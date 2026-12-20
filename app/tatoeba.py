"""Tatoeba'dan Hollandaca cümleleri, Türkçe/İngilizce çevirilerini ve
insan sesli kayıtları indirir. Lisans: CC BY 2.0 FR (https://tatoeba.org/downloads)
"""
import bz2
import csv
import io
import logging
import re
import tarfile
import urllib.request
from pathlib import Path

log = logging.getLogger("tatoeba")

BASE = "https://downloads.tatoeba.org/exports"
PER_LANG = BASE + "/per_language/{lang}/{name}"
AUDIO_TAR = BASE + "/sentences_with_audio.tar.bz2"
AUDIO_URL = "https://tatoeba.org/audio/download/{audio_id}"

csv.field_size_limit(10_000_000)


def download(url: str, dest: Path) -> Path | None:
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    try:
        log.info("indiriliyor %s", url)
        req = urllib.request.Request(url, headers={"User-Agent": "hollandaca-app"})
        with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        tmp.rename(dest)
        return dest
    except Exception as e:  # ağ hatası uygulamayı durdurmasın
        log.warning("indirilemedi %s: %s", url, e)
        tmp.unlink(missing_ok=True)
        return None


def _rows(path: Path):
    with bz2.open(path, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            yield line.rstrip("\n").split("\t")


def load_sentences(path: Path, keep: set[int] | None = None) -> dict[int, str]:
    out = {}
    for row in _rows(path):
        if len(row) >= 3 and row[0].isdigit():
            sid = int(row[0])
            if keep is None or sid in keep:
                out[sid] = row[2]
    return out


def load_links(path: Path) -> dict[int, list[int]]:
    out: dict[int, list[int]] = {}
    for row in _rows(path):
        if len(row) >= 2 and row[0].isdigit() and row[1].isdigit():
            out.setdefault(int(row[0]), []).append(int(row[1]))
    return out


def load_audio(path: Path, keep: set[int]) -> dict[int, dict]:
    """sentences_with_audio: id, audio_id, kullanıcı, lisans, atıf (eski biçimde audio_id yok)."""
    out = {}
    with tarfile.open(path, "r:bz2") as tar:
        for m in tar:
            if not m.isfile():
                continue
            f = tar.extractfile(m)
            for line in io.TextIOWrapper(f, encoding="utf-8", errors="replace"):
                row = line.rstrip("\n").split("\t")
                if not row or not row[0].isdigit():
                    continue
                sid = int(row[0])
                if sid not in keep:
                    continue
                if len(row) >= 5 and row[1].isdigit():
                    audio_id, user, lic = int(row[1]), row[2], row[3]
                else:
                    audio_id, user, lic = None, row[1] if len(row) > 1 else "", row[2] if len(row) > 2 else ""
                lic = "" if lic in ("\\N", "NULL") else lic
                if not lic:  # lisanssız kayıt Tatoeba dışında kullanılamaz
                    continue
                out.setdefault(sid, {"audio_id": audio_id, "user": user, "license": lic})
            break
    return out


TOKEN = re.compile(r"[a-zà-ÿ'’]+", re.I)


def tokens(text: str) -> list[str]:
    return [t.lower().replace("’", "'") for t in TOKEN.findall(text)]


def fetch_all(work: Path, progress=lambda msg: None) -> list[dict]:
    """Tüm verileri indirir ve [{id, nl, tr, en, audio}] listesi döndürür."""
    progress("Hollandaca cümleler indiriliyor")
    nld_p = download(PER_LANG.format(lang="nld", name="nld_sentences.tsv.bz2"), work / "nld_sentences.tsv.bz2")
    if not nld_p:
        return []
    nld = load_sentences(nld_p)
    # Öğrenmeye uygun uzunluk: 3-16 kelime
    nld = {k: v for k, v in nld.items() if 3 <= len(v.split()) <= 16}

    def translations(other: str) -> dict[int, str]:
        progress(f"{other} çeviriler indiriliyor")
        lp = download(PER_LANG.format(lang="nld", name=f"nld-{other}_links.tsv.bz2"), work / f"nld-{other}_links.tsv.bz2")
        if not lp:
            return {}
        links = load_links(lp)
        need = {t for s, ts in links.items() if s in nld for t in ts}
        sp = download(PER_LANG.format(lang=other, name=f"{other}_sentences.tsv.bz2"), work / f"{other}_sentences.tsv.bz2")
        if not sp:
            return {}
        texts = load_sentences(sp, need)
        out = {}
        for s, ts in links.items():
            if s in nld:
                for t in ts:
                    if t in texts:
                        out[s] = texts[t]
                        break
        return out

    tur = translations("tur")
    eng = translations("eng")

    progress("Sesli cümle listesi indiriliyor")
    ap = download(AUDIO_TAR, work / "sentences_with_audio.tar.bz2")
    audio = load_audio(ap, set(nld)) if ap else {}

    return [
        {"id": sid, "nl": text, "tr": tur.get(sid), "en": eng.get(sid), "audio": audio.get(sid)}
        for sid, text in nld.items()
    ]
