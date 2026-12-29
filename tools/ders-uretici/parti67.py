import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Afet haberleri: {de aardbeving}, {de reddingswerkers}", W("""
de aardbeving = deprem
het puin = enkaz
de reddingswerker = kurtarma görevlisi
de slachtoffers = kurbanlar, mağdurlar
de overlevende = hayatta kalan
dakloos = evsiz
de hulpactie = yardım kampanyası
inzamelen = toplamak (bağış)
de donatie = bağış
"""), [
S(("Er is een zware aardbeving in Turkije.", "Türkiye'de şiddetli bir deprem var.", "Waar is er een aardbeving?", "Nerede deprem var?"),
  ("Vannacht schudde de aarde een minuut lang.", "Dün gece yer bir dakika boyunca sallandı.", "Hoe lang schudde de aarde?", "Yer ne kadar sallandı?"),
  ("De komende dagen worden er naschokken verwacht.", "Önümüzdeki günlerde artçı sarsıntılar bekleniyor.", "Wat wordt er verwacht?", "Ne bekleniyor?")),
S(("Reddingswerkers zoeken onder het puin naar overlevenden.", "Kurtarma ekipleri enkaz altında hayatta kalanları arıyor.", "Waar zoeken ze?", "Nerede arıyorlar?"),
  ("Gisteren haalden ze een meisje levend uit het puin.", "Dün enkazdan bir kızı canlı çıkardılar.", "Wie haalden ze uit het puin?", "Enkazdan kimi çıkardılar?"),
  ("Morgen komt er een Nederlands reddingsteam aan.", "Yarın bir Hollanda kurtarma ekibi gelecek.", "Wie komt er morgen aan?", "Yarın kim gelecek?")),
S(("Duizenden mensen zijn dakloos en slapen buiten.", "Binlerce insan evsiz ve dışarıda uyuyor.", "Waar slapen de mensen?", "İnsanlar nerede uyuyor?"),
  ("Vorige nacht vroor het daar.", "Geçen gece orada don vardı.", "Hoe koud was het vorige nacht?", "Geçen gece hava nasıldı?"),
  ("Volgende week komen er tenten en kachels.", "Gelecek hafta çadırlar ve sobalar gelecek.", "Wat komt er volgende week?", "Gelecek hafta ne gelecek?")),
S(("Mama belt haar nicht in Turkije, maar ze neemt niet op.", "Annem Türkiye'deki kuzenini arıyor ama açmıyor.", "Wie belt mama?", "Annem kimi arıyor?"),
  ("Na drie uur kwam er eindelijk een bericht: 'We leven.'", "Üç saat sonra nihayet bir mesaj geldi: 'Yaşıyoruz.'", "Wat stond er in het bericht?", "Mesajda ne yazıyordu?"),
  ("Morgen belt mama haar weer.", "Annem yarın onu yine arayacak.", "Wanneer belt mama weer?", "Annem ne zaman yine arayacak?")),
S(("Er is een landelijke hulpactie op tv.", "Televizyonda ulusal bir yardım kampanyası var.", "Wat is er op tv?", "Televizyonda ne var?"),
  ("Op één avond werd er veertig miljoen euro ingezameld.", "Bir akşamda kırk milyon avro toplandı.", "Hoeveel geld werd er ingezameld?", "Ne kadar para toplandı?"),
  ("Het geld gaat naar de slachtoffers.", "Para depremzedelere gidecek.", "Naar wie gaat het geld?", "Para kime gidecek?")),
S(("De moskee in Lombok zamelt dekens en kleren in.", "Lombok'taki cami battaniye ve kıyafet topluyor.", "Wat zamelt de moskee in?", "Cami ne topluyor?"),
  ("Henk bracht twee dozen met winterjassen.", "Henk iki kutu kışlık mont getirdi.", "Wat bracht Henk?", "Henk ne getirdi?"),
  ("Zaterdag rijdt er een vrachtwagen naar Turkije.", "Cumartesi Türkiye'ye bir kamyon gidecek.", "Wanneer rijdt de vrachtwagen?", "Kamyon ne zaman gidecek?")),
]))
B.append(("Haberde kısaltmalar: {de NS}, {het KNMI}, {de GGD}", W("""
de afkorting = kısaltma
de NS = Hollanda Demiryolları
het KNMI = meteoroloji enstitüsü
de GGD = belediye sağlık hizmeti
het RIVM = ulusal halk sağlığı enstitüsü
het UWV = işsizlik ve iş ajansı
het CBS = istatistik kurumu
het OM = savcılık
de EU = Avrupa Birliği
"""), [
S(("Het KNMI geeft code geel af voor gladheid.", "Meteoroloji buzlanma için sarı kod veriyor.", "Waarvoor geeft het KNMI code geel?", "Meteoroloji ne için sarı kod veriyor?"),
  ("Vorige winter gaf het KNMI zelfs code rood.", "Geçen kış meteoroloji kırmızı kod bile verdi.", "Welke code gaf het KNMI vorige winter?", "Geçen kış hangi kodu verdi?"),
  ("Morgen wordt het volgens het KNMI weer zachter.", "Meteorolojiye göre yarın hava yine yumuşayacak.", "Hoe wordt het morgen?", "Yarın hava nasıl olacak?")),
S(("Door een storing rijden er geen treinen van de NS.", "Bir arıza yüzünden Hollanda Demiryollarının trenleri çalışmıyor.", "Waarom rijden er geen treinen?", "Trenler neden çalışmıyor?"),
  ("Gisteren stond papa twee uur op het station.", "Dün babam iki saat istasyonda bekledi.", "Hoe lang stond papa op het station?", "Babam ne kadar bekledi?"),
  ("Vanaf vanavond rijden de treinen weer.", "Bu akşamdan itibaren trenler yine çalışacak.", "Wanneer rijden de treinen weer?", "Trenler ne zaman yine çalışacak?")),
S(("De GGD geeft gratis griepprikken aan ouderen.", "Belediye sağlık hizmeti yaşlılara ücretsiz grip aşısı yapıyor.", "Wat geeft de GGD aan ouderen?", "Yaşlılara ne yapılıyor?"),
  ("Opa kreeg vorige week zijn prik.", "Dedem geçen hafta aşısını oldu.", "Wanneer kreeg opa zijn prik?", "Dedem ne zaman aşı oldu?"),
  ("Oma gaat volgende week.", "Anneannem gelecek hafta gidecek.", "Wanneer gaat oma?", "Anneannem ne zaman gidecek?")),
S(("Volgens het CBS stijgen de prijzen minder snel.", "İstatistik kurumuna göre fiyatlar daha yavaş artıyor.", "Wat zegt het CBS?", "İstatistik kurumu ne diyor?"),
  ("Vorig jaar stegen de prijzen veel sneller.", "Geçen yıl fiyatlar çok daha hızlı arttı.", "Hoe stegen de prijzen vorig jaar?", "Geçen yıl fiyatlar nasıl arttı?"),
  ("Het CBS publiceert volgende maand nieuwe cijfers.", "İstatistik kurumu gelecek ay yeni rakamlar yayımlayacak.", "Wanneer komen er nieuwe cijfers?", "Yeni rakamlar ne zaman gelecek?")),
S(("Wie zijn baan verliest, moet zich melden bij het UWV.", "İşini kaybeden kişi işsizlik ajansına başvurmalı.", "Waar moet je je melden?", "Nereye başvurmalısın?"),
  ("Priya meldde zich na het faillissement bij het UWV.", "Priya iflastan sonra işsizlik ajansına başvurdu.", "Wanneer meldde Priya zich?", "Priya ne zaman başvurdu?"),
  ("Ze zal maar kort een uitkering krijgen, want ze heeft al werk.", "Sadece kısa süre işsizlik parası alacak, çünkü artık işi var.", "Waarom krijgt ze maar kort een uitkering?", "Neden kısa süre para alacak?")),
S(("Het OM eist drie jaar cel tegen de inbreker.", "Savcılık hırsız için üç yıl hapis istiyor.", "Wat eist het OM?", "Savcılık ne istiyor?"),
  ("De rechter gaf hem vorig jaar ook al een straf.", "Hâkim ona geçen yıl da bir ceza vermişti.", "Wat gaf de rechter vorig jaar?", "Hâkim geçen yıl ne verdi?"),
  ("Over twee weken doet de rechter uitspraak.", "Hâkim iki hafta sonra kararını açıklayacak.", "Wanneer doet de rechter uitspraak?", "Hâkim ne zaman karar verecek?")),
]))
B.append(("Uzun birleşik kelimeler: {de woningbouwvereniging}", W("""
samengesteld = birleşik
de woningbouwvereniging = sosyal konut derneği
de huurverhoging = kira artışı
de zorgverzekering = sağlık sigortası
de kinderopvang = çocuk bakımevi, kreş
het verkeersongeluk = trafik kazası
de bezorgdienst = teslimat hizmeti
de ouderavond = veli toplantısı
het laatste woord = son kelime
"""), [
S(("Een lang woord is vaak een paar korte woorden achter elkaar.", "Uzun bir kelime çoğu zaman art arda birkaç kısa kelimedir.", "Wat is een lang woord vaak?", "Uzun bir kelime çoğu zaman nedir?"),
  ("Eerst begreep papa die lange woorden helemaal niet.", "Babam önce o uzun kelimeleri hiç anlamadı.", "Wat begreep papa eerst niet?", "Babam önce neyi anlamadı?"),
  ("Straks knipt hij ze in stukjes.", "Birazdan onları parçalara ayıracak.", "Wat doet hij straks?", "Birazdan ne yapacak?")),
S(("Woningbouwvereniging: woning, bouw, vereniging.", "Sosyal konut derneği: konut, inşaat, dernek.", "Uit welke woorden bestaat het?", "Hangi kelimelerden oluşuyor?"),
  ("Onze woningbouwvereniging stuurde gisteren een brief.", "Bizim konut derneğimiz dün bir mektup gönderdi.", "Wie stuurde een brief?", "Kim mektup gönderdi?"),
  ("Vanaf juli komt er een huurverhoging van vier procent.", "Temmuzdan itibaren yüzde dört kira artışı gelecek.", "Wat komt er vanaf juli?", "Temmuzdan itibaren ne gelecek?")),
S(("Het laatste woord zegt wat het is.", "Son kelime onun ne olduğunu söyler.", "Welk woord zegt wat het is?", "Hangi kelime ne olduğunu söyler?"),
  ("Zo raadde hij dat een verkeersongeluk een ongeluk in het verkeer is.", "Böylece trafik kazasının trafikte bir kaza olduğunu tahmin etti.", "Wat raadde hij?", "Neyi tahmin etti?"),
  ("Zo raadt hij voortaan nieuwe woorden.", "Bundan sonra yeni kelimeleri böyle tahmin edecek.", "Hoe raadt hij voortaan?", "Bundan sonra nasıl tahmin edecek?")),
S(("Het lidwoord komt ook van het laatste woord.", "Artikel de son kelimeden gelir.", "Waar komt het lidwoord van?", "Artikel nereden gelir?"),
  ("Papa zei eerst 'het kinderopvang', maar het is 'de opvang'.", "Babam önce 'het kinderopvang' dedi, ama 'de opvang' oluyor.", "Wat zei papa eerst?", "Babam önce ne dedi?"),
  ("Voortaan let hij op het laatste stukje.", "Bundan sonra son parçaya dikkat edecek.", "Waarop let hij voortaan?", "Bundan sonra neye dikkat edecek?")),
S(("Onze zorgverzekering wordt duurder.", "Sağlık sigortamız pahalanıyor.", "Wat wordt duurder?", "Ne pahalanıyor?"),
  ("Vorig jaar kozen we een goedkopere zorgverzekering.", "Geçen yıl daha ucuz bir sağlık sigortası seçtik.", "Wat kozen ze vorig jaar?", "Geçen yıl ne seçtiler?"),
  ("In december vergelijken we weer.", "Aralıkta yine karşılaştıracağız.", "Wanneer vergelijken ze weer?", "Ne zaman yine karşılaştıracaklar?")),
S(("Deniz maakt een spel van lange woorden.", "Deniz uzun kelimelerden bir oyun yapıyor.", "Wat maakt Deniz?", "Deniz ne yapıyor?"),
  ("Ze bedacht 'schoolfietsenstallingsleutel'.", "'Okulbisikletparkanahtarı' diye bir kelime uydurdu.", "Welk woord bedacht ze?", "Hangi kelimeyi uydurdu?"),
  ("Can zal het nooit goed kunnen zeggen.", "Can onu asla doğru söyleyemeyecek.", "Kan Can het zeggen?", "Can onu söyleyebilecek mi?")),
]))
B.append(("Avrupa haberleri: {de EU}, {de lidstaten}", W("""
Europa = Avrupa
Europees = Avrupa'ya ait
de lidstaat = üye ülke
het Europees Parlement = Avrupa Parlamentosu
Brussel = Brüksel
de regel = kural
de grens = sınır
de euro = avro
het akkoord = anlaşma
"""), [
S(("Nederland is lid van de Europese Unie.", "Hollanda Avrupa Birliği üyesi.", "Waarvan is Nederland lid?", "Hollanda neyin üyesi?"),
  ("Nederland was in 1957 een van de eerste lidstaten.", "Hollanda 1957'de ilk üye ülkelerden biriydi.", "Wanneer werd Nederland lid?", "Hollanda ne zaman üye oldu?"),
  ("Volgend jaar komt er misschien een nieuwe lidstaat bij.", "Gelecek yıl belki yeni bir üye ülke katılacak.", "Wat komt er volgend jaar misschien bij?", "Gelecek yıl belki ne katılacak?")),
S(("De ministers van alle lidstaten praten in Brussel.", "Bütün üye ülkelerin bakanları Brüksel'de görüşüyor.", "Waar praten de ministers?", "Bakanlar nerede görüşüyor?"),
  ("Ze praatten tot diep in de nacht.", "Gece yarısına kadar konuştular.", "Hoe lang praatten ze?", "Ne kadar konuştular?"),
  ("Morgen sluiten ze waarschijnlijk een akkoord.", "Yarın muhtemelen bir anlaşma yapacaklar.", "Wat doen ze morgen waarschijnlijk?", "Yarın muhtemelen ne yapacaklar?")),
S(("Iedereen in de EU mag in een ander land werken.", "AB'deki herkes başka bir ülkede çalışabilir.", "Waar mag je werken?", "Nerede çalışabilirsin?"),
  ("Bram werkte vroeger twee jaar in Duitsland.", "Bram eskiden iki yıl Almanya'da çalıştı.", "Waar werkte Bram vroeger?", "Bram eskiden nerede çalıştı?"),
  ("Murat zal als Turk altijd een verblijfsvergunning nodig hebben, tenzij hij Nederlander wordt.", "Murat Türk olarak, Hollandalı olmadıkça hep oturma iznine ihtiyaç duyacak.", "Wat zal Murat nodig hebben?", "Murat neye ihtiyaç duyacak?")),
S(("Aan de grens met België staat geen controle.", "Belçika sınırında kontrol yok.", "Wat staat er aan de grens?", "Sınırda ne var?"),
  ("Vorige zomer reden we zonder stoppen naar Brussel.", "Geçen yaz durmadan Brüksel'e gittik.", "Hoe reden ze naar Brussel?", "Brüksel'e nasıl gittiler?"),
  ("Op vakantie in Frankrijk betalen we ook met de euro.", "Fransa'da tatilde de avro ile ödeyeceğiz.", "Waarmee betalen ze in Frankrijk?", "Fransa'da neyle ödeyecekler?")),
S(("Het Europees Parlement stemt over nieuwe regels voor plastic.", "Avrupa Parlamentosu plastik için yeni kurallar oylanıyor.", "Waarover stemt het Parlement?", "Parlamento neyi oyluyor?"),
  ("Door een eerdere regel verdwenen de plastic rietjes.", "Daha önceki bir kural yüzünden plastik pipetler kayboldu.", "Wat verdween er?", "Ne kayboldu?"),
  ("Over twee jaar moeten alle lidstaten de regel volgen.", "İki yıl sonra bütün üye ülkeler kurala uymak zorunda olacak.", "Wanneer moeten ze de regel volgen?", "Kurala ne zaman uymaları gerekecek?")),
S(("Henk vindt dat Brussel te veel beslist.", "Henk Brüksel'in çok fazla karar verdiğini düşünüyor.", "Wat vindt Henk?", "Henk ne düşünüyor?"),
  ("Toch stemde hij vorige keer bij de Europese verkiezingen.", "Yine de geçen sefer Avrupa seçimlerinde oy verdi.", "Wanneer stemde hij?", "Ne zaman oy verdi?"),
  ("Volgende keer gaat hij weer stemmen, zegt hij.", "Gelecek sefer yine oy vereceğini söylüyor.", "Wat doet hij volgende keer?", "Gelecek sefer ne yapacak?")),
]))
B.append(("Ulaşım 2: {de OV-chipkaart}, {de deelauto}, {de laadpaal}", W("""
het openbaar vervoer = toplu taşıma
de OV-chipkaart = toplu taşıma kartı
inchecken = (kartı okutup) binmek
uitchecken = (kartı okutup) inmek
de deelauto = paylaşımlı araba
de elektrische auto = elektrikli araba
de laadpaal = şarj direği
opladen = şarj etmek
de spits = yoğun saat
"""), [
S(("In de bus moet je inchecken met je kaart.", "Otobüste kartını okutman gerekiyor.", "Wat moet je doen in de bus?", "Otobüste ne yapman gerekiyor?"),
  ("Elif vergat gisteren uit te checken.", "Elif dün inerken kartı okutmayı unuttu.", "Wat vergat Elif?", "Elif neyi unuttu?"),
  ("Ze zal de reis online terugvragen.", "Yolculuk parasını internetten geri isteyecek.", "Wat zal ze doen?", "Ne yapacak?")),
S(("Tegenwoordig kun je ook inchecken met je bankpas.", "Artık banka kartınla da binebilirsin.", "Waarmee kun je inchecken?", "Neyle binebilirsin?"),
  ("Vroeger had je kaartjes van papier.", "Eskiden kâğıt biletler vardı.", "Wat had je vroeger?", "Eskiden ne vardı?"),
  ("Misschien verdwijnt de OV-chipkaart over een paar jaar.", "Belki toplu taşıma kartı birkaç yıl sonra kalkacak.", "Wat verdwijnt misschien?", "Ne belki kalkacak?")),
S(("In de spits is de trein heel vol.", "Yoğun saatte tren çok dolu.", "Wanneer is de trein vol?", "Tren ne zaman dolu?"),
  ("Vanochtend moest papa de hele reis staan.", "Bu sabah babam bütün yol ayakta durmak zorunda kaldı.", "Wat moest papa doen?", "Babam ne yapmak zorunda kaldı?"),
  ("Morgen gaat hij een uur eerder.", "Yarın bir saat erken gidecek.", "Wanneer gaat hij morgen?", "Yarın ne zaman gidecek?")),
S(("Onze auto staat bij de garage, dus we gebruiken een deelauto.", "Arabamız tamirde, o yüzden paylaşımlı araba kullanıyoruz.", "Wat gebruiken ze?", "Ne kullanıyorlar?"),
  ("Mama reserveerde hem gisteren met een app.", "Annem onu dün bir uygulamayla ayırttı.", "Hoe reserveerde mama hem?", "Annem onu nasıl ayırttı?"),
  ("Zaterdag rijden we ermee naar oma in Rotterdam.", "Cumartesi onunla Rotterdam'a anneanneme gideceğiz.", "Waar rijden ze zaterdag heen?", "Cumartesi nereye gidecekler?")),
S(("De deelauto is elektrisch en moet aan de laadpaal.", "Paylaşımlı araba elektrikli ve şarj direğine takılması gerekiyor.", "Wat moet de auto?", "Arabanın neye ihtiyacı var?"),
  ("De laadpaal in onze straat was gisteren bezet.", "Sokağımızdaki şarj direği dün doluydu.", "Wat was er gisteren met de laadpaal?", "Dün şarj direğinde ne vardı?"),
  ("De gemeente plaatst volgend jaar tien nieuwe laadpalen.", "Belediye gelecek yıl on yeni şarj direği koyacak.", "Wat plaatst de gemeente?", "Belediye ne koyacak?")),
S(("Henk zegt dat elektrische auto's te duur zijn.", "Henk elektrikli arabaların çok pahalı olduğunu söylüyor.", "Wat zegt Henk?", "Henk ne diyor?"),
  ("Toch reed hij vorige week een stukje in de deelauto.", "Yine de geçen hafta paylaşımlı arabayla biraz sürdü.", "Wat deed hij vorige week?", "Geçen hafta ne yaptı?"),
  ("'Misschien koop ik er ooit een,' zegt hij nu.", "'Belki bir gün bir tane alırım,' diyor şimdi.", "Wat zegt hij nu?", "Şimdi ne diyor?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 344
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=345):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[344:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
