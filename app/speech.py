"""Konuşma pratiği: uygulama bir cümleyi Türkçe (ya da Hollandaca soru + Türkçe ipucu) söyler,
kullanıcı Hollandacasını sesli söyler; ses Whisper ile yazıya dökülür ve doğru cümleyle karşılaştırılır.

Yazıya dökme: faster-whisper (CPU, ücretsiz, çevrimdışı). Model ilk kullanımda /data/models/whisper
klasörüne indirilir. WHISPER_MODEL ile seçilir (tiny/base/small/medium); varsayılan "small".

Yapay zekâ ile düzeltme isteğe bağlı: OLLAMA_URL verilmişse yanlış/yarı doğru cevaplarda
Ollama (yerel dil modeli) cevabın da doğru sayılıp sayılamayacağına bakar ve hatayı tek kısa
Türkçe cümleyle açıklar. Ollama yoksa açıklama kelime karşılaştırmasından üretilir.
"""
import difflib
import json
import logging
import os
import re
import subprocess
import tempfile
import threading
import urllib.request
from pathlib import Path

log = logging.getLogger("speech")

WHISPER_MODEL = os.environ.get("WHISPER_MODEL", "small")
OLLAMA_URL = os.environ.get("OLLAMA_URL", "").rstrip("/")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5:7b")
OK_SCORE = 0.85      # bu benzerlikten yukarısı doğru
LLM_MIN_SCORE = 0.4  # bunun altı zaten yanlış; arası için yapay zekâya sorulur

NUMS = ("nul een twee drie vier vijf zes zeven acht negen tien elf twaalf dertien veertien "
        "vijftien zestien zeventien achttien negentien twintig").split()


def words(text: str) -> list[str]:
    t = text.lower().replace("’", "'")
    t = re.sub(r"[^\w' ]+", " ", t)
    out = []
    for w in t.split():
        if w.isdigit() and int(w) < len(NUMS):
            w = NUMS[int(w)]
        out.append(w.strip("'"))
    return [w for w in out if w]


ARTICLES = {"de", "het", "een", "'t"}


def score(heard: str, expected: str) -> float:
    a, b = words(heard), words(expected)
    if len(b) <= 3:  # tek kelime: "het water" yerine "water" demek de doğru sayılır
        a = [w for w in a if w not in ARTICLES] or a
        b = [w for w in b if w not in ARTICLES] or b
    if not a or not b:
        return 0.0
    return difflib.SequenceMatcher(None, a, b).ratio()


def diff_hint(heard: str, expected: str) -> str:
    """Ollama yoksa: eksik / fazla kelimeleri ve kelime sırasını Türkçe söyle."""
    a, b = words(heard), words(expected)
    if not a:
        return "Seni duyamadım."
    missing = [w for w in b if w not in a]
    extra = [w for w in a if w not in b]
    # Not: bu metin Türkçe sesle okunur, Hollandaca kelime koymuyoruz (Türkçe ses onları bozar).
    parts = []
    if not missing and not extra and sorted(a) == sorted(b):
        parts.append("Kelimeler doğru ama sırası farklı.")
    if missing:
        parts.append("Bir kelime eksik." if len(missing) == 1 else "Birkaç kelime eksik.")
    if extra:
        parts.append("Bir kelime yanlış ya da fazla." if len(extra) == 1 else "Birkaç kelime yanlış ya da fazla.")
    return " ".join(parts)


