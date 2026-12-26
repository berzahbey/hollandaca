"""Hollandaca dinle - bölüm bölüm, tamamen sesli dersler.

Her bölüm: 10-15 kelime + bu kelimelerle cümleler, her cümle 3 zamanda (şimdi / dün / yarın).
1. tur: sırayla ve tekrarlı. Sonraki turlar: kelimeler, cümleler ve zamanlar karışık.
Bölüm, kullanıcı "Öğrendim" diyene kadar döner. Kaldığı yer sunucuda saklanır.
"""
import json
import logging
import os
import random
import re
import asyncio
import hashlib
import sqlite3
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from . import books, news, seviye, speech
from .tts import NL_VOICES, TR_VOICES, TTS

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
log = logging.getLogger("app")

DATA = Path(os.environ.get("DATA_DIR", "/data"))
CONTENT = Path(os.environ.get("WORDLIST_DIR", Path(__file__).parent.parent / "data"))
STATIC = Path(__file__).parent / "static"
DATA.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA / "app.db"

LESSONS = json.loads((CONTENT / "lessen" / "lessen.json").read_text(encoding="utf-8"))


def _load_path() -> tuple[list[int], dict[int, int], list[dict]]:
    """Ders sırası (data/lessen/yol.json): çocuk dil edinimine göre aşamalar. Bölüm numaraları kimlik olarak
    kalır (ilerleme kaydı onlarla tutulur); sadece çalma sırası değişir. Dosya yoksa numara sırası."""
    f = CONTENT / "lessen" / "yol.json"
    stages = json.loads(f.read_text(encoding="utf-8"))["asamalar"] if f.exists() else []
    order, seen = [], set()
    for a in stages:
        for no in a["bolumler"]:
            if 1 <= no <= len(LESSONS) and no not in seen:
                order.append(no); seen.add(no)
    if not stages:
        stages = [{"ad": "", "bolumler": []}]
    order += [no for no in range(1, len(LESSONS) + 1) if no not in seen]  # yolda olmayanlar sona
    stage_of = {}
    for si, a in enumerate(stages):
        for no in a["bolumler"]:
            stage_of.setdefault(no, si)
    return order, stage_of, stages


PATH, STAGE_OF, STAGES = _load_path()
POS = {no: i for i, no in enumerate(PATH)}
# Küçük çocuk aşamasında çalınmayan uzun / bağlaçlı cümleler (çocuk önce kısa cümle kurar)
LONG_WORDS = {"want", "omdat", "als", "toen", "terwijl", "voordat", "nadat", "zodra", "dus", "zodat", "hoewel",
              "totdat", "tenzij", "doordat", "sinds", "maar"}
SHORT_MAX = 7


def is_short_stage(no: int) -> bool:
    si = STAGE_OF.get(no)
    return si is not None and bool(STAGES[si].get("kisa"))


def too_long(text: str) -> bool:
    w = [x.strip(".,!?;:'\"").lower() for x in text.split()]
    return len(w) > SHORT_MAX or bool(LONG_WORDS & set(w)) or bool(re.search(r"\w{4,}, dat ", text.lower()))


def learned() -> set[int]:
    return set(meta_get("learned", []))


def known_lessons(cur: int) -> set[int]:
    """Duymuş sayıldığın bölümler: yolda şu ana kadarki bölümler + "Öğrendim" dediklerin."""
    return set(PATH[: POS.get(cur, 0) + 1]) | learned()


def next_lesson(cur: int) -> int | None:
    """Sonraki ders: yolda hemen sonraki (Zahir: ileri / geri her zaman sırayla, atlama yok)."""
    i = POS.get(cur, -1)
    return PATH[i + 1] if i + 1 < len(PATH) else None


def ders_no(no: int) -> int:
    """Ekranda ve seste gösterilen sıra ("Ders 1"): yol.json'daki yer. Kayıt numarası (bolum) değişmez."""
    return POS.get(no, no - 1) + 1


def prev_lesson(cur: int) -> int | None:
    i = POS.get(cur, 0)
    return PATH[i - 1] if i > 0 else None


def migrate_path():
    """İlk açılışta: eski sırayla geçtiğin bölümler (şu anki bölümden küçükler) öğrenilmiş sayılır."""
    if meta_get("yol_v") == 1:
        return
    if meta_get("learned") is None:
        cur = meta_get("state", {"lesson": 1})["lesson"]
        meta_set("learned", list(range(1, cur)))
    meta_set("yol_v", 1)
TENSES = ("simdi", "gecmis", "gelecek")

VERSION = "2026-12-26 23:30"  # Ayarlar'da görünür: güncellemenin kurulduğunu doğrulamak için

DEFAULT_SETTINGS = {
    "nl_voice": os.environ.get("NL_VOICE", "edge:nl-NL-FennaNeural"),
    "tr_voice": os.environ.get("TR_VOICE", "edge:tr-TR-EmelNeural"),
}

tts = TTS(DATA)
NEWS_DIR = DATA / "news"
library = books.Library(DATA, CONTENT)
status = {"pregen": "bekliyor", "news": "bekliyor"}


# ---------------------------------------------------------------- veritabanı
def db() -> sqlite3.Connection:
    con = sqlite3.connect(DB_PATH, timeout=30, check_same_thread=False)
    con.execute("CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT)")
    con.execute("CREATE TABLE IF NOT EXISTS progress(day TEXT, kind TEXT, key TEXT, seconds REAL DEFAULT 0,"
                " rounds INTEGER DEFAULT 0, said INTEGER DEFAULT 0, correct INTEGER DEFAULT 0,"
                " PRIMARY KEY(day, kind, key))")
    return con


def progress_add(kind: str, key: str, seconds: float = 0, rounds: int = 0, said: int = 0, correct: int = 0):
    day = time.strftime("%Y-%m-%d")  # TZ ortam değişkenine göre yerel gün
    with db() as con:
        con.execute("INSERT OR IGNORE INTO progress(day, kind, key) VALUES(?,?,?)", (day, kind, key))
        con.execute("UPDATE progress SET seconds=seconds+?, rounds=rounds+?, said=said+?, correct=correct+?"
                    " WHERE day=? AND kind=? AND key=?", (seconds, rounds, said, correct, day, kind, key))


def meta_get(key, default=None):
    with db() as con:
        r = con.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
    return json.loads(r[0]) if r else default


def meta_set(key, value):
    with db() as con:
        con.execute("INSERT OR REPLACE INTO meta VALUES(?,?)", (key, json.dumps(value)))


def settings() -> dict:
    s = {**DEFAULT_SETTINGS, **meta_get("settings", {})}
    if s["nl_voice"] not in NL_VOICES:
        s["nl_voice"] = NL_VOICES[0]
    if s["tr_voice"] not in TR_VOICES:
        s["tr_voice"] = TR_VOICES[0]
    return s


def get_state() -> dict:
    st = meta_get("state", {"lesson": 1, "round": 0, "index": 0})
    st["lesson"] = min(max(1, st["lesson"]), len(LESSONS))
    return st


