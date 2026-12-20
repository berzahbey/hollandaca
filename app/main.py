"""Hollandaca dinleme uygulaması - sunucu.

Kelime listesi + Tatoeba örnek cümleleri + Piper seslendirme + FSRS tekrar sistemi.
"""
import json
import logging
import os
import sqlite3
import threading
import time
import urllib.request
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fsrs import Card, Rating, Scheduler
from pydantic import BaseModel

from . import tatoeba
from .tts import NL_VOICES, TR_VOICES, TTS
from .words import parse

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
log = logging.getLogger("app")

DATA = Path(os.environ.get("DATA_DIR", "/data"))
WORDLIST_DIR = Path(os.environ.get("WORDLIST_DIR", Path(__file__).parent.parent / "data"))
STATIC = Path(__file__).parent / "static"
DATA.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA / "app.db"

DEFAULT_SETTINGS = {
    "new_per_day": int(os.environ.get("NEW_PER_DAY", 15)),
    "new_zin_per_day": int(os.environ.get("NEW_ZIN_PER_DAY", 8)),
    "nl_voice": os.environ.get("NL_VOICE", "edge:nl-NL-FennaNeural"),
    "tr_voice": os.environ.get("TR_VOICE", "edge:tr-TR-EmelNeural"),
}

tts = TTS(DATA)
scheduler = Scheduler(desired_retention=0.9)
status = {"tatoeba": "bekliyor", "pregen": "bekliyor"}
_db_lock = threading.Lock()


# ---------------------------------------------------------------- veritabanı
def db() -> sqlite3.Connection:
    con = sqlite3.connect(DB_PATH, timeout=30, check_same_thread=False)
    con.row_factory = sqlite3.Row
    return con


SCHEMA = """
CREATE TABLE IF NOT EXISTS words(
  id INTEGER PRIMARY KEY, raw TEXT UNIQUE, tr TEXT, article TEXT, speak TEXT,
  match TEXT, pos INTEGER, source TEXT, difficulty REAL);
CREATE TABLE IF NOT EXISTS sentences(
  id INTEGER PRIMARY KEY, nl TEXT, tr TEXT, en TEXT,
  audio_id INTEGER, audio_user TEXT, audio_license TEXT, has_audio INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS word_sentences(word_id INTEGER, sentence_id INTEGER, rank INTEGER,
  PRIMARY KEY(word_id, sentence_id));
CREATE TABLE IF NOT EXISTS cards(word_id INTEGER PRIMARY KEY, data TEXT, due TEXT,
  first_seen TEXT, reps INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS reviews(id INTEGER PRIMARY KEY, word_id INTEGER, rating INTEGER, ts TEXT);
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
"""


def meta_get(con, key, default=None):
    r = con.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
    return json.loads(r[0]) if r else default


def meta_set(con, key, value):
    con.execute("INSERT OR REPLACE INTO meta VALUES(?,?)", (key, json.dumps(value)))


def settings(con) -> dict:
    s = {**DEFAULT_SETTINGS, **meta_get(con, "settings", {})}
    # Listeden çıkarılmış bir ses seçiliyse varsayılana dön
    if s["nl_voice"] not in NL_VOICES:
        s["nl_voice"] = NL_VOICES[0]
    if s["tr_voice"] not in TR_VOICES:
        s["tr_voice"] = TR_VOICES[0]
    return s


def difficulty(p: dict) -> float:
    """Bebek seviyesi önce: kısa, tek anlamlı, lidwoord'lu (somut isim) kelimeler."""
    head = p["heads"][0]
    return (len(head) + 3 * (len(p["heads"]) - 1) + 4 * head.count(" ")
            + (0 if p["article"] else 2) + (1 if p["plural"] else 0))


def migrate(con):
    cols = {r[1] for r in con.execute("PRAGMA table_info(words)")}
    if "kind" not in cols:
        con.execute("ALTER TABLE words ADD COLUMN kind TEXT DEFAULT 'woord'")
    if "niveau" not in cols:
        con.execute("ALTER TABLE words ADD COLUMN niveau INTEGER DEFAULT 0")


NIVEAUS = {n["niveau"]: n for n in json.loads(
    (WORDLIST_DIR / "zinnen" / "niveaus.json").read_text(encoding="utf-8"))}


