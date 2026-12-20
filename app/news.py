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
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

log = logging.getLogger("news")

FEEDS = [
    ("Jeugdjournaal", "https://feeds.nos.nl/jeugdjournaal"),
    ("NOS", "https://feeds.nos.nl/nosnieuwsalgemeen"),
]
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
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'‘“0-9])", text)
    out = []
    for p in parts:
        p = p.strip()
        if len(p.split()) >= 3:
            out.append(p if p.endswith((".", "!", "?")) else p + ".")
    return out


def fetch_articles(feed_url: str) -> list[dict]:
    root = ET.fromstring(_get(feed_url))
    items = []
    for it in root.iter("item"):
        title = clean(it.findtext("title"))
        body = clean(it.findtext("description"))
        if title and body:
            items.append({"title": title, "body": body, "link": it.findtext("link") or ""})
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
    url = (f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={src}&tl={tgt}&dt=t&q="
           + urllib.parse.quote(text))
    data = json.loads(_get(url))
    return "".join(seg[0] for seg in data[0] if seg and seg[0]).strip()


def build_today(news_dir: Path) -> Path | None:
    """Bugünün haber dersini oluşturur (zaten varsa dokunmaz)."""
    news_dir.mkdir(parents=True, exist_ok=True)
    out = news_dir / f"{date.today().isoformat()}.json"
    if out.exists():
        return out
    articles = []
    for source, url in FEEDS:
        try:
            for a in fetch_articles(url):
                if any(x["title"] == a["title"] for x in articles):
                    continue
                a["source"] = source
                articles.append(a)
        except Exception as e:
            log.warning("haber alınamadı %s: %s", url, e)
        if len(articles) >= MAX_ARTICLES:
            break
    lesson = {"id": out.stem, "baslik": f"Haberler {out.stem}", "haberler": []}
    for a in articles[:MAX_ARTICLES]:
        sents = sentences(clean(a["title"] + ". " + a["body"]))[:MAX_SENTENCES]
        pairs = []
        for s in sents:
            try:
                pairs.append({"nl": s, "tr": translate(s)})
            except Exception as e:
                log.warning("çeviri hatası: %s", e)
        if pairs:
            lesson["haberler"].append({"baslik": a["title"], "kaynak": a["source"],
                                       "link": a["link"], "cumleler": pairs})
    if not lesson["haberler"]:
        return None
    out.write_text(json.dumps(lesson, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def list_news(news_dir: Path) -> list[dict]:
    out = []
    for f in sorted(news_dir.glob("*.json"), reverse=True)[:14]:
        d = json.loads(f.read_text(encoding="utf-8"))
        out.append({"id": d["id"], "baslik": d["baslik"],
                    "haberler": [h["baslik"] for h in d["haberler"]]})
    return out


def load(news_dir: Path, news_id: str) -> dict:
    f = news_dir / f"{Path(news_id).name}.json"
    return json.loads(f.read_text(encoding="utf-8"))
