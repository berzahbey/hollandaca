import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Miras ve vasiyet: {de erfenis}, {het testament}, {de notaris}", W("""
de erfenis = miras
erven = miras almak
het testament = vasiyetname
de notaris = noter
nalaten = miras bırakmak
de erfgenaam = mirasçı
de erfbelasting = veraset vergisi
regelen = düzenlemek, halletmek
de laatste wil = son arzu
"""), [
S(("Henk gaat naar de notaris voor zijn testament.", "Henk vasiyetnamesi için notere gidiyor.", "Waarom gaat Henk naar de notaris?", "Henk neden notere gidiyor?"),
  ("Na de dood van Gerrit dacht hij er lang over na.", "Gerrit'in ölümünden sonra bunu uzun uzun düşündü.", "Wanneer dacht hij erover na?", "Bunu ne zaman düşündü?"),
  ("Volgende week tekent hij het testament.", "Gelecek hafta vasiyetnameyi imzalayacak.", "Wanneer tekent hij?", "Ne zaman imzalayacak?")),
S(("Zijn vrouw en zijn kinderen zijn de erfgenamen.", "Karısı ve çocukları mirasçılar.", "Wie zijn de erfgenamen?", "Mirasçılar kim?"),
  ("Vroeger dacht Henk dat alles vanzelf naar zijn vrouw ging.", "Henk eskiden her şeyin kendiliğinden karısına geçtiğini sanırdı.", "Wat dacht Henk vroeger?", "Henk eskiden ne sanırdı?"),
  ("De notaris zal het hem precies uitleggen.", "Noter ona tam olarak açıklayacak.", "Wie zal het uitleggen?", "Kim açıklayacak?")),
S(("Ruben krijgt de oude scheepsklok van zijn opa.", "Ruben dedesinin eski gemi saatini alıyor.", "Wat krijgt Ruben?", "Ruben ne alıyor?"),
  ("Die klok hing veertig jaar op zijn schip.", "O saat kırk yıl gemisinde asılıydı.", "Waar hing de klok?", "Saat nerede asılıydı?"),
  ("Henk zal dat apart in het testament zetten.", "Henk bunu vasiyetnameye ayrıca yazdıracak.", "Wat zal Henk apart zetten?", "Henk neyi ayrıca yazdıracak?")),
S(("Over een grote erfenis betaal je erfbelasting.", "Büyük bir mirasa veraset vergisi ödersin.", "Waarover betaal je erfbelasting?", "Neye veraset vergisi ödersin?"),
  ("Bram moest na de dood van zijn vader veel papieren regelen.", "Bram babasının ölümünden sonra bir sürü evrak halletmek zorunda kaldı.", "Wat moest Bram regelen?", "Bram ne halletmek zorunda kaldı?"),
  ("Hij zal Henk zijn ervaring vertellen.", "Henk'e deneyimini anlatacak.", "Wat zal hij vertellen?", "Ne anlatacak?")),
S(("Murat en Elif hebben nog geen testament.", "Murat ile Elif'in henüz vasiyetnamesi yok.", "Hebben ze een testament?", "Vasiyetnameleri var mı?"),
  ("Ze praatten er gisteravond voor het eerst over.", "Dün akşam ilk kez bunu konuştular.", "Wanneer praatten ze erover?", "Bunu ne zaman konuştular?"),
  ("Ze zullen ook regelen wie voor de kinderen zorgt als hun iets overkomt.", "Başlarına bir şey gelirse çocuklara kimin bakacağını da düzenleyecekler.", "Wat zullen ze ook regelen?", "Başka neyi de düzenleyecekler?")),
S(("Praten over de dood is moeilijk, maar het geeft rust.", "Ölüm hakkında konuşmak zor ama huzur veriyor.", "Wat geeft praten over de dood?", "Ölüm hakkında konuşmak ne veriyor?"),
  ("Henks vrouw huilde even toen hij het vertelde.", "Henk anlattığında karısı biraz ağladı.", "Wat deed Henks vrouw?", "Henk'in karısı ne yaptı?"),
  ("Daarna drinken ze samen koffie en praten ze over vroeger.", "Sonra birlikte kahve içip eski günlerden konuşacaklar.", "Wat doen ze daarna?", "Sonra ne yapacaklar?")),
]))
B.append(("Kendi işini kurmak: {de ondernemer}, {de factuur}, {de omzet}", W("""
de ondernemer = girişimci, iş sahibi
een eigen bedrijf beginnen = kendi işini kurmak
de Kamer van Koophandel = ticaret odası (KvK)
inschrijven = kaydolmak
de factuur = fatura
de btw = KDV
de omzet = ciro
de klant = müşteri
de zzp'er = serbest çalışan
"""), [
S(("Fatima begint een eigen bedrijf.", "Fatima kendi işini kuruyor.", "Wat begint Fatima?", "Fatima ne kuruyor?"),
  ("Ze kookte jarenlang voor feesten van vrienden.", "Yıllarca arkadaşların kutlamaları için yemek yaptı.", "Waarvoor kookte ze?", "Ne için yemek yaptı?"),
  ("Vanaf februari kookt ze voor betalende klanten.", "Şubattan itibaren para ödeyen müşteriler için yemek yapacak.", "Voor wie kookt ze vanaf februari?", "Şubattan itibaren kimin için yapacak?")),
S(("Eerst schrijft ze zich in bij de Kamer van Koophandel.", "Önce ticaret odasına kaydoluyor.", "Waar schrijft ze zich in?", "Nereye kaydoluyor?"),
  ("Murat zocht gisteren met haar uit welke papieren ze nodig heeft.", "Murat dün onunla hangi evraklara ihtiyacı olduğunu araştırdı.", "Wat zocht Murat uit?", "Murat neyi araştırdı?"),
  ("Over twee weken krijgt ze een KvK-nummer.", "İki hafta sonra bir KvK numarası alacak.", "Wat krijgt ze over twee weken?", "İki hafta sonra ne alacak?")),
S(("Als zzp'er stuur je zelf een factuur.", "Serbest çalışan olarak faturayı kendin gönderirsin.", "Wat stuur je als zzp'er zelf?", "Serbest çalışan olarak ne gönderirsin?"),
  ("Op haar eerste factuur vergat ze de btw.", "İlk faturasında KDV'yi unuttu.", "Wat vergat ze?", "Neyi unuttu?"),
  ("Voortaan zal Elif elke factuur controleren.", "Bundan sonra Elif her faturayı kontrol edecek.", "Wie zal de facturen controleren?", "Faturaları kim kontrol edecek?")),
S(("De eerste maanden is de omzet nog laag.", "İlk aylar ciro henüz düşük.", "Hoe is de omzet de eerste maanden?", "İlk aylar ciro nasıl?"),
  ("In maart had ze maar drie klanten.", "Martta sadece üç müşterisi vardı.", "Hoeveel klanten had ze in maart?", "Martta kaç müşterisi vardı?"),
  ("Maar na de ramadan zal het veel drukker worden.", "Ama ramazandan sonra çok daha yoğun olacak.", "Wanneer wordt het drukker?", "Ne zaman yoğunlaşacak?")),
S(("Een ondernemer moet ook belasting betalen.", "Bir iş sahibi de vergi ödemek zorunda.", "Wat moet een ondernemer betalen?", "İş sahibi ne ödemek zorunda?"),
  ("Karim schrok toen hij de eerste aanslag zag.", "Karim ilk vergi tahakkukunu görünce irkildi.", "Wanneer schrok Karim?", "Karim ne zaman irkildi?"),
  ("Ze zullen elke maand geld opzij zetten.", "Her ay bir kenara para ayıracaklar.", "Wat zullen ze elke maand doen?", "Her ay ne yapacaklar?")),
S(("Tevreden klanten zijn de beste reclame.", "Memnun müşteriler en iyi reklamdır.", "Wat is de beste reclame?", "En iyi reklam nedir?"),
  ("Henk bestelde couscous voor zijn verjaardag en vertelde het aan iedereen.", "Henk doğum günü için kuskus ısmarladı ve herkese anlattı.", "Wat bestelde Henk?", "Henk ne ısmarladı?"),
  ("Willem zal haar vragen voor de kerstlunch van het werk.", "Willem iş yerinin Noel yemeği için onu çağıracak.", "Waarvoor zal Willem haar vragen?", "Willem onu ne için çağıracak?")),
]))
B.append(("Gibi ve sanki: {zoals}, {alsof}, {doen alsof}", W("""
zoals = gibi, nasıl ki
alsof = sanki
doen alsof = -mış gibi yapmak
net als = tıpkı ... gibi
lijken op = -e benzemek
het lijkt alsof = sanki ... gibi görünüyor
anders dan = -den farklı
hetzelfde als = ile aynı
"""), [
S(("Can doet alsof hij slaapt.", "Can uyuyormuş gibi yapıyor.", "Wat doet Can?", "Can ne yapıyor?"),
  ("Gisteren deed hij ook alsof hij sliep, maar hij lachte.", "Dün de uyuyormuş gibi yaptı ama güldü.", "Wat deed hij gisteren?", "Dün ne yaptı?"),
  ("Morgen zal mama het meteen zien.", "Yarın annem hemen fark edecek.", "Wat zal mama morgen zien?", "Annem yarın neyi fark edecek?")),
S(("Deniz lijkt op haar moeder.", "Deniz annesine benziyor.", "Op wie lijkt Deniz?", "Deniz kime benziyor?"),
  ("Oma zei vorige week dat ze precies zo lacht als Elif vroeger.", "Anneanne geçen hafta Elif'in eskiden güldüğü gibi güldüğünü söyledi.", "Wat zei oma?", "Anneanne ne dedi?"),
  ("Over tien jaar zal ze nog meer op haar lijken.", "On yıl sonra ona daha da çok benzeyecek.", "Wanneer lijkt ze nog meer op haar?", "Ne zaman daha çok benzeyecek?")),
S(("Murat praat Nederlands alsof hij hier geboren is.", "Murat sanki burada doğmuş gibi Hollandaca konuşuyor.", "Hoe praat Murat Nederlands?", "Murat nasıl Hollandaca konuşuyor?"),
  ("Dat zei een nieuwe collega gisteren tegen hem.", "Bunu dün yeni bir iş arkadaşı ona söyledi.", "Wie zei dat?", "Bunu kim söyledi?"),
  ("Hij zal het nooit vergeten.", "Bunu asla unutmayacak.", "Zal hij het vergeten?", "Bunu unutacak mı?")),
S(("Ik maak de soep zoals mijn moeder het doet.", "Çorbayı annemin yaptığı gibi yapıyorum.", "Hoe maakt ze de soep?", "Çorbayı nasıl yapıyor?"),
  ("Vorige keer deed ik het anders dan zij, en het was niet lekker.", "Geçen sefer ondan farklı yaptım ve lezzetli değildi.", "Hoe was de soep vorige keer?", "Geçen sefer çorba nasıldı?"),
  ("Volgende keer bel ik haar eerst.", "Bir dahaki sefere önce onu arayacağım.", "Wat doet ze volgende keer eerst?", "Bir dahaki sefere önce ne yapacak?")),
S(("Het lijkt alsof het gaat regenen.", "Sanki yağmur yağacak gibi görünüyor.", "Hoe lijkt het weer?", "Hava nasıl görünüyor?"),
  ("Gisteren leek het ook alsof het ging regenen, maar het bleef droog.", "Dün de yağacak gibi görünüyordu ama kuru kaldı.", "Bleef het gisteren droog?", "Dün kuru mu kaldı?"),
  ("We nemen toch maar een paraplu mee.", "Biz yine de bir şemsiye alacağız.", "Wat nemen ze mee?", "Yanlarına ne alacaklar?")),
S(("Henk loopt net als vroeger elke ochtend met Max.", "Henk tıpkı eskisi gibi her sabah Max'le yürüyor.", "Wat doet Henk elke ochtend?", "Henk her sabah ne yapıyor?"),
  ("Vorige winter deed hij alsof zijn knie geen pijn deed.", "Geçen kış dizi ağrımıyormuş gibi yaptı.", "Wat deed hij vorige winter?", "Geçen kış ne yaptı?"),
  ("Deze winter loopt Ruben af en toe mee.", "Bu kış Ruben ara sıra onunla yürüyecek.", "Wie loopt deze winter mee?", "Bu kış kim onunla yürüyecek?")),
]))
B.append(("Doğada: {het nationaal park}, {de boswachter}, {de natuurbrand}", W("""
het nationaal park = milli park
de boswachter = orman bekçisi
de heide = fundalık
het wild = yaban hayvanları
de natuurbrand = orman/doğa yangını
de droogte = kuraklık
wandelen = yürüyüş yapmak
het pad = patika
de verrekijker = dürbün
"""), [
S(("De familie wandelt op de Veluwe.", "Aile Veluwe'de yürüyüş yapıyor.", "Waar wandelt de familie?", "Aile nerede yürüyor?"),
  ("Vorig jaar zagen ze daar een wild zwijn.", "Geçen yıl orada bir yaban domuzu gördüler.", "Wat zagen ze vorig jaar?", "Geçen yıl ne gördüler?"),
  ("Dit jaar neemt Can een verrekijker mee.", "Bu yıl Can yanına bir dürbün alacak.", "Wat neemt Can mee?", "Can yanına ne alacak?")),
S(("In augustus is de heide paars.", "Ağustosta fundalık mor oluyor.", "Welke kleur heeft de heide in augustus?", "Ağustosta fundalık ne renk?"),
  ("Elif had nog nooit zo veel paars gezien.", "Elif daha önce hiç bu kadar mor görmemişti.", "Wat had Elif nog nooit gezien?", "Elif daha önce neyi görmemişti?"),
  ("Ze zal er een schilderij van maken.", "Bundan bir tablo yapacak.", "Wat zal ze maken?", "Ne yapacak?")),
S(("De boswachter vertelt over de dieren.", "Orman bekçisi hayvanları anlatıyor.", "Wie vertelt over de dieren?", "Hayvanları kim anlatıyor?"),
  ("Hij liet de kinderen sporen van een hert zien.", "Çocuklara bir geyiğin izlerini gösterdi.", "Wat liet hij zien?", "Ne gösterdi?"),
  ("In de herfst organiseert hij een excursie in de schemering.", "Sonbaharda alacakaranlıkta bir gezi düzenleyecek.", "Wat organiseert hij in de herfst?", "Sonbaharda ne düzenleyecek?")),
S(("Door de droogte is er kans op natuurbrand.", "Kuraklık yüzünden doğa yangını tehlikesi var.", "Waardoor is er kans op brand?", "Yangın tehlikesi neden var?"),
  ("Twee jaar geleden brandde hier een groot stuk heide af.", "İki yıl önce burada fundalığın büyük bir kısmı yandı.", "Wat gebeurde twee jaar geleden?", "İki yıl önce ne oldu?"),
  ("Deze zomer mag je niet barbecueën in het park.", "Bu yaz parkta mangal yapılamayacak.", "Wat mag je deze zomer niet?", "Bu yaz ne yapılamayacak?")),
S(("Blijf op het pad, want de dieren hebben rust nodig.", "Patikada kal, çünkü hayvanların dinlenmeye ihtiyacı var.", "Waarom moet je op het pad blijven?", "Neden patikada kalmalısın?"),
  ("Een man met een hond liep gisteren dwars door het bos.", "Dün köpekli bir adam ormanın içinden geçti.", "Wat deed de man?", "Adam ne yaptı?"),
  ("De boswachter zal hem een boete geven als hij het weer doet.", "Yine yaparsa orman bekçisi ona ceza kesecek.", "Wat zal de boswachter doen?", "Orman bekçisi ne yapacak?")),
S(("Na de wandeling eten we pannenkoeken.", "Yürüyüşten sonra krep yiyoruz.", "Wat eten ze na de wandeling?", "Yürüyüşten sonra ne yiyorlar?"),
  ("Can at er vorige keer drie.", "Can geçen sefer üç tane yedi.", "Hoeveel at Can?", "Can kaç tane yedi?"),
  ("Deze keer zal hij er vier proberen.", "Bu sefer dört tane deneyecek.", "Hoeveel zal hij proberen?", "Kaç tane deneyecek?")),
]))
B.append(("Gazete başlıklarını okumak: {de kop}, {aangehouden}, {akkoord}", W("""
de kop = başlık (gazete)
aangehouden = gözaltına alınmış
akkoord = anlaşma, uzlaşmış
het kabinet = kabine, hükümet
de verdachte = şüpheli
fors = sert, büyük ölçüde
stijgen = artmak
dalen = düşmek
ophef over = ... hakkında tartışma, gürültü
"""), [
S(("Een kop in de krant heeft vaak geen werkwoord.", "Gazete başlığında çoğu zaman fiil yoktur.", "Wat heeft een kop vaak niet?", "Başlıkta çoğu zaman ne yoktur?"),
  ("Murat begreep de koppen in het begin helemaal niet.", "Murat başta başlıkları hiç anlamıyordu.", "Wat begreep Murat niet?", "Murat neyi anlamıyordu?"),
  ("Na deze les zal hij ze beter begrijpen.", "Bu dersten sonra onları daha iyi anlayacak.", "Wat zal hij beter begrijpen?", "Neyi daha iyi anlayacak?")),
S(("'Man (34) aangehouden na inbraak' betekent: de politie heeft een man van 34 opgepakt.", "'Adam (34) hırsızlık sonrası gözaltında' demek: polis 34 yaşında bir adamı yakaladı.", "Hoe oud is de man?", "Adam kaç yaşında?"),
  ("Gisteren stond er een kop over een inbraak in Lombok.", "Dün Lombok'taki bir hırsızlık hakkında bir başlık vardı.", "Waarover ging de kop gisteren?", "Dünkü başlık ne hakkındaydı?"),
  ("Morgen staat er vast meer over de verdachte.", "Yarın şüpheli hakkında kesin daha fazlası yazacak.", "Waarover staat er morgen meer?", "Yarın ne hakkında daha fazlası yazacak?")),
S(("'Kabinet akkoord over woningbouw' betekent: de regering is het eens.", "'Kabine konut yapımında uzlaştı' demek: hükümet anlaştı.", "Wat betekent 'akkoord'?", "'Akkoord' ne demek?"),
  ("De onderhandelingen duurden drie weken.", "Görüşmeler üç hafta sürdü.", "Hoe lang duurden de onderhandelingen?", "Görüşmeler ne kadar sürdü?"),
  ("Er komen honderdduizend nieuwe huizen, zegt het kabinet.", "Kabineye göre yüz bin yeni ev yapılacak.", "Hoeveel huizen komen er?", "Kaç ev yapılacak?")),
S(("'Prijzen fors gestegen' betekent: alles is veel duurder.", "'Fiyatlar sert yükseldi' demek: her şey çok daha pahalı.", "Wat betekent 'fors gestegen'?", "'Fors gestegen' ne demek?"),
  ("Vorige maand daalde de prijs van benzine een beetje.", "Geçen ay benzin fiyatı biraz düştü.", "Wat daalde vorige maand?", "Geçen ay ne düştü?"),
  ("Economen verwachten dat de prijzen volgend jaar minder hard stijgen.", "Ekonomistler fiyatların gelecek yıl daha az artmasını bekliyor.", "Wat verwachten economen?", "Ekonomistler ne bekliyor?")),
S(("'Ophef over nieuwe regel' betekent: veel mensen zijn boos of praten erover.", "'Yeni kurala tepki' demek: birçok insan kızgın ya da bunu konuşuyor.", "Wat betekent 'ophef'?", "'Ophef' ne demek?"),
  ("Op de buurtapp was er ophef over de nieuwe parkeerregels.", "Mahalle uygulamasında yeni park kuralları hakkında tartışma vardı.", "Waarover was er ophef?", "Ne hakkında tartışma vardı?"),
  ("De gemeente zal er een avond over organiseren.", "Belediye bu konuda bir akşam toplantısı düzenleyecek.", "Wat zal de gemeente organiseren?", "Belediye ne düzenleyecek?")),
S(("Papa leest eerst alle koppen en dan één artikel helemaal.", "Babam önce bütün başlıkları, sonra tek bir makaleyi baştan sona okuyor.", "Hoe leest papa de krant?", "Babam gazeteyi nasıl okuyor?"),
  ("Mevrouw Jansen gaf hem die tip in zijn eerste jaar.", "Bayan Jansen ona bu tavsiyeyi ilk yılında verdi.", "Wie gaf hem die tip?", "Ona bu tavsiyeyi kim verdi?"),
  ("Hij zal het ook aan Omar leren.", "Bunu Omar'a da öğretecek.", "Aan wie zal hij het leren?", "Bunu kime öğretecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 399
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=400):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[399:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
