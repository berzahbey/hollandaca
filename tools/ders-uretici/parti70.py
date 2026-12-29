import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Emeklilik: {het pensioen}, {de AOW}", W("""
het pensioen = emekli maaşı, emeklilik
met pensioen gaan = emekli olmak
de AOW = devlet emekli maaşı
de AOW-leeftijd = emeklilik yaşı
gepensioneerd = emekli
opbouwen = biriktirmek, oluşturmak
het pensioenfonds = emeklilik fonu
de werkgever = işveren
stoppen met werken = çalışmayı bırakmak
"""), [
S(("In Nederland krijg je AOW vanaf ongeveer zevenenzestig jaar.", "Hollanda'da yaklaşık altmış yedi yaşından itibaren devlet emekli maaşı alırsın.", "Vanaf wanneer krijg je AOW?", "Devlet emekli maaşını ne zamandan itibaren alırsın?"),
  ("Vroeger lag de AOW-leeftijd op vijfenzestig.", "Eskiden emeklilik yaşı altmış beşti.", "Waar lag de AOW-leeftijd vroeger?", "Emeklilik yaşı eskiden kaçtı?"),
  ("Voor jongeren wordt die leeftijd waarschijnlijk nog hoger.", "Gençler için o yaş muhtemelen daha da yükselecek.", "Wat gebeurt er voor jongeren?", "Gençler için ne olacak?")),
S(("Je bouwt elk jaar dat je hier woont een stukje AOW op.", "Burada yaşadığın her yıl devlet emekli maaşından bir parça biriktirirsin.", "Wat bouw je elk jaar op?", "Her yıl ne biriktirirsin?"),
  ("Papa kwam pas op zijn vijfendertigste naar Nederland.", "Babam Hollanda'ya ancak otuz beş yaşında geldi.", "Wanneer kwam papa naar Nederland?", "Babam Hollanda'ya ne zaman geldi?"),
  ("Daarom krijgt hij later geen volledige AOW.", "Bu yüzden ileride tam devlet emekli maaşı almayacak.", "Wat krijgt hij later niet?", "İleride neyi almayacak?")),
S(("Via de werkgever bouw je ook pensioen op.", "İşveren üzerinden de emeklilik birikimi yaparsın.", "Hoe bouw je ook pensioen op?", "Başka nasıl birikim yaparsın?"),
  ("Papa keek gisteren voor het eerst op de pensioenwebsite.", "Babam dün ilk kez emeklilik sitesine baktı.", "Waar keek papa gisteren?", "Babam dün nereye baktı?"),
  ("Hij gaat extra sparen voor later.", "İleriye yönelik ekstra birikim yapacak.", "Wat gaat hij doen?", "Ne yapacak?")),
S(("Henk is al vijftien jaar met pensioen.", "Henk on beş yıldır emekli.", "Hoe lang is Henk met pensioen?", "Henk kaç yıldır emekli?"),
  ("Hij stopte op zijn vijfenzestigste met varen.", "Altmış beş yaşında denize açılmayı bıraktı.", "Wanneer stopte hij met varen?", "Ne zaman denize açılmayı bıraktı?"),
  ("Hij zegt dat hij nooit zal stoppen met klussen.", "Tamir işlerini asla bırakmayacağını söylüyor.", "Waarmee zal hij nooit stoppen?", "Neyi asla bırakmayacak?")),
S(("Bram telt de jaren af tot zijn pensioen.", "Bram emekliliğine kadar yılları sayıyor.", "Wat telt Bram af?", "Bram neyi sayıyor?"),
  ("Vorig jaar dacht hij nog aan eerder stoppen.", "Geçen yıl daha erken bırakmayı düşünüyordu.", "Waaraan dacht hij vorig jaar?", "Geçen yıl neyi düşünüyordu?"),
  ("Nu blijft hij tot de AOW-leeftijd werken.", "Şimdi emeklilik yaşına kadar çalışmaya devam edecek.", "Tot wanneer blijft hij werken?", "Ne zamana kadar çalışacak?")),
S(("In Turkije gaan mensen vaak eerder met pensioen.", "Türkiye'de insanlar sık sık daha erken emekli oluyor.", "Wanneer gaan mensen in Turkije met pensioen?", "Türkiye'de insanlar ne zaman emekli oluyor?"),
  ("Papa's vader stopte al op zijn vijftigste.", "Babamın babası elli yaşında bıraktı.", "Wanneer stopte papa's vader?", "Babamın babası ne zaman bıraktı?"),
  ("Maar op de boerderij zal hij altijd blijven helpen.", "Ama çiftlikte hep yardım etmeye devam edecek.", "Waar zal hij blijven helpen?", "Nerede yardım etmeye devam edecek?")),
]))
B.append(("Bilim haberleri: {het onderzoek}, {de wetenschappers}", W("""
het onderzoek = araştırma
de onderzoeker = araştırmacı
de wetenschapper = bilim insanı
uit onderzoek blijkt = araştırmaya göre, araştırma gösteriyor ki
aantonen = kanıtlamak, göstermek
de proef = deney
het resultaat = sonuç
de ontdekking = keşif
de universiteit = üniversite
"""), [
S(("Uit onderzoek blijkt dat kinderen te weinig bewegen.", "Araştırmaya göre çocuklar çok az hareket ediyor.", "Wat blijkt uit onderzoek?", "Araştırma ne gösteriyor?"),
  ("Tien jaar geleden bewogen kinderen nog veel meer.", "On yıl önce çocuklar çok daha fazla hareket ediyordu.", "Hoe was het tien jaar geleden?", "On yıl önce nasıldı?"),
  ("Scholen gaan daarom elke dag een kwartier extra sporten.", "Okullar bu yüzden her gün on beş dakika ekstra spor yapacak.", "Wat gaan scholen doen?", "Okullar ne yapacak?")),
S(("Wetenschappers in Utrecht doen onderzoek naar slaap.", "Utrecht'teki bilim insanları uyku üzerine araştırma yapıyor.", "Waarnaar doen ze onderzoek?", "Ne üzerine araştırma yapıyorlar?"),
  ("Ze volgden een jaar lang honderd gezinnen.", "Bir yıl boyunca yüz aileyi takip ettiler.", "Wie volgden ze?", "Kimi takip ettiler?"),
  ("De resultaten verschijnen volgend voorjaar.", "Sonuçlar gelecek bahar yayımlanacak.", "Wanneer verschijnen de resultaten?", "Sonuçlar ne zaman yayımlanacak?")),
S(("Dit onderzoek toont aan dat tweetalige kinderen flexibel denken.", "Bu araştırma iki dilli çocukların esnek düşündüğünü gösteriyor.", "Wat toont het onderzoek aan?", "Araştırma neyi gösteriyor?"),
  ("Mama las het artikel gisteren aan papa voor.", "Annem makaleyi dün babama okudu.", "Wat deed mama gisteren?", "Annem dün ne yaptı?"),
  ("Ze blijven thuis gewoon Turks praten.", "Evde Türkçe konuşmaya devam edecekler.", "Wat blijven ze thuis doen?", "Evde ne yapmaya devam edecekler?")),
S(("Onderzoekers ontdekken een nieuw soort vlinder.", "Araştırmacılar yeni bir kelebek türü keşfediyor.", "Wat ontdekken ze?", "Ne keşfediyorlar?"),
  ("De ontdekking werd gedaan in een Nederlandse tuin.", "Keşif bir Hollanda bahçesinde yapıldı.", "Waar werd de ontdekking gedaan?", "Keşif nerede yapıldı?"),
  ("Deniz zal er een spreekbeurt over houden.", "Deniz bunun hakkında bir sunum yapacak.", "Wat zal Deniz doen?", "Deniz ne yapacak?")),
S(("Eén onderzoek bewijst nog niet alles.", "Tek bir araştırma henüz her şeyi kanıtlamaz.", "Bewijst één onderzoek alles?", "Tek bir araştırma her şeyi kanıtlar mı?"),
  ("Vorig jaar zeiden onderzoekers precies het omgekeerde.", "Geçen yıl araştırmacılar tam tersini söyledi.", "Wat zeiden ze vorig jaar?", "Geçen yıl ne söylediler?"),
  ("Er zal nog meer onderzoek nodig zijn.", "Daha fazla araştırma gerekecek.", "Wat zal er nodig zijn?", "Ne gerekecek?")),
S(("De universiteit zoekt vrijwilligers voor een proef.", "Üniversite bir deney için gönüllü arıyor.", "Wat zoekt de universiteit?", "Üniversite ne arıyor?"),
  ("Ruben deed vorig jaar mee aan een proef over koffie.", "Ruben geçen yıl kahve üzerine bir deneye katıldı.", "Waaraan deed Ruben mee?", "Ruben neye katıldı?"),
  ("Hij krijgt de resultaten binnenkort per mail.", "Sonuçları yakında e-postayla alacak.", "Hoe krijgt hij de resultaten?", "Sonuçları nasıl alacak?")),
]))
B.append(("Doktorda ileri: {doorverwijzen}, {de specialist}, {de wachtlijst}", W("""
doorverwijzen = sevk etmek
de verwijzing = sevk
de specialist = uzman doktor
de wachtlijst = bekleme listesi
het consult = muayene
de uitslag = (test) sonucu
het bloedonderzoek = kan tahlili
de klachten = şikâyetler
het eigen risico = sağlık sigortasında kendi payın
"""), [
S(("Voor een specialist heb je een verwijzing van de huisarts nodig.", "Uzman doktor için aile hekiminden sevk gerekiyor.", "Wat heb je nodig voor een specialist?", "Uzman doktor için neye ihtiyacın var?"),
  ("In Turkije ging oma vroeger meteen naar de specialist.", "Türkiye'de anneannem eskiden doğrudan uzmana giderdi.", "Waar ging oma vroeger meteen naartoe?", "Anneannem eskiden doğrudan nereye giderdi?"),
  ("De huisarts zal je doorverwijzen als het nodig is.", "Gerekirse aile hekimi seni sevk edecek.", "Wat zal de huisarts doen?", "Aile hekimi ne yapacak?")),
S(("Ik heb al drie weken last van mijn knie.", "Üç haftadır dizim ağrıyor.", "Waar heeft hij last van?", "Neresi ağrıyor?"),
  ("Ik stootte hem tijdens het voetballen.", "Futbol oynarken çarptım.", "Wanneer stootte hij zijn knie?", "Dizini ne zaman çarptı?"),
  ("De huisarts verwijst me door naar de orthopeed.", "Aile hekimi beni ortopediye sevk edecek.", "Naar wie verwijst ze hem door?", "Onu kime sevk edecek?")),
S(("Er is een wachtlijst van acht weken.", "Sekiz haftalık bir bekleme listesi var.", "Hoe lang is de wachtlijst?", "Bekleme listesi ne kadar?"),
  ("Vorig jaar was het nog vier weken.", "Geçen yıl hâlâ dört haftaydı.", "Hoe lang was het vorig jaar?", "Geçen yıl ne kadardı?"),
  ("Als er iemand afzegt, bellen ze me eerder.", "Biri iptal ederse beni daha erken arayacaklar.", "Wanneer bellen ze eerder?", "Ne zaman daha erken arayacaklar?")),
S(("De dokter wil bloedonderzoek laten doen.", "Doktor kan tahlili yaptırmak istiyor.", "Wat wil de dokter?", "Doktor ne istiyor?"),
  ("Mama liet gisteren bloed prikken bij de prikpost.", "Annem dün kan alma noktasında kan verdi.", "Wat deed mama gisteren?", "Annem dün ne yaptı?"),
  ("Over drie dagen belt de assistente met de uitslag.", "Üç gün sonra asistan sonuçla arayacak.", "Wanneer belt de assistente?", "Asistan ne zaman arayacak?")),
S(("Het eerste deel van de rekening betaal je zelf: het eigen risico.", "Faturanın ilk kısmını kendin ödersin: kendi payın.", "Wat betaal je zelf?", "Neyi kendin ödersin?"),
  ("Papa schrok vorig jaar van een rekening van het ziekenhuis.", "Babam geçen yıl hastaneden gelen bir faturaya şaşırdı.", "Waarvan schrok papa?", "Babam neye şaşırdı?"),
  ("Dit jaar zal hij niet meer schrikken.", "Bu yıl artık şaşırmayacak.", "Zal hij dit jaar schrikken?", "Bu yıl şaşıracak mı?")),
S(("Schrijf je klachten op voordat je naar de dokter gaat.", "Doktora gitmeden önce şikâyetlerini yaz.", "Wat moet je opschrijven?", "Neyi yazmalısın?"),
  ("Opa vergat de vorige keer de helft te vertellen.", "Dedem geçen sefer yarısını anlatmayı unuttu.", "Wat vergat opa?", "Dedem neyi unuttu?"),
  ("Mama gaat volgende keer met hem mee.", "Annem gelecek sefer onunla gidecek.", "Wie gaat volgende keer mee?", "Gelecek sefer kim gidecek?")),
]))
B.append(("Belediyede söz hakkı: {de inspraak}, {de bewoners}", W("""
de inspraak = söz hakkı, görüş bildirme
de bewoner = sakin, oturan
de inspraakavond = halk toplantısı
het plan = plan
de bomen kappen = ağaçları kesmek
de bouwvergunning = inşaat izni
de wethouder = belediye meclis üyesi (yönetici)
het bezwaar = itiraz
de handtekening = imza
"""), [
S(("De gemeente wil twintig bomen in het park kappen.", "Belediye parktaki yirmi ağacı kesmek istiyor.", "Wat wil de gemeente?", "Belediye ne istiyor?"),
  ("Vorig jaar werden er ook al bomen gekapt bij de school.", "Geçen yıl okulun yanında da ağaçlar kesildi.", "Waar werden vorig jaar bomen gekapt?", "Geçen yıl nerede ağaç kesildi?"),
  ("Er komt een parkeerplaats voor in de plaats.", "Yerine bir otopark gelecek.", "Wat komt er in de plaats?", "Yerine ne gelecek?")),
S(("Bewoners mogen op de inspraakavond hun mening geven.", "Sakinler halk toplantısında görüşlerini söyleyebilir.", "Wat mogen bewoners doen?", "Sakinler ne yapabilir?"),
  ("Vorige week kwamen er tweehonderd mensen.", "Geçen hafta iki yüz kişi geldi.", "Hoeveel mensen kwamen er?", "Kaç kişi geldi?"),
  ("Volgende maand beslist de gemeenteraad.", "Gelecek ay belediye meclisi karar verecek.", "Wanneer beslist de gemeenteraad?", "Belediye meclisi ne zaman karar verecek?")),
S(("Henk spreekt namens de straat.", "Henk sokak adına konuşuyor.", "Namens wie spreekt Henk?", "Henk kimin adına konuşuyor?"),
  ("Hij schreef zijn toespraak gisteren op drie kaartjes.", "Konuşmasını dün üç küçük karta yazdı.", "Waarop schreef hij zijn toespraak?", "Konuşmasını neye yazdı?"),
  ("Murat zal achter hem staan voor steun.", "Murat destek için arkasında duracak.", "Waar zal Murat staan?", "Murat nerede duracak?")),
S(("Deniz verzamelt handtekeningen tegen het plan.", "Deniz plana karşı imza topluyor.", "Wat verzamelt Deniz?", "Deniz ne topluyor?"),
  ("Op één middag haalde ze honderd handtekeningen op.", "Bir öğleden sonrada yüz imza topladı.", "Hoeveel handtekeningen haalde ze op?", "Kaç imza topladı?"),
  ("Morgen brengt ze ze naar het stadhuis.", "Yarın onları belediye binasına götürecek.", "Waar brengt ze ze morgen naartoe?", "Yarın onları nereye götürecek?")),
S(("De wethouder luistert en maakt aantekeningen.", "Belediye yöneticisi dinliyor ve not alıyor.", "Wat doet de wethouder?", "Belediye yöneticisi ne yapıyor?"),
  ("Na de avond zei hij: 'Ik neem het mee.'", "Toplantıdan sonra 'Bunu dikkate alacağım' dedi.", "Wat zei hij na de avond?", "Toplantıdan sonra ne dedi?"),
  ("Of hij het plan echt aanpast, zullen we zien.", "Planı gerçekten değiştirip değiştirmeyeceğini göreceğiz.", "Wat zullen ze zien?", "Neyi görecekler?")),
S(("In Nederland kun je als bewoner veel invloed hebben.", "Hollanda'da sakin olarak çok etkili olabilirsin.", "Wat kun je als bewoner hebben?", "Sakin olarak neye sahip olabilirsin?"),
  ("Papa dacht eerst dat het geen zin had.", "Babam önce bunun bir anlamı olmadığını düşündü.", "Wat dacht papa eerst?", "Babam önce ne düşündü?"),
  ("Na deze avond gaat hij vaker naar zulke bijeenkomsten.", "Bu akşamdan sonra bu tür toplantılara daha sık gidecek.", "Wat gaat hij vaker doen?", "Ne yapmayı daha sık yapacak?")),
]))
B.append(("Uzun cümleleri çözmek: yan cümle + ana cümle", W("""
de zin = cümle
de hoofdzin = ana cümle
de bijzin = yan cümle
het onderwerp = özne
het werkwoord = fiil
achteraan = sonda
vooraan = başta
de komma = virgül
in stukjes knippen = parçalara bölmek
"""), [
S(("Omdat het regent, blijven we binnen.", "Yağmur yağdığı için içeride kalıyoruz.", "Waarom blijven ze binnen?", "Neden içeride kalıyorlar?"),
  ("Omdat het regende, bleven we gisteren binnen.", "Yağmur yağdığı için dün içeride kaldık.", "Waarom bleven ze gisteren binnen?", "Dün neden içeride kaldılar?"),
  ("Als het morgen regent, blijven we weer binnen.", "Yarın yağmur yağarsa yine içeride kalacağız.", "Wat doen ze als het morgen regent?", "Yarın yağmur yağarsa ne yapacaklar?")),
S(("Na de komma komt eerst het werkwoord: 'blijven we'.", "Virgülden sonra önce fiil gelir: 'kalıyoruz'.", "Wat komt er eerst na de komma?", "Virgülden sonra önce ne gelir?"),
  ("Papa zei eerst altijd 'we blijven' na de komma.", "Babam önce virgülden sonra hep 'we blijven' diyordu.", "Wat zei papa eerst?", "Babam önce ne diyordu?"),
  ("Met oefenen zal het vanzelf goed gaan.", "Alıştırmayla kendiliğinden düzelecek.", "Hoe zal het goed gaan?", "Nasıl düzelecek?")),
S(("De man die naast ons woont, heet Henk.", "Yanımızda oturan adamın adı Henk.", "Hoe heet de man die naast hen woont?", "Yanlarında oturan adamın adı ne?"),
  ("De man die naast ons woonde, verhuisde naar Zeeland.", "Yanımızda oturan adam Zeeland'a taşındı.", "Waarheen verhuisde de man?", "Adam nereye taşındı?"),
  ("De mensen die volgende maand komen, krijgen de sleutel van Henk.", "Gelecek ay gelecek kişiler anahtarı Henk'ten alacak.", "Van wie krijgen ze de sleutel?", "Anahtarı kimden alacaklar?")),
S(("Ik weet niet of de trein vandaag rijdt.", "Trenin bugün çalışıp çalışmadığını bilmiyorum.", "Wat weet hij niet?", "Neyi bilmiyor?"),
  ("Ik wist niet dat de trein gisteren niet reed.", "Trenin dün çalışmadığını bilmiyordum.", "Wat wist hij niet?", "Neyi bilmiyordu?"),
  ("Ik kijk straks in de app of de trein morgen rijdt.", "Trenin yarın çalışıp çalışmayacağına birazdan uygulamadan bakacağım.", "Waar kijkt hij straks?", "Birazdan nereye bakacak?")),
S(("In een lange zin zoek je eerst het onderwerp en het werkwoord.", "Uzun bir cümlede önce özneyi ve fiili ararsın.", "Wat zoek je eerst?", "Önce neyi ararsın?"),
  ("Papa knipte gisteren een zin uit de krant in stukjes.", "Babam dün gazeteden bir cümleyi parçalara ayırdı.", "Wat deed papa gisteren?", "Babam dün ne yaptı?"),
  ("Daarna snapt hij ook de lange zinnen in brieven.", "Bundan sonra mektuplardaki uzun cümleleri de anlayacak.", "Wat snapt hij daarna?", "Bundan sonra neyi anlayacak?")),
S(("Hoewel het druk is, neemt de dokter de tijd voor opa.", "Kalabalık olmasına rağmen doktor dedeme vakit ayırıyor.", "Wat doet de dokter?", "Doktor ne yapıyor?"),
  ("Hoewel het druk was, nam de dokter de tijd voor opa.", "Kalabalık olmasına rağmen doktor dedeme vakit ayırdı.", "Wat deed de dokter?", "Doktor ne yaptı?"),
  ("Ook als het volgende keer druk is, zal ze de tijd nemen.", "Gelecek sefer kalabalık olsa bile vakit ayıracak.", "Wat zal ze volgende keer doen?", "Gelecek sefer ne yapacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 359
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=360):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[359:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
