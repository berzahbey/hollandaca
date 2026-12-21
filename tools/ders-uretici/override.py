import json, sys
O = {
"in, mağara": "in, mağara", "-in aksine": "-in aksine", "ah, of": "ah, of", "ah, of (acıyınca)": "ah, of (acıyınca)",
"in cin top oynuyor, kimse yok": "in cin top oynuyor, kimse yok",
"gidiş (heen en terug = gidiş-dönüş)": "gidiş ({heen en terug} = gidiş-dönüş)",
"Bazı fiiller geçmişte heb değil, ben ile kurulur. Bunlar çoğunlukla gitmek, gelmek, kalmak gibi hareket ya da durum değişikliği bildiren fiillerdir.":
 "Bazı fiiller geçmişte {heb} değil, {ben} ile kurulur. Bunlar çoğunlukla gitmek, gelmek, kalmak gibi hareket ya da durum değişikliği bildiren fiillerdir.",
"Ben yerine was, hebben yerine had denir. Tekilde was ve had, çoğulda waren ve hadden.":
 "{Ben} yerine {was}, {hebben} yerine {had} denir. Tekilde {was} ve {had}, çoğulda {waren} ve {hadden}.",
"Geçmişte heb mi ben mi? Çoğu fiil heb alır. Gitmek, gelmek, kalmak, olmak, düşmek, taşınmak gibi yer ya da durum değiştiren fiiller ben alır.":
 "Geçmişte {heb} mi, {ben} mi? Çoğu fiil {heb} alır. Gitmek, gelmek, kalmak, olmak, düşmek, taşınmak gibi yer ya da durum değiştiren fiiller {ben} alır.",
"olmak (ben, is, zijn)": "olmak ({ben}, {is}, {zijn})",
"Paris'te bulundum, Paris'e gittim": "Paris'te bulundum, Paris'e gittim",
"zijn'in -miş hali (ben/is ... geweest)": "{zijn} kelimesinin -miş hali ({ben geweest}, {is geweest})",
"hebben'in -miş hali (heb/heeft ... gehad)": "{hebben} kelimesinin -miş hali ({heb gehad}, {heeft gehad})",
"kalkmak (ik sta op, ik ben opgestaan)": "kalkmak ({ik sta op}, {ik ben opgestaan})",
"telefonla aramak (ik bel op, ik heb opgebeld)": "telefonla aramak ({ik bel op}, {ik heb opgebeld})",
"toplamak (ik ruim op, ik heb opgeruimd)": "toplamak ({ik ruim op}, {ik heb opgeruimd})",
"gidip almak (ik haal op, ik heb opgehaald)": "gidip almak ({ik haal op}, {ik heb opgehaald})",
"dikkat etmek (ik let op)": "dikkat etmek ({ik let op})",
"vazgeçmek (ik geef op)": "vazgeçmek ({ik geef op})",
"onun içine/içinde (in + het)": "onun içine, içinde ({in het})",
"onunla (met + het)": "onunla ({met het})", "onun için; önünde (voor + het)": "onun için, önünde ({voor het})",
"onun hakkında (over + het)": "onun hakkında ({over het})", "ona (aan + het)": "ona ({aan het})",
"ona (doğru) (naar + het)": "ona doğru ({naar het})", "yanında, ona ek olarak (bij + het)": "yanında, ona ek olarak ({bij het})",
"Duygular için ik ben kullanılır: mutluyum, korkuyorum. Açlık, susuzluk ve ağrı için ise ik heb denir.":
 "Duygular için {ik ben} kullanılır: mutluyum, korkuyorum. Açlık, susuzluk ve ağrı için ise {ik heb} denir.",
"Zaman zarfları: al, nog, pas, net, ooit": "Zaman zarfları: {al}, {nog}, {pas}, {net}, {ooit}",
"Geçmişte devam eden: was aan het ..., had al ...": "Geçmişte devam eden: {was aan het}, {had al}",
"yarım (half drie: iki buçuk)": "yarım ({half drie}: iki buçuk)",
"başarmak (het lukt)": "başarmak ({het lukt})",
"Om ... te, -mek için ya da -meye demek. Fiil en sona, te'den sonra gelir.": "{Om te}, -mek için ya da -meye demek. Fiil en sona, {te} kelimesinden sonra gelir.",
"Amaç: om ... te": "Amaç: {om te}",
}
L = json.load(open(sys.argv[1], encoding="utf-8")); A = json.load(open(sys.argv[2], encoding="utf-8"))
n = 0
for x, y in zip(L, A):  # x orijinal, y otomatik işaretli
    def fix(o, a, key):
        global n
        if o.get(key) in O:
            a[key] = O[o[key]]; n += 1
    fix(x, y, "baslik")
    for w, v in zip(x["kelimeler"], y["kelimeler"]):
        fix(w, v, "tr")
    for p, q in zip(x.get("aciklama") or [], y.get("aciklama") or []):
        fix(p, q, "tr")
json.dump(A, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("override", n, "of", len(O))
