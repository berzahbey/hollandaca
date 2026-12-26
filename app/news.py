"""Haber dinleme: NOS Jeugdjournaal (çocuklar için kolay Hollandaca haberler).

Her gün en yeni haberler indirilir, cümlelere bölünür ve Türkçeye çevrilir.
Çeviri: OLLAMA_URL verilmişse sunucudaki yerel yapay zekâ (ücretsiz, çevrimdışı),
yoksa Google'ın ücretsiz çeviri adresi.
"""
import html
import json
import logging
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

log = logging.getLogger("news")

FEEDS = {
    # Gerçek Hollandaca haberler (Türkçeye çevrilir)
    "nl": [("Jeugdjournaal", "https://feeds.nos.nl/jeugdjournaal"),
           ("NOS", "https://feeds.nos.nl/nosnieuwsalgemeen")],
    # Türkçe haberler (Hollandacaya çevrilir): konusu tanıdık olduğu için takip etmesi kolay
    "tr": [("BBC Türkçe", "https://feeds.bbci.co.uk/turkce/rss.xml"),
           ("DW Türkçe", "https://rss.dw.com/rdf/rss-tur-all")],
}
MAX_ARTICLES_TR = 8
OLLAMA_URL = os.environ.get("OLLAMA_URL", "").rstrip("/")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5:7b")
UA = {"User-Agent": "Mozilla/5.0 (hollandaca-app)"}
MAX_ARTICLES = 4
MAX_SENTENCES = 14


def _get(url: str, timeout=30, data=None, headers=None) -> bytes:
    req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def clean(text: str) -> str:
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", text or "", flags=re.S | re.I)
    text = re.sub(r"<br\s*/?>|</p>|</h\d>|</li>", ". ", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"([.!?])(\s*\.)+", r"\1", text)  # "school.." -> "school."
    return text.strip(" .") + "." if text and not text.endswith(("!", "?")) else text


def sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-ÞÇĞİŞ\"'‘“0-9])", text)
    out = []
    for p in parts:
        p = p.strip()
        if len(p.split()) >= 3:
            out.append(p if p.endswith((".", "!", "?")) else p + ".")
    return out


def fetch_articles(feed_url: str) -> list[dict]:
    root = ET.fromstring(_get(feed_url))
    items = []
    local = lambda e: e.tag.rsplit("}", 1)[-1]  # RSS 2.0 ve RDF (ad alanlı) için
    for it in root.iter():
        if local(it) != "item":
            continue
        f = {local(c): (c.text or "") for c in it}
        title, body = clean(f.get("title", "")), clean(f.get("description", ""))
        if title and body:
            items.append({"title": title, "body": body, "link": f.get("link", "")})
    return items


LANG_NAMES = {"nl": "Dutch", "tr": "Turkish"}


def translate(text: str, src: str = "nl", tgt: str = "tr") -> str:
    if OLLAMA_URL:
        try:
            body = json.dumps({
                "model": OLLAMA_MODEL, "stream": False,
                "prompt": (f"Translate this {LANG_NAMES[src]} sentence into simple, natural "
                           f"{LANG_NAMES[tgt]}. Reply with only the {LANG_NAMES[tgt]} translation."
                           "\n\n" + text),
                "options": {"temperature": 0.1},
            }).encode()
            r = json.loads(_get(OLLAMA_URL + "/api/generate", timeout=120, data=body,
                                headers={"Content-Type": "application/json"}))
            out = r.get("response", "").strip().strip('"')
            if out:
                return out
        except Exception as e:
            log.warning("ollama çeviri hatası: %s", e)
    errors = []
    url = (f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={src}&tl={tgt}&dt=t&q="
           + urllib.parse.quote(text))
    for attempt in range(2):
        try:
            data = json.loads(_get(url))
            out = "".join(seg[0] for seg in data[0] if seg and seg[0]).strip()
            if out:
                return out
        except Exception as e:
            errors.append(f"google: {e}")
            time.sleep(1.5 * (attempt + 1))
    # Yedek: MyMemory (ücretsiz, anahtarsız; günlük sınırı var)
    try:
        url = ("https://api.mymemory.translated.net/get?langpair=" + urllib.parse.quote(f"{src}|{tgt}")
               + "&q=" + urllib.parse.quote(text[:480]))
        out = html.unescape(json.loads(_get(url))["responseData"]["translatedText"]).strip()
        if out and "MYMEMORY WARNING" not in out.upper():
            return out
        errors.append("mymemory: boş ya da sınır")
    except Exception as e:
        errors.append(f"mymemory: {e}")
    raise RuntimeError("; ".join(errors))


def build_today(news_dir: Path, lang: str = "nl") -> Path | None:
    """Bugünün haber dersini oluşturur (zaten varsa dokunmaz).
    lang="nl": Hollandaca haber, Türkçesi çevrilir. lang="tr": Türkçe haber, Hollandacası çevrilir."""
    news_dir.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    out = news_dir / (f"{today}.json" if lang == "nl" else f"{today}-tr.json")
    if out.exists():
        return out
    limit = MAX_ARTICLES if lang == "nl" else MAX_ARTICLES_TR
    articles = []
    last_error = "bilinmeyen hata"
    for source, url in FEEDS[lang]:
        try:
            for a in fetch_articles(url):
                if any(x["title"] == a["title"] for x in articles):
                    continue
                a["source"] = source
                articles.append(a)
        except Exception as e:
            log.warning("haber alınamadı %s: %s", url, e)
            last_error = f"{source}: {e}"
        if len(articles) >= limit:
            break
    baslik = f"Hollandaca haberler {today}" if lang == "nl" else f"Türkçe haberler {today} (Hollandacaya çevrildi)"
    lesson = {"id": out.stem, "baslik": baslik, "dil": lang, "haberler": []}
    for a in articles[:limit]:
        sents = sentences(clean(a["title"] + ". " + a["body"]))[:MAX_SENTENCES]
        pairs = []
        for s in sents:
            try:
                pairs.append({"nl": s, "tr": translate(s, "nl", "tr")} if lang == "nl"
                             else {"nl": translate(s, "tr", "nl"), "tr": s})
            except Exception as e:
                log.warning("çeviri hatası: %s", e)
                last_error = f"çeviri yapılamadı ({e})"
        if pairs:
            lesson["haberler"].append({"baslik": a["title"], "kaynak": a["source"],
                                       "link": a["link"], "cumleler": pairs})
    if not lesson["haberler"]:
        raise RuntimeError(last_error if articles else "haber kaynaklarına ulaşılamadı (" + last_error + ")")
    out.write_text(json.dumps(lesson, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def list_news(news_dir: Path) -> list[dict]:
    """Haber günleri (en yeni önce). Yalnızca tarih adlı dosyalar: aynı klasördeki kelimeler.json
    gibi başka dosyalar listeyi bozmasın."""
    out = []
    files = [f for f in news_dir.glob("*.json") if re.match(r"\d{4}-\d{2}-\d{2}(-tr)?\.json$", f.name)]
    for f in sorted(files, reverse=True)[:20]:
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            out.append({"id": d["id"], "baslik": d["baslik"],
                        "haberler": [h["baslik"] for h in d["haberler"]]})
        except Exception as e:
            log.warning("haber dosyası okunamadı %s: %s", f.name, e)
    return out


def load(news_dir: Path, news_id: str) -> dict:
    f = news_dir / f"{Path(news_id).name}.json"
    return json.loads(f.read_text(encoding="utf-8"))
