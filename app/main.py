"""Hollandaca dinle - bölüm bölüm, tamamen sesli dersler.

Her bölüm: 10-15 kelime + bu kelimelerle cümleler, her cümle 3 zamanda (şimdi / dün / yarın).
1. tur: sırayla ve tekrarlı. Sonraki turlar: kelimeler, cümleler ve zamanlar karışık.
Bölüm, kullanıcı "Öğrendim" diyene kadar döner. Kaldığı yer sunucuda saklanır.
"""
import json
import logging
import os
import random
import sqlite3
import threading
import time
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .tts import NL_VOICES, TR_VOICES, TTS

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
log = logging.getLogger("app")

DATA = Path(os.environ.get("DATA_DIR", "/data"))
CONTENT = Path(os.environ.get("WORDLIST_DIR", Path(__file__).parent.parent / "data"))
STATIC = Path(__file__).parent / "static"
DATA.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA / "app.db"

LESSONS = json.loads((CONTENT / "lessen" / "lessen.json").read_text(encoding="utf-8"))
TENSES = ("simdi", "gecmis", "gelecek")

DEFAULT_SETTINGS = {
    "nl_voice": os.environ.get("NL_VOICE", "edge:nl-NL-FennaNeural"),
    "tr_voice": os.environ.get("TR_VOICE", "edge:tr-TR-EmelNeural"),
}

tts = TTS(DATA)
status = {"pregen": "bekliyor"}


# ---------------------------------------------------------------- veritabanı
def db() -> sqlite3.Connection:
    con = sqlite3.connect(DB_PATH, timeout=30, check_same_thread=False)
    con.execute("CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT)")
    return con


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
def nl(text, slow=False):
    return {"lang": "nl", "text": text, "slow": slow}


def tr(text):
    return {"lang": "tr", "text": text}


def pause(ms):
    return {"pause": ms}


def playlist(lesson_no: int, rnd: int) -> list[dict]:
    """Bir turun parçaları. Her öğe: Hollandaca -> Türkçe -> Hollandaca."""
    les = LESSONS[lesson_no - 1]
    words = [(f"k{i}", w["nl"], w["tr"]) for i, w in enumerate(les["kelimeler"])]
    sents = [(f"c{i}-{t}", c[t]["nl"], c[t]["tr"])
             for i, c in enumerate(les["cumleler"]) for t in TENSES]
    items = []
    if rnd == 0:
        # İlk tur: sırayla, Hollandaca üç kez (normal, yavaş, normal)
        items.append({"id": "intro", "parts": [
            tr(f"Bölüm {les['bolum']}. {les['baslik']}. Önce kelimeler."), pause(1200)]})
        for iid, n, t in words:
            items.append({"id": iid, "parts": [nl(n), pause(700), nl(n, True), pause(1200),
                                               tr(t), pause(700), nl(n), pause(1500)]})
        items.append({"id": "intro2", "parts": [
            tr("Şimdi cümleler. Her cümle önce şimdiki, sonra geçmiş, sonra gelecek zamanda."),
            pause(1200)]})
        for iid, n, t in sents:
            items.append({"id": iid, "parts": [nl(n), pause(800), nl(n, True), pause(1500),
                                               tr(t), pause(800), nl(n), pause(1800)]})
    else:
        # Sonraki turlar: karışık; 2. turda cümleler hâlâ iki kez Hollandaca
        mixed = words + sents
        random.Random(f"{lesson_no}-{rnd}").shuffle(mixed)
        for iid, n, t in mixed:
            parts = [nl(n), pause(800)]
            if rnd == 1 and iid.startswith("c"):
                parts += [nl(n, True), pause(1200)]
            parts += [tr(t), pause(800), nl(n), pause(1600)]
            items.append({"id": iid, "parts": parts})
    return items


def lesson_texts(lesson_no: int):
    seen = set()
    for rnd in (0, 1):
        for it in playlist(lesson_no, rnd):
            for p in it["parts"]:
                if "text" in p:
                    key = (p["lang"], p["text"], p.get("slow", False))
                    if key not in seen:
                        seen.add(key)
                        yield key


def pregen_job():
    """Şu anki ve sonraki bölümün seslerini önceden hazırla."""
    time.sleep(3)
    while True:
        try:
            s, st = settings(), get_state()
            todo = []
            for no in (st["lesson"], st["lesson"] + 1):
                if no <= len(LESSONS):
                    for lang, text, slow in lesson_texts(no):
                        v = s["nl_voice"] if lang == "nl" else s["tr_voice"]
                        if not tts.cache_path(text, v, slow).exists():
                            todo.append((text, v, slow))
            status["pregen"] = f"{len(todo)} ses hazırlanacak" if todo else "hazır"
            for text, v, slow in todo[:10]:
                tts.speak(text, v, slow)
            time.sleep(300 if time.time() - tts.failed_at < 300 else (1 if todo else 30))
        except Exception as e:
            status["pregen"] = f"hata: {e}"
            log.exception("pregen")
            time.sleep(120)


@asynccontextmanager
async def lifespan(app):
    threading.Thread(target=pregen_job, daemon=True).start()
    yield


app = FastAPI(title="Hollandaca", lifespan=lifespan)


# ---------------------------------------------------------------------- API
def state_info(st: dict) -> dict:
    les = LESSONS[st["lesson"] - 1]
    return {**st, "baslik": les["baslik"], "toplam_bolum": len(LESSONS),
            "kelime": len(les["kelimeler"]), "cumle": len(les["cumleler"]) * 3}


@app.get("/api/state")
def api_state():
    return {**state_info(get_state()), "settings": settings(), "pregen": status["pregen"],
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


@app.post("/api/state")
def api_set_state(st: State):
    if not 1 <= st.lesson <= len(LESSONS):
        raise HTTPException(400, "geçersiz bölüm")
    meta_set("state", st.model_dump())
    return state_info(st.model_dump())


@app.post("/api/lesson/{direction}")
def api_lesson(direction: str):
    st = get_state()
    step = 1 if direction == "next" else -1
    st = {"lesson": min(max(1, st["lesson"] + step), len(LESSONS)), "round": 0, "index": 0}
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
