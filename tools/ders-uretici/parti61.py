import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Haber kalıpları: {men}, {er is sprake van}, {bevestigen}", W("""
men = insanlar, -ılır (genel özne)
er is sprake van = -den söz ediliyor, söz konusu
het betreft = söz konusu olan, ilgili olan
bevestigen = doğrulamak
ontkennen = inkâr etmek
laten weten = bildirmek
naar verluidt = söylendiğine göre
ter plaatse = olay yerinde
aldus = (alıntıdan sonra) diyor, dedi
de woordvoerder = sözcü
"""), [
S(("Men verwacht dat de prijzen stijgen.", "Fiyatların artması bekleniyor.", "Wat verwacht men?", "Ne bekleniyor?"),
  ("Men dacht vroeger dat de aarde plat was.", "Eskiden dünyanın düz olduğu sanılırdı.", "Wat dacht men vroeger?", "Eskiden ne sanılırdı?"),
  ("Men zal het pas later weten.", "Bu ancak sonra bilinecek.", "Wanneer zal men het weten?", "Bu ne zaman bilinecek?")),
S(("Er is sprake van een groot lek.", "Büyük bir sızıntıdan söz ediliyor.", "Waarvan is er sprake?", "Neden söz ediliyor?"),
  ("Er was geen sprake van opzet.", "Kasıt söz konusu değildi.", "Was er sprake van opzet?", "Kasıt söz konusu muydu?"),
  ("Van een oplossing zal voorlopig geen sprake zijn.", "Şimdilik bir çözüm söz konusu olmayacak.", "Komt er snel een oplossing?", "Yakında çözüm gelecek mi?")),
S(("De politie bevestigt dat er twee gewonden zijn.", "Polis iki yaralı olduğunu doğruluyor.", "Wat bevestigt de politie?", "Polis neyi doğruluyor?"),
  ("De minister ontkende het bericht.", "Bakan haberi yalanladı.", "Wat deed de minister?", "Bakan ne yaptı?"),
  ("Het bedrijf laat morgen meer weten.", "Şirket yarın daha fazla bilgi verecek.", "Wanneer laat het bedrijf meer weten?", "Şirket ne zaman bilgi verecek?")),
S(("De brandweer is ter plaatse.", "İtfaiye olay yerinde.", "Wie is ter plaatse?", "Olay yerinde kim var?"),
  ("Een verslaggever was snel ter plaatse.", "Bir muhabir hızla olay yerine geldi.", "Wie was snel ter plaatse?", "Olay yerine kim hızla geldi?"),
  ("Er komen straks meer hulpdiensten ter plaatse.", "Birazdan olay yerine daha çok acil ekip gelecek.", "Wat komt er straks?", "Birazdan ne gelecek?")),
S(("Het betreft een man van veertig jaar.", "Söz konusu kişi kırk yaşında bir adam.", "Wie betreft het?", "Söz konusu kim?"),
  ("Naar verluidt werd hij vorige week ontslagen.", "Söylendiğine göre geçen hafta işten çıkarıldı.", "Wat gebeurde er naar verluidt?", "Söylendiğine göre ne oldu?"),
  ("De rechter zal volgende maand uitspraak doen.", "Hâkim gelecek ay karar verecek.", "Wanneer doet de rechter uitspraak?", "Hâkim ne zaman karar verecek?")),
S(("\"We doen er alles aan,\" aldus een woordvoerder.", "\"Elimizden geleni yapıyoruz,\" dedi bir sözcü.", "Wie zei dat?", "Bunu kim söyledi?"),
  ("De woordvoerder wilde verder niets kwijt.", "Sözcü daha fazla bir şey söylemek istemedi.", "Wat wilde de woordvoerder niet?", "Sözcü ne istemedi?"),
  ("Later vandaag volgt een persconferentie.", "Bugün daha sonra bir basın toplantısı yapılacak.", "Wat volgt er later vandaag?", "Bugün daha sonra ne olacak?")),
]))
B.append(("Dünya haberleri: {de Verenigde Staten}, {de sancties}", W("""
de Verenigde Staten = Amerika Birleşik Devletleri
Russisch = Rus
Brits = İngiliz
Chinees = Çinli
de Europese Unie = Avrupa Birliği
de NAVO = NATO
de sancties = yaptırımlar
de steun = destek
het staakt-het-vuren = ateşkes
de vluchtelingen = mülteciler
de grens = sınır
onderhandelen = müzakere etmek
"""), [
S(("De Europese Unie neemt nieuwe sancties.", "Avrupa Birliği yeni yaptırımlar uyguluyor.", "Wat neemt de EU?", "AB ne yapıyor?"),
  ("Vorig jaar namen de Verenigde Staten ook maatregelen.", "Geçen yıl ABD de önlemler aldı.", "Wat deden de Verenigde Staten vorig jaar?", "ABD geçen yıl ne yaptı?"),
  ("De sancties gaan volgende maand in.", "Yaptırımlar gelecek ay başlayacak.", "Wanneer gaan de sancties in?", "Yaptırımlar ne zaman başlayacak?")),
S(("De Russische president spreekt vandaag.", "Rus devlet başkanı bugün konuşuyor.", "Wie spreekt er vandaag?", "Bugün kim konuşuyor?"),
  ("De Britse premier reisde gisteren naar Brussel.", "İngiltere başbakanı dün Brüksel'e gitti.", "Waar reisde de Britse premier naartoe?", "İngiltere başbakanı nereye gitti?"),
  ("De Chinese minister komt volgende week naar Den Haag.", "Çin bakanı gelecek hafta Lahey'e gelecek.", "Wie komt er naar Den Haag?", "Lahey'e kim gelecek?")),
S(("De landen onderhandelen over een staakt-het-vuren.", "Ülkeler ateşkes için müzakere ediyor.", "Waarover onderhandelen ze?", "Ne için müzakere ediyorlar?"),
  ("Het vorige staakt-het-vuren hield maar drie dagen.", "Önceki ateşkes sadece üç gün sürdü.", "Hoe lang hield het vorige?", "Öncekisi ne kadar sürdü?"),
  ("Morgen gaan de gesprekken verder.", "Görüşmeler yarın devam edecek.", "Wanneer gaan de gesprekken verder?", "Görüşmeler ne zaman devam edecek?")),
S(("Nederland geeft steun aan de getroffen landen.", "Hollanda etkilenen ülkelere destek veriyor.", "Wat geeft Nederland?", "Hollanda ne veriyor?"),
  ("De NAVO kwam bijeen in Brussel.", "NATO Brüksel'de toplandı.", "Waar kwam de NAVO bijeen?", "NATO nerede toplandı?"),
  ("De ministers zullen een gezamenlijke verklaring geven.", "Bakanlar ortak bir açıklama yapacak.", "Wat zullen de ministers geven?", "Bakanlar ne yapacak?")),
S(("Duizenden vluchtelingen staan aan de grens.", "Binlerce mülteci sınırda bekliyor.", "Wie staan er aan de grens?", "Sınırda kimler var?"),
  ("Turkije ving miljoenen vluchtelingen op.", "Türkiye milyonlarca mülteciyi kabul etti.", "Wat deed Turkije?", "Türkiye ne yaptı?"),
  ("De grens gaat misschien morgen open.", "Sınır belki yarın açılacak.", "Wanneer gaat de grens misschien open?", "Sınır belki ne zaman açılacak?")),
S(("Papa kijkt elke avond naar het journaal.", "Babam her akşam haberleri izliyor.", "Waarnaar kijkt papa?", "Babası neyi izliyor?"),
  ("Eerst begreep hij bijna niets.", "Önce neredeyse hiçbir şey anlamıyordu.", "Wat begreep hij eerst?", "Önce ne anlıyordu?"),
  ("Over een jaar zal hij alles begrijpen.", "Bir yıl sonra her şeyi anlayacak.", "Wat zal hij over een jaar begrijpen?", "Bir yıl sonra neyi anlayacak?")),
]))
B.append(("Sağlık haberleri: {het virus}, {het vaccin}", W("""
het virus = virüs
de besmetting = bulaş, enfeksiyon
besmettelijk = bulaşıcı
het vaccin = aşı
zich laten vaccineren = aşı olmak
de griep = grip
het RIVM = Hollanda halk sağlığı enstitüsü
de zorg = sağlık hizmeti
de wachtlijst = bekleme listesi
het tekort = eksiklik, açık
"""), [
S(("Het aantal besmettingen stijgt.", "Bulaş sayısı artıyor.", "Wat stijgt?", "Ne artıyor?"),
  ("Vorige week waren er nog weinig besmettingen.", "Geçen hafta hâlâ az bulaş vardı.", "Hoeveel besmettingen waren er vorige week?", "Geçen hafta kaç bulaş vardı?"),
  ("Het RIVM verwacht dat het aantal daalt.", "Halk sağlığı enstitüsü sayının düşeceğini bekliyor.", "Wat verwacht het RIVM?", "Enstitü ne bekliyor?")),
S(("Het virus is erg besmettelijk.", "Virüs çok bulaşıcı.", "Hoe is het virus?", "Virüs nasıl?"),
  ("Op Cans school werden tien kinderen ziek.", "Can'ın okulunda on çocuk hastalandı.", "Hoeveel kinderen werden ziek?", "Kaç çocuk hastalandı?"),
  ("De school gaat de klaslokalen beter luchten.", "Okul sınıfları daha iyi havalandıracak.", "Wat gaat de school doen?", "Okul ne yapacak?")),
S(("Opa laat zich vaccineren tegen de griep.", "Dede grip aşısı oluyor.", "Waartegen laat opa zich vaccineren?", "Dede neye karşı aşı oluyor?"),
  ("Hij kreeg een brief van de huisarts.", "Aile hekiminden bir mektup aldı.", "Wat kreeg hij?", "Ne aldı?"),
  ("Volgende week krijgt hij de prik.", "Gelecek hafta aşıyı olacak.", "Wanneer krijgt hij de prik?", "Aşıyı ne zaman olacak?")),
S(("Er is een tekort aan verpleegkundigen.", "Hemşire açığı var.", "Waaraan is er een tekort?", "Neyin açığı var?"),
  ("Het ziekenhuis moest operaties uitstellen.", "Hastane ameliyatları ertelemek zorunda kaldı.", "Wat moest het ziekenhuis doen?", "Hastane ne yapmak zorunda kaldı?"),
  ("De regering gaat meer geld in de zorg steken.", "Hükümet sağlığa daha çok para yatıracak.", "Wat gaat de regering doen?", "Hükümet ne yapacak?")),
S(("De wachtlijsten worden langer.", "Bekleme listeleri uzuyor.", "Wat wordt langer?", "Ne uzuyor?"),
  ("Henk wachtte vier maanden op een nieuwe heup.", "Henk yeni bir kalça için dört ay bekledi.", "Hoe lang wachtte Henk?", "Henk ne kadar bekledi?"),
  ("Volgens de minister worden ze volgend jaar korter.", "Bakana göre seneye kısalacaklar.", "Wat zegt de minister?", "Bakan ne diyor?")),
S(("Blijf thuis als je koorts hebt.", "Ateşin varsa evde kal.", "Wat moet je doen als je koorts hebt?", "Ateşin varsa ne yapmalısın?"),
  ("Iedereen moest toen afstand houden.", "O zaman herkes mesafe tutmak zorundaydı.", "Wat moest iedereen toen doen?", "O zaman herkes ne yapmak zorundaydı?"),
  ("Hopelijk hoeft dat nooit meer.", "Umarım bir daha asla gerekmez.", "Wat hoopt mama?", "Annesi ne umuyor?")),
]))
B.append(("Konuşma dili 1: {hè}, {toch}, {nou}, {hoor}", W("""
hè = değil mi? / ha?
toch = değil mi (onay), yine de
nou = eh, şey, peki
joh = be, yahu (samimi)
hoor = (yumuşatıcı) yani, işte
zeg = baksana, hey
even = bir saniye, şöyle bir
maar = (emirde yumuşatma) haydi
wel = (vurgu) aslında, öyle
"""), [
S(("Mooi weer, hè?", "Güzel hava, değil mi?", "Wat zegt Henk over het weer?", "Henk hava hakkında ne diyor?"),
  ("Dat was een lange dag, hè?", "Uzun bir gündü, değil mi?", "Hoe was de dag?", "Gün nasıldı?"),
  ("Morgen wordt het weer warm, hè?", "Yarın yine sıcak olacak, değil mi?", "Hoe wordt het morgen?", "Yarın nasıl olacak?")),
S(("Je komt toch ook?", "Sen de geliyorsun, değil mi?", "Wat vraagt Lotte?", "Lotte ne soruyor?"),
  ("Ik had het je toch gezegd!", "Sana söylemiştim ya!", "Wat had mama gezegd?", "Annesi ne demişti?"),
  ("Het komt toch wel goed.", "Nasılsa düzelecek.", "Wat denkt papa?", "Babası ne düşünüyor?")),
S(("Nou, ik weet het niet.", "Şey, bilmiyorum.", "Weet hij het?", "Biliyor mu?"),
  ("Nou, dat viel tegen!", "Eh, o hayal kırıklığıydı!", "Hoe was het?", "Nasıldı?"),
  ("Nou, we zien wel.", "Peki, bakarız.", "Wat zegt hij?", "Ne diyor?")),
S(("Doe maar rustig aan, joh.", "Acele etme be.", "Wat zegt Henk?", "Henk ne diyor?"),
  ("Joh, dat was echt niet nodig!", "Yahu, gerçekten gerek yoktu!", "Wat zei de buurvrouw?", "Komşu kadın ne dedi?"),
  ("Joh, dat gaat je heus wel lukken.", "Be, başaracaksın merak etme.", "Wat zegt hij?", "Ne diyor?")),
S(("Het is goed, hoor.", "Tamam, sorun yok.", "Is het goed?", "Sorun var mı?"),
  ("Ik vond het heel lekker, hoor.", "Bence çok lezzetliydi, gerçekten.", "Vond ze het lekker?", "Lezzetli buldu mu?"),
  ("Ik kom zo, hoor.", "Hemen geliyorum, tamam mı.", "Wanneer komt ze?", "Ne zaman geliyor?")),
S(("Zeg, weet jij waar mijn sleutels zijn?", "Baksana, anahtarlarım nerede biliyor musun?", "Wat zoekt papa?", "Babası ne arıyor?"),
  ("Kom even kijken!", "Bir gel bak!", "Wat vraagt Can?", "Can ne istiyor?"),
  ("Ga maar zitten, ik pak even koffie.", "Haydi otur, ben bir kahve alayım.", "Wat gaat ze pakken?", "Ne alacak?")),
]))
B.append(("Konuşma dili 2: {snap je}, {zeg maar}, {gewoon}", W("""
snap je? = anlıyor musun?
weet je = biliyor musun, hani
bedoel je = demek istiyorsun
zeg maar = yani, diyelim ki
gewoon = sadece, düpedüz
echt = gerçekten
best = epey, oldukça; olur
eigenlijk = aslında
ofzo = falan
nogal = epey, bayağı
"""), [
S(("Ik ben moe, snap je?", "Yorgunum, anlıyor musun?", "Wat zegt Noor?", "Noor ne diyor?"),
  ("Weet je, ik had er eigenlijk geen zin in.", "Biliyor musun, aslında hiç canım istemiyordu.", "Had ze er zin in?", "Canı istiyor muydu?"),
  ("Snap je wat ik bedoel?", "Ne demek istediğimi anlıyor musun?", "Wat vraagt ze?", "Ne soruyor?")),
S(("Bedoel je die blauwe auto?", "O mavi arabayı mı demek istiyorsun?", "Welke auto bedoelt hij?", "Hangi arabayı kastediyor?"),
  ("Ik bedoelde het niet zo.", "Öyle demek istemedim.", "Bedoelde hij het zo?", "Öyle mi demek istedi?"),
  ("Ik zal het anders uitleggen.", "Başka türlü açıklayacağım.", "Wat zal hij doen?", "Ne yapacak?")),
S(("Het is zeg maar een soort winkel.", "Yani bir çeşit dükkân gibi.", "Wat is het?", "Ne bu?"),
  ("Hij was zeg maar de baas.", "Diyelim ki patron oydu.", "Wie was hij?", "O kimdi?"),
  ("Ik kom zeg maar om acht uur.", "Diyelim ki saat sekizde gelirim.", "Hoe laat komt hij?", "Saat kaçta gelecek?")),
S(("Ik doe het gewoon.", "Düpedüz yapıyorum işte.", "Wat doet ze?", "Ne yapıyor?"),
  ("Het was echt heel leuk.", "Gerçekten çok eğlenceliydi.", "Hoe was het?", "Nasıldı?"),
  ("Dat wordt best druk.", "Bu epey kalabalık olacak.", "Hoe wordt het?", "Nasıl olacak?")),
S(("Zullen we iets drinken ofzo?", "Bir şey içelim mi falan?", "Wat stelt Daan voor?", "Daan ne öneriyor?"),
  ("Het was nogal duur.", "Bayağı pahalıydı.", "Hoe duur was het?", "Ne kadar pahalıydı?"),
  ("Mag ik je fiets lenen? Ja hoor, best.", "Bisikletini ödünç alabilir miyim? Tabii, olur.", "Mag hij de fiets lenen?", "Bisikleti ödünç alabilir mi?")),
S(("Eigenlijk wilde ik thuisblijven.", "Aslında evde kalmak istiyordum.", "Wat wilde ze eigenlijk?", "Aslında ne istiyordu?"),
  ("Eigenlijk was het best gezellig.", "Aslında epey keyifliydi.", "Hoe was het eigenlijk?", "Aslında nasıldı?"),
  ("Volgende keer ga ik gewoon weer mee.", "Gelecek sefer yine giderim işte.", "Wat doet ze volgende keer?", "Gelecek sefer ne yapacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 314
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=315):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[314:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
