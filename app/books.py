"""Kitap dinleme: EPUB/PDF/TXT kitaplar parça parça, cümle cümle dinletilir.

Türkçe kitaplar cümle cümle Hollandacaya çevrilir; Hollandaca kitaplar Türkçeye.
Her durumda dinleme sırası: Hollandaca -> Türkçe -> Hollandaca.

Kitaplar /data/boeken klasörüne konur (ZimaOS'ta /DATA/AppData/hollandaca/boeken) ya da
uygulamadan yüklenir. Her parça ~20 cümledir; çeviri ilk dinlemede yapılır ve saklanır.
"""
import hashlib
import json
import logging
import posixpath
import re
import threading
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from .news import clean, sentences, translate

log = logging.getLogger("books")
PART_SIZE = 20
EXTS = (".epub", ".pdf", ".txt")
TR_CHARS = set("çğıöşüÇĞİÖŞÜ")
TR_WORDS = {"ve", "bir", "bu", "da", "de", "için", "ile", "ama", "çok", "gibi", "ne", "o", "ben", "sen"}
NL_WORDS = {"de", "het", "een", "en", "van", "is", "ik", "niet", "dat", "op", "te", "zijn", "je", "met"}


def detect_lang(sents: list[str]) -> str:
    """Kitap Türkçe mi Hollandaca mı? (ilk 200 cümleye bakar)"""
    tr = nl = 0
    for s in sents[:200]:
        words = s.lower().split()
        tr += sum(ch in TR_CHARS for ch in s) + sum(w in TR_WORDS for w in words)
        nl += sum(w in NL_WORDS for w in words)
    return "tr" if tr > nl else "nl"


def _pdf_text(path: Path) -> tuple[str, str]:
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    title = (reader.metadata.title if reader.metadata and reader.metadata.title else path.stem)
    pages = []
    for page in reader.pages:
        t = page.extract_text() or ""
        lines = [l.strip() for l in t.splitlines()]
        # tek başına sayı olan satırlar (sayfa numarası) atılır; satır sonu tirelemesi birleştirilir
        lines = [l for l in lines if l and not l.isdigit()]
        pages.append(re.sub(r"-\s+(?=[a-zçğıöşü])", "", " ".join(lines)))
    title = title.strip()
    if not title or re.search(r"\.\w{2,4}$", title):  # "kitap.html" gibi dosya adı başlıkları
        title = path.stem
    return title, re.sub(r"\s+", " ", " ".join(pages))
_lock = threading.Lock()


def book_id(path: Path) -> str:
    return hashlib.sha1(path.name.encode()).hexdigest()[:12]


def _epub_text(path: Path) -> tuple[str, str]:
    """EPUB'u okuma sırasına (spine) göre düz metne çevirir. (başlık, metin)"""
    with zipfile.ZipFile(path) as z:
        container = ET.fromstring(z.read("META-INF/container.xml"))
        opf_path = next(e.get("full-path") for e in container.iter() if e.tag.endswith("rootfile"))
        opf = ET.fromstring(z.read(opf_path))
        base = posixpath.dirname(opf_path)
        title = next((e.text for e in opf.iter() if e.tag.endswith("}title") and e.text), path.stem)
        manifest = {e.get("id"): e.get("href") for e in opf.iter() if e.tag.endswith("}item")}
        texts = []
        for ref in (e.get("idref") for e in opf.iter() if e.tag.endswith("}itemref")):
            href = manifest.get(ref)
            if not href:
                continue
            name = posixpath.normpath(posixpath.join(base, href.split("#")[0]))
            try:
                raw = z.read(name).decode("utf-8", errors="replace")
            except KeyError:
                continue
            body = re.search(r"<body[^>]*>(.*)</body>", raw, re.S | re.I)
            texts.append(clean(body.group(1) if body else raw))
        return title.strip(), " ".join(t for t in texts if t)


def _txt_text(path: Path) -> tuple[str, str]:
    raw = path.read_bytes()
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    return path.stem, " ".join(re.sub(r"\s+", " ", p).rstrip(" .") + "." for p in paras)