# ------------------------------------------------------------ çalma listesi
def nl(text, slow=False, rol=None):
    d = {"lang": "nl", "text": text, "slow": slow}
    if rol:
        d["rol"] = rol
    return d


# Sahnelerdeki karakterlerin sesleri (sadece Hollandaca ses edge ise; değilse herkes seçili sesle konuşur).
# Biçim: edge:AD|perde|hız
ROLE_VOICES = {
    "papa": "edge:nl-NL-MaartenNeural",
    "mama": "edge:nl-NL-FennaNeural",
    "deniz": "edge:nl-NL-ColetteNeural|+12Hz|+0%",
    "can": "edge:nl-NL-ColetteNeural|+35Hz|+3%",
    "henk": "edge:nl-NL-MaartenNeural|-18Hz|-10%",
    "baas": "edge:nl-NL-MaartenNeural|+10Hz|+6%",
    "juf": "edge:nl-NL-ColetteNeural|+0Hz|-3%",
    "sanne": "edge:nl-NL-FennaNeural|+30Hz|+3%",
    "oma": "edge:nl-NL-FennaNeural|-15Hz|-12%",
    "opa": "edge:nl-NL-MaartenNeural|-25Hz|-12%",
    "tante": "edge:nl-NL-ColetteNeural|-5Hz|+5%",
    "oom": "edge:nl-NL-MaartenNeural|-8Hz|+0%",
    "mevrouw": "edge:nl-NL-ColetteNeural|-8Hz|-4%",
    "meneer": "edge:nl-NL-MaartenNeural|+15Hz|-4%",
}


def voice_for(p: dict, s: dict) -> str:
    if p["lang"] != "nl":
        return s["tr_voice"]
    if p.get("rol") in ROLE_VOICES and s["nl_voice"].startswith("edge:"):
        return ROLE_VOICES[p["rol"]]
    return s["nl_voice"]


def tr(text):
    return {"lang": "tr", "text": text}


def pause(ms):
    return {"pause": ms}


def playlist(lesson_no: int, rnd: int) -> list[dict]:
    """Bir turun parçaları. Her öğe: Hollandaca -> Türkçe -> Hollandaca."""
    les = LESSONS[lesson_no - 1]
    short = is_short_stage(lesson_no)
    words = [(f"k{i}", w["nl"], w["tr"]) for i, w in enumerate(les["kelimeler"])
             if not (short and w["nl"].lower() in LONG_WORDS)]
    sents = [(f"c{i}-{t}", c[t]["nl"], c[t]["tr"])
             for i, c in enumerate(les["cumleler"]) for t in TENSES if not (short and too_long(c[t]["nl"]))]
    pats = [(f"p{i}", p["nl"], p["tr"]) for i, p in enumerate(les.get("kaliplar") or [])]
    questions = {f"c{i}-{t}": c[t]["soru"]
                 for i, c in enumerate(les["cumleler"]) for t in TENSES if "soru" in c[t]}
    items = []
    if rnd == 0:
        # İlk tur: sırayla, Hollandaca üç kez (normal, yavaş, normal)
        items.append({"id": "intro", "parts": [
            tr(f"Ders {ders_no(les['bolum'])}. {les['baslik']}."), pause(1000)]})
        items += explanation_items(les, short)
        items.append({"id": "intro-k", "parts": [tr("Önce kelimeler."), pause(1200)]})
        for iid, n, t in words:
            img = les["kelimeler"][int(iid[1:])].get("hayal")
            pre = [tr(img), pause(1500)] if img else []
            items.append({"id": iid, "parts": pre + [nl(n), pause(700), nl(n, True), pause(1200),
                                                     tr(t), pause(700), nl(n), pause(1500)]})
        items.append({"id": "intro2", "parts": [
            tr("Şimdi cümleler. Her cümle önce şimdiki, sonra geçmiş, sonra gelecek zamanda."),
            pause(1200)]})
        for iid, n, t in sents:
            items.append({"id": iid, "parts": [nl(n), pause(800), nl(n, True), pause(1500),
                                               tr(t), pause(800), nl(n), pause(1800)]})
        if pats:
            items.append({"id": "intro-p", "parts": [tr("Şimdi aynı kelimeler başka durumlarda."), pause(1200)]})
            for iid, n, t in pats:
                items.append({"id": iid, "parts": [nl(n), pause(800), nl(n, True), pause(1200),
                                                   tr(t), pause(800), nl(n), pause(1600)]})
        items += scene_items(les, rnd)
    else:
        # Sonraki turlar: karışık; 2. turda cümleler hâlâ iki kez Hollandaca.
        # Zahir: her tur bölümün açıklamasıyla başlasın, sonra ders devam etsin (düğme sadece tekrar için).
        expl = explanation_items(les, short)
        if expl:
            items.append({"id": "intro", "parts": [tr(f"Ders {ders_no(les['bolum'])}. Önce kısa açıklama."), pause(900)]})
            items += expl
            items.append({"id": "intro-k", "parts": [tr("Şimdi ders."), pause(1200)]})
        mixed = words + sents + pats
        rng = random.Random(f"{lesson_no}-{rnd}")
        rng.shuffle(mixed)
        for iid, n, t in mixed:
            q = questions.get(iid)
            if q and rng.random() < 0.5:
                # Soru-cevap: soru -> Türkçesi -> düşünme arası -> cevap
                items.append({"id": iid + "-soru", "parts": [
                    nl(q["nl"]), pause(800), tr(q["tr"]), pause(2500),
                    nl(n), pause(800), tr(t), pause(800), nl(n), pause(1600)]})
                continue
            parts = [nl(n), pause(800)]
            if rnd == 1 and iid.startswith("c"):
                parts += [nl(n, True), pause(1200)]
            parts += [tr(t), pause(800), nl(n), pause(1600)]
            items.append({"id": iid, "parts": parts})
        items += scene_items(les, rnd)
        items += review_items(lesson_no, rnd)
    return items


def scene_items(les: dict, rnd: int) -> list[dict]:
    """Aile sahnesi (lessen.json "sahne"): her karakter kendi sesiyle. 1. tur: önce Türkçe giriş, sahnenin tamamı
    Hollandaca, sonra satır satır Türkçesiyle, sonra yine tamamı. 2.-3. tur: tamamı + satır satır.
    4. turdan sonra Türkçesiz (çocuk gibi bağlamdan anla); "anlatici" satırları Türkçe sahne notudur."""
    sc = les.get("sahne")
    if not sc:
        return []
    lines = sc["satirlar"]

    def full(tag):
        parts = []
        for ln in lines:
            parts += ([tr(ln["tr"]), pause(900)] if ln["rol"] == "anlatici" else [nl(ln["nl"], rol=ln["rol"]), pause(650)])
        return {"id": f"sahne-{tag}", "parts": parts + [pause(1500)]}

    out = [{"id": "sahne", "parts": [tr("Şimdi kısa bir sahne." if rnd else "Şimdi kısa bir sahne. " + sc["giris"]),
                                     pause(1200)]}, full("a")]
    if rnd <= 2:
        out.append({"id": "sahne-tr", "parts": [tr("Şimdi satır satır."), pause(900)]})
        for i, ln in enumerate(lines):
            if ln["rol"] == "anlatici":
                out.append({"id": f"sahne-{i}", "parts": [tr(ln["tr"]), pause(900)]})
                continue
            out.append({"id": f"sahne-{i}", "parts": [nl(ln["nl"], rol=ln["rol"]), pause(800), tr(ln["tr"]), pause(800),
                                                      nl(ln["nl"], rol=ln["rol"]), pause(1400)]})
    if rnd == 0 or rnd > 2:
        out.append(full("b"))
    return out