class Whisper:
    def __init__(self, data: Path):
        self.dir = data / "models" / "whisper"
        self.model = None
        self.loading = False
        self.error = ""
        self._lock = threading.Lock()

    def load(self):
        with self._lock:
            if self.model is not None:
                return self.model
            self.loading, self.error = True, ""
            try:
                from faster_whisper import WhisperModel
                self.dir.mkdir(parents=True, exist_ok=True)
                threads = max(1, (os.cpu_count() or 2) - 1)
                self.model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8",
                                          download_root=str(self.dir), cpu_threads=threads)
                log.info("whisper %s hazır", WHISPER_MODEL)
                return self.model
            except Exception as e:
                self.error = str(e)
                log.exception("whisper yüklenemedi")
                raise
            finally:
                self.loading = False

    def preload(self):
        if self.model is None and not self.loading:
            threading.Thread(target=lambda: _quiet(self.load), daemon=True).start()

    def transcribe(self, audio: bytes, hint: str = "") -> str:
        model = self.load()
        # Sesi ffmpeg ile 16 kHz mono sayı dizisine çeviriyoruz; faster-whisper'ın kendi çözücüsü (PyAV)
        # yeni av sürümleriyle uyumsuz ("metadata_errors" hatası), onu hiç kullanmıyoruz.
        import numpy as np
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "in"
            src.write_bytes(audio)
            raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(src), "-ac", "1", "-ar", "16000",
                                  "-f", "s16le", "-"], check=True, timeout=60, capture_output=True).stdout
            pcm = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
            if pcm.size < 1600:  # 0,1 sn'den kısa
                return ""
            segs, _ = model.transcribe(pcm, language="nl", beam_size=5, vad_filter=True,
                                       condition_on_previous_text=False,
                                       initial_prompt=hint or None)
            return " ".join(s.text.strip() for s in segs).strip()


def _quiet(fn):
    try:
        fn()
    except Exception:
        pass


def ask_llm(tr_text: str, expected: str, heard: str) -> dict | None:
    """{"dogru": bool, "aciklama": "..."} ya da Ollama yoksa/hata olursa None."""
    if not OLLAMA_URL:
        return None
    prompt = (
        "You are a friendly Dutch teacher for a Turkish speaker (beginner level).\n"
        f"Turkish sentence: {tr_text}\n"
        f"Model Dutch answer: {expected}\n"
        f"What the student said (speech recognition, may lack punctuation): {heard}\n\n"
        "Is the student's sentence correct, natural Dutch with the same meaning? Small "
        "differences that are also correct count as correct. Answer only with JSON: "
        '{"dogru": true or false, "aciklama": "<one short, simple sentence IN TURKISH explaining '
        'the main mistake (word order, verb tense, missing or wrong word); do not quote Dutch words, '
        'they will be read aloud by a Turkish voice; empty if correct>"}'
    )
    body = json.dumps({"model": OLLAMA_MODEL, "prompt": prompt, "stream": False,
                       "format": "json", "options": {"temperature": 0.1}}).encode()
    try:
        req = urllib.request.Request(OLLAMA_URL + "/api/generate", data=body,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=90) as r:
            out = json.loads(json.loads(r.read())["response"])
        return {"dogru": bool(out.get("dogru")), "aciklama": str(out.get("aciklama", "")).strip()}
    except Exception as e:
        log.warning("ollama düzeltme hatası: %s", e)
        return None


# Sesli komutlar (Türkçe ya da Hollandaca). Whisper Hollandaca dinlediği için Türkçe kelimeleri
# biraz farklı yazabilir; boşluksuz harf dizisi üzerinden benzerlikle eşleştiriyoruz.
COMMANDS = {
    "tekrar": ["tekrar", "tekrarla", "birdaha", "opnieuw", "herhaal", "nogeenkeer", "nogeens", "wat"],
    "yavas": ["yavaş", "yavas", "yavaşsöyle", "langzaam", "langzamer"],
    "sonraki": ["sonraki", "geç", "gec", "atla", "volgende", "verder", "skip", "overslaan"],
    "bilmiyorum": ["bilmiyorum", "bilmiyom", "bilmem", "weetikniet", "ikweethetniet", "geenidee"],
    "dur": ["dur", "durdur", "stop", "stoppen", "pauze"],
    "kolay": ["kolay", "dahakolay", "makkelijk", "makkelijker"],
    "zor": ["zor", "dahazor", "moeilijk", "moeilijker"],
    "devam": ["devam", "devamet", "başla", "basla", "doorgaan", "start", "begin", "gaverder"],
}


