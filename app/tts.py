"""Piper ile ücretsiz, çevrimdışı seslendirme. Sesler ilk kullanımda indirilir."""
import hashlib
import io
import logging
import os
import subprocess
import threading
import time
import urllib.request
import wave
from pathlib import Path

log = logging.getLogger("tts")

VOICE_URL = ("https://huggingface.co/rhasspy/piper-voices/resolve/main/"
             "{family}/{code}/{name}/{quality}/{code}-{name}-{quality}{ext}?download=true")

CHATTERBOX_URL = os.environ.get("CHATTERBOX_URL", "").rstrip("/")

# Sıra: en doğal olan önce. edge: Microsoft'un ücretsiz çevrimiçi sinir ağı sesleri (GPU gerekmez).
# chatterbox: kendi NVIDIA GPU'nuzda çalışan açık kaynak model (isteğe bağlı ikinci servis).
# Piper: tamamen çevrimdışı yedek.
NL_VOICES = [
    "edge:nl-NL-FennaNeural",
    "edge:nl-NL-ColetteNeural",
    "edge:nl-NL-MaartenNeural",
    *(["chatterbox:nl"] if CHATTERBOX_URL else []),
    "nl_NL-mls-medium",
    "nl_BE-nathalie-medium",
    "nl_BE-rdh-medium",
]
FALLBACK = {"nl": "nl_NL-mls-medium", "tr": "tr_TR-dfki-medium"}
TR_VOICES = ["edge:tr-TR-EmelNeural", "edge:tr-TR-AhmetNeural",
             *(["chatterbox:tr"] if CHATTERBOX_URL else []), "tr_TR-dfki-medium", "tr_TR-fahrettin-medium", "tr_TR-fettah-medium"]


_EDGE_SEM = threading.BoundedSemaphore(int(os.environ.get("EDGE_PARALEL", "4")))