def explanation_items(les: dict, short: bool = False) -> list[dict]:
    """Bölümün sesli dilbilgisi açıklaması (lessen.json "aciklama"): Türkçe anlatım + Hollandaca örnekler.
    short: küçük çocuk aşamasında bağlaç anlatan parçalar (ve örnekleri) atlanır."""
    out, skip = [], False
    for i, p in enumerate(les.get("aciklama") or []):
        if p.get("tr"):
            skip = short and bool(LONG_WORDS & {x.strip("{}.,'").lower() for x in p["tr"].split()[:2]})
        if skip:
            continue
        if p.get("tr"):
            parts = [tr(p["tr"]), pause(900)]
            if p.get("nl_uitleg"):  # aynı açıklama basit Hollandaca
                parts += [nl(p["nl_uitleg"]), pause(1200)]
            out.append({"id": f"aciklama-{i}", "parts": parts})
        elif p.get("nl"):
            out.append({"id": f"aciklama-{i}", "parts": [nl(p["nl"]), pause(700), nl(p["nl"], True), pause(1500)]})
    return out


SPACING = (1, 2, 4, 8, 16, 32)  # kaç bölüm geriden tekrar: aralıklı tekrar


def review_items(lesson_no: int, rnd: int) -> list[dict]:
    """Karışık turların sonuna: (1) konuşmada zorlandığın cümleler, (2) önceki bölümlerden aralıklı tekrar
    (1, 2, 4, 8, 16... bölüm geriden; her turda farklı bölümler ve farklı kelime/cümleler)."""
    out = []
    rng = random.Random(f"tekrar-{lesson_no}-{rnd}")
    wrong = meta_get("speak_wrong", {})
    known = known_lessons(lesson_no)
    hard = []
    for sid, n in sorted(wrong.items(), key=lambda x: -x[1]):
        try:
            if int(sid.split("-")[0]) in known:
                hard.append(speak_item(sid))
        except Exception:
            continue
        if len(hard) >= 4:
            break
    if hard:
        out.append({"id": "zor", "parts": [tr("Konuşmada zorlandığın cümleler."), pause(1000)]})
        for it in hard:
            out.append({"id": "zor-" + it["id"], "parts": [
                nl(it["nl"]), pause(800), nl(it["nl"], True), pause(1200), tr(it["tr"]), pause(800),
                nl(it["nl"]), pause(1600)]})
    i = POS.get(lesson_no, 0)
    back = [PATH[i - d] for d in SPACING if i - d >= 0]
    if back:
        k = len(back)
        picks = [back[(rnd + i) % k] for i in range(min(3, k))]
        out.append({"id": "tekrar", "parts": [tr("Şimdi önceki bölümlerden tekrar."), pause(1000)]})
        for no in picks:
            les = LESSONS[no - 1]
            w = rng.choice(les["kelimeler"])
            ci = rng.randrange(len(les["cumleler"]))
            c = les["cumleler"][ci][rng.choice(TENSES)]
            if is_short_stage(lesson_no) and too_long(c["nl"]):
                c = les["cumleler"][ci]["simdi"]
            for iid, n, t in ((f"t{no}-k", w["nl"], w["tr"]), (f"t{no}-c{ci}", c["nl"], c["tr"])):
                out.append({"id": iid, "parts": [nl(n), pause(800), tr(t), pause(800), nl(n), pause(1600)]})
    return out


def news_playlist(news_id: str, rnd: int) -> list[dict]:
    """1. tur: cümle cümle (Hollandaca, Türkçe, yavaş Hollandaca).
    Sonraki turlar: önce haberin tamamı akıcı Hollandaca (gerçek haber gibi), sonra cümle cümle."""
    d = news.load(NEWS_DIR, news_id)
    intro = "Bugünün Hollandaca haberleri." if d.get("dil", "nl") == "nl" else "Bugünün Türkçe haberleri, Hollandaca."
    items = [{"id": "intro", "parts": [tr(intro), pause(1000)]}]
    for h, art in enumerate(d["haberler"]):
        cs = art["cumleler"]
        items.append({"id": f"h{h}", "parts": [tr(f"Haber {h + 1}."), pause(800)]})
        if rnd <= 1:
            items += news_words(h, cs)
        if rnd > 0:
            full = []
            for c in cs:
                full += [nl(c["nl"]), pause(450)]
            items.append({"id": f"h{h}-tam", "parts": full + [pause(2000)]})
        for i, c in enumerate(cs):
            parts = [nl(c["nl"]), pause(800), tr(c["tr"]), pause(800)]
            if rnd == 0:
                parts += [nl(c["nl"], True), pause(1500)]
            else:
                parts += [nl(c["nl"]), pause(1200)]
            items.append({"id": f"h{h}-{i}", "parts": parts})
    return items


_word_tr_lock = threading.Lock()


def word_tr(words: list[str]) -> dict[str, str]:
    """Kelimelerin Türkçesi; bir kere çevrilip news/kelimeler.json'da saklanır."""
    f = NEWS_DIR / "kelimeler.json"
    with _word_tr_lock:
        cache = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
        new = False
        for w in words:
            if w not in cache:
                try:
                    cache[w] = news.translate(w, "nl", "tr").strip().rstrip(".")
                    new = True
                except Exception as e:
                    log.warning("kelime çevrilemedi %s: %s", w, e)
        if new:
            NEWS_DIR.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
    return {w: cache[w] for w in words if cache.get(w)}


def news_words(h: int, cs: list[dict], limit: int = 5) -> list[dict]:
    """Haberi dinlemeden önce: haberde geçen, derslerde henüz duymadığın en sık kelimeler."""
    lesson = get_state()["lesson"]
    known = _cov_cache.get(("known", lesson))
    if known is None:
        known = _cov_cache[("known", lesson)] = seviye.known_words(LESSONS, known_lessons(lesson))
    count: dict[str, int] = {}
    form: dict[str, str] = {}
    for c in cs:
        for i, w in enumerate(seviye.TOKEN.findall(c["nl"])):
            if (i > 0 and w[:1].isupper()) or len(w) < 4:
                continue
            st = seviye.stem(w)
            if st in known:
                continue
            count[st] = count.get(st, 0) + 1
            form.setdefault(st, w.lower())
    top = [form[st] for st, _ in sorted(count.items(), key=lambda x: (-x[1], x[0]))[:limit]]
    if not top:
        return []
    trs = word_tr(top)
    out = [{"id": f"h{h}-kelimeler", "parts": [tr("Önce bu haberdeki yeni kelimeler."), pause(900)]}]
    for w in top:
        if w in trs and trs[w].lower() != w:
            out.append({"id": f"h{h}-k-{w}", "parts": [nl(w), pause(600), nl(w, True), pause(900),
                                                       tr(trs[w]), pause(700), nl(w), pause(1300)]})
    out.append({"id": f"h{h}-dinle", "parts": [tr("Şimdi haberi dinle."), pause(900)]})
    return out if len(out) > 2 else []