def import_zinnen():
    """data/zinnen/zinnen.tsv: niveau<TAB>turkce<TAB>hollandaca (Cümle kur bölümü)."""
    with _db_lock, db() as con:
        pos = con.execute("SELECT COALESCE(MAX(pos),0) FROM words").fetchone()[0]
        added = 0
        for line in (WORDLIST_DIR / "zinnen" / "zinnen.tsv").read_text(encoding="utf-8").splitlines()[1:]:
            parts = line.split("\t")
            if len(parts) != 3 or not parts[0].isdigit():
                continue
            niv, tr, nl = int(parts[0]), parts[1].strip(), parts[2].strip()
            if con.execute("SELECT 1 FROM words WHERE raw=?", (nl,)).fetchone():
                continue
            pos += 1
            con.execute(
                "INSERT INTO words(raw,tr,speak,match,pos,source,difficulty,kind,niveau)"
                " VALUES(?,?,?,?,?,?,?,?,?)",
                (nl, tr, nl, "[]", pos, "zinnen.tsv", niv, "zin", niv))
            added += 1
        log.info("cümle kalıpları: %d yeni cümle", added)


def import_wordlists():
    """data/ klasöründeki tüm .tsv dosyalarını (hollandaca<TAB>turkce) içe aktarır."""
    with _db_lock, db() as con:
        pos = con.execute("SELECT COALESCE(MAX(pos),0) FROM words").fetchone()[0]
        added = 0
        for f in sorted(WORDLIST_DIR.glob("*.tsv")):
            for line in f.read_text(encoding="utf-8").splitlines()[1:]:
                if "\t" not in line:
                    continue
                nl, tr = line.split("\t", 1)
                if con.execute("SELECT 1 FROM words WHERE raw=?", (nl,)).fetchone():
                    continue
                p = parse(nl)
                pos += 1
                con.execute(
                    "INSERT INTO words(raw,tr,article,speak,match,pos,source,difficulty)"
                    " VALUES(?,?,?,?,?,?,?,?)",
                    (nl, tr, p["article"], p["speak"], json.dumps(p["match"]), pos, f.name,
                     difficulty(p)))
                added += 1
        log.info("kelime listesi: %d yeni kelime", added)


# --------------------------------------------------------- tatoeba eşleştirme
def link_sentences(con):
    """Her kelime için en uygun 5 örnek cümleyi seç."""
    rows = con.execute("SELECT id, nl, tr, has_audio FROM sentences").fetchall()
    index: dict[str, set[int]] = {}
    info = {}
    for r in rows:
        toks = tatoeba.tokens(r["nl"])
        info[r["id"]] = (toks, r["tr"], r["has_audio"])
        for t in set(toks):
            index.setdefault(t, set()).add(r["id"])

    con.execute("DELETE FROM word_sentences")
    for w in con.execute("SELECT id, match FROM words WHERE kind='woord'").fetchall():
        cands = set()
        for phrase in json.loads(w["match"]):
            pt = tatoeba.tokens(phrase)
            if not pt:
                continue
            ids = set(index.get(pt[0], set()))
            for t in pt[1:]:
                ids &= index.get(t, set())
            if len(pt) > 1:  # kelime grubu: sırayla geçmeli
                ids = {i for i in ids if " ".join(pt) in " ".join(info[i][0])}
            cands |= ids
        # Türkçe çevirisi olan, sesli ve kısa cümleler önce
        best = sorted(cands, key=lambda i: (info[i][1] is None, not info[i][2], len(info[i][0])))[:5]
        for rank, sid in enumerate(best):
            con.execute("INSERT INTO word_sentences VALUES(?,?,?)", (w["id"], sid, rank))


def tatoeba_job():
    with db() as con:
        if meta_get(con, "tatoeba_done"):
            status["tatoeba"] = "hazır"
            return
    try:
        def progress(msg):
            status["tatoeba"] = msg
        sents = tatoeba.fetch_all(DATA / "tatoeba", progress)
        if not sents:
            status["tatoeba"] = "indirilemedi (internet?), sonra tekrar denenecek"
            return
        status["tatoeba"] = f"{len(sents)} cümle kaydediliyor"
        with _db_lock, db() as con:
            con.execute("DELETE FROM sentences")
            con.executemany(
                "INSERT INTO sentences VALUES(?,?,?,?,?,?,?,?)",
                [(s["id"], s["nl"], s["tr"], s["en"],
                  (s["audio"] or {}).get("audio_id"), (s["audio"] or {}).get("user"),
                  (s["audio"] or {}).get("license"), 1 if s["audio"] else 0) for s in sents])
            status["tatoeba"] = "kelimeler cümlelerle eşleştiriliyor"
            link_sentences(con)
            meta_set(con, "tatoeba_done", True)
        status["tatoeba"] = "hazır"
    except Exception as e:
        log.exception("tatoeba")
        status["tatoeba"] = f"hata: {e}"


