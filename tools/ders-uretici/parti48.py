import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Ne zamandır? {al}, {sinds}, {geleden}", W("""
al ... = ...dır (süre)
sinds = -den beri
geleden = önce (… yıl önce)
hoe lang al? = ne zamandır?
lang = uzun (süre)
pas = ancak, daha yeni
een half jaar = altı ay
"""), [
S(("Ik woon hier al vijf jaar.", "Beş yıldır burada oturuyorum.", "Hoe lang woont hij hier al?", "Ne zamandır burada oturuyor?"),
  ("Vijf jaar geleden woonden we nog in Turkije.", "Beş yıl önce hâlâ Türkiye'de oturuyorduk.", "Waar woonden ze vijf jaar geleden?", "Beş yıl önce nerede oturuyorlardı?"),
  ("Volgend jaar wonen we hier al zes jaar.", "Seneye altı yıldır burada oturuyor olacağız.", "Hoe lang wonen ze hier volgend jaar?", "Seneye ne zamandır burada oturuyor olacaklar?")),
S(("Ik zit sinds september op deze school.", "Eylülden beri bu okuldayım.", "Sinds wanneer zit Deniz op deze school?", "Deniz ne zamandan beri bu okulda?"),
  ("Daarvoor zat ik op een andere school.", "Ondan önce başka bir okuldaydım.", "Waar zat ze daarvoor?", "Ondan önce neredeydi?"),
  ("Ik blijf hier tot groep acht.", "Sekizinci sınıfa kadar burada kalacağım.", "Hoe lang blijft ze hier?", "Ne kadar burada kalacak?")),
S(("Hoe lang wacht je al?", "Ne zamandır bekliyorsun?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Ik wachtte een half uur op de bus.", "Otobüsü yarım saat bekledim.", "Hoe lang wachtte hij?", "Ne kadar bekledi?"),
  ("Ik wacht nog vijf minuten, dan ga ik lopen.", "Beş dakika daha bekleyeceğim, sonra yürüyeceğim.", "Wat doet hij na vijf minuten?", "Beş dakika sonra ne yapacak?")),
S(("Papa leert al een jaar Nederlands.", "Babam bir yıldır Hollandaca öğreniyor.", "Hoe lang leert papa al Nederlands?", "Babası ne zamandır Hollandaca öğreniyor?"),
  ("Een jaar geleden sprak hij geen woord.", "Bir yıl önce tek kelime konuşamıyordu.", "Hoe was het een jaar geleden?", "Bir yıl önce nasıldı?"),
  ("Over een jaar spreekt hij het vast goed.", "Bir yıl sonra kesin iyi konuşacak.", "Hoe spreekt hij over een jaar?", "Bir yıl sonra nasıl konuşacak?")),
S(("Ik ken Sanne al heel lang.", "Sanne'yi çok uzun zamandır tanıyorum.", "Hoe lang kent Deniz Sanne al?", "Deniz Sanne'yi ne zamandır tanıyor?"),
  ("We leerden elkaar in groep één kennen.", "Anaokulunun ilk yılında tanıştık.", "Wanneer leerden ze elkaar kennen?", "Ne zaman tanıştılar?"),
  ("We blijven altijd vriendinnen.", "Hep arkadaş kalacağız.", "Wat blijven ze?", "Ne kalacaklar?")),
S(("Can kan pas sinds kort fietsen.", "Can daha yeni bisiklete binebiliyor.", "Sinds wanneer kan Can fietsen?", "Can ne zamandan beri bisiklete binebiliyor?"),
  ("Hij leerde het in de zomervakantie.", "Yaz tatilinde öğrendi.", "Wanneer leerde hij het?", "Ne zaman öğrendi?"),
  ("Binnenkort fietst hij zelf naar school.", "Yakında okula kendisi bisikletle gidecek.", "Wat doet hij binnenkort?", "Yakında ne yapacak?")),
]))
B.append(("{De} mi {het} mi? {deze}, {die}, {dit}, {dat}", W("""
de = (eril/dişil isimlerin) belirli tanımlığı
het = (nötr isimlerin) belirli tanımlığı
deze = bu (de-kelimeleri)
die = şu, o (de-kelimeleri)
dit = bu (het-kelimeleri)
dat = şu, o (het-kelimeleri)
het boek = kitap
de pen = kalem
het huis = ev
de tafel = masa
"""), [
S(("Dit boek is van mij.", "Bu kitap benim.", "Van wie is dit boek?", "Bu kitap kimin?"),
  ("Dat boek lag gisteren op de tafel.", "O kitap dün masanın üstündeydi.", "Waar lag dat boek?", "O kitap neredeydi?"),
  ("Ik lees dit boek morgen uit.", "Bu kitabı yarın bitireceğim.", "Wanneer leest hij het uit?", "Onu ne zaman bitirecek?")),
S(("Deze pen schrijft niet.", "Bu kalem yazmıyor.", "Wat is er met de pen?", "Kaleme ne oldu?"),
  ("Die pen deed het gisteren nog.", "O kalem dün hâlâ çalışıyordu.", "Deed die pen het gisteren?", "O kalem dün çalışıyor muydu?"),
  ("Ik koop morgen een nieuwe pen.", "Yarın yeni bir kalem alacağım.", "Wat koopt hij morgen?", "Yarın ne alacak?")),
S(("Welke jas is van jou? Deze of die?", "Hangi mont senin? Bu mu şu mu?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Ik pakte de verkeerde jas.", "Yanlış montu aldım.", "Welke jas pakte hij?", "Hangi montu aldı?"),
  ("Ik schrijf straks mijn naam in mijn jas.", "Birazdan montuma adımı yazacağım.", "Wat doet hij straks?", "Birazdan ne yapacak?")),
S(("Dat huis daar is van Henk.", "Şuradaki ev Henk'in.", "Van wie is dat huis?", "O ev kimin?"),
  ("Vroeger woonde er een oude mevrouw in dat huis.", "Eskiden o evde yaşlı bir kadın otururdu.", "Wie woonde er vroeger?", "Eskiden orada kim otururdu?"),
  ("Volgend jaar schildert Henk het huis.", "Seneye Henk evi boyayacak.", "Wat doet Henk volgend jaar?", "Henk seneye ne yapacak?")),
S(("Alle kleine woordjes met -je zijn het-woorden.", "-je ile biten bütün küçük kelimeler het-kelimesidir.", "Wat zijn woordjes met -je?", "-je ile biten kelimeler nedir?"),
  ("Het meisje gaf me het boekje.", "Kız bana kitapçığı verdi.", "Wat gaf het meisje?", "Kız ne verdi?"),
  ("Ik geef het boekje morgen terug.", "Kitapçığı yarın geri vereceğim.", "Wanneer geeft hij het terug?", "Onu ne zaman geri verecek?")),
S(("Meer dan één? Dan is het altijd de.", "Birden fazlaysa her zaman de olur.", "Wat zeg je bij meer dan één?", "Birden fazlada ne denir?"),
  ("De boeken lagen op de grond.", "Kitaplar yerdeydi.", "Waar lagen de boeken?", "Kitaplar neredeydi?"),
  ("Ik zet de boeken straks in de kast.", "Kitapları birazdan dolaba dizeceğim.", "Waar zet hij de boeken?", "Kitapları nereye dizecek?")),
]))
B.append(("Kibar konuşmak: {u}, {zou u}, {graag}", W("""
u = siz (saygı)
jij / je = sen
zou u ... kunnen? = ... yapabilir misiniz?
zou je ... willen? = ... ister misin, rica etsem
ik wil graag = ... istiyorum (kibar)
mag ik ...? = ... alabilir miyim?
alstublieft = lütfen, buyurun (u ile)
alsjeblieft = lütfen, buyur (jij ile)
dank u wel = çok teşekkür ederim (u ile)
pardon = pardon, affedersiniz
"""), [
S(("Pardon, mag ik iets vragen?", "Affedersiniz, bir şey sorabilir miyim?", "Wat zegt Deniz?", "Deniz ne diyor?"),
  ("Ik vroeg de weg aan een mevrouw.", "Bir hanımefendiye yolu sordum.", "Aan wie vroeg ze de weg?", "Yolu kime sordu?"),
  ("Ik zal het straks aan de meester vragen.", "Birazdan öğretmene soracağım.", "Aan wie vraagt ze het straks?", "Birazdan kime soracak?")),
S(("Zou u de deur open kunnen doen?", "Kapıyı açabilir misiniz?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("De meneer deed de deur voor ons open.", "Beyefendi kapıyı bizim için açtı.", "Wat deed de meneer?", "Beyefendi ne yaptı?"),
  ("Volgende keer doe ik de deur voor hem open.", "Gelecek sefer ben ona kapıyı açacağım.", "Wat doet Can de volgende keer?", "Can gelecek sefer ne yapacak?")),
S(("Ik wil graag een ijsje, alstublieft.", "Bir dondurma istiyorum, lütfen.", "Wat wil Can?", "Can ne istiyor?"),
  ("Ik bestelde een ijsje met aardbei.", "Çilekli bir dondurma ısmarladım.", "Wat bestelde hij?", "Ne ısmarladı?"),
  ("Volgende keer neem ik chocola.", "Gelecek sefer çikolatalı alacağım.", "Wat neemt hij de volgende keer?", "Gelecek sefer ne alacak?")),
S(("Dank u wel, meneer.", "Çok teşekkür ederim, beyefendi.", "Wat zegt Deniz?", "Deniz ne diyor?"),
  ("Ik zei netjes dank u wel.", "Kibarca çok teşekkür ederim dedim.", "Wat zei ze?", "Ne dedi?"),
  ("Ik schrijf hem een bedankkaartje.", "Ona bir teşekkür kartı yazacağım.", "Wat schrijft ze?", "Ne yazacak?")),
S(("Zou je even willen helpen?", "Biraz yardım eder misin?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Deniz hielp meteen.", "Deniz hemen yardım etti.", "Wat deed Deniz?", "Deniz ne yaptı?"),
  ("Ze helpt straks ook met de afwas.", "Birazdan bulaşıkta da yardım edecek.", "Waarmee helpt ze straks?", "Birazdan neye yardım edecek?")),
S(("Tegen de juf zeg ik jij, tegen de dokter u.", "Öğretmene sen, doktora siz diyorum.", "Wat zeg je tegen de dokter?", "Doktora ne dersin?"),
  ("Opa zei vroeger u tegen zijn vader.", "Dede eskiden babasına siz derdi.", "Wat zei opa tegen zijn vader?", "Dede babasına ne derdi?"),
  ("Tegen nieuwe mensen zeg ik eerst u.", "Yeni insanlara önce siz diyeceğim.", "Wat zegt hij tegen nieuwe mensen?", "Yeni insanlara ne diyecek?")),
]))
B.append(("Arkadaşlık: {afspreken}, {logeren}, {uitnodigen}", W("""
afspreken = sözleşmek, buluşmak için anlaşmak
logeren = (bir gece) misafir kalmak
uitnodigen = davet etmek
de uitnodiging = davetiye
spelen bij = ...de oynamak
de beste vriendin = en iyi kız arkadaş
de beste vriend = en iyi arkadaş
het weer goedmaken = barışmak
ruzie maken = kavga etmek
"""), [
S(("Zullen we morgen afspreken?", "Yarın buluşalım mı?", "Wat vraagt Sanne?", "Sanne ne soruyor?"),
  ("We spraken af bij de speeltuin.", "Oyun parkında buluşmak üzere sözleştik.", "Waar spraken ze af?", "Nerede sözleştiler?"),
  ("Morgen spreek ik af met Sanne.", "Yarın Sanne ile buluşacağım.", "Met wie spreekt Deniz af?", "Deniz kiminle buluşacak?")),
S(("Mag Sanne bij ons logeren?", "Sanne bizde kalabilir mi?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Sanne logeerde vorige week bij ons.", "Sanne geçen hafta bizde kaldı.", "Wanneer logeerde Sanne?", "Sanne ne zaman kaldı?"),
  ("Volgende week logeer ik bij haar.", "Gelecek hafta ben onda kalacağım.", "Bij wie logeert Deniz?", "Deniz kimde kalacak?")),
S(("Ik nodig de hele klas uit voor mijn feest.", "Partime bütün sınıfı davet ediyorum.", "Wie nodigt Can uit?", "Can kimi davet ediyor?"),
  ("Ik kreeg een uitnodiging van Tim.", "Tim'den bir davetiye aldım.", "Van wie kreeg hij een uitnodiging?", "Kimden davetiye aldı?"),
  ("Zaterdag ga ik naar zijn feest.", "Cumartesi onun partisine gideceğim.", "Wanneer gaat hij naar het feest?", "Partiye ne zaman gidecek?")),
S(("Sanne is mijn beste vriendin.", "Sanne en iyi arkadaşım.", "Wie is de beste vriendin van Deniz?", "Deniz'in en iyi arkadaşı kim?"),
  ("We maakten ruzie over een spelletje.", "Bir oyun yüzünden kavga ettik.", "Waarover maakten ze ruzie?", "Ne yüzünden kavga ettiler?"),
  ("Morgen maken we het weer goed.", "Yarın barışacağız.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
S(("Ik speel vaak bij Sanne thuis.", "Sık sık Sanne'nin evinde oynarım.", "Waar speelt Deniz vaak?", "Deniz sık sık nerede oynar?"),
  ("Haar moeder maakte pannenkoeken voor ons.", "Annesi bize krep yaptı.", "Wat maakte haar moeder?", "Annesi ne yaptı?"),
  ("Volgende keer kookt mijn moeder voor Sanne.", "Gelecek sefer annem Sanne için yemek yapacak.", "Wie kookt de volgende keer?", "Gelecek sefer kim yemek yapacak?")),
S(("Wil je mijn vriend zijn?", "Arkadaşım olur musun?", "Wat vraagt de nieuwe jongen?", "Yeni çocuk ne soruyor?"),
  ("Hij was nieuw in de klas.", "Sınıfta yeniydi.", "Wie was nieuw?", "Kim yeniydi?"),
  ("Morgen laat ik hem de school zien.", "Yarın ona okulu gezdireceğim.", "Wat doet Can morgen?", "Can yarın ne yapacak?")),
]))
B.append(("Fikir: {volgens mij}, {ik ben het eens}", W("""
volgens mij = bence
ik ben het met je eens = sana katılıyorum
ik ben het niet met je eens = sana katılmıyorum
gelijk hebben = haklı olmak
ongelijk hebben = haksız olmak
de mening = fikir, görüş
eerlijk = adil, dürüst
oneerlijk = adaletsiz
"""), [
S(("Volgens mij is dat niet eerlijk.", "Bence bu adil değil.", "Wat vindt Deniz?", "Deniz ne düşünüyor?"),
  ("Volgens mij was het jouw beurt.", "Bence sıra sendeydi.", "Wiens beurt was het?", "Sıra kimdeydi?"),
  ("Volgens mij wint Sanne morgen.", "Bence yarın Sanne kazanacak.", "Wie wint morgen?", "Yarın kim kazanacak?")),
S(("Ik ben het met je eens.", "Sana katılıyorum.", "Wat zegt Can?", "Can ne diyor?"),
  ("De meester was het met ons eens.", "Öğretmen bize katıldı.", "Was de meester het eens?", "Öğretmen katıldı mı?"),
  ("Mama zal het er niet mee eens zijn.", "Annem buna katılmayacak.", "Is mama het ermee eens?", "Annesi buna katılıyor mu?")),
S(("Je hebt gelijk.", "Haklısın.", "Wat zegt papa?", "Babası ne diyor?"),
  ("Deniz had gelijk.", "Deniz haklıydı.", "Wie had gelijk?", "Kim haklıydı?"),
  ("We zullen zien wie er gelijk heeft.", "Kimin haklı olduğunu göreceğiz.", "Wat zullen ze zien?", "Neyi görecekler?")),
S(("Wat is jouw mening?", "Senin fikrin ne?", "Wat vraagt de juf?", "Öğretmen ne soruyor?"),
  ("Iedereen gaf zijn mening.", "Herkes fikrini söyledi.", "Wat deed iedereen?", "Herkes ne yaptı?"),
  ("Morgen stemmen we.", "Yarın oylayacağız.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
S(("Ik ben het niet met je eens.", "Sana katılmıyorum.", "Wat zegt Sanne?", "Sanne ne diyor?"),
  ("Hij had ongelijk, maar hij gaf het niet toe.", "Haksızdı ama kabul etmedi.", "Gaf hij het toe?", "Kabul etti mi?"),
  ("Misschien geeft hij het later toe.", "Belki sonra kabul eder.", "Wanneer geeft hij het toe?", "Ne zaman kabul edecek?")),
S(("Ik vind dat iedereen moet helpen opruimen.", "Bence herkes toplamaya yardım etmeli.", "Wat vindt Deniz?", "Deniz ne düşünüyor?"),
  ("Niemand hielp, behalve Can.", "Can dışında kimse yardım etmedi.", "Wie hielp?", "Kim yardım etti?"),
  ("Morgen maken we een rooster.", "Yarın bir nöbet çizelgesi yapacağız.", "Wat maken ze morgen?", "Yarın ne yapacaklar?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 249
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=250):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[249:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
