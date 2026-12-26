import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Ortaokul seçimi: {vmbo}, {havo}, {vwo}", W("""
de middelbare school = ortaokul-lise
het schooladvies = okul tavsiyesi
de doorstroomtoets = 8. sınıf seviye sınavı
het vmbo = meslek odaklı ortaöğretim
de havo = genel lise (5 yıl)
het vwo = üniversiteye hazırlık lisesi (6 yıl)
het gymnasium = Latince-Yunanca okuyan vwo
de open dag = okul tanıtım günü
kiezen = seçmek
"""), [
S(("In groep acht krijg je een schooladvies.", "Sekizinci sınıfta okul tavsiyesi alırsın.", "Wat krijg je in groep acht?", "Sekizinci sınıfta ne alırsın?"),
  ("Ece kreeg een havo-advies.", "Ece havo tavsiyesi aldı.", "Welk advies kreeg Ece?", "Ece hangi tavsiyeyi aldı?"),
  ("Deniz krijgt haar advies over drie jaar.", "Deniz tavsiyesini üç yıl sonra alacak.", "Wanneer krijgt Deniz haar advies?", "Deniz tavsiyesini ne zaman alacak?")),
S(("Het vwo duurt zes jaar.", "Vwo altı yıl sürer.", "Hoe lang duurt het vwo?", "Vwo ne kadar sürer?"),
  ("Mama deed in Turkije een gewone middelbare school.", "Annem Türkiye'de normal bir lise okudu.", "Welke school deed mama?", "Annesi hangi okulu okudu?"),
  ("Na het vwo kun je naar de universiteit.", "Vwo'dan sonra üniversiteye gidebilirsin.", "Waar kun je na het vwo naartoe?", "Vwo'dan sonra nereye gidebilirsin?")),
S(("We gaan naar de open dag van een school.", "Bir okulun tanıtım gününe gidiyoruz.", "Waar gaan ze naartoe?", "Nereye gidiyorlar?"),
  ("Ece bezocht drie open dagen.", "Ece üç tanıtım gününe katıldı.", "Hoeveel open dagen bezocht Ece?", "Ece kaç tanıtım gününe katıldı?"),
  ("In maart kiest ze haar school.", "Martta okulunu seçecek.", "Wanneer kiest ze?", "Ne zaman seçecek?")),
S(("Op het vmbo leer je ook een vak.", "Vmbo'da bir meslek de öğrenirsin.", "Wat leer je op het vmbo?", "Vmbo'da ne öğrenirsin?"),
  ("Oom Kees deed vroeger het vmbo.", "Kees amca eskiden vmbo okudu.", "Wat deed oom Kees?", "Kees amca ne okudu?"),
  ("Daarna is hij elektricien geworden.", "Sonra elektrikçi oldu.", "Wat is hij geworden?", "Ne oldu?")),
S(("De doorstroomtoets is in februari.", "Seviye sınavı şubatta.", "Wanneer is de doorstroomtoets?", "Seviye sınavı ne zaman?"),
  ("Ece was heel zenuwachtig voor de toets.", "Ece sınav için çok gergindi.", "Hoe was Ece?", "Ece nasıldı?"),
  ("Haar uitslag komt over twee weken.", "Sonucu iki hafta sonra gelecek.", "Wanneer komt de uitslag?", "Sonuç ne zaman gelecek?")),
S(("Je kunt later altijd nog overstappen.", "Sonra her zaman okul değiştirebilirsin.", "Wat kun je later doen?", "Sonra ne yapabilirsin?"),
  ("Papa's collega begon op de havo en ging naar het vwo.", "Babamın iş arkadaşı havo'da başlayıp vwo'ya geçti.", "Wat deed de collega?", "İş arkadaşı ne yaptı?"),
  ("We zullen samen een goede school kiezen.", "Birlikte iyi bir okul seçeceğiz.", "Wat zullen ze doen?", "Ne yapacaklar?")),
]))
B.append(("İlk iş: {een bijbaantje}, {de krantenwijk}", W("""
het bijbaantje = yan iş, öğrenci işi
de krantenwijk = gazete dağıtma işi
folders rondbrengen = broşür dağıtmak
verdienen = kazanmak
het loon = ücret
per uur = saat başına
oppassen = çocuk bakmak, bebek bakıcılığı
de vakkenvuller = market rafçısı
"""), [
S(("Ece wil een bijbaantje.", "Ece bir öğrenci işi istiyor.", "Wat wil Ece?", "Ece ne istiyor?"),
  ("Ze begon met folders rondbrengen.", "Broşür dağıtarak başladı.", "Waarmee begon ze?", "Neyle başladı?"),
  ("Als ze vijftien is, wordt ze vakkenvuller.", "On beş yaşına girince market rafçısı olacak.", "Wat wordt ze als ze vijftien is?", "On beşinde ne olacak?")),
S(("Hij heeft een krantenwijk.", "Gazete dağıtıyor.", "Wat heeft hij?", "Neyi var?"),
  ("Hij stond elke zaterdag om zes uur op.", "Her cumartesi saat altıda kalktı.", "Hoe laat stond hij op?", "Saat kaçta kalktı?"),
  ("Volgend jaar stopt hij ermee.", "Seneye bırakacak.", "Wat doet hij volgend jaar?", "Seneye ne yapacak?")),
S(("Hoeveel verdien je per uur?", "Saatte ne kadar kazanıyorsun?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("Ze verdiende vijf euro per uur.", "Saatte beş euro kazandı.", "Hoeveel verdiende ze?", "Ne kadar kazandı?"),
  ("Als ze ouder is, krijgt ze meer loon.", "Büyüyünce daha fazla ücret alacak.", "Wanneer krijgt ze meer?", "Ne zaman daha fazla alacak?")),
S(("Ece past op de buurkinderen.", "Ece komşu çocuklarına bakıyor.", "Op wie past Ece?", "Ece kime bakıyor?"),
  ("Ze paste gisteren op de baby van Henks kleindochter.", "Dün Henk'in torununun bebeğine baktı.", "Op wie paste ze?", "Kime baktı?"),
  ("Zaterdag past ze weer op.", "Cumartesi yine bakacak.", "Wanneer past ze weer op?", "Ne zaman yine bakacak?")),
S(("Met mijn geld koop ik zelf mijn kleren.", "Paramla kıyafetlerimi kendim alıyorum.", "Wat koopt ze zelf?", "Kendi ne alıyor?"),
  ("Van mijn eerste loon kocht ik een telefoon.", "İlk maaşımla bir telefon aldım.", "Wat kocht ze?", "Ne aldı?"),
  ("Ik ga sparen voor een scooter.", "Bir scooter için para biriktireceğim.", "Waarvoor gaat ze sparen?", "Ne için para biriktirecek?")),
S(("Werken naast school is soms zwaar.", "Okulun yanında çalışmak bazen zor.", "Wat is soms zwaar?", "Ne bazen zor?"),
  ("Hij was te moe voor zijn huiswerk.", "Ödevi için çok yorgundu.", "Waarvoor was hij te moe?", "Ne için çok yorgundu?"),
  ("Hij gaat minder uren werken.", "Daha az saat çalışacak.", "Wat gaat hij doen?", "Ne yapacak?")),
]))
B.append(("Sağlıklı yaşam: {gezond eten}, {genoeg slapen}", W("""
gezond = sağlıklı
ongezond = sağlıksız
genoeg = yeterince
bewegen = hareket etmek
de groente = sebze
het fruit = meyve
suiker = şeker
het ontbijt overslaan = kahvaltıyı atlamak
fit = zinde
"""), [
S(("Kinderen moeten genoeg slapen.", "Çocuklar yeterince uyumalı.", "Wat moeten kinderen?", "Çocuklar ne yapmalı?"),
  ("Can sliep maar zeven uur.", "Can sadece yedi saat uyudu.", "Hoe lang sliep Can?", "Can ne kadar uyudu?"),
  ("Vanavond gaat hij om acht uur naar bed.", "Bu akşam saat sekizde yatacak.", "Hoe laat gaat hij naar bed?", "Saat kaçta yatacak?")),
S(("Eet elke dag groente en fruit.", "Her gün sebze ve meyve ye.", "Wat moet je elke dag eten?", "Her gün ne yemelisin?"),
  ("Deniz at gisteren drie stuks fruit.", "Deniz dün üç meyve yedi.", "Hoeveel fruit at Deniz?", "Deniz kaç meyve yedi?"),
  ("Morgen neem ik een appel mee naar school.", "Yarın okula bir elma götüreceğim.", "Wat neemt ze mee?", "Ne götürecek?")),
S(("Frisdrank bevat veel suiker.", "Gazlı içeceklerde çok şeker var.", "Wat bevat veel suiker?", "Neyde çok şeker var?"),
  ("Op het feest dronk Can vier glazen cola.", "Partide Can dört bardak kola içti.", "Hoeveel glazen cola dronk Can?", "Can kaç bardak kola içti?"),
  ("Voortaan drinkt hij meer water.", "Bundan sonra daha çok su içecek.", "Wat drinkt hij voortaan?", "Bundan sonra ne içecek?")),
S(("Sla je ontbijt niet over.", "Kahvaltını atlama.", "Wat moet je niet overslaan?", "Neyi atlamamalısın?"),
  ("Deniz sloeg haar ontbijt over en kreeg hoofdpijn.", "Deniz kahvaltıyı atladı ve başı ağrıdı.", "Wat kreeg Deniz?", "Deniz'in neyi oldu?"),
  ("Morgen staat ze tien minuten eerder op.", "Yarın on dakika erken kalkacak.", "Wat doet ze morgen?", "Yarın ne yapacak?")),
S(("Bewegen is goed voor je lijf.", "Hareket etmek vücuduna iyi gelir.", "Wat is goed voor je lijf?", "Vücuduna ne iyi gelir?"),
  ("We fietsten in het weekend dertig kilometer.", "Hafta sonu otuz kilometre bisiklet sürdük.", "Hoeveel kilometer fietsten ze?", "Kaç kilometre bisiklet sürdüler?"),
  ("Volgende week gaan we zwemmen.", "Gelecek hafta yüzmeye gideceğiz.", "Wat doen ze volgende week?", "Gelecek hafta ne yapacaklar?")),
S(("Ik voel me fit.", "Kendimi zinde hissediyorum.", "Hoe voelt ze zich?", "Kendini nasıl hissediyor?"),
  ("Vroeger at ik veel chips.", "Eskiden çok cips yerdim.", "Wat at ze vroeger?", "Eskiden ne yerdi?"),
  ("Ik blijf gezond eten.", "Sağlıklı beslenmeye devam edeceğim.", "Wat blijft ze doen?", "Neye devam edecek?")),
]))
B.append(("Edatlı fiiller: {wachten op}, {denken aan}, {bang zijn voor}", W("""
wachten op = -i beklemek
denken aan = -i düşünmek
bang zijn voor = -den korkmak
zin hebben in = canı ... istemek
trots zijn op = -le gurur duymak
houden van = -i sevmek
zorgen voor = -e bakmak
praten over = ... hakkında konuşmak
"""), [
S(("Ik wacht op de bus.", "Otobüsü bekliyorum.", "Waarop wacht hij?", "Neyi bekliyor?"),
  ("Ik wachtte een half uur op Lotte.", "Lotte'yi yarım saat bekledim.", "Op wie wachtte ze?", "Kimi bekledi?"),
  ("Ik wacht morgen bij de ingang op je.", "Yarın seni girişte bekleyeceğim.", "Waar wacht ze morgen?", "Yarın nerede bekleyecek?")),
S(("Ik denk vaak aan opa.", "Dedemi sık sık düşünüyorum.", "Aan wie denkt Deniz vaak?", "Deniz kimi sık sık düşünüyor?"),
  ("Ik dacht niet aan mijn gymtas.", "Spor çantamı düşünmedim.", "Waaraan dacht Can niet?", "Can neyi düşünmedi?"),
  ("Ik zal eraan denken!", "Aklımda tutacağım!", "Wat zal hij doen?", "Ne yapacak?")),
S(("Can is bang voor onweer.", "Can gök gürültüsünden korkuyor.", "Waarvoor is Can bang?", "Can neyden korkuyor?"),
  ("Vroeger was hij bang voor honden.", "Eskiden köpeklerden korkardı.", "Waarvoor was hij vroeger bang?", "Eskiden neyden korkardı?"),
  ("Later is hij nergens meer bang voor.", "İleride hiçbir şeyden korkmayacak.", "Waarvoor is hij later bang?", "İleride neyden korkacak?")),
S(("Ik heb zin in pizza.", "Canım pizza istiyor.", "Waar heeft ze zin in?", "Canı ne istiyor?"),
  ("Ik had geen zin in school.", "Okula gidesim yoktu.", "Waar had hij geen zin in?", "Canı neyi istemiyordu?"),
  ("Ik heb al zin in de vakantie.", "Tatili şimdiden dört gözle bekliyorum.", "Waar heeft ze al zin in?", "Şimdiden neyi bekliyor?")),
S(("Papa is trots op zijn kinderen.", "Babam çocuklarıyla gurur duyuyor.", "Waarop is papa trots?", "Babası neyle gurur duyuyor?"),
  ("Hij was trots op het rapport van Deniz.", "Deniz'in karnesiyle gurur duydu.", "Waarop was hij trots?", "Neyle gurur duydu?"),
  ("Hij zal ook trots zijn op Can.", "Can ile de gurur duyacak.", "Op wie zal hij ook trots zijn?", "Kiminle de gurur duyacak?")),
S(("Deniz zorgt voor de planten.", "Deniz bitkilere bakıyor.", "Waarvoor zorgt Deniz?", "Deniz neye bakıyor?"),
  ("We praatten lang over de vakantie.", "Tatil hakkında uzun uzun konuştuk.", "Waarover praatten ze?", "Ne hakkında konuştular?"),
  ("Morgen praten we over de verjaardag van oma.", "Yarın anneannenin doğum günü hakkında konuşacağız.", "Waarover praten ze morgen?", "Yarın ne hakkında konuşacaklar?")),
]))
B.append(("Ortaokulun ilk yılı: {de brugklas}, {het rooster}", W("""
de brugklas = ortaokulun ilk yılı
het rooster = ders programı
het vak = ders
de mentor = sınıf rehber öğretmeni
het tussenuur = boş ders saati
de agenda = ajanda
plannen = planlamak
het proefwerk = yazılı sınav
het kluisje = dolap (okulda)
"""), [
S(("Noor, de zus van Lotte, zit nu in de brugklas.", "Lotte'nin ablası Noor şimdi ortaokulun ilk yılında.", "In welke klas zit Noor?", "Noor hangi sınıfta?"),
  ("Vorig jaar zat ze nog op de basisschool.", "Geçen yıl hâlâ ilkokuldaydı.", "Waar zat ze vorig jaar?", "Geçen yıl neredeydi?"),
  ("Volgend jaar gaat ze naar de tweede klas.", "Seneye ikinci sınıfa geçecek.", "Waar gaat ze volgend jaar heen?", "Seneye nereye geçecek?")),
S(("Ze heeft elk uur een ander vak.", "Her saat başka bir dersi var.", "Wat heeft ze elk uur?", "Her saat neyi var?"),
  ("Op maandag had ze zeven uur les.", "Pazartesi yedi saat dersi vardı.", "Hoeveel uur les had ze?", "Kaç saat dersi vardı?"),
  ("Morgen begint ze pas om tien uur.", "Yarın ancak saat onda başlayacak.", "Hoe laat begint ze morgen?", "Yarın saat kaçta başlayacak?")),
S(("Ze schrijft haar huiswerk in haar agenda.", "Ödevlerini ajandasına yazıyor.", "Waarin schrijft ze haar huiswerk?", "Ödevlerini nereye yazıyor?"),
  ("Ze vergat een keer haar huiswerk.", "Bir kere ödevini unuttu.", "Wat vergat ze?", "Neyi unuttu?"),
  ("Ze gaat beter plannen.", "Daha iyi planlayacak.", "Wat gaat ze doen?", "Ne yapacak?")),
S(("Ze heeft een tussenuur.", "Boş dersi var.", "Wat heeft ze?", "Neyi var?"),
  ("In het tussenuur maakte ze haar huiswerk.", "Boş derste ödevini yaptı.", "Wat deed ze in het tussenuur?", "Boş derste ne yaptı?"),
  ("Na het tussenuur heeft ze Frans.", "Boş dersten sonra Fransızcası var.", "Wat heeft ze daarna?", "Sonra neyi var?")),
S(("De mentor helpt als je problemen hebt.", "Sorunun olursa rehber öğretmen yardım eder.", "Wie helpt als je problemen hebt?", "Sorunun olursa kim yardım eder?"),
  ("Ze praatte met haar mentor over haar cijfers.", "Notları hakkında rehber öğretmeniyle konuştu.", "Waarover praatte ze?", "Ne hakkında konuştu?"),
  ("Volgende week is er een gesprek met papa en mama.", "Gelecek hafta anne babasıyla bir görüşme var.", "Wat is er volgende week?", "Gelecek hafta ne var?")),
S(("Vrijdag heeft ze een proefwerk wiskunde.", "Cuma günü matematik yazılısı var.", "Wat heeft ze vrijdag?", "Cuma günü neyi var?"),
  ("Ze haalde een zeven voor Engels.", "İngilizceden yedi aldı.", "Welk cijfer haalde ze?", "Kaç aldı?"),
  ("Ze gaat het hele weekend leren.", "Bütün hafta sonu çalışacak.", "Wat doet ze in het weekend?", "Hafta sonu ne yapacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 274
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=275):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[274:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