def book_playlist(bid: str, part: int, rnd: int) -> list[dict]:
    """1. tur cümle cümle (Hollandaca, Türkçe, yavaş Hollandaca);
    sonraki turlar: önce parçanın tamamı akıcı Hollandaca, sonra cümle cümle."""
    cs = library.part(bid, part)
    items = []
    if rnd > 0:
        full = []
        for c in cs:
            full += [nl(c["nl"]), pause(450)]
        items.append({"id": "tam", "parts": full + [pause(2000)]})
    for i, c in enumerate(cs):
        parts = [nl(c["nl"]), pause(800), tr(c["tr"]), pause(800)]
        parts += [nl(c["nl"], True), pause(1500)] if rnd == 0 else [nl(c["nl"]), pause(1200)]
        items.append({"id": f"c{i}", "parts": parts})
    return items


def _try(fn, *a):
    try:
        return fn(*a)
    except Exception:
        log.exception("haber")
        return None


def build_news() -> bool:
    """Bugünün Hollandaca ve Türkçe haberlerini hazırla; durum yazısına hatayı da koy."""
    status["news"] = "hazırlanıyor"
    ok, errs = [], []
    for lang in ("nl", "tr"):
        try:
            if news.build_today(NEWS_DIR, lang):
                ok.append(lang)
        except Exception as e:
            log.exception("haber %s", lang)
            errs.append(f"{'Hollandaca' if lang == 'nl' else 'Türkçe'}: {e}")
    status["news"] = "hazır" if ok and not errs else ("kısmen hazır; " if ok else "alınamadı; ") + " | ".join(errs)
    for n in news.list_news(NEWS_DIR)[:2]:  # yeni kelimelerin çevirisi önceden hazır olsun
        _try(news_playlist, n["id"], 0)
    return bool(ok)


def news_job():
    """Her gün haberleri hazırla: 6 saatte bir; alınamazsa 30 dakika sonra yeniden dene."""
    time.sleep(20)
    while True:
        try:
            ok = build_news()
        except Exception as e:
            ok = False
            status["news"] = f"hata: {e}"
            log.exception("news")
        time.sleep(6 * 3600 if ok else 1800)


def lesson_texts(lesson_no: int):
    seen = set()
    for rnd in (0, 1, 2, 3):
        for it in expand_items(playlist(lesson_no, rnd)):
            for p in it["parts"]:
                if "text" in p:
                    key = (p["lang"], p["text"], p.get("slow", False), p.get("rol"))
                    if key not in seen:
                        seen.add(key)
                        yield p


def pregen_job():
    """Şu anki ve sonraki bölümün seslerini önceden hazırla."""
    time.sleep(3)
    while True:
        try:
            s, st = settings(), get_state()
            todo = []
            for no in (st["lesson"], next_lesson(st["lesson"])):
                if no:
                    for p in lesson_texts(no):
                        v, text, slow = voice_for(p, s), p["text"], p.get("slow", False)
                        if not tts.cache_path(text, v, slow).exists():
                            todo.append((text, v, slow))
            status["pregen"] = f"{len(todo)} ses hazırlanacak" if todo else "hazır"
            if not todo:
                gap = meta_get("gap", 1.0)
                for r in (st["round"], st["round"] + 1):
                    build_round(st["lesson"], r, gap)
            before = tts.fallbacks
            list(_tts_pool.map(lambda k: tts.speak(*k), todo[:TTS_WORKERS * 4]))  # paralel
            # yedek sese düştüyse (ses servisi çalışmıyor) aşağıdaki uzun bekleme devreye girer
            time.sleep(300 if time.time() - tts.failed_at < 300 else (1 if todo else 30))
        except Exception as e:
            status["pregen"] = f"hata: {e}"
            log.exception("pregen")
            time.sleep(120)


# ----------------------------------------------- tur = tek ses dosyası
# iPhone kilitliyken sayfadaki zamanlayıcılar durur; bu yüzden her tur, aralar dahil,
# tek bir MP3 olarak üretilir. Telefon bunu bir podcast gibi kesintisiz çalar.
SR = 24000
ROUND_DIR = DATA / "cache" / "rounds"
_round_lock = threading.Lock()


def pcm(path: Path) -> bytes:
    return subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-i", str(path), "-ar", str(SR), "-ac", "1",
         "-f", "s16le", "pipe:1"], capture_output=True, check=True).stdout


def build_round(lesson_no: int, rnd: int, gap: float) -> tuple[Path, list[float]]:
    return render(playlist(lesson_no, rnd), f"{lesson_no}-{rnd}", gap)


TTS_WORKERS = int(os.environ.get("TTS_WORKERS", "6"))
_tts_pool = ThreadPoolExecutor(max_workers=TTS_WORKERS, thread_name_prefix="tts")


_NL_MARK = re.compile(r"\{([^{}]+)\}")


def strip_marks(text: str) -> str:
    """Ekranda ve tek sesli yerlerde: {..} işaretlerini kaldır."""
    return _NL_MARK.sub(r"\1", text or "")


def expand_items(items: list[dict]) -> list[dict]:
    """Türkçe metindeki {Hollandaca} parçalar Türkçe sesle bozuk okunuyor: onları ayrı Hollandaca
    konuşmaya böl (ör. "{Want}, çünkü demek." -> nl "Want" + tr "çünkü demek.")."""
    out = []
    for it in items:
        parts = []
        for p in it["parts"]:
            if p.get("lang") != "tr" or "{" not in p.get("text", ""):
                parts.append(p)
                continue
            pos = 0
            for m in _NL_MARK.finditer(p["text"]):
                seg = re.sub(r"[()]", " ", p["text"][pos:m.start()]).strip(" ,;:/+=-")
                if re.search(r"\w", seg):
                    parts.append(tr(seg))
                parts.append(nl(m.group(1).replace("...", "").strip()))
                pos = m.end()
            seg = re.sub(r"[()]", " ", p["text"][pos:]).strip(" ,;:/+=-")
            if re.search(r"\w", seg):
                parts.append(tr(seg))
        out.append({**it, "parts": parts})
    return out


def _round_paths(items: list[dict], name: str, gap: float, s: dict) -> tuple[Path, Path]:
    key = hashlib.sha1(json.dumps(["r2", gap, s["nl_voice"], s["tr_voice"], items]).encode()).hexdigest()[:16]
    out = ROUND_DIR / f"{name}-{key}.mp3"
    return out, out.with_suffix(".json")


def _speech_parts(items: list[dict], s: dict) -> list[tuple[str, str, bool]]:
    seen, out = set(), []
    for it in items:
        for p in it["parts"]:
            if "pause" not in p:
                k = (p["text"], voice_for(p, s), p.get("slow", False))
                if k not in seen:
                    seen.add(k)
                    out.append(k)
    return out


