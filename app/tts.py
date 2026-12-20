"""Piper ile ücretsiz, çevrimdışı seslendirme. Sesler ilk kullanımda indirilir."""
import hashlib
import io
import logging
import subprocess
import threading
import urllib.request
import wave
from pathlib import Path

log = logging.getLogger("tts")

VOICE_URL = ("https://huggingface.co/rhasspy/piper-voices/resolve/main/"
             "{family}/{code}/{name}/{quality}/{code}-{name}-{quality}{ext}?download=true")

NL_VOICES = [
    "nl_NL-mls-medium",
    "nl_BE-nathalie-medium",
    "nl_BE-rdh-medium",
]
TR_VOICES = ["tr_TR-dfki-medium", "tr_TR-fahrettin-medium", "tr_TR-fettah-medium"]


class TTS:
    def __init__(self, data_dir: Path):
        self.voice_dir = data_dir / "voices"
        self.cache_dir = data_dir / "cache" / "tts"
        self.voice_dir.mkdir(parents=True, exist_ok=True)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._voices = {}
        self._lock = threading.Lock()  # Piper aynı anda tek iş yapsın (CPU)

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
        if voice not in self._voices:
            from piper_tts import PiperVoice
            onnx = self._download_voice(voice)
            self._voices[voice] = PiperVoice.load(onnx)
        return self._voices[voice]

    def cache_path(self, text: str, voice: str, slow: bool) -> Path:
        key = hashlib.sha1(f"{voice}|{int(slow)}|{text}".encode()).hexdigest()
        return self.cache_dir / key[:2] / f"{key}.mp3"

    def speak(self, text: str, voice: str, slow: bool = False) -> Path:
        out = self.cache_path(text, voice, slow)
        if out.exists():
            return out
        from piper_tts import SynthesisConfig
        with self._lock:
            if out.exists():
                return out
            v = self.voice(voice)
            buf = io.BytesIO()
            with wave.open(buf, "wb") as wf:
                cfg = SynthesisConfig(length_scale=1.35 if slow else 1.0)
                v.synthesize_wav(text, wf, syn_config=cfg)
            out.parent.mkdir(parents=True, exist_ok=True)
            tmp = out.with_suffix(".tmp.mp3")
            subprocess.run(
                ["ffmpeg", "-loglevel", "error", "-y", "-f", "wav", "-i", "pipe:0",
                 "-ac", "1", "-codec:a", "libmp3lame", "-q:a", "5", str(tmp)],
                input=buf.getvalue(), check=True)
            tmp.rename(out)
        return out