def pregen_job():
    """Sıradaki kelimelerin seslerini arka planda hazırla (ilk dinleme beklemesin)."""
    time.sleep(5)
    while True:
        try:
            with db() as con:
                s = settings(con)
                lvl = zin_level(con)
                rows = con.execute(
                    """SELECT w.id, w.speak, w.tr FROM words w LEFT JOIN cards c ON c.word_id=w.id
                       WHERE NOT (w.kind='zin' AND c.due IS NULL AND w.niveau>?)
                       ORDER BY (c.due IS NULL), c.due, w.difficulty, w.pos LIMIT 80""", (lvl,)).fetchall()
                items = [(NIVEAUS[n]["uitleg"], s["tr_voice"]) for n in NIVEAUS if n <= lvl]
                for r in rows:
                    items.append((r["speak"], s["nl_voice"]))
                    items.append((r["tr"], s["tr_voice"]))
                    for st in con.execute(
                            """SELECT s.nl, s.tr FROM word_sentences ws JOIN sentences s ON s.id=ws.sentence_id
                               WHERE ws.word_id=? ORDER BY rank LIMIT 2""", (r["id"],)):
                        items.append((st["nl"], s["nl_voice"]))
                        if st["tr"]:
                            items.append((st["tr"], s["tr_voice"]))
            todo = [it for it in items if not tts.cache_path(it[0], it[1], False).exists()]
            status["pregen"] = f"{len(todo)} ses hazırlanacak" if todo else "hazır"
            for text, voice in todo[:20]:
                tts.speak(text, voice)
            # internet sesi çalışmıyorsa bir süre zorlamayalım
            time.sleep(300 if time.time() - tts.failed_at < 300 else (2 if todo else 60))
        except Exception as e:
            status["pregen"] = f"hata: {e}"
            log.exception("pregen")
            time.sleep(120)


@asynccontextmanager
async def lifespan(app):
    with db() as con:
        con.executescript(SCHEMA)
        migrate(con)
    import_wordlists()
    import_zinnen()

    def tatoeba_loop():
        while True:
            tatoeba_job()
            if status["tatoeba"] == "hazır" or status["tatoeba"].startswith("hata"):
                return
            time.sleep(1800)

    threading.Thread(target=tatoeba_loop, daemon=True).start()
    threading.Thread(target=pregen_job, daemon=True).start()
    yield


app = FastAPI(title="Hollandaca", lifespan=lifespan)


# --------------------------------------------------------------- yardımcılar
def now() -> datetime:
    return datetime.now(timezone.utc)


def today_start() -> str:
    n = datetime.now().astimezone()
    return n.replace(hour=0, minute=0, second=0, microsecond=0).astimezone(timezone.utc).isoformat()


def stage(con) -> dict:
    """Çocuk gibi ilerleme: önce sadece kelime, sonra kısa cümle, sonra uzun cümle."""
    learned = con.execute("SELECT COUNT(*) FROM cards c JOIN words w ON w.id=c.word_id"
                          " WHERE w.kind='woord' AND c.reps>=3").fetchone()[0]
    if learned < 50:
        return {"level": 1, "name": "Bebek: tek kelimeler", "max_words": 5, "learned": learned, "next": 50}
    if learned < 200:
        return {"level": 2, "name": "Çocuk: kısa cümleler", "max_words": 8, "learned": learned, "next": 200}
    if learned < 500:
        return {"level": 3, "name": "Okul: günlük cümleler", "max_words": 12, "learned": learned, "next": 500}
    return {"level": 4, "name": "Yetişkin: uzun cümleler", "max_words": 16, "learned": learned, "next": None}


def word_item(con, wid: int, is_new: bool, max_words: int | None = None) -> dict:
    w = con.execute("SELECT * FROM words WHERE id=?", (wid,)).fetchone()
    c = con.execute("SELECT reps FROM cards WHERE word_id=?", (wid,)).fetchone()
    reps = c["reps"] if c else 0
    if max_words is None:
        max_words = stage(con)["max_words"]
    sents = []
    # Kelime önce tek başına duyulur; 2. karşılaşmadan sonra cümle içinde
    if w["kind"] == "zin":
        return {"id": w["id"], "kind": "zin", "speak": w["speak"], "tr": w["tr"], "is_new": is_new,
                "reps": reps, "niveau": w["niveau"], "sentences": []}
    if reps >= 2:
        rows = con.execute(
            """SELECT s.id, s.nl, s.tr, s.has_audio FROM word_sentences ws
               JOIN sentences s ON s.id=ws.sentence_id WHERE ws.word_id=? ORDER BY rank""",
            (wid,)).fetchall()
        sents = [dict(s) for s in rows if len(s["nl"].split()) <= max_words][:3]
    return {"id": w["id"], "kind": "woord", "speak": w["speak"], "tr": w["tr"], "is_new": is_new,
            "reps": reps, "sentences": sents}


