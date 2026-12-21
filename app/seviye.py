"""Haber ve kitapların zorluğu: metindeki kelimelerin yüzde kaçını derslerde (bulunduğun bölüme kadar)
duydun? Basit kök bulma ile "drink / drinkt / gedronken" gibi biçimler de bilinen sayılır."""
import re

TOKEN = re.compile(r"[A-Za-zÀ-ÿ']+")


def stem(w: str) -> str:
    w = w.lower().strip("'")
    if w.startswith("ge") and len(w) > 6:
        w = w[2:]
    for suf in ("heden", "ingen", "ing", "ten", "den", "en", "te", "de", "t", "e", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            w = w[: -len(suf)]
            break
    # dubbele medeklinker: "bakken" -> "bak", "zitten" -> "zit"
    if len(w) > 3 and w[-1] == w[-2] and w[-1] not in "aeiou":
        w = w[:-1]
    return w


def known_words(lessons: list[dict], upto) -> set[str]:
    """upto: bölüm sayısı (ilk upto bölüm) ya da bölüm numaraları kümesi."""
    out = set()
    nos = range(1, upto + 1) if isinstance(upto, int) else upto
    for les in (lessons[n - 1] for n in sorted(nos) if 1 <= n <= len(lessons)):
        texts = [w["nl"] for w in les["kelimeler"]]
        for c in les["cumleler"]:
            for t in c.values():
                texts.append(t["nl"])
                if t.get("soru"):
                    texts.append(t["soru"]["nl"])
        for t in texts:
            out.update(stem(w) for w in TOKEN.findall(t))
    return out


def coverage(sentences: list[str], known: set[str]) -> int | None:
    total = hit = 0
    for s in sentences:
        for i, w in enumerate(TOKEN.findall(s)):
            if i > 0 and w[:1].isupper():  # özel isimler (Amsterdam, Rutte...) sayılmaz
                continue
            total += 1
            hit += stem(w) in known
    return round(100 * hit / total) if total else None


def label(pct: int | None) -> str:
    if pct is None:
        return ""
    return "kolay" if pct >= 85 else "orta" if pct >= 70 else "zor"