class Iptal(Exception):
    pass


def render(items: list[dict], name: str, gap: float, progress: dict | None = None) -> tuple[Path, list[float]]:
    """Turu tek MP3 yap. Konuşmalar paralel üretilir ve çözülür (TTS_WORKERS iş parçacığı);
    birleştirme kilit altında ama hızlı. progress verilirse {"hazir", "toplam"} güncellenir."""
    items = expand_items(items)
    s = settings()
    out, meta = _round_paths(items, name, gap, s)
    if out.exists() and meta.exists():
        return out, json.loads(meta.read_text())
    parts = _speech_parts(items, s)
    if progress is not None:
        progress.update(hazir=0, toplam=len(parts))
    fallbacks_before = tts.fallbacks

    plock = threading.Lock()

    def job(k):
        if progress is not None and progress.get("iptal"):
            return k, None  # başka derse geçildi: bu hazırlık boşuna, sırayı meşgul etme
        text, v, slow = k
        b = None
        for attempt in range(2):
            try:
                path = tts.speak(text, v, slow)
                b = pcm(path)
                if b:
                    break
                path.unlink(missing_ok=True)  # bozuk ya da boş önbellek dosyası: sil, yeniden üret
            except Exception as e:
                log.warning("konuşma üretilemedi (%s): %s", e, text[:50])
                try:
                    tts.cache_path(text, v, slow).unlink(missing_ok=True)
                except Exception:
                    pass
        if not b:
            tts.fallbacks += 1  # tur saklanmasın; bu parça yerine kısa sessizlik
            b = b"\0\0" * int(SR * 0.5)
        if progress is not None:
            with plock:
                progress["hazir"] += 1
        return k, b

    audio = dict(_tts_pool.map(job, parts))
    if progress is not None and progress.get("iptal"):
        raise Iptal("başka derse geçildi")
    with _round_lock:
        if out.exists() and meta.exists():
            return out, json.loads(meta.read_text())
        chunks, starts, total = [], [], 0
        lead = b"\0\0" * int(SR * 0.15)  # her konuşmanın başına kısa sessizlik: ilk hece kırpılmasın
        for it in items:
            starts.append(total / (2 * SR))
            for p in it["parts"]:
                if "pause" in p:
                    b = b"\0\0" * int(SR * p["pause"] * gap / 1000)
                else:
                    b = lead + audio[(p["text"], voice_for(p, s), p.get("slow", False))]
                chunks.append(b)
                total += len(b)
        ROUND_DIR.mkdir(parents=True, exist_ok=True)
        tmp = out.with_suffix(".tmp.mp3")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1",
                        "-i", "pipe:0", "-codec:a", "libmp3lame", "-q:a", "6", str(tmp)],
                       input=b"".join(chunks), check=True)
        if tts.fallbacks == fallbacks_before:
            tmp.rename(out)
            meta.write_text(json.dumps(starts))
        else:
            # Bazı konuşmalar yedek (Piper) sesle yapıldı: bu turu kalıcı saklama, internet sesi
            # düzelince yeniden üretilsin. Ayrı bir dosya adı alır ki tarayıcı ya da Cloudflare
            # önbelleği bozuk sesi iyi sesin adresinde saklamasın.
            log.warning("tur yedek sesle üretildi: %s", tts.last_error)
            out = out.with_name(f"{out.stem}-yedek{int(time.time())}.mp3")
            tmp.rename(out)
        # eski tur dosyalarını temizle (son 40 kalsın)
        old = sorted(ROUND_DIR.glob("*.mp3"), key=lambda f: f.stat().st_mtime)[:-40]
        for f in old:
            f.unlink(missing_ok=True)
            f.with_suffix(".json").unlink(missing_ok=True)
        return out, starts


# Uzun süren tur hazırlığı isteği bekletmesin (Cloudflare 100 sn'de keser): arka planda hazırlanır,
# istemci birkaç saniyede bir sorar ve "Ses hazırlanıyor 40 / 180" görür.
_jobs: dict[str, dict] = {}
_jobs_lock = threading.Lock()


def render_api(items: list[dict], name: str, gap: float, wait: float = 8.0, grup: str = "") -> dict:
    """grup: aynı ders / haber / kitap parçası. Başka bir gruba geçilince eski hazırlıklar iptal edilir."""
    items = expand_items(items)
    s = settings()
    out, meta = _round_paths(items, name, gap, s)
    if out.exists() and meta.exists():
        return {"url": f"api/round_audio/{out.name}", "starts": json.loads(meta.read_text())}
    key = out.name
    with _jobs_lock:
        for k, j in list(_jobs.items()):
            if grup and j.get("grup") != grup and not j["bitti"].is_set():
                j["iptal"] = True
            if j["bitti"].is_set() and (j.get("iptal") or j.get("hata")):
                _jobs.pop(k, None)
        job = _jobs.get(key)
        if job is None or job.get("hata") or job.get("iptal"):
            job = _jobs[key] = {"hazir": 0, "toplam": 0, "bitti": threading.Event(), "grup": grup}

            def run(job=job):
                try:
                    job["sonuc"] = render(items, name, gap, job)
                except Iptal:
                    pass
                except Exception as e:
                    log.exception("tur hazırlanamadı")
                    job["hata"] = str(e)
                job["bitti"].set()

            threading.Thread(target=run, daemon=True).start()
    job["bitti"].wait(wait)  # kısa işler hemen biter, uzunlar için ilerleme döner
    if job.get("sonuc"):
        with _jobs_lock:
            _jobs.pop(key, None)
        path, starts = job["sonuc"]
        return {"url": f"api/round_audio/{path.name}", "starts": starts}
    if job.get("hata"):
        raise HTTPException(503, f"ses hazırlanamadı: {job['hata']}")
    return {"hazirlaniyor": True, "hazir": job["hazir"], "toplam": job["toplam"]}


@asynccontextmanager
async def lifespan(app):
    migrate_path()
    threading.Thread(target=pregen_job, daemon=True).start()
    threading.Thread(target=news_job, daemon=True).start()
    yield


app = FastAPI(title="Hollandaca", lifespan=lifespan)


# ---------------------------------------------------------------------- API
def state_info(st: dict) -> dict:
    les = LESSONS[st["lesson"] - 1]
    si = STAGE_OF.get(st["lesson"])
    stage = STAGES[si] if si is not None else {"ad": "", "bolumler": []}
    in_stage = [no for no in stage["bolumler"] if no in POS]
    nxt = next_lesson(st["lesson"])
    return {**st, "baslik": strip_marks(les["baslik"]), "toplam_bolum": len(LESSONS), "aciklama": bool(les.get("aciklama")),
            "kelime": len(les["kelimeler"]), "cumle": len(les["cumleler"]) * 3,
            "sira": POS.get(st["lesson"], 0) + 1, "asama": stage["ad"],
            "asama_sira": in_stage.index(st["lesson"]) + 1 if st["lesson"] in in_stage else 0,
            "asama_toplam": len(in_stage), "ogrenilen": len(learned()),
            "sonraki": nxt, "onceki": prev_lesson(st["lesson"]),
            "sonraki_ders": ders_no(nxt) if nxt else None}