def zin_level(con=None) -> int:
    """Açık olan en yüksek cümle seviyesi: önceki seviyenin %80'i bilinince sonraki açılır."""
    own = con is None
    con = con or db()
    try:
        level = 1
        for niv in sorted(NIVEAUS):
            total, known = con.execute(
                """SELECT COUNT(*), SUM(CASE WHEN c.reps>=2 THEN 1 ELSE 0 END) FROM words w
                   LEFT JOIN cards c ON c.word_id=w.id WHERE w.kind='zin' AND w.niveau=?""",
                (niv,)).fetchone()
            level = niv
            if total and (known or 0) < 0.8 * total:
                break
        return level
    finally:
        if own:
            con.close()


def kind_counts(con, kind: str) -> dict:
    s = settings(con)
    limit = s["new_per_day"] if kind == "woord" else s["new_zin_per_day"]
    q = "SELECT COUNT(*) FROM cards c JOIN words w ON w.id=c.word_id WHERE w.kind=? AND "
    total = con.execute("SELECT COUNT(*) FROM words WHERE kind=?", (kind,)).fetchone()[0]
    seen = con.execute(q + "1", (kind,)).fetchone()[0]
    due = con.execute(q + "c.due<=?", (kind, now().isoformat())).fetchone()[0]
    new_today = con.execute(q + "c.first_seen>=?", (kind, today_start())).fetchone()[0]
    return {"total": total, "seen": seen, "due": due, "new_today": new_today,
            "new_left": max(0, min(limit - new_today, total - seen))}


# ---------------------------------------------------------------------- API
@app.get("/api/status")
def api_status():
    with db() as con:
        woord, zin = kind_counts(con, "woord"), kind_counts(con, "zin")
        lvl = zin_level(con)
        reviews_today = con.execute("SELECT COUNT(*) FROM reviews WHERE ts>=?", (today_start(),)).fetchone()[0]
        sentences = con.execute("SELECT COUNT(*) FROM sentences").fetchone()[0]
        return {
            **woord, "zin": {**zin, "level": lvl, "naam": NIVEAUS[lvl]["naam"], "levels": len(NIVEAUS)},
            "reviews_today": reviews_today, "sentences": sentences,
            "tatoeba": status["tatoeba"], "pregen": status["pregen"], "settings": settings(con),
            "voices": {"nl": NL_VOICES, "tr": TR_VOICES}, "stage": stage(con),
        }


@app.get("/api/next")
def api_next(n: int = 10, kind: str = "woord"):
    """Önce vakti gelen tekrarlar, sonra günlük sınır kadar yeni kelime/cümle."""
    if kind not in ("woord", "zin"):
        raise HTTPException(400, "kind")
    with db() as con:
        items = []
        for r in con.execute(
                """SELECT c.word_id FROM cards c JOIN words w ON w.id=c.word_id
                   WHERE w.kind=? AND c.due<=? ORDER BY c.due LIMIT ?""", (kind, now().isoformat(), n)):
            items.append(word_item(con, r["word_id"], False))
        room = min(n - len(items), kind_counts(con, kind)["new_left"])
        if room > 0:
            lvl = zin_level(con) if kind == "zin" else 0
            started = {r[0] for r in con.execute(
                "SELECT DISTINCT w.niveau FROM words w JOIN cards c ON c.word_id=w.id WHERE w.kind='zin'")}
            for r in con.execute(
                    """SELECT id FROM words WHERE kind=? AND (?='woord' OR niveau<=?)
                       AND id NOT IN (SELECT word_id FROM cards) ORDER BY difficulty, pos LIMIT ?""",
                    (kind, kind, lvl, room)):
                it = word_item(con, r["id"], True)
                if kind == "zin" and it["niveau"] not in started:  # yeni seviye: önce açıklama
                    it["uitleg"] = NIVEAUS[it["niveau"]]["uitleg"]
                    started.add(it["niveau"])
                items.append(it)
    return items


