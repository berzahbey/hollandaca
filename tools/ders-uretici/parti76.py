import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Kültür: {het museum}, {de voorstelling}, {de pauze}", W("""
het museum = müze
de tentoonstelling = sergi
het theater = tiyatro
de voorstelling = gösteri, oyun
het concert = konser
de pauze = ara
het kaartje = bilet
de museumkaart = müze kartı
het applaus = alkış
"""), [
S(("Met de museumkaart kun je gratis naar bijna elk museum.", "Müze kartıyla neredeyse her müzeye ücretsiz gidebilirsin.", "Wat kun je met de museumkaart?", "Müze kartıyla ne yapabilirsin?"),
  ("Mama kocht er vorig jaar een voor haar verjaardag.", "Annem geçen yıl doğum günü için bir tane aldı.", "Wanneer kocht mama er een?", "Annem ne zaman bir tane aldı?"),
  ("Zondag gaan we naar het Centraal Museum in Utrecht.", "Pazar Utrecht'teki Centraal Museum'a gideceğiz.", "Waar gaan ze zondag heen?", "Pazar nereye gidecekler?")),
S(("Er is een tentoonstelling over Turkse tegels.", "Türk çinileri hakkında bir sergi var.", "Waarover is de tentoonstelling?", "Sergi ne hakkında?"),
  ("Oma zag vorige week de foto's in de krant.", "Anneannem geçen hafta gazetede fotoğrafları gördü.", "Wat zag oma?", "Anneannem ne gördü?"),
  ("Ze gaat er met mevrouw Visser naartoe.", "Bayan Visser ile oraya gidecek.", "Met wie gaat oma erheen?", "Anneannem kiminle gidecek?")),
S(("De voorstelling begint om acht uur.", "Gösteri saat sekizde başlıyor.", "Hoe laat begint de voorstelling?", "Gösteri saat kaçta başlıyor?"),
  ("Vorige keer kwamen we vijf minuten te laat.", "Geçen sefer beş dakika geç kaldık.", "Wat gebeurde er vorige keer?", "Geçen sefer ne oldu?"),
  ("Dit keer vertrekken we om zeven uur.", "Bu sefer saat yedide çıkacağız.", "Hoe laat vertrekken ze?", "Saat kaçta çıkacaklar?")),
S(("In de pauze drinken mensen iets aan de bar.", "Arada insanlar barda bir şey içiyor.", "Wat doen mensen in de pauze?", "Arada insanlar ne yapıyor?"),
  ("Papa kocht in de pauze een thee voor vier euro.", "Babam arada dört avroya bir çay aldı.", "Wat kocht papa in de pauze?", "Babam arada ne aldı?"),
  ("Volgende keer neemt hij een thermosfles mee.", "Gelecek sefer termos götürecek.", "Wat neemt hij volgende keer mee?", "Gelecek sefer ne götürecek?")),
S(("Na het concert is er een lang applaus.", "Konserden sonra uzun bir alkış var.", "Wat is er na het concert?", "Konserden sonra ne var?"),
  ("Het publiek stond op en klapte vijf minuten.", "Seyirci ayağa kalkıp beş dakika alkışladı.", "Hoe lang klapte het publiek?", "Seyirci ne kadar alkışladı?"),
  ("Deniz zal dat nooit vergeten.", "Deniz bunu asla unutmayacak.", "Wie zal dat nooit vergeten?", "Bunu kim asla unutmayacak?")),
S(("De kaartjes zijn uitverkocht.", "Biletler tükendi.", "Wat is er met de kaartjes?", "Biletlere ne oldu?"),
  ("Mama probeerde ze gisteren om tien uur te kopen.", "Annem dün saat onda onları almaya çalıştı.", "Wanneer probeerde mama ze te kopen?", "Annem onları ne zaman almaya çalıştı?"),
  ("Misschien komen er nog kaartjes vrij.", "Belki hâlâ bilet çıkar.", "Wat gebeurt er misschien?", "Belki ne olacak?")),
]))
B.append(("Futbol izlemek: {de wedstrijd}, {de scheidsrechter}", W("""
de wedstrijd = maç
de scheidsrechter = hakem
de supporter = taraftar
het doelpunt = gol
gelijkspel = beraberlik
de strafschop = penaltı
het EK = Avrupa Şampiyonası
het WK = Dünya Kupası
oranje = turuncu (milli takım)
"""), [
S(("Vanavond speelt Nederland tegen Turkije.", "Bu akşam Hollanda Türkiye'ye karşı oynuyor.", "Tegen wie speelt Nederland?", "Hollanda kime karşı oynuyor?"),
  ("De vorige keer won Turkije met twee-één.", "Geçen sefer Türkiye iki-bir kazandı.", "Wie won de vorige keer?", "Geçen sefer kim kazandı?"),
  ("Morgen praat de hele straat erover.", "Yarın bütün sokak bunu konuşacak.", "Wie praat er morgen over?", "Yarın bunu kim konuşacak?")),
S(("Papa is voor Turkije, Can is voor Nederland.", "Babam Türkiye'yi, Can Hollanda'yı tutuyor.", "Voor wie is Can?", "Can kimi tutuyor?"),
  ("Vorige keer huilde Can toen Nederland verloor.", "Geçen sefer Hollanda kaybedince Can ağladı.", "Wat deed Can vorige keer?", "Can geçen sefer ne yaptı?"),
  ("Mama zal voor allebei juichen.", "Annem ikisi için de tezahürat yapacak.", "Voor wie zal mama juichen?", "Annem kimin için tezahürat yapacak?")),
S(("De scheidsrechter geeft een strafschop.", "Hakem penaltı veriyor.", "Wat geeft de scheidsrechter?", "Hakem ne veriyor?"),
  ("Henk riep gisteren: 'Scheids, ben je blind?'", "Henk dün 'Hakem, kör müsün?' diye bağırdı.", "Wat riep Henk?", "Henk ne diye bağırdı?"),
  ("Na de wedstrijd zal hij het nog lang over die strafschop hebben.", "Maçtan sonra o penaltıdan uzun süre bahsedecek.", "Waarover zal Henk het hebben?", "Henk neden bahsedecek?")),
S(("Het is één-één. Gelijkspel.", "Bir-bir. Beraberlik.", "Wat is de stand?", "Skor ne?"),
  ("In de laatste minuut viel er een doelpunt.", "Son dakikada bir gol oldu.", "Wanneer viel het doelpunt?", "Gol ne zaman oldu?"),
  ("Over vier dagen spelen ze de volgende wedstrijd.", "Dört gün sonra bir sonraki maçı oynayacaklar.", "Wanneer is de volgende wedstrijd?", "Bir sonraki maç ne zaman?")),
S(("Tijdens het EK hangt de hele straat oranje vlaggen op.", "Avrupa Şampiyonası sırasında bütün sokak turuncu bayraklar asıyor.", "Wat hangt de straat op?", "Sokak ne asıyor?"),
  ("Vorig jaar hing papa er ook een Turkse vlag naast.", "Geçen yıl babam yanına bir Türk bayrağı da astı.", "Wat hing papa ernaast?", "Babam yanına ne astı?"),
  ("Dit jaar maakt Can een vlag die half oranje en half rood is.", "Bu yıl Can yarısı turuncu yarısı kırmızı bir bayrak yapacak.", "Wat maakt Can?", "Can ne yapacak?")),
S(("Supporters kijken samen in het café.", "Taraftarlar birlikte kafede izliyor.", "Waar kijken supporters?", "Taraftarlar nerede izliyor?"),
  ("Na de vorige winst was het feest tot diep in de nacht.", "Önceki galibiyetten sonra gece yarısına kadar kutlama vardı.", "Hoe lang was het feest?", "Kutlama ne kadar sürdü?"),
  ("Als Nederland wint, rijden er straks overal toeterende auto's.", "Hollanda kazanırsa birazdan her yerde korna çalan arabalar olacak.", "Wat gebeurt er als Nederland wint?", "Hollanda kazanırsa ne olacak?")),
]))
B.append(("Yaşlanmak: {vergeetachtig}, {de dementie}, {het verzorgingshuis}", W("""
vergeetachtig = unutkan
de dementie = demans, bunama
de geheugentest = hafıza testi
het verzorgingshuis = huzurevi, bakımevi
de thuiszorg = evde bakım
de mantelzorger = bakım veren yakın
verward = kafası karışık
de diagnose = teşhis
geduld hebben = sabırlı olmak
"""), [
S(("Opa wordt steeds vergeetachtiger.", "Dedem gittikçe daha unutkan oluyor.", "Hoe wordt opa?", "Dedem nasıl oluyor?"),
  ("Vorige week vergat hij het gas uit te zetten.", "Geçen hafta ocağı kapatmayı unuttu.", "Wat vergat hij?", "Neyi unuttu?"),
  ("De huisarts gaat een geheugentest doen.", "Aile hekimi bir hafıza testi yapacak.", "Wat gaat de huisarts doen?", "Aile hekimi ne yapacak?")),
S(("Vergeetachtig zijn is niet altijd dementie.", "Unutkan olmak her zaman demans değildir.", "Is vergeetachtig altijd dementie?", "Unutkanlık her zaman demans mı?"),
  ("De dokter zei dat het ook door stress kan komen.", "Doktor bunun stresten de olabileceğini söyledi.", "Wat zei de dokter?", "Doktor ne dedi?"),
  ("Over een maand weten we de diagnose.", "Bir ay sonra teşhisi öğreneceğiz.", "Wanneer weten ze de diagnose?", "Teşhisi ne zaman öğrenecekler?")),
S(("Twee keer per week komt de thuiszorg.", "Haftada iki kez evde bakım geliyor.", "Hoe vaak komt de thuiszorg?", "Evde bakım ne sıklıkla geliyor?"),
  ("In het begin wilde opa geen vreemden in huis.", "Başta dedem evde yabancı istemedi.", "Wat wilde opa in het begin niet?", "Dedem başta ne istemedi?"),
  ("Nu wacht hij al bij de deur met koffie.", "Şimdi kapıda kahveyle bekliyor.", "Wat doet hij nu?", "Şimdi ne yapıyor?")),
S(("Mama is mantelzorger voor haar vader.", "Annem babasının bakımını üstleniyor.", "Voor wie zorgt mama?", "Annem kime bakıyor?"),
  ("Ze reed vorige maand elke donderdag naar Rotterdam.", "Geçen ay her perşembe Rotterdam'a gitti.", "Wanneer reed ze naar Rotterdam?", "Ne zaman Rotterdam'a gitti?"),
  ("Haar zus neemt binnenkort de dinsdag over.", "Kız kardeşi yakında salıyı üstlenecek.", "Wat neemt haar zus over?", "Kız kardeşi neyi üstlenecek?")),
S(("Als opa verward is, moet je rustig blijven.", "Dedemin kafası karışınca sakin kalmalısın.", "Wat moet je doen als opa verward is?", "Dedemin kafası karışınca ne yapmalısın?"),
  ("Gisteren noemde hij Can bij de naam van zijn eigen broer.", "Dün Can'a kendi kardeşinin adıyla seslendi.", "Wat deed opa gisteren?", "Dedem dün ne yaptı?"),
  ("Can zal er gewoon om lachen, zegt hij.", "Can buna gülüp geçeceğini söylüyor.", "Wat zal Can doen?", "Can ne yapacak?")),
S(("Een verzorgingshuis is voor nu nog niet nodig.", "Huzurevi şimdilik henüz gerekli değil.", "Is een verzorgingshuis nodig?", "Huzurevi gerekli mi?"),
  ("In Turkije woonden ouderen vroeger altijd bij hun kinderen.", "Türkiye'de yaşlılar eskiden hep çocuklarıyla yaşardı.", "Waar woonden ouderen vroeger?", "Yaşlılar eskiden nerede yaşardı?"),
  ("Misschien komen opa en oma later bij ons in Utrecht wonen.", "Belki dedemle anneannem ileride bizimle Utrecht'te yaşayacak.", "Waar komen ze misschien wonen?", "Belki nerede yaşayacaklar?")),
]))
B.append(("Aktarılan söz ileri: {in de krant staat dat}, {hij beweert dat}", W("""
in de krant staat dat = gazetede ... yazıyor
volgens de minister = bakana göre
hij beweert dat = ... olduğunu iddia ediyor
ze ontkent dat = ... olduğunu yalanlıyor
hij vroeg of = ... olup olmadığını sordu
ze wil weten waarom = neden olduğunu bilmek istiyor
melden dat = bildirmek
naar verluidt = söylendiğine göre
de woordvoerder = sözcü
"""), [
S(("In de krant staat dat de huren weer stijgen.", "Gazetede kiraların yine arttığı yazıyor.", "Wat staat er in de krant?", "Gazetede ne yazıyor?"),
  ("Vorige maand stond er dat ze zouden dalen.", "Geçen ay düşeceklerini yazıyordu.", "Wat stond er vorige maand?", "Geçen ay ne yazıyordu?"),
  ("Morgen staat er misschien weer iets anders.", "Yarın belki yine başka bir şey yazacak.", "Wat staat er morgen misschien?", "Yarın belki ne yazacak?")),
S(("De woordvoerder meldt dat de trein weer rijdt.", "Sözcü trenin yine çalıştığını bildiriyor.", "Wat meldt de woordvoerder?", "Sözcü ne bildiriyor?"),
  ("Hij meldde gisteren dat het probleem opgelost was.", "Dün sorunun çözüldüğünü bildirdi.", "Wat meldde hij gisteren?", "Dün ne bildirdi?"),
  ("Hij zal straks melden hoe het kon gebeuren.", "Birazdan bunun nasıl olabildiğini bildirecek.", "Wat zal hij straks melden?", "Birazdan ne bildirecek?")),
S(("De verdachte beweert dat hij thuis was.", "Şüpheli evde olduğunu iddia ediyor.", "Wat beweert de verdachte?", "Şüpheli ne iddia ediyor?"),
  ("Zijn buurvrouw ontkende dat hij thuis was.", "Kadın komşusu onun evde olduğunu yalanladı.", "Wat ontkende de buurvrouw?", "Komşu neyi yalanladı?"),
  ("De rechter zal beslissen wie de waarheid spreekt.", "Hâkim kimin doğruyu söylediğine karar verecek.", "Wat zal de rechter beslissen?", "Hâkim neye karar verecek?")),
S(("Deniz wil weten waarom de lucht blauw is.", "Deniz gökyüzünün neden mavi olduğunu bilmek istiyor.", "Wat wil Deniz weten?", "Deniz ne bilmek istiyor?"),
  ("Can vroeg gisteren of de maan ons volgt.", "Can dün ayın bizi takip edip etmediğini sordu.", "Wat vroeg Can?", "Can ne sordu?"),
  ("Papa gaat het morgen opzoeken.", "Babam yarın araştıracak.", "Wat gaat papa doen?", "Babam ne yapacak?")),
S(("Volgens de minister is er genoeg geld.", "Bakana göre yeterince para var.", "Wat zegt de minister?", "Bakan ne diyor?"),
  ("De oppositie zei gisteren dat dat niet klopt.", "Muhalefet dün bunun doğru olmadığını söyledi.", "Wat zei de oppositie?", "Muhalefet ne dedi?"),
  ("Volgende week debatteert de Kamer erover.", "Gelecek hafta Meclis bunu tartışacak.", "Wat doet de Kamer volgende week?", "Meclis gelecek hafta ne yapacak?")),
S(("Naar verluidt stopt de bekende presentator.", "Söylendiğine göre ünlü sunucu bırakıyor.", "Wat doet de presentator naar verluidt?", "Söylendiğine göre sunucu ne yapıyor?"),
  ("Hij zei vorig jaar nog dat hij nooit zou stoppen.", "Geçen yıl hiç bırakmayacağını söylemişti.", "Wat zei hij vorig jaar?", "Geçen yıl ne demişti?"),
  ("Vanavond vertelt hij het zelf in zijn programma.", "Bu akşam bunu kendisi programında anlatacak.", "Wanneer vertelt hij het zelf?", "Bunu ne zaman kendisi anlatacak?")),
]))
B.append(("Evi yalıtmak: {de zonnepanelen}, {isoleren}, {de subsidie}", W("""
de zonnepanelen = güneş panelleri
isoleren = yalıtmak
de isolatie = yalıtım
de subsidie = devlet desteği, hibe
het dubbel glas = çift cam
de energierekening = enerji faturası
besparen = tasarruf etmek
tochten = cereyan yapmak
duurzaam = sürdürülebilir
"""), [
S(("Henk heeft al jaren zonnepanelen op zijn dak.", "Henk'in yıllardır çatısında güneş panelleri var.", "Wat heeft Henk op zijn dak?", "Henk'in çatısında ne var?"),
  ("Hij legde ze in 2015, na lang twijfelen.", "Onları uzun tereddütten sonra 2015'te koydurdu.", "Wanneer legde hij ze?", "Onları ne zaman koydurdu?"),
  ("Volgend jaar komen er nog vier panelen bij.", "Gelecek yıl dört panel daha eklenecek.", "Wat komt er volgend jaar bij?", "Gelecek yıl ne eklenecek?")),
S(("Ons huis tocht bij de ramen.", "Evimiz pencerelerden cereyan yapıyor.", "Waar tocht het huis?", "Ev nereden cereyan yapıyor?"),
  ("Vorige winter zaten we met dekens op de bank.", "Geçen kış kanepede battaniyelerle oturduk.", "Hoe zaten ze vorige winter?", "Geçen kış nasıl oturdular?"),
  ("De verhuurder zal dubbel glas laten plaatsen.", "Ev sahibi çift cam taktıracak.", "Wat zal de verhuurder laten plaatsen?", "Ev sahibi ne taktıracak?")),
S(("Voor isolatie kun je subsidie krijgen.", "Yalıtım için devlet desteği alabilirsin.", "Waarvoor kun je subsidie krijgen?", "Ne için destek alabilirsin?"),
  ("Henk vroeg vorig jaar subsidie aan voor zijn zolder.", "Henk geçen yıl çatı katı için destek başvurusu yaptı.", "Waarvoor vroeg Henk subsidie aan?", "Henk ne için başvurdu?"),
  ("Hij krijgt de helft van de kosten terug.", "Masrafların yarısını geri alacak.", "Hoeveel krijgt hij terug?", "Ne kadar geri alacak?")),
S(("Een warme trui aantrekken is de goedkoopste besparing.", "Sıcak bir kazak giymek en ucuz tasarruf.", "Wat is de goedkoopste besparing?", "En ucuz tasarruf ne?"),
  ("Henk zette vroeger de verwarming nooit hoger dan achttien.", "Henk eskiden kaloriferi asla on sekizden fazla açmazdı.", "Hoe hoog zette Henk de verwarming?", "Henk kaloriferi kaça açardı?"),
  ("Dit jaar probeert papa negentien graden.", "Bu yıl babam on dokuz dereceyi deneyecek.", "Wat probeert papa dit jaar?", "Babam bu yıl neyi deneyecek?")),
S(("Huurders kunnen zelf geen zonnepanelen leggen.", "Kiracılar kendileri güneş paneli koyamaz.", "Wat kunnen huurders niet?", "Kiracılar neyi yapamaz?"),
  ("Mama vroeg het toch aan de verhuurder.", "Annem yine de ev sahibine sordu.", "Wat deed mama toch?", "Annem yine de ne yaptı?"),
  ("Hij zal er volgend jaar over nadenken.", "Gelecek yıl bunu düşünecek.", "Wat zal de verhuurder doen?", "Ev sahibi ne yapacak?")),
S(("Duurzaam wonen is goed voor de portemonnee en de aarde.", "Sürdürülebilir yaşamak cüzdan ve dünya için iyi.", "Waarvoor is duurzaam wonen goed?", "Sürdürülebilir yaşamak ne için iyi?"),
  ("In het dorp van papa verwarmden ze vroeger met hout.", "Babamın köyünde eskiden odunla ısınırlardı.", "Waarmee verwarmden ze vroeger?", "Eskiden neyle ısınırlardı?"),
  ("Papa's broer zet volgend jaar zonnepanelen op de stal.", "Babamın kardeşi gelecek yıl ahırın üstüne güneş paneli koyacak.", "Wat doet papa's broer volgend jaar?", "Babamın kardeşi gelecek yıl ne yapacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 389
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=390):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[389:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
