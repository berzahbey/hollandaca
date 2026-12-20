"""Kelime listesindeki satırları çözümler: lidwoord (de/het), asıl kelime, çoğul.

Örnekler:
  "letter, de; de letters"  -> de letter / çoğul: letters
  "hek (het; hekken)"       -> het hek / çoğul: hekken
  "verkeer (het; -en)"      -> het verkeer
  "vies, vuil, smerig"      -> vies, vuil, smerig
"""
import re

ARTICLES = {"de", "het"}


def parse(raw: str) -> dict:
    article = None
    plural = None
    heads: list[str] = []

    # Parantez içleri: (het), (de; boten), (de cursisten), (het moet, ...)
    inside = re.findall(r"\(([^)]*)\)", raw)
    outside = re.sub(r"\([^)]*\)", " ", raw)

    for grp in inside:
        toks = [t.strip() for t in re.split(r"[;,]", grp) if t.strip()]
        for i, t in enumerate(toks):
            words = t.split()
            if words and words[0].lower() in ARTICLES:
                if i == 0 and article is None:
                    article = words[0].lower()
                rest = " ".join(words[1:])
                if rest and not rest.startswith("-") and plural is None and i <= 1:
                    plural = rest
            elif i == 1 and len(words) == 1 and not t.startswith("-") and plural is None:
                plural = t

    parts = [p.strip() for p in re.split(r"[,;/]| - ", outside) if p.strip()]
    for p in parts:
        words = p.split()
        low = [w.lower() for w in words]
        if len(words) == 1 and low[0] in ARTICLES:
            if article is None and heads:
                article = low[0]
            continue
        if low[0] in ARTICLES and len(words) >= 2:
            rest = " ".join(words[1:])
            if heads and rest.lower() == heads[0].lower():
                article = article or low[0]
                continue
            if heads and low[0] == "de" and article in (None, "de", "het") and plural is None:
                plural = rest
                continue
            if not heads:
                article = low[0]
                heads.append(rest)
                continue
        # "goudvis de"
        if len(words) == 2 and low[1] in ARTICLES:
            article = article or low[1]
            heads.append(words[0])
            continue
        heads.append(p)

    if not heads:
        heads = [raw.strip()]

    first = heads[0]
    speak = f"{article} {first}" if article else first
    others = heads[1:4]
    if others:
        speak += ", " + ", ".join(others)
    if plural:
        speak += ". de " + plural

    match = [h for h in heads if len(h) >= 2]
    if plural:
        match.append(plural)
    return {
        "article": article,
        "heads": heads,
        "plural": plural,
        "speak": speak,
        "match": match,
    }


if __name__ == "__main__":
    import sys
    for line in open(sys.argv[1], encoding="utf-8").read().splitlines()[1:]:
        nl = line.split("\t")[0]
        print(f"{nl!r:50} -> {parse(nl)['speak']}")