@app.get("/api/listen")
def api_listen(n: int = 40):
    """Eller serbest dinleme: öğrenilmekte olan kelime ve cümleler + biraz yeni kelime."""
    with db() as con:
        ids = [r[0] for r in con.execute("SELECT word_id FROM cards ORDER BY due LIMIT ?", (n,))]
        if len(ids) < n:
            ids += [r[0] for r in con.execute(
                """SELECT id FROM words WHERE kind='woord' AND id NOT IN (SELECT word_id FROM cards)
                   ORDER BY difficulty, pos LIMIT ?""", (n - len(ids),))]
        return [word_item(con, i, False) for i in ids]


class Review(BaseModel):
    word_id: int
    rating: int  # 1=Tekrar 2=Zor 3=İyi 4=Kolay


@app.post("/api/review")
def api_review(r: Review):
    if r.rating not in (1, 2, 3, 4):
        raise HTTPException(400, "rating 1-4")
    with _db_lock, db() as con:
        row = con.execute("SELECT data, first_seen, reps FROM cards WHERE word_id=?", (r.word_id,)).fetchone()
        card = Card.from_dict(json.loads(row["data"])) if row else Card()
        card, _ = scheduler.review_card(card, Rating(r.rating))
        con.execute(
            "INSERT OR REPLACE INTO cards VALUES(?,?,?,?,?)",
            (r.word_id, json.dumps(card.to_dict()), card.due.isoformat(),
             row["first_seen"] if row else now().isoformat(), (row["reps"] if row else 0) + 1))
        con.execute("INSERT INTO reviews(word_id,rating,ts) VALUES(?,?,?)",
                    (r.word_id, r.rating, now().isoformat()))
    return {"due": card.due.isoformat(), "in_minutes": round((card.due - now()).total_seconds() / 60)}


class Settings(BaseModel):
    new_per_day: int | None = None
    new_zin_per_day: int | None = None
    nl_voice: str | None = None
    tr_voice: str | None = None


@app.post("/api/settings")
def api_settings(body: Settings):
    with _db_lock, db() as con:
        s = meta_get(con, "settings", {})
        for k, v in body.model_dump(exclude_none=True).items():
            s[k] = v
        meta_set(con, "settings", s)
    return api_status()["settings"]


@app.get("/api/words")
def api_words(q: str = ""):
    with db() as con:
        rows = con.execute(
            """SELECT w.id, w.kind, w.raw, w.tr, c.due, c.reps FROM words w LEFT JOIN cards c ON c.word_id=w.id
               WHERE w.raw LIKE ? OR w.tr LIKE ? ORDER BY w.pos LIMIT 300""",
            (f"%{q}%", f"%{q}%")).fetchall()
        return [dict(r) for r in rows]


@app.get("/api/word/{wid}")
def api_word(wid: int):
    with db() as con:
        return word_item(con, wid, False)


@app.get("/api/tts")
def api_tts(text: str, lang: str = "nl", slow: bool = False, voice: str | None = None):
    text = text.strip()[:500]
    if not text:
        raise HTTPException(400, "boş metin")
    with db() as con:
        s = settings(con)
    v = voice or (s["nl_voice"] if lang == "nl" else s["tr_voice"])
    if v not in NL_VOICES + TR_VOICES:
        raise HTTPException(400, "bilinmeyen ses")
    try:
        path = tts.speak(text, v, slow)
    except Exception as e:
        log.exception("tts")
        raise HTTPException(503, f"seslendirme hatası: {e}")
    return FileResponse(path, media_type="audio/mpeg", headers={"Cache-Control": "max-age=31536000"})


@app.get("/api/sentence_audio/{sid}")
def api_sentence_audio(sid: int):
    """Tatoeba'daki gerçek insan sesi (varsa)."""
    with db() as con:
        r = con.execute("SELECT audio_id, has_audio FROM sentences WHERE id=?", (sid,)).fetchone()
    if not r or not r["has_audio"] or not r["audio_id"]:
        raise HTTPException(404, "kayıt yok")
    path = DATA / "cache" / "human" / f"{r['audio_id']}.mp3"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            req = urllib.request.Request(tatoeba.AUDIO_URL.format(audio_id=r["audio_id"]),
                                         headers={"User-Agent": "hollandaca-app"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                path.write_bytes(resp.read())
        except Exception as e:
            raise HTTPException(503, f"indirilemedi: {e}")
    return FileResponse(path, media_type="audio/mpeg", headers={"Cache-Control": "max-age=31536000"})


@app.post("/api/retry_tatoeba")
def api_retry_tatoeba():
    with db() as con:
        meta_set(con, "tatoeba_done", False)
    threading.Thread(target=tatoeba_job, daemon=True).start()
    return {"ok": True}


app.mount("/", StaticFiles(directory=STATIC, html=True), name="static")
