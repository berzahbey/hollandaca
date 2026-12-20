"""Chatterbox Multilingual (Resemble AI, MIT) - NVIDIA GPU'da doğal Hollandaca/Türkçe ses.

POST /tts {"text": "...", "lang": "nl"|"tr"}  ->  audio/wav
İsteğe bağlı: /data/ref_nl.wav ve /data/ref_tr.wav koyarsanız (5-10 sn temiz konuşma),
o sesin tınısı kullanılır.
"""
import io
import logging
import threading
from pathlib import Path

import torch
import torchaudio
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("gpu-tts")
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
log.info("cihaz: %s", DEVICE)
model = ChatterboxMultilingualTTS.from_pretrained(device=DEVICE)
lock = threading.Lock()
app = FastAPI()


class Req(BaseModel):
    text: str
    lang: str = "nl"


@app.get("/health")
def health():
    return {"ok": True, "device": DEVICE}


@app.post("/tts")
def tts(r: Req):
    if r.lang not in ("nl", "tr"):
        raise HTTPException(400, "lang nl/tr")
    text = r.text.strip()[:600]
    if not text:
        raise HTTPException(400, "boş metin")
    ref = Path(f"/data/ref_{r.lang}.wav")
    with lock:
        wav = model.generate(text, language_id=r.lang,
                             audio_prompt_path=str(ref) if ref.exists() else None,
                             exaggeration=0.4, cfg_weight=0.5)
    buf = io.BytesIO()
    torchaudio.save(buf, wav.cpu(), model.sr, format="wav")
    return Response(buf.getvalue(), media_type="audio/wav")
