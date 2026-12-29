import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Haberde iddia: {zou hebben}, {zou zijn}", W("""
zou hebben = -miş (iddiaya göre)
zou zijn = -miş, olmuş (iddiaya göre)
de bron = kaynak
anoniem = isimsiz
beweren = iddia etmek
de bewering = iddia
het gerucht = söylenti
de beschuldiging = suçlama
nog niet bevestigd = henüz doğrulanmadı
"""), [
S(("De minister zou het rapport al weken kennen.", "Bakanın raporu haftalardır bildiği iddia ediliyor.", "Wat zou de minister al weken kennen?", "Bakanın neyi bildiği iddia ediliyor?"),
  ("Volgens bronnen zou hij het hebben verzwegen.", "Kaynaklara göre bunu gizlemiş.", "Wat zou hij hebben gedaan?", "Ne yaptığı iddia ediliyor?"),
  ("Morgen moet hij uitleg geven in de Kamer.", "Yarın mecliste açıklama yapması gerekecek.", "Wat moet hij morgen doen?", "Yarın ne yapması gerekecek?")),
S(("De verdachte zou de man hebben bedreigd.", "Şüphelinin adamı tehdit ettiği iddia ediliyor.", "Wat zou de verdachte hebben gedaan?", "Şüphelinin ne yaptığı iddia ediliyor?"),
  ("Hij ontkende alles tegenover de politie.", "Polise her şeyi inkâr etti.", "Wat deed hij tegenover de politie?", "Polise karşı ne yaptı?"),
  ("De rechter zal beslissen wie gelijk heeft.", "Kimin haklı olduğuna hâkim karar verecek.", "Wie zal beslissen?", "Kim karar verecek?")),
S(("Het bedrijf zou failliet zijn.", "Şirketin iflas ettiği söyleniyor.", "Wat zou er met het bedrijf zijn?", "Şirkete ne olduğu söyleniyor?"),
  ("Dat bericht werd later ontkend.", "O haber sonra yalanlandı.", "Wat gebeurde er later met het bericht?", "Haber sonra ne oldu?"),
  ("Het bedrijf zal vandaag een verklaring geven.", "Şirket bugün bir açıklama yapacak.", "Wat zal het bedrijf geven?", "Şirket ne yapacak?")),
S(("Een anonieme bron beweert dat er geld weg is.", "İsimsiz bir kaynak paranın kaybolduğunu iddia ediyor.", "Wat beweert de bron?", "Kaynak ne iddia ediyor?"),
  ("Het gerucht ging gisteren snel rond op internet.", "Söylenti dün internette hızla yayıldı.", "Waar ging het gerucht rond?", "Söylenti nerede yayıldı?"),
  ("Er komt een onderzoek.", "Bir soruşturma başlatılacak.", "Wat komt er?", "Ne olacak?")),
S(("Het nieuws is nog niet bevestigd.", "Haber henüz doğrulanmadı.", "Is het nieuws bevestigd?", "Haber doğrulandı mı?"),
  ("Een krant had het als eerste gemeld.", "Bir gazete bunu ilk olarak bildirmişti.", "Wie had het als eerste gemeld?", "Bunu ilk kim bildirmişti?"),
  ("We wachten op meer informatie.", "Daha fazla bilgi bekleyeceğiz.", "Waarop wachten ze?", "Ne bekliyorlar?")),
S(("In het nieuws betekent 'zou' vaak: het is nog niet zeker.", "Haberlerde 'zou' çoğunlukla: henüz kesin değil demektir.", "Wat betekent 'zou' in het nieuws?", "Haberlerde 'zou' ne demek?"),
  ("Papa dacht eerst dat het 'zal' betekende.", "Babam önce bunun 'zal' anlamına geldiğini sandı.", "Wat dacht papa eerst?", "Babası önce ne sandı?"),
  ("Nu zal hij het altijd herkennen.", "Artık her zaman tanıyacak.", "Wat zal hij nu doen?", "Artık ne yapacak?")),
]))
B.append(("Radyo dili: {de uitzending}, {de luisteraar}", W("""
de uitzending = yayın
de luisteraar = dinleyici
in de studio = stüdyoda
aan de lijn = hatta
de presentator = sunucu
de gast = konuk
het interview = röportaj
de podcast = podcast
inbellen = (programa) telefonla bağlanmak
de verkeersinformatie = trafik bilgisi
"""), [
S(("Goedemorgen luisteraars, het is zeven uur.", "Günaydın dinleyiciler, saat yedi.", "Hoe laat is het?", "Saat kaç?"),
  ("Gisteren belden honderden luisteraars in.", "Dün yüzlerce dinleyici programa bağlandı.", "Hoeveel luisteraars belden in?", "Kaç dinleyici bağlandı?"),
  ("Straks hoort u het laatste nieuws.", "Birazdan son haberleri duyacaksınız.", "Wat hoort u straks?", "Birazdan ne duyacaksınız?")),
S(("We hebben een gast in de studio.", "Stüdyoda bir konuğumuz var.", "Wie is er in de studio?", "Stüdyoda kim var?"),
  ("Vorige week was de burgemeester te gast.", "Geçen hafta belediye başkanı konuktu.", "Wie was vorige week te gast?", "Geçen hafta kim konuktu?"),
  ("Na het nieuws gaan we met haar in gesprek.", "Haberlerden sonra onunla sohbet edeceğiz.", "Wat gebeurt er na het nieuws?", "Haberlerden sonra ne olacak?")),
S(("We hebben Henk aan de lijn.", "Hatta Henk var.", "Wie is er aan de lijn?", "Hatta kim var?"),
  ("Henk belde in over de kapotte brug.", "Henk bozuk köprü hakkında programa bağlandı.", "Waarover belde Henk in?", "Henk ne hakkında bağlandı?"),
  ("De gemeente zal morgen reageren.", "Belediye yarın yanıt verecek.", "Wanneer reageert de gemeente?", "Belediye ne zaman yanıt verecek?")),
S(("En dan nu de verkeersinformatie.", "Ve şimdi trafik bilgisi.", "Wat komt er nu?", "Şimdi ne geliyor?"),
  ("Vanochtend stond er veertig kilometer file.", "Bu sabah kırk kilometre trafik vardı.", "Hoeveel file stond er?", "Ne kadar trafik vardı?"),
  ("Over een half uur hoort u de volgende update.", "Yarım saat sonra bir sonraki güncellemeyi duyacaksınız.", "Wanneer komt de volgende update?", "Bir sonraki güncelleme ne zaman?")),
S(("Papa luistert in de auto naar een Nederlandse podcast.", "Babam arabada Hollandaca bir podcast dinliyor.", "Waarnaar luistert papa?", "Babası ne dinliyor?"),
  ("Eerst zette hij hem op halve snelheid.", "Önce onu yarı hıza ayarladı.", "Hoe zette hij hem eerst?", "Önce nasıl ayarladı?"),
  ("Binnenkort luistert hij op normale snelheid.", "Yakında normal hızda dinleyecek.", "Hoe luistert hij binnenkort?", "Yakında nasıl dinleyecek?")),
S(("Het interview duurt tien minuten.", "Röportaj on dakika sürüyor.", "Hoe lang duurt het interview?", "Röportaj ne kadar sürüyor?"),
  ("De uitzending werd door een miljoen mensen beluisterd.", "Yayın bir milyon kişi tarafından dinlendi.", "Door hoeveel mensen werd hij beluisterd?", "Kaç kişi dinledi?"),
  ("U kunt hem later terugluisteren.", "Sonra yeniden dinleyebilirsiniz.", "Wat kunt u later doen?", "Sonra ne yapabilirsiniz?")),
]))
B.append(("Ekonomi haberleri 2: {de recessie}, {het faillissement}", W("""
de recessie = durgunluk
de groei = büyüme
krimpen = küçülmek
de export = ihracat
het faillissement = iflas
de ontslagen = işten çıkarmalar
de werkloosheid = işsizlik
de koopkracht = alım gücü
het consumentenvertrouwen = tüketici güveni
herstellen = toparlanmak
"""), [
S(("De economie groeit dit jaar nauwelijks.", "Ekonomi bu yıl neredeyse hiç büyümüyor.", "Hoe groeit de economie?", "Ekonomi nasıl büyüyor?"),
  ("Vorig jaar kromp de economie zelfs.", "Geçen yıl ekonomi hatta küçüldü.", "Wat deed de economie vorig jaar?", "Ekonomi geçen yıl ne yaptı?"),
  ("Economen verwachten dat ze volgend jaar herstelt.", "Ekonomistler seneye toparlanacağını bekliyor.", "Wat verwachten economen?", "Ekonomistler ne bekliyor?")),
S(("Twee kwartalen krimp is een recessie.", "İki çeyrek küçülme durgunluktur.", "Wat is een recessie?", "Durgunluk nedir?"),
  ("In 2009 was er een grote recessie.", "2009'da büyük bir durgunluk vardı.", "Wanneer was er een grote recessie?", "Büyük durgunluk ne zamandı?"),
  ("Hopelijk komt er niet snel een nieuwe.", "Umarım yakında yenisi gelmez.", "Wat hoopt men?", "Ne umuluyor?")),
S(("Een bekende winkelketen is failliet.", "Tanınmış bir mağaza zinciri iflas etti.", "Wat is er met de winkelketen?", "Mağaza zincirine ne oldu?"),
  ("Het faillissement kwam als een verrassing.", "İflas sürpriz oldu.", "Hoe kwam het faillissement?", "İflas nasıl karşılandı?"),
  ("Tweeduizend mensen zullen hun baan verliezen.", "İki bin kişi işini kaybedecek.", "Hoeveel mensen verliezen hun baan?", "Kaç kişi işini kaybedecek?")),
S(("De export naar Duitsland daalt.", "Almanya'ya ihracat düşüyor.", "Wat daalt er?", "Ne düşüyor?"),
  ("Duitsland was altijd onze grootste klant.", "Almanya her zaman en büyük müşterimizdi.", "Wie was altijd de grootste klant?", "En büyük müşteri hep kimdi?"),
  ("Bedrijven gaan meer naar Azië verkopen.", "Şirketler Asya'ya daha çok satacak.", "Waar gaan bedrijven meer verkopen?", "Şirketler nereye daha çok satacak?")),
S(("De werkloosheid is laag, er zijn veel vacatures.", "İşsizlik düşük, çok açık iş var.", "Hoe is de werkloosheid?", "İşsizlik nasıl?"),
  ("Toen papa hier kwam, vond hij snel werk.", "Babam buraya geldiğinde çabuk iş buldu.", "Vond papa snel werk?", "Babası çabuk iş buldu mu?"),
  ("Er zullen nog jaren te weinig technici zijn.", "Daha yıllarca yetersiz teknisyen olacak.", "Wat zal er nog jaren zijn?", "Daha yıllarca ne olacak?")),
S(("Het consumentenvertrouwen stijgt.", "Tüketici güveni artıyor.", "Wat stijgt?", "Ne artıyor?"),
  ("Mensen gaven vorige maand meer uit aan vakanties.", "İnsanlar geçen ay tatile daha çok harcadı.", "Waaraan gaven mensen meer uit?", "İnsanlar neye daha çok harcadı?"),
  ("De winkels hopen op een goede decembermaand.", "Mağazalar iyi bir aralık ayı umuyor.", "Waarop hopen de winkels?", "Mağazalar ne umuyor?")),
]))
B.append(("Sohbette görüş: {daar zit wat in}, {ik zie het anders}", W("""
daar zit wat in = bunda bir doğruluk payı var
ik zie het anders = ben farklı görüyorum
helemaal mee eens = tamamen katılıyorum
dat valt te bezien = o belli olmaz
op zich = aslında, kendi başına
aan de ene kant = bir yandan
ik snap je punt = ne demek istediğini anlıyorum
dat is waar = bu doğru
toegeven = kabul etmek
het eens worden = anlaşmak
"""), [
S(("Daar zit wat in.", "Bunda bir doğruluk payı var.", "Wat zegt Willem?", "Willem ne diyor?"),
  ("Bram had een goed idee in de vergadering.", "Bram'ın toplantıda iyi bir fikri vardı.", "Wie had een goed idee?", "Kimin iyi fikri vardı?"),
  ("We gaan het volgende maand proberen.", "Gelecek ay deneyeceğiz.", "Wanneer gaan ze het proberen?", "Ne zaman deneyecekler?")),
S(("Ik snap je punt, maar ik zie het anders.", "Ne demek istediğini anlıyorum ama ben farklı görüyorum.", "Hoe ziet hij het?", "O nasıl görüyor?"),
  ("Sophie was het niet met hem eens.", "Sophie ona katılmadı.", "Was Sophie het eens?", "Sophie katıldı mı?"),
  ("Morgen praten ze er rustig verder over.", "Yarın sakin sakin konuşmaya devam edecekler.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
S(("Ik ben het helemaal met je eens.", "Sana tamamen katılıyorum.", "Is hij het eens?", "Katılıyor mu?"),
  ("Iedereen was het meteen eens.", "Herkes hemen anlaştı.", "Wie was het eens?", "Kim anlaştı?"),
  ("We zullen het zo doen.", "Böyle yapacağız.", "Hoe zullen ze het doen?", "Nasıl yapacaklar?")),
S(("Of het werkt? Dat valt te bezien.", "İşe yarar mı? O belli olmaz.", "Is het zeker dat het werkt?", "İşe yarayacağı kesin mi?"),
  ("Het vorige plan werkte ook niet helemaal.", "Önceki plan da tam işe yaramadı.", "Werkte het vorige plan?", "Önceki plan işe yaradı mı?"),
  ("Over een maand weten we meer.", "Bir ay sonra daha fazlasını bileceğiz.", "Wanneer weten ze meer?", "Ne zaman daha fazlasını bilecekler?")),
S(("Op zich is het een goed plan, maar het is duur.", "Aslında iyi bir plan ama pahalı.", "Wat is het probleem?", "Sorun ne?"),
  ("Ik moet toegeven dat je gelijk had.", "Haklı olduğunu kabul etmeliyim.", "Wat moet hij toegeven?", "Neyi kabul etmeli?"),
  ("Volgende keer luister ik eerder naar je.", "Gelecek sefer seni daha önce dinleyeceğim.", "Wat doet hij volgende keer?", "Gelecek sefer ne yapacak?")),
S(("Dat is waar, maar aan de andere kant kost het tijd.", "Bu doğru ama öte yandan zaman alıyor.", "Wat kost het?", "Neye mal oluyor?"),
  ("Na een uur werden ze het eens.", "Bir saat sonra anlaştılar.", "Wanneer werden ze het eens?", "Ne zaman anlaştılar?"),
  ("Willem stuurt iedereen morgen een samenvatting.", "Willem yarın herkese bir özet gönderecek.", "Wat stuurt Willem?", "Willem ne gönderecek?")),
]))
B.append(("Acil sağlık: {de huisartsenpost}, {de spoedeisende hulp}", W("""
de huisartsenpost = nöbetçi aile hekimi
de spoedeisende hulp = acil servis
de spoed = acil durum
de triage = önceliklendirme
de wachttijd = bekleme süresi
de ambulance = ambulans
de aanrijtijd = ambulansın varış süresi
het noodnummer = acil numara
gebroken = kırık
hechten = dikiş atmak
"""), [
S(("'s Nachts bel je de huisartsenpost.", "Gece nöbetçi aile hekimini ararsın.", "Wie bel je 's nachts?", "Gece kimi ararsın?"),
  ("Can had vorige week midden in de nacht hoge koorts.", "Can geçen hafta gecenin ortasında yüksek ateşlendi.", "Wat had Can?", "Can'ın neyi vardı?"),
  ("De dokter belt over tien minuten terug.", "Doktor on dakika sonra geri arayacak.", "Wanneer belt de dokter terug?", "Doktor ne zaman geri arayacak?")),
S(("Bij levensgevaar bel je 112.", "Hayati tehlikede 112'yi ararsın.", "Wanneer bel je 112?", "112'yi ne zaman ararsın?"),
  ("Henk belde 112 toen zijn buurman viel.", "Henk komşusu düşünce 112'yi aradı.", "Wanneer belde Henk 112?", "Henk 112'yi ne zaman aradı?"),
  ("De ambulance is er binnen een kwartier.", "Ambulans on beş dakika içinde orada olacak.", "Wanneer is de ambulance er?", "Ambulans ne zaman orada olacak?")),
S(("Op de spoedeisende hulp is het druk.", "Acil serviste kalabalık var.", "Hoe is het op de spoedeisende hulp?", "Acil serviste durum nasıl?"),
  ("Deniz brak gisteren haar pols bij het turnen.", "Deniz dün jimnastikte bileğini kırdı.", "Wat brak Deniz?", "Deniz neyini kırdı?"),
  ("Ze krijgt zes weken gips.", "Altı hafta alçıda kalacak.", "Hoe lang krijgt ze gips?", "Ne kadar alçıda kalacak?")),
S(("Eerst komt de triage: wie is het ziekst?", "Önce önceliklendirme: en hasta kim?", "Wat komt er eerst?", "Önce ne geliyor?"),
  ("We wachtten drie uur.", "Üç saat bekledik.", "Hoe lang wachtten ze?", "Ne kadar beklediler?"),
  ("Volgende keer neem ik een boek mee.", "Gelecek sefer bir kitap getireceğim.", "Wat neemt ze volgende keer mee?", "Gelecek sefer ne getirecek?")),
S(("De wond moet gehecht worden.", "Yaraya dikiş atılması gerekiyor.", "Wat moet er met de wond?", "Yaraya ne yapılmalı?"),
  ("Papa sneed zich bij het koken.", "Babam yemek yaparken elini kesti.", "Wat gebeurde er bij het koken?", "Yemek yaparken ne oldu?"),
  ("Over een week gaan de hechtingen eruit.", "Bir hafta sonra dikişler alınacak.", "Wanneer gaan de hechtingen eruit?", "Dikişler ne zaman alınacak?")),
S(("Volgens het nieuws worden de aanrijtijden langer.", "Haberlere göre ambulansın varış süreleri uzuyor.", "Wat wordt langer?", "Ne uzuyor?"),
  ("In sommige dorpen duurde het meer dan twintig minuten.", "Bazı köylerde yirmi dakikadan fazla sürdü.", "Hoe lang duurde het?", "Ne kadar sürdü?"),
  ("Er komen meer ambulances bij.", "Daha çok ambulans eklenecek.", "Wat komt er bij?", "Ne eklenecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 339
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=340):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[339:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
