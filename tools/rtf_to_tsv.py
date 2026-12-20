"""1000 Kelime.rtf dosyasını data/kelimeler.tsv dosyasına çevirir.

Kullanım:  python3 tools/rtf_to_tsv.py "1000 Kelime.rtf" data/kelimeler.tsv
Çıktı sütunları: hollandaca <TAB> turkce
"""
import re
import sys


def rtf_to_lines(raw: str) -> list[str]:
    m = re.search(r"\\f0\\fs\d", raw)
    body = raw[m.start():] if m else raw

    def uni(m):
        n = int(m.group(1))
        return chr(n + 65536 if n < 0 else n)

    body = re.sub(r"\\uc0\\u(-?\d+) ?", uni, body)
    body = re.sub(r"\\u(-?\d+) ?", uni, body)
    body = re.sub(r"\\'([0-9a-fA-F]{2})",
                  lambda m: bytes([int(m.group(1), 16)]).decode("cp1254"), body)
    body = body.replace("\\\n", "\n")
    body = re.sub(r"\\[a-zA-Z]+-?\d* ?", "", body)
    body = body.replace("{", "").replace("}", "")
    return [l.strip() for l in body.split("\n") if l.strip()]


def to_pairs(lines: list[str]) -> list[tuple[str, str]]:
    pairs, pending = [], ""
    for line in lines:
        if "\t" not in line:
            # Satır kırılmış: sonraki satırla birleştir
            pending = (pending + " " + line).strip()
            continue
        nl, tr = line.split("\t", 1)
        nl = re.sub(r"\s+", " ", (pending + " " + nl).strip())
        pending = ""
        tr = re.sub(r"\s+", " ", tr.strip())
        if nl and tr:
            pairs.append((nl, tr))
    return pairs


def main():
    src, dst = sys.argv[1], sys.argv[2]
    raw = open(src, encoding="latin-1").read()
    pairs = to_pairs(rtf_to_lines(raw))
    with open(dst, "w", encoding="utf-8") as f:
        f.write("hollandaca\tturkce\n")
        for nl, tr in pairs:
            f.write(f"{nl}\t{tr}\n")
    print(f"{len(pairs)} kelime yazıldı -> {dst}")


if __name__ == "__main__":
    main()