@app.get("/api/state")
def api_state():
    recent = time.time() - tts.failed_at < 3600
    return {**state_info(get_state()), "settings": settings(), "pregen": status["pregen"],
            "version": VERSION, "tts_error": tts.last_error if recent else "",
            "news": status["news"],
            "voices": {"nl": NL_VOICES, "tr": TR_VOICES}}


@app.get("/api/playlist")
def api_playlist(lesson: int, round: int):
    if not 1 <= lesson <= len(LESSONS) or round < 0:
        raise HTTPException(400, "geçersiz bölüm")
    return playlist(lesson, round)


class State(BaseModel):
    lesson: int
    round: int
    index: int


@app.get("/api/round")
def api_round(lesson: int, round: int, gap: float = 1.0):
    """Turun tek dosyalık sesi hazır mı; her öğenin başlangıç saniyesi."""
    if not 1 <= lesson <= len(LESSONS) or round < 0 or not 0.3 <= gap <= 3:
        raise HTTPException(400, "geçersiz")
    if meta_get("gap", 1.0) != gap:
        meta_set("gap", gap)
    return render_api(playlist(lesson, round), f"{lesson}-{round}", gap, grup=f"les-{lesson}")


_cov_cache: dict = {}


def ease(kind: str, key: str, stamp, texts_fn) -> dict:
    """Metnin ne kadarını derslerden tanıyorsun (bulunduğun bölüme kadar): {"kolaylik": %, "seviye": etiket}."""
    lesson = get_state()["lesson"]
    ck = (kind, key, stamp, lesson)
    if ck not in _cov_cache:
        known = _cov_cache.get(("known", lesson))
        if known is None:
            known = _cov_cache[("known", lesson)] = seviye.known_words(LESSONS, known_lessons(lesson))
        try:
            pct = seviye.coverage(texts_fn(), known)
        except Exception:
            pct = None
        _cov_cache[ck] = {"kolaylik": pct, "seviye": seviye.label(pct)}
    return _cov_cache[ck]


@app.get("/api/aciklama")
def api_aciklama(lesson: int, gap: float = 1.0):
    """Bölümün açıklaması tek MP3 olarak ("Açıklamayı dinle" düğmesi)."""
    if not 1 <= lesson <= len(LESSONS) or not LESSONS[lesson - 1].get("aciklama"):
        raise HTTPException(404, "bu bölümde açıklama yok")
    les = LESSONS[lesson - 1]
    items = [{"id": "intro", "parts": [tr(f"Ders {ders_no(lesson)} açıklaması."), pause(800)]}] + explanation_items(les)
    return render_api(items, f"aciklama-{lesson}", min(max(gap, 0.5), 3), grup=f"les-{lesson}")


@app.get("/api/news")
def api_news():
    lst = news.list_news(NEWS_DIR) if NEWS_DIR.exists() else []
    for n in lst:
        f = NEWS_DIR / f"{n['id']}.json"
        n.update(ease("news", n["id"], f.stat().st_mtime if f.exists() else 0,
                      lambda i=n["id"]: [c["nl"] for h in news.load(NEWS_DIR, i)["haberler"] for c in h["cumleler"]]))
    return {"status": status["news"], "list": lst, "state": meta_get("news_state", None)}


@app.get("/api/news_round")
def api_news_round(id: str, round: int, gap: float = 1.0):
    if round < 0 or not 0.3 <= gap <= 3:
        raise HTTPException(400, "geçersiz")
    try:
        items = news_playlist(id, round)
    except FileNotFoundError:
        raise HTTPException(404, "haber yok")
    return render_api(items, f"news-{Path(id).name}-{round}", gap, grup=f"news-{id}")


class NewsState(BaseModel):
    id: str
    round: int
    index: int


@app.post("/api/news_state")
def api_news_state(st: NewsState):
    meta_set("news_state", st.model_dump())
    return st


@app.post("/api/news_refresh")
def api_news_refresh(yenile: bool = True):
    """yenile=False: sadece eksik olanları getir (bugünün haberleri silinmez)."""
    if yenile:
        for suffix in ("", "-tr"):
            (NEWS_DIR / f"{time.strftime('%Y-%m-%d')}{suffix}.json").unlink(missing_ok=True)

    threading.Thread(target=lambda: _try(build_news), daemon=True).start()
    status["news"] = "hazırlanıyor"
    return {"ok": True}


def _book_texts(bid: str) -> list[str]:
    d = library.index(bid)
    if d.get("dil", "nl") == "nl":
        return d["cumleler"]
    # Türkçe kitap: Hollandacası yalnızca çevrilmiş (dinlenmiş) parçalarda var
    out = []
    for f in sorted((library.cache / bid).glob("parca-*.json")):
        out += [c["nl"] for c in json.loads(f.read_text(encoding="utf-8"))]
    return out


@app.get("/api/books")
def api_books():
    lst = library.all()
    for b in lst:
        stamp = len(list((library.cache / b["id"]).glob("parca-*.json"))) if b.get("dil") == "tr" else 0
        b.update(ease("book", b["id"], stamp, lambda i=b["id"]: _book_texts(i)))
    return {"list": lst, "state": meta_get("book_state", None)}


@app.get("/api/book_round")
def api_book_round(id: str, part: int, round: int, gap: float = 1.0):
    if round < 0 or not 0.3 <= gap <= 3:
        raise HTTPException(400, "geçersiz")
    try:
        items = book_playlist(id, part, round)
    except FileNotFoundError:
        raise HTTPException(404, "kitap ya da parça yok")
    except Exception as e:
        log.exception("book")
        raise HTTPException(503, f"kitap hazırlanamadı: {e}")
    # sonraki parçanın çevirisini arka planda hazırla
    threading.Thread(target=lambda: _safe(library.part, id, part + 1), daemon=True).start()
    return render_api(items, f"book-{Path(id).name}-{part}-{round}", gap, grup=f"book-{id}-{part}")


def _safe(fn, *a):
    try:
        fn(*a)
    except Exception:
        pass


class BookState(BaseModel):
    id: str
    part: int
    round: int
    index: int


@app.post("/api/book_state")
def api_book_state(st: BookState):
    meta_set("book_state", st.model_dump())
    return st


@app.post("/api/books/upload")
async def api_book_upload(name: str, request: Request):
    data = await request.body()
    if not data or len(data) > 100 * 1024 * 1024:
        raise HTTPException(400, "dosya boş ya da çok büyük")
    try:
        bid = library.save_upload(name, data)
        info = library.index(bid)
    except ValueError as e:
        raise HTTPException(400, str(e))
    except Exception as e:
        raise HTTPException(400, f"kitap okunamadı: {e}")
    return {"id": bid, "baslik": info["baslik"], "parca_sayisi": info["parca_sayisi"]}


@app.get("/api/round_audio/{name}")
def api_round_audio(name: str):
    path = ROUND_DIR / Path(name).name
    if not path.exists() or path.suffix != ".mp3":
        raise HTTPException(404, "yok")
    return FileResponse(path, media_type="audio/mpeg", headers={"Cache-Control": "max-age=31536000"})


