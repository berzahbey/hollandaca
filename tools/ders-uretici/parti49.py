import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Küçültme: {-je}, {-tje}, {-pje}, {-etje}", W("""
het huisje = evcik
het boompje = ağaççık
het balletje = topçuk
het kopje = fincan
het briefje = not, pusula
het meisje = kız
het broertje = küçük erkek kardeş
het zusje = küçük kız kardeş
een beetje = biraz
even = biraz, bir saniye
"""), [
S(("Ik heb een broertje en een zusje.", "Bir küçük erkek kardeşim ve bir küçük kız kardeşim var.", "Wat heeft hij?", "Neyi var?"),
  ("Mijn zusje werd vorig jaar geboren.", "Kız kardeşim geçen yıl doğdu.", "Wanneer werd zijn zusje geboren?", "Kız kardeşi ne zaman doğdu?"),
  ("Volgend jaar gaat mijn broertje naar school.", "Seneye küçük kardeşim okula başlayacak.", "Wat doet zijn broertje volgend jaar?", "Küçük kardeşi seneye ne yapacak?")),
S(("Wil je een kopje thee?", "Bir fincan çay ister misin?", "Wat vraagt Henk?", "Henk ne soruyor?"),
  ("Ik dronk twee kopjes koffie.", "İki fincan kahve içtim.", "Hoeveel kopjes dronk hij?", "Kaç fincan içti?"),
  ("Ik neem straks nog een kopje.", "Birazdan bir fincan daha alacağım.", "Wat neemt hij straks?", "Birazdan ne alacak?")),
S(("Mama schrijft een briefje voor de juf.", "Annem öğretmene bir not yazıyor.", "Wat schrijft mama?", "Annesi ne yazıyor?"),
  ("Ik vergat het briefje in mijn tas.", "Notu çantamda unuttum.", "Wat vergat Deniz?", "Deniz neyi unuttu?"),
  ("Morgen geef ik het briefje aan de juf.", "Yarın notu öğretmene vereceğim.", "Aan wie geeft ze het briefje?", "Notu kime verecek?")),
S(("Wacht even!", "Bir saniye bekle!", "Wat zegt papa?", "Babası ne diyor?"),
  ("Ik moest even wachten.", "Biraz beklemem gerekti.", "Wat moest hij doen?", "Ne yapması gerekti?"),
  ("Ik kom zo even langs.", "Birazdan bir uğrayacağım.", "Wat doet hij zo?", "Birazdan ne yapacak?")),
S(("In de tuin staat een klein boompje.", "Bahçede küçük bir ağaççık var.", "Wat staat er in de tuin?", "Bahçede ne var?"),
  ("We plantten het boompje in de lente.", "Ağaççığı ilkbaharda diktik.", "Wanneer plantten ze het?", "Onu ne zaman diktiler?"),
  ("Over tien jaar is het een grote boom.", "On yıl sonra büyük bir ağaç olacak.", "Wat is het over tien jaar?", "On yıl sonra ne olacak?")),
S(("Doe maar een beetje suiker.", "Biraz şeker koy.", "Hoeveel suiker?", "Ne kadar şeker?"),
  ("Het was een beetje te zoet.", "Biraz fazla tatlıydı.", "Hoe was het?", "Nasıldı?"),
  ("Volgende keer doe ik minder.", "Gelecek sefer daha az koyacağım.", "Wat doet hij de volgende keer?", "Gelecek sefer ne yapacak?")),
]))
B.append(("{Laten}: {laat zien}, {laat vallen}, {laat maar}", W("""
laten = bırakmak; yaptırmak
laten zien = göstermek
laten vallen = düşürmek
laten liggen = bırakmak, unutmak (bir yerde)
laat maar = boş ver
laten we = hadi
iemand laten weten = birine haber vermek
de kapper = kuaför, berber
"""), [
S(("Laat eens zien!", "Göster bakalım!", "Wat zegt mama?", "Annesi ne diyor?"),
  ("Can liet zijn tekening aan opa zien.", "Can resmini dedesine gösterdi.", "Wat liet Can zien?", "Can ne gösterdi?"),
  ("Ik laat het morgen aan de juf zien.", "Yarın öğretmene göstereceğim.", "Aan wie laat hij het morgen zien?", "Yarın kime gösterecek?")),
S(("Pas op, laat het niet vallen!", "Dikkat, düşürme!", "Wat moet Can niet doen?", "Can ne yapmamalı?"),
  ("Ik liet mijn ijsje vallen.", "Dondurmamı düşürdüm.", "Wat liet hij vallen?", "Neyi düşürdü?"),
  ("Ik zal het goed vasthouden.", "Onu sıkı tutacağım.", "Wat zal hij doen?", "Ne yapacak?")),
S(("Ik laat mijn haar knippen.", "Saçımı kestiriyorum.", "Wat doet papa?", "Babası ne yapıyor?"),
  ("Papa liet zijn haar kort knippen.", "Babam saçını kısa kestirdi.", "Wat liet papa doen?", "Babası ne yaptırdı?"),
  ("Volgende week ga ik naar de kapper.", "Gelecek hafta berbere gideceğim.", "Waar gaat hij volgende week heen?", "Gelecek hafta nereye gidecek?")),
S(("Ik heb mijn jas op school laten liggen.", "Montumu okulda unuttum.", "Waar ligt de jas?", "Mont nerede?"),
  ("Ik liet hem gisteren ook al liggen.", "Dün de unutmuştum.", "Wanneer liet hij hem ook liggen?", "Ne zaman da unutmuştu?"),
  ("Morgen haal ik hem op.", "Yarın onu alacağım.", "Wanneer haalt hij hem op?", "Onu ne zaman alacak?")),
S(("Laat maar, het is niet belangrijk.", "Boş ver, önemli değil.", "Wat zegt Deniz?", "Deniz ne diyor?"),
  ("Ik wilde het uitleggen, maar ik liet het maar.", "Açıklamak istedim ama boş verdim.", "Wat deed ze?", "Ne yaptı?"),
  ("Ik vertel het later wel.", "Sonra anlatırım.", "Wanneer vertelt ze het?", "Ne zaman anlatacak?")),
S(("Laat je het me weten?", "Bana haber verir misin?", "Wat vraagt Sanne?", "Sanne ne soruyor?"),
  ("Ze liet het me niet weten.", "Bana haber vermedi.", "Liet ze het weten?", "Haber verdi mi?"),
  ("Ik laat het je vanavond weten.", "Bu akşam sana haber vereceğim.", "Wanneer laat ze het weten?", "Ne zaman haber verecek?")),
]))
B.append(("{Iets leuks}, {niets bijzonders}", W("""
iets = bir şey
niets / niks = hiçbir şey
iets leuks = eğlenceli bir şey
iets lekkers = lezzetli bir şey
iets anders = başka bir şey
niets bijzonders = özel bir şey değil
iemand = biri
niemand = kimse
alles = her şey
"""), [
S(("Zullen we iets leuks doen?", "Eğlenceli bir şey yapalım mı?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("We deden iets heel leuks.", "Çok eğlenceli bir şey yaptık.", "Wat deden ze?", "Ne yaptılar?"),
  ("Zaterdag doen we weer iets leuks.", "Cumartesi yine eğlenceli bir şey yapacağız.", "Wanneer doen ze weer iets leuks?", "Ne zaman yine eğlenceli bir şey yapacaklar?")),
S(("Wat heb je gedaan vandaag? Niets bijzonders.", "Bugün ne yaptın? Özel bir şey yok.", "Wat heeft Deniz gedaan?", "Deniz ne yaptı?"),
  ("Het was een gewone dag.", "Sıradan bir gündü.", "Wat voor dag was het?", "Nasıl bir gündü?"),
  ("Morgen gebeurt er vast iets bijzonders.", "Yarın mutlaka özel bir şey olacak.", "Wat gebeurt er morgen?", "Yarın ne olacak?")),
S(("Ik heb zin in iets lekkers.", "Canım lezzetli bir şey istiyor.", "Waar heeft Can zin in?", "Can'ın canı ne istiyor?"),
  ("Oma had iets lekkers voor ons.", "Anneannenin bize lezzetli bir şeyi vardı.", "Wat had oma?", "Anneannenin neyi vardı?"),
  ("Na het eten krijg je iets lekkers.", "Yemekten sonra lezzetli bir şey alacaksın.", "Wat krijgt hij na het eten?", "Yemekten sonra ne alacak?")),
S(("Mag ik iets anders?", "Başka bir şey alabilir miyim?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Hij wilde iets anders eten.", "Başka bir şey yemek istedi.", "Wat wilde hij?", "Ne istedi?"),
  ("Morgen koken we iets anders.", "Yarın başka bir şey pişireceğiz.", "Wat koken ze morgen?", "Yarın ne pişirecekler?")),
S(("Is daar iemand?", "Orada biri var mı?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Er was niemand.", "Kimse yoktu.", "Wie was er?", "Kim vardı?"),
  ("Straks komt er iemand de post brengen.", "Birazdan biri postayı getirecek.", "Wie komt er straks?", "Birazdan kim gelecek?")),
S(("Alles is klaar.", "Her şey hazır.", "Is alles klaar?", "Her şey hazır mı?"),
  ("We hadden alles ingepakt.", "Her şeyi paketlemiştik.", "Wat hadden ze gedaan?", "Ne yapmışlardı?"),
  ("Morgen vertrekken we.", "Yarın yola çıkıyoruz.", "Wanneer vertrekken ze?", "Ne zaman yola çıkıyorlar?")),
]))
B.append(("Kimin: {zijn}, {haar}, {hun}, {ons}/{onze}", W("""
zijn = onun (erkek)
haar = onun (kadın)
hun = onların
ons = bizim (het-kelimeleri)
onze = bizim (de-kelimeleri, çoğul)
jullie = sizin
hen / ze = onları
de buren = komşular
"""), [
S(("Dat is ons huis.", "Bu bizim evimiz.", "Van wie is het huis?", "Ev kimin?"),
  ("Ons oude huis was kleiner.", "Eski evimiz daha küçüktü.", "Hoe was het oude huis?", "Eski ev nasıldı?"),
  ("Volgend jaar schilderen we ons huis.", "Seneye evimizi boyayacağız.", "Wat doen ze volgend jaar?", "Seneye ne yapacaklar?")),
S(("Oma zegt: onze kat heet Minoş.", "Anneanne diyor ki: kedimizin adı Minoş.", "Hoe heet de kat van oma?", "Anneannenin kedisinin adı ne?"),
  ("Hun kat was gisteren de hele dag weg.", "Onların kedisi dün bütün gün yoktu.", "Waar was de kat?", "Kedi neredeydi?"),
  ("Vanavond komt ze vast terug.", "Bu akşam kesin geri gelir.", "Wanneer komt ze terug?", "Ne zaman geri gelecek?")),
S(("De buren en hun kinderen zijn op vakantie.", "Komşular ve çocukları tatilde.", "Waar zijn de buren?", "Komşular nerede?"),
  ("We gaven hun planten water.", "Onların bitkilerini suladık.", "Wat deden ze voor de buren?", "Komşular için ne yaptılar?"),
  ("Morgen komen ze terug.", "Yarın dönüyorlar.", "Wanneer komen ze terug?", "Ne zaman dönüyorlar?")),
S(("Deniz zoekt haar schoenen.", "Deniz ayakkabılarını arıyor.", "Wat zoekt Deniz?", "Deniz ne arıyor?"),
  ("Can had zijn schoenen in de tuin laten staan.", "Can ayakkabılarını bahçede bırakmıştı.", "Waar stonden zijn schoenen?", "Ayakkabıları neredeydi?"),
  ("Ze zetten hun schoenen voortaan bij de deur.", "Artık ayakkabılarını kapının yanına koyacaklar.", "Waar zetten ze hun schoenen?", "Ayakkabılarını nereye koyacaklar?")),
S(("Is dit jullie hond?", "Bu sizin köpeğiniz mi?", "Wat vraagt de mevrouw?", "Hanımefendi ne soruyor?"),
  ("Nee, het was de hond van Henk.", "Hayır, Henk'in köpeğiydi.", "Van wie was de hond?", "Köpek kimindi?"),
  ("We brengen hem straks terug.", "Onu birazdan geri götüreceğiz.", "Wat doen ze straks?", "Birazdan ne yapacaklar?")),
S(("Ik help de kinderen met hun huiswerk.", "Çocuklara ödevlerinde yardım ediyorum.", "Waarmee helpt papa?", "Babası neye yardım ediyor?"),
  ("Ik heb hen gisteren ook geholpen.", "Onlara dün de yardım ettim.", "Wanneer hielp hij hen ook?", "Onlara ne zaman da yardım etti?"),
  ("Morgen helpt mama ze.", "Yarın annesi onlara yardım edecek.", "Wie helpt ze morgen?", "Yarın onlara kim yardım edecek?")),
]))
B.append(("Soru: {wat voor}, {welke}, {hoeveel}, {hoe vaak}", W("""
wat voor ...? = ne tür, nasıl bir?
welke ...? = hangi? (de-kelimeleri, çoğul)
welk ...? = hangi? (het-kelimeleri)
hoeveel? = kaç, ne kadar?
hoe vaak? = kaç kez, ne sıklıkla?
hoe laat? = saat kaçta?
waarmee? = neyle?
waarover? = ne hakkında?
"""), [
S(("Wat voor hond heb je?", "Nasıl bir köpeğin var?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Wat voor film was het?", "Nasıl bir filmdi?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Wat voor taart gaan we bakken?", "Nasıl bir pasta yapacağız?", "Wat vraagt Deniz?", "Deniz ne soruyor?")),
S(("Welke kleur vind je het mooist?", "En çok hangi rengi seviyorsun?", "Wat vraagt de juf?", "Öğretmen ne soruyor?"),
  ("Welk boek heb je gelezen?", "Hangi kitabı okudun?", "Wat vraagt de meester?", "Öğretmen ne soruyor?"),
  ("Welke film gaan we kijken?", "Hangi filmi izleyeceğiz?", "Wat vraagt Can?", "Can ne soruyor?")),
S(("Hoe vaak ga je zwemmen?", "Ne sıklıkla yüzmeye gidiyorsun?", "Wat vraagt Sanne?", "Sanne ne soruyor?"),
  ("Ik ging vorige week twee keer.", "Geçen hafta iki kez gittim.", "Hoe vaak ging Deniz?", "Deniz kaç kez gitti?"),
  ("Volgende week ga ik drie keer.", "Gelecek hafta üç kez gideceğim.", "Hoe vaak gaat ze volgende week?", "Gelecek hafta kaç kez gidecek?")),
S(("Hoe laat begint de film?", "Film saat kaçta başlıyor?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("Hij begon om zeven uur.", "Saat yedide başladı.", "Hoe laat begon hij?", "Saat kaçta başladı?"),
  ("Morgen begint hij om acht uur.", "Yarın saat sekizde başlayacak.", "Hoe laat begint hij morgen?", "Yarın saat kaçta başlayacak?")),
S(("Waarmee schrijf je?", "Neyle yazıyorsun?", "Wat vraagt de juf?", "Öğretmen ne soruyor?"),
  ("Ik schreef met een potlood.", "Kurşun kalemle yazdım.", "Waarmee schreef hij?", "Neyle yazdı?"),
  ("Morgen schrijf ik met een pen.", "Yarın tükenmez kalemle yazacağım.", "Waarmee schrijft hij morgen?", "Yarın neyle yazacak?")),
S(("Waarover gaat het boek?", "Kitap ne hakkında?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("Het ging over een draak.", "Bir ejderha hakkındaydı.", "Waarover ging het?", "Ne hakkındaydı?"),
  ("Het volgende boek gaat over ruimte.", "Bir sonraki kitap uzay hakkında olacak.", "Waarover gaat het volgende boek?", "Bir sonraki kitap ne hakkında?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 254
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=255):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[254:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
