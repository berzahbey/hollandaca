# Her Türkçe açıklama parçasının arkasına basit Hollandaca karşılığı ("nl_uitleg") ekler.
import json, sys
U = {
1: ["Een korte uitleg. Je hoort elke zin in drie tijden.",
    "Nu: het werkwoord komt direct na het onderwerp.",
    "Vroeger: meestal heb, en een werkwoord met ge. Dat werkwoord staat aan het eind.",
    "Later: ga, en het hele werkwoord. Het werkwoord staat weer aan het eind.",
    "Want betekent: de reden. Na want verandert de volgorde niet."],
2: ["Sommige werkwoorden krijgen in het verleden niet heb, maar ben. Dat zijn vaak werkwoorden van beweging, zoals gaan, komen en blijven.",
    "Omdat betekent ook: de reden. Maar na omdat staat het werkwoord aan het eind."],
4: ["Als betekent: wanneer, of misschien. Na als staat het werkwoord aan het eind.",
    "Begin je met als? Dan komt in de tweede zin het werkwoord eerst."],
5: ["Toen gebruik je voor één moment in het verleden. Voor later en voor altijd gebruik je als."],
6: ["Dat verbindt twee zinnen. Na dat staat het werkwoord aan het eind.",
    "Wordt betekent: het wordt zo, straks of nu."],
7: ["Sommige werkwoorden gaan in twee stukken, zoals opstaan. Nu staat op aan het eind van de zin.",
    "In het verleden staat ge in het midden: opgestaan.",
    "Later staat het hele werkwoord aan het eind."],
12: ["Het verleden heeft nog een vorm. Vooral bij zijn en hebben hoor je die vaak.",
     "In plaats van ben zeg je was, in plaats van heb zeg je had. Eén persoon: was en had. Meer personen: waren en hadden.",
     "Bij een verhaal of een situatie zeg je was en had. Voor iets wat klaar is zeg je: ik heb gegeten."],
27: ["Om te betekent: met een doel. Het werkwoord staat aan het eind, na te."],
34: ["Over de toekomst praat je op twee manieren. Meestal met gaan: voor een plan.",
     "Zal gebruik je voor een belofte, een gok, of als je formeel praat.",
     "Met zullen we doe je een voorstel.",
     "Ook de gewone tijd met morgen gaat over de toekomst. Dat hoor je heel vaak.",
     "Zou is het verleden van zal. Het is ook beleefd."],
140: ["In het Nederlands staat het werkwoord op plek twee. Begint de zin met gisteren of morgen? Dan komt eerst het werkwoord, en dan pas de persoon."],
141: ["Na omdat, dat, als, of en waarom staat het werkwoord aan het eind."],
142: ["Heb je kunnen, willen, moeten of mogen? Dan staat het tweede werkwoord heel aan het eind."],
143: ["Heb of ben? De meeste werkwoorden krijgen heb. Gaan, komen, blijven, worden, vallen en verhuizen krijgen ben."],
146: ["Na terwijl, voordat, nadat, zodra, totdat en sinds staat het werkwoord ook aan het eind."],
155: ["Die en dat verbinden twee zinnen. Bij de-woorden en meer dingen: die. Bij het-woorden: dat. Het werkwoord staat aan het eind."],
156: ["Wordt het gedaan? Dan zeg je worden, en een werkwoord met ge. In het verleden: werd."],
160: ["Met zou vraag je beleefd iets, of je droomt."],
165: ["Niet staat meestal na het werkwoord, dicht bij het eind. Bij een ding zeg je geen."],
166: ["Gebeurde iets nog eerder in het verleden? Dan zeg je had of was, en een werkwoord met ge."],
175: ["Sommige werkwoorden hebben een vreemd verleden. Die leer je het best door te luisteren."],
180: ["Het verleden van zijn: één persoon was, meer personen waren."],
181: ["Bij het weer, de tijd en de dag zeg je: het was. Iets bestond? Dan zeg je: er was, of er waren."],
182: ["Het verleden van hebben: één persoon had, meer personen hadden."],
183: ["Was gaat over hoe het toen was. Is geweest gaat over iets wat je ooit hebt meegemaakt."],
184: ["Was je iets aan het doen, en gebeurde er toen iets anders? Dan zeg je: ik was aan het werken."],
185: ["Op betekent: bovenop, het raakt elkaar. In betekent: binnenin."],
186: ["Bij dagen en datums zeg je op. Bij maanden en jaren in. Bij de klok om."],
187: ["Bij sommige plekken zeg je op: op school, op het werk, op het station, op straat, op de markt. Leer ze als vaste woorden."],
188: ["Sommige werkwoorden hebben altijd op erbij: wachten op, letten op."],
189: ["Bij werkwoorden met op staat op aan het eind van de zin."],
190: ["Er is en er zijn betekenen: het bestaat. Eén ding: er is. Meer dingen: er zijn."],
191: ["Er betekent soms: daar. Het is een korte, zachte vorm van daar."],
192: ["Met een getal zeg je er: ik heb er twee. In het Turks zeg je dat niet, in het Nederlands wel."],
193: ["Bij een ding zeg je niet op het, maar erop. Niet met het, maar ermee."],
194: ["Is het niet belangrijk wie het doet? Dan zeg je er en wordt: er wordt gebeld."],
195: ["Nee zeggen kan op twee manieren. Bij een werkwoord zeg je niet.",
      "Bij een ding zeg je geen."],
196: ["Er zijn twee paren. Bij het-woorden: dit en dat. Bij de-woorden: deze en die.",
      "Dit en deze zijn dichtbij, dat en die zijn ver weg. Hier is dichtbij, daar is ver weg."],
197: ["Als we praten zeggen we vaak kort: je in plaats van jij, ze in plaats van zij, we in plaats van wij.",
      "Hij is voor een man, zij voor een vrouw. Zij betekent ook: meer mensen."],
198: ["Bij dingen hoor je drie werkwoorden. Rechtop: staan. Plat: liggen. Binnenin: zitten."],
199: ["Is het eten of drinken weg? Dan zeg je: het is op. Is je werk af? Dan zeg je: ik ben klaar."],
201: ["Iets vragen? Begin met mag ik. Het werkwoord staat aan het eind.",
      "Het antwoord: ja, dat mag. Of: nee, dat mag niet."],
203: ["Bij gevoelens zeg je ik ben: ik ben blij, ik ben bang. Bij honger, dorst en pijn zeg je ik heb."],
204: ["Eerst, en dan of daarna. Na dan komt direct het werkwoord.",
      "Want betekent: de reden. Na want verandert de volgorde niet."],
205: ["Ik wil. Is er nog een werkwoord? Dat staat aan het eind.",
      "Het verleden is wilde."],
208: ["Ik kan. Het andere werkwoord staat aan het eind. Het verleden is kon."],
}
L = json.load(open(sys.argv[1], encoding="utf-8"))
miss = []
for x in L:
    parts = [p for p in x.get("aciklama") or [] if "tr" in p]
    if not parts:
        continue
    u = U.get(x["bolum"], [])
    if len(u) != len(parts):
        miss.append((x["bolum"], len(parts), len(u))); continue
    for p, s in zip(parts, u):
        p["nl_uitleg"] = s
    for p in parts:
        p["tr"] = p["tr"].replace("{Ik} kan,", "{Ik kan},")
json.dump(L, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("eksik:", miss)