class TTS:
    def __init__(self, data_dir: Path):
        self.voice_dir = data_dir / "voices"
        self.cache_dir = data_dir / "cache" / "tts"
        self.voice_dir.mkdir(parents=True, exist_ok=True)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._voices = {}
        self._lock = threading.Lock()
        self.failed_at = 0.0
        self._vlock = threading.Lock()
        self.fallbacks = 0          # yedek sese düşülen konuşma sayısı (tur önbelleği için)
        self.last_error = ""  # Piper aynı anda tek iş yapsın (CPU)

    def _download_voice(self, voice: str) -> Path:
        code, name, quality = voice.split("-", 2)
        family = code.split("_")[0]
        onnx = self.voice_dir / f"{voice}.onnx"
        for ext in (".onnx", ".onnx.json"):
            dest = self.voice_dir / f"{voice}{ext}"
            if dest.exists() and dest.stat().st_size > 0:
                continue
            url = VOICE_URL.format(family=family, code=code, name=name, quality=quality, ext=ext)
            log.info("ses indiriliyor %s", url)
            tmp = dest.with_suffix(dest.suffix + ".part")
            req = urllib.request.Request(url, headers={"User-Agent": "hollandaca-app"})
            try:
                with urllib.request.urlopen(req, timeout=300) as r, open(tmp, "wb") as f:
                    while chunk := r.read(1 << 20):
                        f.write(chunk)
            except Exception:
                tmp.unlink(missing_ok=True)
                raise
            tmp.rename(dest)
        return onnx

    def voice(self, voice: str):
        with self._vlock:
            return self._voice(voice)

    def _voice(self, voice: str):
        if voice not in self._voices:
            from piper_tts import PiperVoice
            onnx = self._download_voice(voice)
            self._voices[voice] = PiperVoice.load(onnx)
        return self._voices[voice]

    def cache_path(self, text: str, voice: str, slow: bool) -> Path:
        key = hashlib.sha1(f"v2|{voice}|{int(slow)}|{text}".encode()).hexdigest()
        return self.cache_dir / key[:2] / f"{key}.mp3"

    def speak(self, text: str, voice: str, slow: bool = False) -> Path:
        out = self.cache_path(text, voice, slow)
        if out.exists():
            return out
        out.parent.mkdir(parents=True, exist_ok=True)
        try:
            if voice.startswith("edge:"):
                return self._edge(text, voice[5:], slow, out)
            if voice.startswith("chatterbox:"):
                return self._chatterbox(text, voice[11:], slow, out)
        except Exception as e:
            fb = FALLBACK["tr" if voice.startswith(("edge:tr", "chatterbox:tr")) else "nl"]
            log.warning("%s çalışmadı (%s), Piper yedeğine geçiliyor", voice, e)
            self.failed_at = __import__("time").time()
            self.fallbacks += 1
            self.last_error = f"{voice}: {e}"
            return self.speak(text, fb, slow)
        return self._piper(text, voice, slow, out)

    def _edge(self, text, name, slow, out: Path) -> Path:
        """Microsoft sesine en fazla EDGE_PARALEL bağlantı; geçici hatalarda 3 kez dener."""
        last = None
        for attempt in range(3):
            try:
                with _EDGE_SEM:
                    return self._edge_once(text, name, slow, out)
            except Exception as e:
                last = e
                log.info("edge denemesi %d başarısız (%s): %s", attempt + 1, e, text[:40])
                time.sleep(1.5 * (attempt + 1) ** 2)
        raise last

    def _edge_once(self, text, name, slow, out: Path) -> Path:
        import edge_tts
        tmp = out.with_suffix(f".{threading.get_ident()}.tmp.mp3")  # paralel üretimde çakışmasın
        # Sahne karakterleri: "AD|perde|hız" (ör. çocuk sesi için perde yükseltilir)
        name, *extra = name.split("|")
        pitch = extra[0] if extra else "+0Hz"
        rate_adj = int(extra[1].rstrip("%")) if len(extra) > 1 else 0
        # Türkçe kısa kelimeler hızlı okununca yutuluyor ("elma" -> "ema"): Türkçe biraz daha yavaş,
        # tek kelimeler ise daha da yavaş ve sonuna nokta konarak (tam vurgu ile) okunur.
        turkish = name.startswith("tr-")
        if turkish and len(text.split()) <= 2 and not text.rstrip().endswith((".", "!", "?")):
            text = text.rstrip() + "."
        rate = "-25%" if slow else ("-15%" if turkish else "-5%")
        if turkish and len(text.split()) <= 2:
            rate = "-25%"
        rate = f"{int(rate.rstrip('%')) + rate_adj:+d}%"
        try:
            edge_tts.Communicate(text, name, rate=rate, pitch=pitch).save_sync(str(tmp))
            if tmp.stat().st_size < 500:
                raise RuntimeError("boş ses")
            tmp.replace(out)
        finally:
            tmp.unlink(missing_ok=True)
        return out

    def _chatterbox(self, text, lang, slow, out: Path) -> Path:
        import json
        req = urllib.request.Request(
            CHATTERBOX_URL + "/tts", data=json.dumps({"text": text, "lang": lang}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=180) as r:
            wav = r.read()
        self._to_mp3(wav, out, "atempo=0.8" if slow else None)
        return out

    def _to_mp3(self, wav: bytes, out: Path, afilter: str | None = None):
        tmp = out.with_suffix(f".{threading.get_ident()}.tmp.mp3")  # paralel üretimde çakışmasın
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "wav", "-i", "pipe:0", "-ac", "1"]
        if afilter:
            cmd += ["-filter:a", afilter]
        subprocess.run(cmd + ["-codec:a", "libmp3lame", "-q:a", "5", str(tmp)], input=wav, check=True)
        tmp.rename(out)

    def _piper(self, text, voice, slow, out: Path) -> Path:
        from piper_tts import SynthesisConfig
        with self._lock:
            if out.exists():
                return out
            v = self.voice(voice)
            buf = io.BytesIO()
            with wave.open(buf, "wb") as wf:
                cfg = SynthesisConfig(length_scale=1.35 if slow else 1.0)
                v.synthesize_wav(text, wf, syn_config=cfg)
            self._to_mp3(buf.getvalue(), out)
        return out