class Library:
    """Kullanıcının kitapları + uygulamayla gelen hazır hikâyeler (data/hikayeler/hikayeler.json).
    Hikâyelerde elle yazılmış Türkçe karşılıklar kullanılır, makine çevirisi yapılmaz."""

    def __init__(self, data: Path, content: Path | None = None):
        self.stories_file = (content / "hikayeler" / "hikayeler.json") if content else None
        self.dir = data / "boeken"
        self.cache = data / "cache" / "boeken"
        self.dir.mkdir(parents=True, exist_ok=True)
        self.cache.mkdir(parents=True, exist_ok=True)

    def stories(self) -> dict[str, dict]:
        if not self.stories_file or not self.stories_file.exists():
            return {}
        try:
            items = json.loads(self.stories_file.read_text(encoding="utf-8"))
        except Exception as e:
            log.warning("hikayeler.json okunamadı: %s", e)
            return {}
        return {f"hikaye-{h['no']}": h for h in items if h.get("cumleler")}

    def _story_index(self, bid: str) -> dict | None:
        h = self.stories().get(bid)
        if not h:
            return None
        n = len(h["cumleler"])
        title = f"Hikâye {h['no']}: {h['baslik']}" + (f" ({h['baslik_tr']})" if h.get("baslik_tr") else "")
        return {"id": bid, "baslik": title, "dil": "nl", "hikaye": True,
                "cumleler": [c["nl"] for c in h["cumleler"]],
                "parca_sayisi": max(1, -(-n // PART_SIZE)), "_pairs": h["cumleler"]}

    def files(self) -> dict[str, Path]:
        return {book_id(p): p for p in sorted(self.dir.iterdir())
                if p.is_file() and p.suffix.lower() in EXTS}

    def index(self, bid: str) -> dict:
        """Kitabın başlığı ve cümleleri (bir kere çıkarılır, saklanır)."""
        story = self._story_index(bid)
        if story:
            return story
        path = self.files().get(bid)
        if not path:
            raise FileNotFoundError(bid)
        f = self.cache / bid / "kitap.json"
        if f.exists():
            return json.loads(f.read_text(encoding="utf-8"))
        with _lock:
            reader = {".epub": _epub_text, ".pdf": _pdf_text}.get(path.suffix.lower(), _txt_text)
            title, text = reader(path)
            sents = sentences(text)
            d = {"id": bid, "baslik": title, "dosya": path.name, "cumleler": sents,
                 "dil": detect_lang(sents),
                 "parca_sayisi": max(1, -(-len(sents) // PART_SIZE))}
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            return d

    def all(self) -> list[dict]:
        out = []
        for bid in self.stories():
            d = self._story_index(bid)
            h = self.stories()[bid]
            out.append({"id": bid, "baslik": d["baslik"], "parca_sayisi": d["parca_sayisi"],
                        "dil": "nl", "hikaye": True,
                        "kaynak": h.get("kaynak", ""), "lisans": h.get("lisans", "")})
        for bid, path in self.files().items():
            try:
                d = self.index(bid)
                out.append({"id": bid, "baslik": d["baslik"], "parca_sayisi": d["parca_sayisi"],
                            "dil": d.get("dil", "nl")})
            except Exception as e:
                log.warning("kitap okunamadı %s: %s", path.name, e)
                out.append({"id": bid, "baslik": f"{path.name} (okunamadı)", "parca_sayisi": 0})
        return out

    def part(self, bid: str, no: int) -> list[dict]:
        """Bir parçanın cümleleri ve Türkçe çevirileri (çeviri saklanır)."""
        d = self.index(bid)
        if not 1 <= no <= d["parca_sayisi"]:
            raise FileNotFoundError(f"{bid}/{no}")
        if d.get("hikaye"):  # elle yazılmış Türkçe karşılıklar
            return [{"nl": c["nl"], "tr": c["tr"]}
                    for c in d["_pairs"][(no - 1) * PART_SIZE: no * PART_SIZE]]
        f = self.cache / bid / f"parca-{no}.json"
        if f.exists():
            return json.loads(f.read_text(encoding="utf-8"))
        sents = d["cumleler"][(no - 1) * PART_SIZE: no * PART_SIZE]
        if d.get("dil") == "tr":  # Türkçe kitap: orijinal Türkçe, Hollandacası çevrilir
            pairs = [{"nl": translate(s, "tr", "nl"), "tr": s} for s in sents]
        else:
            pairs = [{"nl": s, "tr": translate(s, "nl", "tr")} for s in sents]
        f.write_text(json.dumps(pairs, ensure_ascii=False), encoding="utf-8")
        return pairs

    def save_upload(self, name: str, data: bytes) -> str:
        name = Path(name).name
        if Path(name).suffix.lower() not in EXTS:
            raise ValueError("Sadece .epub, .pdf ve .txt")
        name = re.sub(r"[^\w.\- ]", "_", name)
        (self.dir / name).write_bytes(data)
        return book_id(self.dir / name)
