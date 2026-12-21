# Türkçe seslendirilen metinlerdeki Hollandaca kelimeleri {..} ile işaretler (uygulama onları Hollandaca sesle okur).
import json, re, sys
TR_STOP = set("""de da ben en e bak al an at ver top kat ken den bende dik kas ton film internet motor video model karakter golf
euro kilo plan test alarm park pizza dans modern pardon net b a o ne bu şu ve ile ama için gibi var yok tim sara ali zahir
amsterdam rotterdam utrecht afrika dolma ns knmi wifi gram rol bravo sinterklaas adres hotel taxi bus tram radyo kamp
mama papa oma opa can deniz henk murat elif max demek kelime zaten kan metro beton partner bar alibi helikopter tempo paris""".split())
FUNC = set("""op ik het er was heb in is dat zij zijn had als hebben waren kan of niet zaten die hadden om van aan jij hij wij want
omdat wordt zou kunnen geen daar dit dan wil te gaan we morgen hem eet waarom willen moeten terwijl voordat nadat zodra nog
ga gaat zal zullen ben bent hebt heeft werd worden mag mogen moet kun kunt zich deze ze je mijn jouw haar ons onze jullie
wie wat waar wanneer hoe welke wel ook al pas net ooit zo maar en dus toen totdat sinds hoewel tenzij zodat doordat
gisteren nu straks later vroeger erop ermee ervoor erin eraan geweest gehad gedaan gegeten opstaan sta staat staan ligt
liggen zit zitten hangt staat lag stond zat ging gingen kwam at dronk zag deed zei vond las schreef liep sliep kocht dacht
wist kon wilde moest mocht nam gaf bleef aan het een de niets iets ja nee kijk hier mij jou u met voor over naar bij ge""".split())
SUF = [(r"(?:tan|ten|dan|den)", " kelimesinden"), (r"(?:nin|nın|nun|nün|in|ın|un|ün)", " kelimesinin"),
       (r"(?:yi|yı|yu|yü|i|ı|u|ü)", " kelimesini"), (r"(?:ye|ya|e|a)", " kelimesine"),
       (r"(?:yle|yla|le|la)", " kelimesiyle"), (r"(?:de|da|te|ta)", " kelimesinde")]
TOK = re.compile(r"[A-Za-zÀ-ÿçğıöşüÇĞİÖŞÜâîû]+")

def is_nl(tok, lesson_vocab):
    t = tok.lower()
    if t in TR_STOP and t not in ("de", "en") :
        return False
    if t in ("de", "en"):
        return False  # belirsiz; aşağıda bağlamla
    return t in FUNC or t in lesson_vocab

def mark(s, vocab):
    if "{" in s:
        return s
    toks = list(TOK.finditer(s))
    flags = [is_nl(m.group(), vocab) for m in toks]
    # "de/het + kelimeleri" ve Hollandaca komşulu de/en
    for i, m in enumerate(toks):
        t = m.group().lower()
        if t in ("de", "en", "het"):
            nxt = toks[i + 1].group().lower() if i + 1 < len(toks) else ""
            prv = flags[i - 1] if i else False
            nf = flags[i + 1] if i + 1 < len(toks) else False
            if nxt.startswith("kelime") or (prv and nf and t != "het") or (t in ("de",) and nf and toks[i+1].start()-m.end()==1 and not s[m.end()]==","):
                flags[i] = True
    out, i, pos = [], 0, 0
    while i < len(toks):
        if not flags[i]:
            i += 1; continue
        j = i
        # aynı Hollandaca öbekte: arada sadece boşluk / virgül / "..." olan komşular
        while j + 1 < len(toks) and flags[j + 1] and re.fullmatch(r"[ ,.]*(?:\.\.\.)?[ ]*|\s", s[toks[j].end():toks[j + 1].start()]) and "," not in s[toks[j].end():toks[j + 1].start()]:
            j += 1
        a, b = toks[i].start(), toks[j].end()
        # tırnak içindeyse tırnakları da al
        if a > 0 and s[a - 1] == "'" and b < len(s) and s[b] == "'":
            a -= 1; b += 1
        out.append(s[pos:a])
        frag = s[a:b].strip("'")
        rest = s[b:]
        m = re.match(r"'(\w+)", rest)
        if m:
            suf = m.group(1)
            rep = next((r for p, r in SUF if re.fullmatch(p, suf)), "")
            out.append("{" + frag + "}" + rep)
            b += len(m.group(0))
        else:
            out.append("{" + frag + "}")
        pos = b
        i = j + 1
        while i < len(toks) and toks[i].start() < b:
            i += 1
    out.append(s[pos:])
    return "".join(out)

if __name__ == "__main__":
    L = json.load(open(sys.argv[1], encoding="utf-8"))
    changed = []
    for x in L:
        vocab = set()
        for w in x["kelimeler"]:
            vocab.update(t.lower() for t in TOK.findall(w["nl"]))
        for c in x["cumleler"]:
            for t in c.values():
                vocab.update(v.lower() for v in TOK.findall(t["nl"]) if len(v) > 4)
        vocab -= TR_STOP
        def do(kind, obj, key):
            old = obj[key]; new = mark(old, vocab)
            if new != old:
                obj[key] = new; changed.append((x["bolum"], kind, old, new))
        do("baslik", x, "baslik")
        for w in x["kelimeler"]:
            do("ktr", w, "tr")
            if w.get("hayal"): do("hayal", w, "hayal")
        for p in x.get("aciklama") or []:
            if "tr" in p: do("acik", p, "tr")
    json.dump(L, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(sys.argv[3], "w", encoding="utf-8") as f:
        for c in changed:
            f.write(f"{c[0]}\t{c[1]}\t{c[2]}\n\t\t{c[3]}\n")
    print(len(changed))
