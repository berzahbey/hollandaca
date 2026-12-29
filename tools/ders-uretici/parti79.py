import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Tüketici hakları: {de bedenktijd}, {de garantie}, {terugsturen}", W("""
de bedenktijd = cayma süresi
het herroepingsrecht = cayma hakkı
de garantie = garanti
defect = arızalı
terugsturen = geri göndermek
het geld terugkrijgen = parayı geri almak
de bon = fiş
de webwinkel = internet mağazası
de Consumentenbond = Tüketiciler Birliği
"""), [
S(("Online heb je veertien dagen bedenktijd.", "İnternetten alışverişte on dört gün cayma süren var.", "Hoeveel dagen bedenktijd heb je?", "Kaç gün cayma süren var?"),
  ("Elif bestelde vorige week een jas, maar hij was te klein.", "Elif geçen hafta bir mont sipariş etti ama küçük geldi.", "Wat was er mis met de jas?", "Montun sorunu neydi?"),
  ("Ze stuurt hem morgen terug.", "Yarın onu geri gönderecek.", "Wanneer stuurt ze hem terug?", "Ne zaman geri gönderecek?")),
S(("De webwinkel moet je geld binnen veertien dagen terugbetalen.", "İnternet mağazası paranı on dört gün içinde geri ödemek zorunda.", "Binnen hoeveel dagen?", "Kaç gün içinde?"),
  ("Na drie weken had Elif nog niets teruggekregen.", "Üç hafta sonra Elif hâlâ hiçbir şey geri almamıştı.", "Wat had Elif na drie weken?", "Elif üç hafta sonra ne almıştı?"),
  ("Ze zal de winkel een formele mail sturen.", "Mağazaya resmi bir e-posta gönderecek.", "Wat zal ze sturen?", "Ne gönderecek?")),
S(("Een nieuwe wasmachine heeft minstens twee jaar garantie.", "Yeni bir çamaşır makinesinin en az iki yıl garantisi var.", "Hoeveel garantie heeft een wasmachine?", "Çamaşır makinesinin ne kadar garantisi var?"),
  ("Die van Henk ging na anderhalf jaar kapot.", "Henk'inki bir buçuk yıl sonra bozuldu.", "Wanneer ging die van Henk kapot?", "Henk'inki ne zaman bozuldu?"),
  ("De winkel zal hem gratis repareren.", "Mağaza onu ücretsiz tamir edecek.", "Wat zal de winkel doen?", "Mağaza ne yapacak?")),
S(("Bewaar altijd je bon.", "Fişini her zaman sakla.", "Wat moet je altijd bewaren?", "Neyi her zaman saklamalısın?"),
  ("Murat gooide de bon van de koptelefoon weg.", "Murat kulaklığın fişini attı.", "Wat gooide Murat weg?", "Murat neyi attı?"),
  ("Gelukkig zal het bankafschrift ook genoeg zijn.", "Neyse ki banka dökümü de yeterli olacak.", "Wat zal ook genoeg zijn?", "Ne de yeterli olacak?")),
S(("Bij de Consumentenbond lees je wat je rechten zijn.", "Tüketiciler Birliği'nde haklarının neler olduğunu okursun.", "Waar lees je je rechten?", "Haklarını nerede okursun?"),
  ("Papa zocht daar gisteren de regels voor garantie op.", "Babam dün oradan garanti kurallarına baktı.", "Wat zocht papa op?", "Babam neye baktı?"),
  ("Hij zal de winkel een link sturen.", "Mağazaya bir bağlantı gönderecek.", "Wat zal hij sturen?", "Ne gönderecek?")),
S(("Als een product defect is, hoef je niet te betalen voor reparatie.", "Ürün arızalıysa tamir için ödeme yapman gerekmez.", "Moet je betalen voor reparatie?", "Tamir için ödemen gerekir mi?"),
  ("De verkoper zei eerst dat Murat zelf de schuld had.", "Satıcı önce suçun Murat'ta olduğunu söyledi.", "Wat zei de verkoper eerst?", "Satıcı önce ne dedi?"),
  ("Na de mail van papa krijgt hij een nieuwe.", "Babamın e-postasından sonra yenisini alacak.", "Wat krijgt hij na de mail?", "E-postadan sonra ne alacak?")),
]))
B.append(("Tahmin etmek: {zal wel}, {moet wel}, {kan niet}", W("""
dat zal wel = herhalde öyledir
zal wel = herhalde, muhtemelen
moet wel = mutlaka ... olmalı
kan niet = olamaz
zou kunnen = olabilir
waarschijnlijk = muhtemelen
vast = kesin, mutlaka
misschien = belki
het kan zijn dat = ... olabilir
"""), [
S(("De bel gaat. Dat zal Henk wel zijn.", "Zil çalıyor. Herhalde Henk'tir.", "Wie zal het wel zijn?", "Herhalde kim?"),
  ("Gisteren dachten we ook dat het Henk was, maar het was de postbode.", "Dün de Henk sandık ama postacıydı.", "Wie was het gisteren?", "Dün kimdi?"),
  ("Straks komt Henk echt, met de krant.", "Birazdan Henk gerçekten gazeteyle gelecek.", "Wie komt straks?", "Birazdan kim gelecek?")),
S(("Er brandt licht bij de buren. Ze moeten wel thuis zijn.", "Komşuların ışığı yanıyor. Mutlaka evdeler.", "Waarom moeten ze thuis zijn?", "Neden evde olmalılar?"),
  ("Maar vorige week brandde het licht de hele vakantie.", "Ama geçen hafta ışık bütün tatil boyunca yandı.", "Wat gebeurde vorige week?", "Geçen hafta ne oldu?"),
  ("Volgende keer zetten ze een tijdschakelaar.", "Bir dahaki sefere zaman ayarlı priz koyacaklar.", "Wat zetten ze volgende keer?", "Bir dahaki sefere ne koyacaklar?")),
S(("Dat kan niet! Ik heb mijn sleutels net nog gezien.", "Olamaz! Anahtarlarımı az önce gördüm.", "Wat kan niet?", "Ne olamaz?"),
  ("Papa zocht ze een kwartier. Ze zaten in zijn jaszak.", "Babam onları çeyrek saat aradı. Ceket cebindeydiler.", "Waar zaten de sleutels?", "Anahtarlar neredeydi?"),
  ("Morgen hangt hij ze meteen aan het haakje.", "Yarın onları hemen askıya asacak.", "Waar hangt hij ze morgen?", "Yarın onları nereye asacak?")),
S(("Deniz is stil. Ze zal wel moe zijn.", "Deniz sessiz. Herhalde yorgundur.", "Waarom is Deniz stil?", "Deniz neden sessiz?"),
  ("Later bleek dat ze ruzie had gehad met Lotte.", "Sonra Lotte'yle kavga ettiği ortaya çıktı.", "Wat bleek later?", "Sonra ne ortaya çıktı?"),
  ("Mama zal het voortaan gewoon vragen.", "Annem bundan sonra düpedüz soracak.", "Wat zal mama voortaan doen?", "Annem bundan sonra ne yapacak?")),
S(("Het zou kunnen dat de trein vertraging heeft.", "Trenin gecikmesi olabilir.", "Wat zou kunnen?", "Ne olabilir?"),
  ("Vorige maand had de trein elke dag vertraging.", "Geçen ay tren her gün gecikti.", "Wat gebeurde vorige maand?", "Geçen ay ne oldu?"),
  ("Papa neemt morgen waarschijnlijk de fiets.", "Babam yarın muhtemelen bisikleti alacak.", "Wat neemt papa morgen?", "Babam yarın neyi alacak?")),
S(("Er zitten vast nog koekjes in de kast.", "Dolapta kesin hâlâ kurabiye vardır.", "Wat zit er vast in de kast?", "Dolapta kesin ne var?"),
  ("Can had ze gisteravond stiekem allemaal opgegeten.", "Can dün akşam gizlice hepsini yemişti.", "Wat had Can gedaan?", "Can ne yapmıştı?"),
  ("Mama zal ze voortaan hoger leggen.", "Annem bundan sonra onları daha yükseğe koyacak.", "Waar zal mama ze leggen?", "Annem onları nereye koyacak?")),
]))
B.append(("Grip ve aşı: {de griepprik}, {het virus}, {de griepgolf}", W("""
de griep = grip
de griepgolf = grip salgını
het virus = virüs
de griepprik = grip aşısı
inenten = aşılamak
de vaccinatie = aşılama
besmettelijk = bulaşıcı
de koorts = ateş
het RIVM = Halk Sağlığı Enstitüsü
"""), [
S(("Het RIVM meldt een griepgolf.", "RIVM bir grip salgını bildiriyor.", "Wat meldt het RIVM?", "RIVM ne bildiriyor?"),
  ("Vorige winter begon de griepgolf pas in februari.", "Geçen kış grip salgını ancak şubatta başladı.", "Wanneer begon de griepgolf vorige winter?", "Geçen kış salgın ne zaman başladı?"),
  ("Hij zal waarschijnlijk zes weken duren.", "Muhtemelen altı hafta sürecek.", "Hoe lang zal hij duren?", "Ne kadar sürecek?")),
S(("Mensen boven de zestig krijgen een gratis griepprik.", "Altmış yaş üstü insanlar ücretsiz grip aşısı oluyor.", "Wie krijgt een gratis griepprik?", "Kim ücretsiz grip aşısı oluyor?"),
  ("Opa kreeg vorig jaar een brief van de huisarts.", "Dede geçen yıl aile hekiminden bir mektup aldı.", "Wat kreeg opa?", "Dede ne aldı?"),
  ("Dit jaar gaat Elif met hem mee.", "Bu yıl Elif onunla gidecek.", "Wie gaat met hem mee?", "Onunla kim gidecek?")),
S(("Griep is besmettelijk, dus blijf thuis als je koorts hebt.", "Grip bulaşıcıdır, bu yüzden ateşin varsa evde kal.", "Wanneer moet je thuisblijven?", "Ne zaman evde kalmalısın?"),
  ("Bram ging vorige week ziek naar het werk.", "Bram geçen hafta hasta hasta işe gitti.", "Wat deed Bram vorige week?", "Bram geçen hafta ne yaptı?"),
  ("Daarna werd de halve afdeling ziek.", "Sonra bölümün yarısı hastalandı.", "Wat gebeurde daarna?", "Sonra ne oldu?")),
S(("Kinderen worden in Nederland ingeënt via het consultatiebureau.", "Hollanda'da çocuklar bebek sağlığı merkezi aracılığıyla aşılanır.", "Waar worden kinderen ingeënt?", "Çocuklar nerede aşılanır?"),
  ("Toen we hier kwamen, vroegen ze naar Deniz' vaccinaties uit Turkije.", "Buraya geldiğimizde Deniz'in Türkiye'deki aşılarını sordular.", "Waarnaar vroegen ze?", "Neyi sordular?"),
  ("Can krijgt dit jaar nog één prik.", "Can bu yıl bir aşı daha olacak.", "Wat krijgt Can nog?", "Can ne olacak?")),
S(("Een virus verspreidt zich snel op scholen.", "Bir virüs okullarda hızla yayılır.", "Waar verspreidt een virus zich snel?", "Virüs nerede hızla yayılır?"),
  ("In Can's klas waren vorige week acht kinderen ziek.", "Geçen hafta Can'ın sınıfında sekiz çocuk hastaydı.", "Hoeveel kinderen waren ziek?", "Kaç çocuk hastaydı?"),
  ("De juf zal vaker de ramen openzetten.", "Öğretmen camları daha sık açacak.", "Wat zal de juf vaker doen?", "Öğretmen neyi daha sık yapacak?")),
S(("Was je handen vaak en nies in je elleboog.", "Ellerini sık yıka ve dirseğinin içine hapşır.", "Waarin moet je niezen?", "Nereye hapşırmalısın?"),
  ("Henk leerde dat vroeger op het schip.", "Henk bunu eskiden gemide öğrendi.", "Waar leerde Henk dat?", "Henk bunu nerede öğrendi?"),
  ("Hij zal het Can laten zien.", "Bunu Can'a gösterecek.", "Aan wie zal hij het laten zien?", "Bunu kime gösterecek?")),
]))
B.append(("Evde güvenlik: {de rookmelder}, {de koolmonoxide}, {de brandblusser}", W("""
de rookmelder = duman dedektörü
de koolmonoxide = karbonmonoksit
de koolmonoxidemelder = karbonmonoksit dedektörü
de brandblusser = yangın söndürücü
de blusdeken = yangın battaniyesi
de cv-ketel = kombi
het vluchtplan = kaçış planı
afgaan = (alarm) çalmak
de batterij = pil
"""), [
S(("In elk huis moet op elke verdieping een rookmelder hangen.", "Her evde her katta bir duman dedektörü olmalı.", "Waar moet een rookmelder hangen?", "Duman dedektörü nerede olmalı?"),
  ("Henk hing er vorig jaar drie op bij Karim.", "Henk geçen yıl Karim'lerde üç tane taktı.", "Hoeveel hing Henk er op?", "Henk kaç tane taktı?"),
  ("Hij zal ze elke maand testen.", "Onları her ay test edecek.", "Hoe vaak zal hij ze testen?", "Onları ne sıklıkla test edecek?")),
S(("De rookmelder gaat af als mama vis bakt.", "Annem balık kızartınca duman dedektörü çalıyor.", "Wanneer gaat de rookmelder af?", "Duman dedektörü ne zaman çalıyor?"),
  ("Gisteren haalde papa uit boosheid de batterij eruit.", "Dün babam sinirlenip pilini çıkardı.", "Wat deed papa gisteren?", "Babam dün ne yaptı?"),
  ("Vanavond doet hij hem er weer in, beloofd.", "Bu akşam geri takacak, söz.", "Wat doet hij vanavond?", "Bu akşam ne yapacak?")),
S(("Koolmonoxide ruik je niet, maar het is gevaarlijk.", "Karbonmonoksidin kokusu yoktur ama tehlikelidir.", "Kun je koolmonoxide ruiken?", "Karbonmonoksidi koklayabilir misin?"),
  ("Vorige winter werd een gezin in Utrecht ziek door de cv-ketel.", "Geçen kış Utrecht'te bir aile kombi yüzünden zehirlendi.", "Waardoor werd het gezin ziek?", "Aile neden zehirlendi?"),
  ("De verhuurder zal een koolmonoxidemelder ophangen.", "Ev sahibi bir karbonmonoksit dedektörü takacak.", "Wat zal de verhuurder doen?", "Ev sahibi ne yapacak?")),
S(("Gooi nooit water op een pan met brandende olie.", "Yanan yağlı tencereye asla su dökme.", "Wat moet je nooit doen?", "Asla ne yapmamalısın?"),
  ("Op televisie zag Deniz wat er dan gebeurt: een grote vlam.", "Deniz televizyonda o zaman ne olduğunu gördü: büyük bir alev.", "Wat zag Deniz?", "Deniz ne gördü?"),
  ("Mama koopt morgen een blusdeken voor de keuken.", "Annem yarın mutfak için bir yangın battaniyesi alacak.", "Wat koopt mama?", "Annem ne alacak?")),
S(("Een gezin heeft een vluchtplan nodig.", "Bir ailenin kaçış planına ihtiyacı var.", "Wat heeft een gezin nodig?", "Bir ailenin neye ihtiyacı var?"),
  ("De brandweer kwam vorige week op school vertellen hoe dat werkt.", "İtfaiye geçen hafta okula bunun nasıl işlediğini anlatmaya geldi.", "Wie kwam op school?", "Okula kim geldi?"),
  ("Zaterdag oefent de familie het samen.", "Cumartesi aile bunu birlikte prova edecek.", "Wat doet de familie zaterdag?", "Aile cumartesi ne yapacak?")),
S(("Bij brand: eruit, deur dicht, 112 bellen.", "Yangında: dışarı çık, kapıyı kapat, 112'yi ara.", "Wat doe je bij brand?", "Yangında ne yaparsın?"),
  ("Can riep het gisteren de hele dag door het huis.", "Can dün bütün gün bunu evin içinde bağırdı.", "Wat deed Can gisteren?", "Can dün ne yaptı?"),
  ("Hij zal het nooit meer vergeten.", "Bunu bir daha asla unutmayacak.", "Zal hij het vergeten?", "Bunu unutacak mı?")),
]))
B.append(("Yetişkin arkadaşlıkları: {afspreken}, {de agenda}, {we moeten echt eens}", W("""
de agenda = ajanda
afspreken = buluşmak için sözleşmek
we moeten echt eens afspreken = gerçekten bir ara buluşmalıyız
uitnodigen = davet etmek
een datum prikken = tarih belirlemek
de vriendschap = arkadaşlık
langskomen = uğramak
onaangekondigd = haber vermeden
afzeggen = iptal etmek
"""), [
S(("In Nederland spreek je af voordat je langskomt.", "Hollanda'da uğramadan önce sözleşirsin.", "Wat doe je voordat je langskomt?", "Uğramadan önce ne yaparsın?"),
  ("In het begin stond Murat onaangekondigd voor Brams deur.", "Başlarda Murat haber vermeden Bram'ın kapısında belirdi.", "Wat deed Murat in het begin?", "Murat başlarda ne yaptı?"),
  ("Nu stuurt hij altijd eerst een appje.", "Şimdi hep önce bir mesaj atıyor.", "Wat doet hij nu eerst?", "Şimdi önce ne yapıyor?")),
S(("'We moeten echt eens afspreken' betekent niet altijd dat het gebeurt.", "'Gerçekten bir ara buluşmalıyız' her zaman olacağı anlamına gelmez.", "Gebeurt het altijd?", "Her zaman oluyor mu?"),
  ("Murat wachtte een jaar op een uitnodiging van een collega.", "Murat bir iş arkadaşından bir yıl davet bekledi.", "Waarop wachtte Murat?", "Murat neyi bekledi?"),
  ("Voortaan prikt hij zelf meteen een datum.", "Bundan sonra kendisi hemen bir tarih belirleyecek.", "Wat doet hij voortaan?", "Bundan sonra ne yapacak?")),
S(("Bram kijkt in zijn agenda. \"Over drie weken kan ik.\"", "Bram ajandasına bakıyor. \"Üç hafta sonra olur.\"", "Wanneer kan Bram?", "Bram ne zaman müsait?"),
  ("Elif lachte de eerste keer: \"Drie weken voor een kop koffie?\"", "Elif ilk seferinde güldü: \"Bir fincan kahve için üç hafta mı?\"", "Waarom lachte Elif?", "Elif neden güldü?"),
  ("Inmiddels heeft ze zelf ook een volle agenda.", "Artık kendisinin de dolu bir ajandası var.", "Wat heeft ze inmiddels?", "Artık neyi var?")),
S(("Wie afzegt, laat het op tijd weten.", "İptal eden zamanında haber verir.", "Wat doe je als je afzegt?", "İptal edersen ne yaparsın?"),
  ("Lotte's moeder zei vorige week een uur van tevoren af.", "Lotte'nin annesi geçen hafta bir saat önceden iptal etti.", "Wanneer zei ze af?", "Ne zaman iptal etti?"),
  ("Ze zal de volgende keer koken om het goed te maken.", "Gönlünü almak için bir dahaki sefere yemek yapacak.", "Wat zal ze de volgende keer doen?", "Bir dahaki sefere ne yapacak?")),
S(("Een echte vriendschap groeit langzaam.", "Gerçek bir arkadaşlık yavaş büyür.", "Hoe groeit een echte vriendschap?", "Gerçek arkadaşlık nasıl büyür?"),
  ("Het duurde drie jaar voordat Henk 'je' zei tegen Murat.", "Henk'in Murat'a 'sen' demesi üç yıl sürdü.", "Hoe lang duurde het?", "Ne kadar sürdü?"),
  ("Nu zijn ze vrienden voor het leven.", "Artık ömür boyu arkadaşlar.", "Wat zijn ze nu?", "Şimdi ne oldular?")),
S(("Turkse gastvrijheid en Nederlandse agenda's passen soms niet bij elkaar.", "Türk misafirperverliği ile Hollanda ajandaları bazen birbirine uymuyor.", "Wat past soms niet bij elkaar?", "Ne bazen birbirine uymuyor?"),
  ("Op het Suikerfeest kwamen er ineens twintig gasten.", "Şeker Bayramı'nda birden yirmi misafir geldi.", "Hoeveel gasten kwamen er?", "Kaç misafir geldi?"),
  ("Volgend jaar nodigen ze de Nederlandse buren ook uit, met een datum.", "Gelecek yıl Hollandalı komşuları da, tarih vererek, davet edecekler.", "Wie nodigen ze ook uit?", "Kimi de davet edecekler?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 404
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=405):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[404:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