@app.post("/api/state")
def api_set_state(st: State):
    if not 1 <= st.lesson <= len(LESSONS):
        raise HTTPException(400, "geçersiz bölüm")
    meta_set("state", st.model_dump())
    return state_info(st.model_dump())


@app.get("/api/lessons")
def api_lessons():
    """Tüm dersler, yoldaki sırayla ("Ders N"), aşamalarına göre."""
    done, cur = learned(), get_state()["lesson"]
    out = []
    for no in PATH:
        si = STAGE_OF.get(no)
        out.append({"ders": ders_no(no), "bolum": no, "baslik": strip_marks(LESSONS[no - 1]["baslik"]),
                    "asama": STAGES[si]["ad"] if si is not None else "", "ogrenildi": no in done,
                    "simdiki": no == cur})
    return {"list": out}


@app.post("/api/lesson/goto/{no}")
def api_lesson_goto(no: int):
    """Listeden istenen derse doğrudan git. "Öğrendim" kaydına dokunmaz; ileri/geri yine yol sırasıyla."""
    if not 1 <= no <= len(LESSONS):
        raise HTTPException(400, "geçersiz ders")
    st = get_state()
    if st["lesson"] != no:
        st = {"lesson": no, "round": 0, "index": 0}
        meta_set("state", st)
    return state_info(st)


@app.post("/api/lesson/restart")
def api_lesson_restart():
    """Yolu baştan başlat: ilk bölüme dön, "öğrendim" listesini sıfırla (yedeği saklanır).
    Dinleme süreleri, konuşma istatistikleri ve ayarlar silinmez."""
    meta_set("learned_yedek", sorted(learned()))
    meta_set("learned", [])
    st = {"lesson": PATH[0], "round": 0, "index": 0}
    meta_set("state", st)
    return state_info(st)


@app.post("/api/lesson/{direction}")
def api_lesson(direction: str):
    st = get_state()
    if direction == "next":
        meta_set("learned", sorted(learned() | {st["lesson"]}))
        to = next_lesson(st["lesson"])
    else:
        to = prev_lesson(st["lesson"])
    st = {"lesson": to or st["lesson"], "round": 0, "index": 0}
    meta_set("state", st)
    return state_info(st)


class Settings(BaseModel):
    nl_voice: str | None = None
    tr_voice: str | None = None


@app.post("/api/settings")
def api_settings(body: Settings):
    s = meta_get("settings", {})
    s.update(body.model_dump(exclude_none=True))
    meta_set("settings", s)
    return settings()


# ------------------------------------------------------------ konuşma pratiği
whisper = speech.Whisper(DATA)
_recent_speak: list[str] = []


def speak_item(item_id: str) -> dict:
    """id = "bölüm-sıra-zaman-tür". tür: c Türkçe cümle, s Hollandaca soru + ipucu, k kelime,
    a / b bağlaçlı cümlenin birinci / ikinci yarısı."""
    no, ci, tense, kind = item_id.split("-")
    les = LESSONS[int(no) - 1]
    base = {"id": item_id, "bolum": int(no), "soru_nl": "", "soru_tr": "",
            "ipucu": " ".join(w["nl"] for w in les["kelimeler"])[:400]}
    if kind == "k":
        w = les["kelimeler"][int(ci)]
        return {**base, "tr": strip_marks(w["tr"]), "nl": w["nl"], "seviye": 1}
    c = les["cumleler"][int(ci)][tense]
    if kind in ("a", "b"):
        nlA, trA, nlB, trB = speech.split_conj(c["nl"], c["tr"])
        return {**base, "tr": trA if kind == "a" else trB, "nl": nlA if kind == "a" else nlB, "seviye": 5}
    soru = c.get("soru") if kind == "s" else None
    return {**base, "tr": c["tr"], "nl": c["nl"], "seviye": speech.level(c["nl"], tense, kind),
            "soru_nl": soru["nl"] if soru else "", "soru_tr": soru["tr"] if soru else ""}


def speak_pool() -> list[tuple[str, int, int]]:
    """Tüm pratik öğeleri: (id, seviye, bölüm)."""
    out = []
    for no, les in enumerate(LESSONS, 1):
        for wi, w in enumerate(les["kelimeler"]):
            if len(w["nl"].split()) <= 3:
                out.append((f"{no}-{wi}-w-k", 1, no))
        for ci, c in enumerate(les["cumleler"]):
            for tense in TENSES:
                lv = speech.level(c[tense]["nl"], tense, "c")
                out.append((f"{no}-{ci}-{tense}-c", lv, no))
                if c[tense].get("soru") and lv < 5:
                    out.append((f"{no}-{ci}-{tense}-s", 4, no))
    return out


SPEAK_POOL = speak_pool()


def speak_level() -> int:
    return min(max(1, meta_get("speak_level", 1)), 5)


def speak_record(lv: int, ok: bool) -> int | None:
    """Sonucu kaydet; şu anki seviyede son 8 denemenin 6'sı doğruysa bir üst seviyeye geç."""
    hist = meta_get("speak_hist", {})
    h = (hist.get(str(lv), []) + [int(ok)])[-8:]
    hist[str(lv)] = h
    cur = speak_level()
    new = None
    if lv == cur and cur < 5 and len(h) >= 8 and sum(h) >= 6:
        new = cur + 1
        meta_set("speak_level", new)
        hist[str(new)] = []
    meta_set("speak_hist", hist)
    return new


@app.get("/api/speak/next")
def api_speak_next():
    """Sıradaki pratik: çoğunlukla bulunduğun seviyeden, biraz da alt seviyelerden tekrar.
    Bağlaçlı cümleler önce iki yarısı ayrı ayrı, sonra birleşik olarak gelir."""
    cur, lv = get_state()["lesson"], speak_level()
    rng = random.Random()
    known = known_lessons(cur)
    pool = [p for p in SPEAK_POOL if p[2] in known]
    want = lv if lv == 1 or rng.random() < 0.75 else rng.randint(1, lv - 1)
    cands = [p for p in pool if p[1] == want] or [p for p in pool if p[1] <= lv] or pool
    here = [p for p in cands if p[2] == cur]
    if here and rng.random() < 0.6:
        cands = here
    fresh = [p for p in cands if p[0] not in _recent_speak] or cands
    item_id = rng.choice(fresh)[0]
    _recent_speak.append(item_id)
    del _recent_speak[:-25]
    chain = [item_id]
    no, ci, tense, kind = item_id.split("-")
    if kind == "c" and speech.level(speak_item(item_id)["nl"], tense, kind) == 5:
        c = LESSONS[int(no) - 1]["cumleler"][int(ci)][tense]
        if speech.split_conj(c["nl"], c["tr"]):
            chain = [f"{no}-{ci}-{tense}-a", f"{no}-{ci}-{tense}-b", item_id]
    items = []
    for i in chain:
        it = speak_item(i)
        it.pop("ipucu")
        items.append(it)
    return {"seviye": lv, "seviye_adi": speech.SEVIYE_ADLARI[lv], "items": items}


