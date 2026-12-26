import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Gelecek planları: {het beroep}, {de opleiding}", W("""
het beroep = meslek
de opleiding = eğitim, okul (meslek için)
de stage = staj
studeren = üniversitede okumak
worden = olmak
de toekomst = gelecek
het diploma = diploma
de droom = hayal
"""), [
S(("Wat wil je later worden?", "İleride ne olmak istiyorsun?", "Wat vraagt de mentor?", "Rehber öğretmen ne soruyor?"),
  ("Vroeger wilde Emre piloot worden.", "Eskiden Emre pilot olmak istiyordu.", "Wat wilde Emre vroeger worden?", "Emre eskiden ne olmak istiyordu?"),
  ("Nu wil hij verpleegkundige worden.", "Şimdi hemşire olmak istiyor.", "Wat wil hij nu worden?", "Şimdi ne olmak istiyor?")),
S(("Voor dat beroep heb je een opleiding nodig.", "O meslek için bir eğitim gerekiyor.", "Wat heb je nodig?", "Neye ihtiyacın var?"),
  ("Oom Kees volgde een opleiding tot elektricien.", "Kees amca elektrikçilik eğitimi aldı.", "Welke opleiding volgde Kees?", "Kees hangi eğitimi aldı?"),
  ("Na de havo gaat Ece studeren.", "Ece havo'dan sonra üniversitede okuyacak.", "Wat doet Ece na de havo?", "Ece havo'dan sonra ne yapacak?")),
S(("Emre loopt een week stage in het ziekenhuis.", "Emre bir hafta hastanede staj yapıyor.", "Waar loopt Emre stage?", "Emre nerede staj yapıyor?"),
  ("Hij hielp de verpleegkundigen met eten rondbrengen.", "Hemşirelere yemek dağıtmada yardım etti.", "Waarmee hielp hij?", "Neye yardım etti?"),
  ("Volgend jaar loopt hij stage bij een dierenarts.", "Seneye bir veterinerde staj yapacak.", "Waar loopt hij volgend jaar stage?", "Seneye nerede staj yapacak?")),
S(("Mijn droom is om dokter te worden.", "Hayalim doktor olmak.", "Wat is de droom van Deniz?", "Deniz'in hayali ne?"),
  ("Mama werkte in Turkije als lerares.", "Annem Türkiye'de öğretmen olarak çalıştı.", "Wat deed mama in Turkije?", "Annesi Türkiye'de ne yaptı?"),
  ("Ze gaat hier weer lesgeven als haar Nederlands goed genoeg is.", "Hollandacası yeterince iyi olunca burada yine ders verecek.", "Wanneer gaat mama weer lesgeven?", "Annesi ne zaman yine ders verecek?")),
S(("Na vier jaar krijg je je diploma.", "Dört yıl sonra diplomanı alırsın.", "Wanneer krijg je je diploma?", "Diplomanı ne zaman alırsın?"),
  ("Noors neef haalde zijn diploma met een feest.", "Noor'un kuzeni diplomasını bir partiyle kutladı.", "Hoe vierde hij zijn diploma?", "Diplomasını nasıl kutladı?"),
  ("Als Ece slaagt, hangen we de vlag met haar schooltas uit.", "Ece geçerse bayrağı okul çantasıyla birlikte asacağız.", "Wat hangen ze uit als Ece slaagt?", "Ece geçerse ne asacaklar?")),
S(("Niemand weet hoe de toekomst eruitziet.", "Geleceğin nasıl olacağını kimse bilmiyor.", "Wat weet niemand?", "Kim neyi bilmiyor?"),
  ("Papa had nooit gedacht dat hij in Nederland zou wonen.", "Babam Hollanda'da yaşayacağını hiç düşünmemişti.", "Wat had papa nooit gedacht?", "Babası neyi hiç düşünmemişti?"),
  ("We zullen zien wat er komt.", "Ne olacağını göreceğiz.", "Wat zullen ze zien?", "Neyi görecekler?")),
]))
B.append(("Gönüllülük: {vrijwilligerswerk}, {helpen in de buurt}", W("""
het vrijwilligerswerk = gönüllü çalışma
de vrijwilliger = gönüllü
de buurt = mahalle
de voedselbank = gıda bankası
inzamelen = toplamak (bağış)
de ouderen = yaşlılar
het verzorgingshuis = huzurevi
zich inzetten voor = -e emek vermek
"""), [
S(("Mama doet vrijwilligerswerk bij de voedselbank.", "Annem gıda bankasında gönüllü çalışıyor.", "Waar doet mama vrijwilligerswerk?", "Annesi nerede gönüllü çalışıyor?"),
  ("Ze pakte gisteren honderd pakketten in.", "Dün yüz paket hazırladı.", "Hoeveel pakketten pakte ze in?", "Kaç paket hazırladı?"),
  ("Volgende week helpt Deniz ook mee.", "Gelecek hafta Deniz de yardım edecek.", "Wie helpt volgende week mee?", "Gelecek hafta kim yardım edecek?")),
S(("De klas zamelt geld in voor een goed doel.", "Sınıf iyi bir amaç için para topluyor.", "Waarvoor zamelt de klas geld in?", "Sınıf ne için para topluyor?"),
  ("We verkochten zelfgemaakte koekjes.", "Kendi yaptığımız kurabiyeleri sattık.", "Wat verkochten ze?", "Ne sattılar?"),
  ("Vrijdag brengen we het geld weg.", "Cuma günü parayı götüreceğiz.", "Wanneer brengen ze het geld weg?", "Parayı ne zaman götürecekler?")),
S(("We bezoeken ouderen in het verzorgingshuis.", "Huzurevindeki yaşlıları ziyaret ediyoruz.", "Wie bezoeken ze?", "Kimi ziyaret ediyorlar?"),
  ("Een oude meneer vertelde over de oorlog.", "Yaşlı bir bey savaşı anlattı.", "Waarover vertelde de meneer?", "Bey ne anlattı?"),
  ("Volgende maand gaan we weer.", "Gelecek ay yine gideceğiz.", "Wanneer gaan ze weer?", "Ne zaman yine gidecekler?")),
S(("Henk zet zich in voor de buurt.", "Henk mahalle için emek veriyor.", "Waarvoor zet Henk zich in?", "Henk ne için emek veriyor?"),
  ("Hij organiseerde het buurtfeest.", "Mahalle şenliğini düzenledi.", "Wat organiseerde Henk?", "Henk ne düzenledi?"),
  ("Volgend jaar helpt papa hem.", "Seneye babam ona yardım edecek.", "Wie helpt Henk volgend jaar?", "Henk'e seneye kim yardım edecek?")),
S(("Vrijwilligers krijgen geen geld.", "Gönüllüler para almaz.", "Wat krijgen vrijwilligers niet?", "Gönüllüler neyi almaz?"),
  ("Ze deden het omdat ze wilden helpen.", "Yardım etmek istedikleri için yaptılar.", "Waarom deden ze het?", "Neden yaptılar?"),
  ("Het zal je een goed gevoel geven.", "Sana iyi bir his verecek.", "Wat zal het je geven?", "Sana ne verecek?")),
S(("Op zaterdag ruimen we zwerfafval op.", "Cumartesi sokaktaki çöpleri topluyoruz.", "Wat doen ze op zaterdag?", "Cumartesi ne yapıyorlar?"),
  ("We vonden drie zakken vol blikjes.", "Üç çuval dolusu teneke kutu bulduk.", "Wat vonden ze?", "Ne buldular?"),
  ("Volgende maand doen we het weer.", "Gelecek ay yine yapacağız.", "Wanneer doen ze het weer?", "Ne zaman yine yapacaklar?")),
]))
B.append(("Çevre: {afval scheiden}, {recyclen}", W("""
het afval = çöp
afval scheiden = çöpleri ayırmak
het plastic = plastik
het papier = kâğıt
het glas = cam
de glasbak = cam kumbarası
het gft = organik çöp
recyclen = geri dönüştürmek
het milieu = çevre
"""), [
S(("Bij ons scheiden we het afval.", "Bizde çöpleri ayırıyoruz.", "Wat doen ze met het afval?", "Çöpleri ne yapıyorlar?"),
  ("In Turkije deden we dat nog niet.", "Türkiye'de bunu henüz yapmıyorduk.", "Deden ze dat in Turkije?", "Türkiye'de bunu yapıyorlar mıydı?"),
  ("Ook in het dorp van dede gaan ze het afval scheiden.", "Dedenin köyünde de çöpleri ayıracaklar.", "Waar gaan ze het ook doen?", "Nerede de yapacaklar?")),
S(("Plastic gaat in de oranje container.", "Plastik turuncu konteynere gider.", "Waar gaat plastic in?", "Plastik nereye gider?"),
  ("Can gooide een fles in de verkeerde bak.", "Can bir şişeyi yanlış kutuya attı.", "Wat deed Can?", "Can ne yaptı?"),
  ("Hij zal voortaan beter kijken.", "Bundan sonra daha dikkatli bakacak.", "Wat zal hij voortaan doen?", "Bundan sonra ne yapacak?")),
S(("Lege flessen breng je naar de glasbak.", "Boş şişeleri cam kumbarasına götürürsün.", "Waar breng je lege flessen naartoe?", "Boş şişeleri nereye götürürsün?"),
  ("Papa bracht een hele doos naar de glasbak.", "Babam koca bir kutuyu cam kumbarasına götürdü.", "Wat bracht papa weg?", "Babası neyi götürdü?"),
  ("Zaterdag brengen we het papier weg.", "Cumartesi kâğıtları götüreceğiz.", "Wat brengen ze zaterdag weg?", "Cumartesi neyi götürecekler?")),
S(("Schillen gaan in de groene bak.", "Kabuklar yeşil kutuya gider.", "Waar gaan schillen in?", "Kabuklar nereye gider?"),
  ("Van het gft werd compost gemaakt.", "Organik çöpten kompost yapıldı.", "Wat werd er van het gft gemaakt?", "Organik çöpten ne yapıldı?"),
  ("We gebruiken de compost straks in de tuin.", "Kompostu birazdan bahçede kullanacağız.", "Waar gebruiken ze de compost?", "Kompostu nerede kullanacaklar?")),
S(("Van oud plastic maken ze nieuwe dingen.", "Eski plastikten yeni şeyler yapıyorlar.", "Wat maken ze van oud plastic?", "Eski plastikten ne yapıyorlar?"),
  ("Mijn jas is gemaakt van gerecyclede flessen.", "Montum geri dönüştürülmüş şişelerden yapılmış.", "Waarvan is de jas gemaakt?", "Mont neyden yapılmış?"),
  ("In de toekomst gaan we nog meer recyclen.", "Gelecekte daha da çok geri dönüştüreceğiz.", "Wat gaan ze in de toekomst doen?", "Gelecekte ne yapacaklar?")),
S(("Minder afval is beter voor het milieu.", "Daha az çöp çevre için daha iyi.", "Wat is beter voor het milieu?", "Çevre için ne daha iyi?"),
  ("We namen een eigen tas mee naar de winkel.", "Dükkâna kendi çantamızı götürdük.", "Wat namen ze mee?", "Ne götürdüler?"),
  ("Voortaan koop ik geen plastic flesjes meer.", "Bundan sonra plastik şişe almayacağım.", "Wat koopt ze voortaan niet meer?", "Bundan sonra neyi almayacak?")),
]))
B.append(("Spor izlemek: {Oranje}, {supporteren}", W("""
Oranje = Hollanda milli takımı
supporteren = taraftarlık yapmak
de supporter = taraftar
het EK = Avrupa Şampiyonası
het WK = Dünya Kupası
de scheidsrechter = hakem
de penalty = penaltı
juichen = sevinçle bağırmak
de straat versieren = sokağı süslemek
"""), [
S(("Heel Nederland kijkt naar Oranje.", "Bütün Hollanda Oranje'yi izliyor.", "Waar kijkt Nederland naar?", "Hollanda neyi izliyor?"),
  ("Bij het EK werd de hele straat oranje.", "Avrupa Şampiyonasında bütün sokak turuncu oldu.", "Wat gebeurde er bij het EK?", "Avrupa Şampiyonasında ne oldu?"),
  ("Bij het WK versieren we de straat weer.", "Dünya Kupasında sokağı yine süsleyeceğiz.", "Wat doen ze bij het WK?", "Dünya Kupasında ne yapacaklar?")),
S(("Papa supportert voor Turkije én Nederland.", "Babam hem Türkiye'yi hem Hollanda'yı tutuyor.", "Voor wie supportert papa?", "Babası kimi tutuyor?"),
  ("Toen ze tegen elkaar speelden, wist hij niet wat hij moest doen.", "Birbirlerine karşı oynadıklarında ne yapacağını bilemedi.", "Wat wist papa niet?", "Babası neyi bilemedi?"),
  ("De volgende keer juicht hij voor allebei.", "Gelecek sefer ikisi için de sevinecek.", "Wat doet hij de volgende keer?", "Gelecek sefer ne yapacak?")),
S(("De scheidsrechter geeft een penalty.", "Hakem penaltı veriyor.", "Wat geeft de scheidsrechter?", "Hakem ne veriyor?"),
  ("De keeper hield de penalty tegen.", "Kaleci penaltıyı kurtardı.", "Wat deed de keeper?", "Kaleci ne yaptı?"),
  ("Hij wordt vast de held van de avond.", "Kesin gecenin kahramanı olacak.", "Wat wordt de keeper?", "Kaleci ne olacak?")),
S(("Iedereen juicht!", "Herkes sevinçle bağırıyor!", "Wat doet iedereen?", "Herkes ne yapıyor?"),
  ("Henk sprong van de bank van blijdschap.", "Henk sevinçten kanepeden fırladı.", "Wat deed Henk?", "Henk ne yaptı?"),
  ("Na de wedstrijd gaan we de straat op.", "Maçtan sonra sokağa çıkacağız.", "Wat doen ze na de wedstrijd?", "Maçtan sonra ne yapacaklar?")),
S(("We kijken de wedstrijd bij Henk.", "Maçı Henk'te izliyoruz.", "Waar kijken ze de wedstrijd?", "Maçı nerede izliyorlar?"),
  ("Hij had een groot scherm in de tuin gezet.", "Bahçeye büyük bir ekran koymuştu.", "Wat had Henk gedaan?", "Henk ne yapmıştı?"),
  ("Volgende keer neemt mama börek mee.", "Gelecek sefer annem börek getirecek.", "Wat neemt mama mee?", "Annesi ne getirecek?")),
S(("Can draagt een oranje shirt.", "Can turuncu bir forma giyiyor.", "Wat draagt Can?", "Can ne giyiyor?"),
  ("Nederland verloor in de halve finale.", "Hollanda yarı finalde kaybetti.", "Wanneer verloor Nederland?", "Hollanda ne zaman kaybetti?"),
  ("Over twee jaar winnen ze misschien.", "İki yıl sonra belki kazanırlar.", "Wanneer winnen ze misschien?", "Belki ne zaman kazanacaklar?")),
]))
B.append(("Geri bildirim: {een compliment}, {kritiek}", W("""
het compliment = iltifat, övgü
een compliment geven = iltifat etmek
de kritiek = eleştiri
de tip = öneri, ipucu
verbeteren = geliştirmek, düzeltmek
eerlijk = dürüst
beleefd = kibar
gekwetst = incinmiş, kırılmış
"""), [
S(("Wat een mooie tekening! Dat is een compliment.", "Ne güzel bir resim! Bu bir iltifat.", "Wat is dat?", "Bu ne?"),
  ("De juf gaf me een compliment voor mijn verhaal.", "Öğretmen hikâyem için beni övdü.", "Waarvoor kreeg Deniz een compliment?", "Deniz neyle övgü aldı?"),
  ("Ik zal Lotte ook een compliment geven.", "Ben de Lotte'yi öveceğim.", "Wat zal Deniz doen?", "Deniz ne yapacak?")),
S(("Mag ik je een tip geven?", "Sana bir öneride bulunabilir miyim?", "Wat vraagt de trainer?", "Antrenör ne soruyor?"),
  ("Hij zei dat ik meer moest passen.", "Daha çok pas vermem gerektiğini söyledi.", "Wat zei de trainer?", "Antrenör ne dedi?"),
  ("Volgende wedstrijd ga ik het verbeteren.", "Bir sonraki maçta bunu düzelteceğim.", "Wat gaat Can doen?", "Can ne yapacak?")),
S(("Nederlanders zijn heel direct.", "Hollandalılar çok dolaysızdır.", "Hoe zijn Nederlanders?", "Hollandalılar nasıldır?"),
  ("Papa's collega zei: dat plan is niet goed.", "Babamın iş arkadaşı: bu plan iyi değil, dedi.", "Wat zei de collega?", "İş arkadaşı ne dedi?"),
  ("Papa zal eraan wennen.", "Babam buna alışacak.", "Waaraan zal papa wennen?", "Babası neye alışacak?")),
S(("Kritiek is soms moeilijk om te horen.", "Eleştiriyi duymak bazen zordur.", "Wat is moeilijk om te horen?", "Neyi duymak zordur?"),
  ("Emre voelde zich gekwetst.", "Emre kendini kırılmış hissetti.", "Hoe voelde Emre zich?", "Emre kendini nasıl hissetti?"),
  ("Morgen praat hij er rustig over.", "Yarın sakin sakin konuşacak.", "Wat doet hij morgen?", "Yarın ne yapacak?")),
S(("Zeg het eerlijk, maar wel beleefd.", "Dürüstçe söyle ama kibarca.", "Hoe moet je het zeggen?", "Nasıl söylemelisin?"),
  ("Deniz zei eerlijk dat ze het boek saai vond.", "Deniz kitabı sıkıcı bulduğunu dürüstçe söyledi.", "Wat zei Deniz?", "Deniz ne dedi?"),
  ("Ze zal ook zeggen wat ze wel mooi vond.", "Neyi güzel bulduğunu da söyleyecek.", "Wat zal ze ook zeggen?", "Ne de söyleyecek?")),
S(("Dank je voor je tip.", "Önerin için teşekkürler.", "Wat zegt Can?", "Can ne diyor?"),
  ("Door die tip werd mijn werkstuk veel beter.", "O öneri sayesinde ödevim çok daha iyi oldu.", "Wat werd beter?", "Ne daha iyi oldu?"),
  ("Ik vraag de volgende keer weer om feedback.", "Gelecek sefer yine geri bildirim isteyeceğim.", "Wat vraagt hij de volgende keer?", "Gelecek sefer ne isteyecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 284
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=285):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[284:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