def _letters(t: str) -> str:
    return re.sub(r"[^a-zçğıöşüéëï]", "", t.lower())


def command(heard: str, expected: str = "") -> str | None:
    """Kısa bir söz bir komutsa komutun adı. Cevaba benziyorsa komut sayılmaz."""
    w = words(heard)
    if not w or len(w) > 4:
        return None
    if expected and score(heard, expected) >= 0.5:
        return None
    flat = _letters(heard)
    best, best_r = None, 0.0
    for name, keys in COMMANDS.items():
        for k in keys:
            r = difflib.SequenceMatcher(None, flat, _letters(k)).ratio()
            if r > best_r:
                best, best_r = name, r
    return best if best_r >= 0.75 else None


def check(tr_text: str, expected: str, heard: str) -> dict:
    s = score(heard, expected)
    res = {"heard": heard, "expected": expected, "score": round(s, 2), "ok": s >= OK_SCORE,
           "aciklama": "", "llm": False}
    if res["ok"] or not heard:
        if not heard:
            res["aciklama"] = "Seni duyamadım."
        return res
    if s >= LLM_MIN_SCORE:
        llm = ask_llm(tr_text, expected, heard)
        if llm:
            res.update(ok=llm["dogru"], aciklama="" if llm["dogru"] else llm["aciklama"], llm=True)
            return res
    res["aciklama"] = diff_hint(heard, expected)
    return res


# ------------------------------------------------------------ kolaydan zora
# Seviyeler: 1 kelime, 2 kısa basit cümle (şimdiki zaman), 3 basit cümle (geçmiş/gelecek),
# 4 soru-cevap, 5 bağlaçlı / birleşik cümle. Bir seviyede son 8 denemenin 6'sı doğruysa bir üste geçilir.
SEVIYE_ADLARI = {1: "kelimeler", 2: "kısa cümleler", 3: "geçmiş ve gelecek zaman",
                 4: "soru cevap", 5: "bağlaçlı cümleler"}
COMPLEX = re.compile(r",|;|\b(want|maar|omdat|dus|als|toen|die|terwijl|wanneer|nadat|voordat|zodat|"
                     r"hoewel|of|en|daarna)\b", re.I)


def level(nl: str, tense: str, kind: str) -> int:
    if kind == "k":
        return 1
    if COMPLEX.search(nl.rstrip(".!?")) or nl.strip().rstrip(".!?").count(".") or nl.count("?") > 1:
        return 5
    if kind == "s":
        return 4
    return 2 if tense == "simdi" and len(nl.split()) <= 7 else 3


SUBJ = r"(ik|jij|je|hij|zij|ze|wij|we|jullie|u|het|de|het|mijn|onze|ons|zijn|haar|er|dat|dit)"
NL_SPLIT = re.compile(rf"^(.+?),?\s+(want|maar)\s+({SUBJ}\b.+)$", re.I)
TR_SPLIT = re.compile(r"^(.+?),?\s+(çünkü|ama|fakat|ancak)\s+(.+)$", re.I)
PAIR = {"want": ("çünkü",), "maar": ("ama", "fakat", "ancak")}


def _sentence(t: str) -> str:
    t = t.strip().strip(",").strip()
    t = t[0].upper() + t[1:] if t else t
    return t if t.endswith((".", "!", "?")) else t + "."


def split_conj(nl: str, tr: str):
    """Bağlaçlı cümleyi iki kısa cümleye böl: (nlA, trA, nlB, trB) ya da bölünemiyorsa None.
    Yalnızca kelime sırası bozulmayan bağlaçlar (want, maar) bölünür."""
    m, n = NL_SPLIT.match(nl.strip()), TR_SPLIT.match(tr.strip())
    if not m or not n or n.group(2).lower() not in PAIR[m.group(2).lower()]:
        return None
    if len(m.group(1).split()) < 2 or len(m.group(3).split()) < 2:
        return None
    return _sentence(m.group(1)), _sentence(n.group(1)), _sentence(m.group(3)), _sentence(n.group(3))