class SpeakLevel(BaseModel):
    seviye: int | None = None
    fark: int = 0


@app.post("/api/speak/level")
def api_speak_level(b: SpeakLevel):
    lv = min(max(1, b.seviye if b.seviye else speak_level() + b.fark), 5)
    meta_set("speak_level", lv)
    return {"seviye": lv, "seviye_adi": speech.SEVIYE_ADLARI[lv]}


@app.get("/api/speak/status")
def api_speak_status():
    whisper.preload()
    return {"ready": whisper.model is not None, "loading": whisper.loading, "error": whisper.error,
            "model": speech.WHISPER_MODEL, "llm": bool(speech.OLLAMA_URL),
            "seviye": speak_level(), "seviye_adi": speech.SEVIYE_ADLARI[speak_level()]}


@app.post("/api/speak/check")
async def api_speak_check(id: str, request: Request, only_cmd: bool = False):
    try:
        it = speak_item(id)
    except Exception:
        raise HTTPException(400, "bilinmeyen cümle")
    audio = await request.body()
    if not audio or len(audio) > 10 * 1024 * 1024:
        raise HTTPException(400, "ses yok ya da çok büyük")
    try:
        heard = await asyncio.to_thread(whisper.transcribe, audio, it["ipucu"])
    except Exception as e:
        log.exception("whisper")
        raise HTTPException(503, f"konuşma tanınamadı: {e}")
    cmd = speech.command(heard, it["nl"])
    if cmd or only_cmd:
        return {"komut": cmd, "heard": heard}
    res = await asyncio.to_thread(speech.check, it["tr"], it["nl"], heard)
    stats = meta_get("speak_stats", {"toplam": 0, "dogru": 0})
    stats["toplam"] += 1
    stats["dogru"] += int(res["ok"])
    meta_set("speak_stats", stats)
    progress_add("speak", str(it["bolum"]), said=1, correct=int(res["ok"]))
    # Yanlış söylenen cümleler dinleme turlarında tekrar edilir; doğru söyleyince listeden düşer.
    wrong = meta_get("speak_wrong", {})
    if res["ok"]:
        if wrong.get(it["id"], 0) > 1:
            wrong[it["id"]] -= 1
        else:
            wrong.pop(it["id"], None)
    elif heard and it["seviye"] > 1:
        wrong[it["id"]] = wrong.get(it["id"], 0) + 1
    meta_set("speak_wrong", dict(sorted(wrong.items(), key=lambda x: -x[1])[:30]))
    new = speak_record(it["seviye"] if it["id"][-1] not in "ab" else 2, res["ok"])
    if new:
        res["yeni_seviye"] = new
        res["seviye_adi"] = speech.SEVIYE_ADLARI[new]
    return {**res, "stats": stats}


# ------------------------------------------------------------ ilerleme takibi
class Progress(BaseModel):
    kind: str          # les / news / book / speak
    key: str           # bölüm no, haber id, kitap id
    seconds: float = 0
    rounds: int = 0


@app.post("/api/progress")
def api_progress_add(p: Progress):
    if p.kind not in ("les", "news", "book", "speak"):
        raise HTTPException(400, "bilinmeyen tür")
    progress_add(p.kind, p.key[:100], min(max(p.seconds, 0), 300), min(max(p.rounds, 0), 1))
    return {"ok": True}


@app.get("/api/progress")
def api_progress():
    from datetime import date, timedelta
    with db() as con:
        rows = con.execute("SELECT day, kind, key, seconds, rounds, said, correct FROM progress").fetchall()
    today = date.today()
    by_day: dict[str, float] = {}
    lessons: dict[int, dict] = {}
    kinds = {"les": 0.0, "news": 0.0, "book": 0.0, "speak": 0.0}
    said = correct = 0
    for day, kind, key, sec, rnd, sd, cr in rows:
        by_day[day] = by_day.get(day, 0) + sec
        kinds[kind] = kinds.get(kind, 0) + sec
        said += sd; correct += cr
        if kind in ("les", "speak") and key.isdigit():
            l = lessons.setdefault(int(key), {"bolum": int(key), "tur": 0, "dakika": 0.0, "soylenen": 0, "dogru": 0})
            l["tur"] += rnd; l["dakika"] += sec / 60; l["soylenen"] += sd; l["dogru"] += cr
    streak, d = 0, today
    if by_day.get(d.isoformat(), 0) < 60:
        d -= timedelta(days=1)  # bugün henüz dinlenmediyse seri dünden sayılır
    while by_day.get(d.isoformat(), 0) >= 60:
        streak += 1
        d -= timedelta(days=1)
    week = [{"gun": (today - timedelta(days=i)).isoformat(),
             "dakika": round(by_day.get((today - timedelta(days=i)).isoformat(), 0) / 60)} for i in range(6, -1, -1)]
    cur = get_state()["lesson"]
    for l in lessons.values():
        l["dakika"] = round(l["dakika"])
        l["baslik"] = strip_marks(LESSONS[l["bolum"] - 1]["baslik"]) if l["bolum"] <= len(LESSONS) else ""
        l["ders"] = ders_no(l["bolum"])
    return {"bugun_dakika": round(by_day.get(today.isoformat(), 0) / 60),
            "toplam_dakika": round(sum(by_day.values()) / 60), "seri_gun": streak, "hafta": week,
            "tur_dakika": {k: round(v / 60) for k, v in kinds.items()},
            "konusma": {"soylenen": said, "dogru": correct}, "su_anki_bolum": cur,
            "bolumler": sorted(lessons.values(), key=lambda l: l["ders"])}


@app.get("/api/tts_test")
def api_tts_test(lang: str, voice: str):
    """Ayarlar'daki 'Sesi dene': seçilen ses gerçekten çalışıyor mu, yoksa yedeğe mi düşüyor?"""
    if voice not in NL_VOICES + TR_VOICES:
        raise HTTPException(400, "bilinmeyen ses")
    text = ("Goedemorgen! Ik eet brood en ik drink koffie." if lang == "nl"
            else "Günaydın! Ekmek yiyorum. Elma. Ekmek. Su.")
    before = tts.fallbacks
    path = tts.speak(text, voice)
    ok = tts.fallbacks == before
    return {"ok": ok, "error": "" if ok else tts.last_error,
            "url": f"api/tts?lang={lang}&voice={voice}&text={text}"}


@app.get("/api/tts")
def api_tts(text: str, lang: str = "nl", slow: bool = False, voice: str | None = None):
    text = text.strip()[:500]
    if not text:
        raise HTTPException(400, "boş metin")
    s = settings()
    v = voice or (s["nl_voice"] if lang == "nl" else s["tr_voice"])
    if v not in NL_VOICES + TR_VOICES:
        raise HTTPException(400, "bilinmeyen ses")
    try:
        path = tts.speak(text, v, slow)
    except Exception as e:
        log.exception("tts")
        raise HTTPException(503, f"seslendirme hatası: {e}")
    return FileResponse(path, media_type="audio/mpeg", headers={"Cache-Control": "max-age=31536000"})


app.mount("/", StaticFiles(directory=STATIC, html=True), name="static")
