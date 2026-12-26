import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Bakım: {de mantelzorg}, {zorgen voor}", W("""
de mantelzorg = yakınına bakım (gönüllü)
de mantelzorger = yakınına bakan kişi
zorgen voor = bakmak, ilgilenmek
de thuiszorg = evde bakım hizmeti
de boodschappen doen = alışveriş yapmak
de medicijnen = ilaçlar
vergeetachtig = unutkan
zwaar = ağır, zor
ontlasten = yükünü hafifletmek
"""), [
S(("Mama zorgt elke week voor opa.", "Annem her hafta dedeye bakıyor.", "Voor wie zorgt mama?", "Annesi kime bakıyor?"),
  ("Vorige week reed ze twee keer naar Rotterdam.", "Geçen hafta iki kez Rotterdam'a gitti.", "Hoe vaak reed ze naar Rotterdam?", "Rotterdam'a kaç kez gitti?"),
  ("Volgende week gaat papa mee.", "Gelecek hafta babam da gidecek.", "Wie gaat volgende week mee?", "Gelecek hafta kim gidecek?")),
S(("Opa wordt een beetje vergeetachtig.", "Dede biraz unutkan oluyor.", "Hoe wordt opa?", "Dede nasıl oluyor?"),
  ("Hij vergat gisteren zijn medicijnen in te nemen.", "Dün ilaçlarını içmeyi unuttu.", "Wat vergat opa?", "Dede neyi unuttu?"),
  ("We gaan een pillendoos met dagen kopen.", "Günlü bir ilaç kutusu alacağız.", "Wat gaan ze kopen?", "Ne alacaklar?")),
S(("Mama doet de boodschappen voor oma en opa.", "Annem anneanne ve dede için alışveriş yapıyor.", "Wat doet mama voor hen?", "Annesi onlar için ne yapıyor?"),
  ("Vroeger deed oma alles zelf.", "Eskiden anneanne her şeyi kendisi yapardı.", "Wie deed vroeger alles?", "Eskiden her şeyi kim yapardı?"),
  ("Straks bestellen we de boodschappen online.", "Yakında alışverişi internetten sipariş edeceğiz.", "Hoe bestellen ze straks?", "Yakında nasıl sipariş edecekler?")),
S(("Mantelzorg is soms zwaar.", "Yakın bakımı bazen ağırdır.", "Wat is soms zwaar?", "Ne bazen ağırdır?"),
  ("Mama was vorige maand heel moe.", "Annem geçen ay çok yorgundu.", "Hoe was mama vorige maand?", "Annesi geçen ay nasıldı?"),
  ("Tante gaat haar ontlasten.", "Teyzem onun yükünü hafifletecek.", "Wie gaat haar ontlasten?", "Onun yükünü kim hafifletecek?")),
S(("Twee keer per week komt de thuiszorg.", "Haftada iki kez evde bakım geliyor.", "Hoe vaak komt de thuiszorg?", "Evde bakım ne sıklıkla geliyor?"),
  ("De huisarts had het voor ons aangevraagd.", "Aile hekimi bunu bizim için istemişti.", "Wie had het aangevraagd?", "Bunu kim istemişti?"),
  ("Misschien komen ze straks vaker.", "Belki ileride daha sık gelecekler.", "Wanneer komen ze misschien vaker?", "Belki ne zaman daha sık gelecekler?")),
S(("In Turkije zorgt de familie voor de ouderen.", "Türkiye'de yaşlılara aile bakar.", "Wie zorgt in Turkije voor de ouderen?", "Türkiye'de yaşlılara kim bakar?"),
  ("Papa's broer zorgde jarenlang voor dede.", "Babamın kardeşi yıllarca dedeye baktı.", "Wie zorgde voor dede?", "Dedeye kim baktı?"),
  ("Misschien gaan oma en opa dichterbij wonen.", "Belki anneanne ve dede daha yakına taşınacak.", "Wat gaan oma en opa misschien doen?", "Anneanne ve dede belki ne yapacak?")),
]))
B.append(("Araba işleri: {de APK}, {het rijbewijs}", W("""
de APK = araç muayenesi
gekeurd worden = muayene edilmek
het rijbewijs = ehliyet
omwisselen = değiştirmek (başka ülkenin belgesini)
het rijexamen = ehliyet sınavı
de rijles = sürücü kursu dersi
de flitser = radar (hız kamerası)
geflitst worden = radara yakalanmak
de boete = ceza
de parkeervergunning = park izni
"""), [
S(("Onze auto moet elk jaar naar de APK.", "Arabamız her yıl muayeneye gitmeli.", "Waarheen moet de auto elk jaar?", "Araba her yıl nereye gitmeli?"),
  ("Vorig jaar werd hij afgekeurd door de remmen.", "Geçen yıl frenler yüzünden muayeneden geçmedi.", "Waarom werd de auto afgekeurd?", "Araba neden geçmedi?"),
  ("Dit jaar wordt hij vast goedgekeurd.", "Bu yıl kesin geçecek.", "Wat gebeurt er dit jaar?", "Bu yıl ne olacak?")),
S(("Papa's Turkse rijbewijs is hier niet geldig.", "Babamın Türk ehliyeti burada geçerli değil.", "Welk rijbewijs is niet geldig?", "Hangi ehliyet geçerli değil?"),
  ("Hij kon het niet omwisselen.", "Onu değiştiremedi.", "Wat kon hij niet?", "Neyi yapamadı?"),
  ("Hij moest opnieuw rijexamen doen.", "Yeniden ehliyet sınavına girmesi gerekti.", "Wat moest hij doen?", "Ne yapması gerekti?")),
S(("Mama neemt rijles.", "Annem sürücü kursuna gidiyor.", "Wat neemt mama?", "Annesi ne alıyor?"),
  ("In Turkije reed ze nooit zelf.", "Türkiye'de hiç kendisi araba sürmezdi.", "Reed mama in Turkije?", "Annesi Türkiye'de araba sürer miydi?"),
  ("Over een maand doet ze examen.", "Bir ay sonra sınava girecek.", "Wanneer doet ze examen?", "Ne zaman sınava girecek?")),
S(("Pas op, daar staat een flitser.", "Dikkat, orada radar var.", "Wat staat daar?", "Orada ne var?"),
  ("Papa werd vorige week geflitst.", "Babam geçen hafta radara yakalandı.", "Wat gebeurde er met papa?", "Babasına ne oldu?"),
  ("De boete komt over een paar weken met de post.", "Ceza birkaç hafta sonra postayla gelecek.", "Hoe komt de boete?", "Ceza nasıl gelecek?")),
S(("Hij reed vijf kilometer te hard.", "Beş kilometre fazla hızla gitti.", "Hoeveel te hard reed hij?", "Ne kadar fazla hızla gitti?"),
  ("Het kostte hem veertig euro.", "Ona kırk avroya mal oldu.", "Hoeveel kostte het?", "Ne kadara mal oldu?"),
  ("Voortaan zet hij de cruisecontrol aan.", "Bundan sonra hız sabitleyiciyi açacak.", "Wat doet hij voortaan?", "Bundan sonra ne yapacak?")),
S(("In onze straat heb je een parkeervergunning nodig.", "Bizim sokakta park izni gerekiyor.", "Wat heb je nodig?", "Neye ihtiyacın var?"),
  ("We hebben hem online aangevraagd.", "İnternetten başvurduk.", "Hoe vroegen ze hem aan?", "Nasıl başvurdular?"),
  ("Voor bezoek kopen we straks een dagkaart.", "Misafirler için birazdan günlük kart alacağız.", "Wat kopen ze voor bezoek?", "Misafirler için ne alacaklar?")),
]))
B.append(("Taziye: {condoleren}, {de begrafenis}", W("""
overlijden = vefat etmek
overleden = vefat etmiş
de begrafenis = cenaze, defin
condoleren = taziyede bulunmak
gecondoleerd = başınız sağ olsun
de rouwkaart = vefat duyurusu kartı
het verdriet = acı, keder
sterkte! = Allah sabır versin / güç diliyorum
missen = özlemek
herinneren = hatırlamak
"""), [
S(("Bram is er niet. Zijn vader is overleden.", "Bram yok. Babası vefat etti.", "Waarom is Bram er niet?", "Bram neden yok?"),
  ("Hij overleed afgelopen zondag in het ziekenhuis.", "Geçen pazar hastanede vefat etti.", "Wanneer overleed hij?", "Ne zaman vefat etti?"),
  ("De begrafenis is vrijdag.", "Cenaze cuma günü.", "Wanneer is de begrafenis?", "Cenaze ne zaman?")),
S(("Wat zeg je tegen iemand die verdriet heeft?", "Acısı olan birine ne dersin?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("Sophie zei: gecondoleerd, en veel sterkte.", "Sophie: başınız sağ olsun, sabır diliyorum, dedi.", "Wat zei Sophie?", "Sophie ne dedi?"),
  ("Papa zal een kaart sturen.", "Babam bir kart gönderecek.", "Wat zal papa sturen?", "Babası ne gönderecek?")),
S(("Het team stuurt bloemen.", "Ekip çiçek gönderiyor.", "Wat stuurt het team?", "Ekip ne gönderiyor?"),
  ("Iedereen schreef iets op de kaart.", "Herkes karta bir şey yazdı.", "Wat deed iedereen?", "Herkes ne yaptı?"),
  ("Willem brengt ze morgen langs.", "Willem yarın götürecek.", "Wie brengt ze langs?", "Kim götürecek?")),
S(("Bij ons wordt iemand binnen een dag begraven.", "Bizde biri bir gün içinde defnedilir.", "Wanneer wordt iemand begraven?", "Biri ne zaman defnedilir?"),
  ("Toen opa Ahmets broer overleed, gingen we naar de moskee.", "Ahmet dedenin kardeşi vefat edince camiye gittik.", "Waar gingen ze naartoe?", "Nereye gittiler?"),
  ("Bij Brams vader zal het een week duren. Dat is hier normaal.", "Bram'ın babasında bir hafta sürecek. Burada bu normal.", "Hoe lang zal het duren?", "Ne kadar sürecek?")),
S(("Bram mist zijn vader heel erg.", "Bram babasını çok özlüyor.", "Wie mist Bram?", "Bram kimi özlüyor?"),
  ("Zijn vader leerde hem vissen.", "Babası ona balık tutmayı öğretti.", "Wat leerde zijn vader hem?", "Babası ona ne öğretti?"),
  ("Die herinnering zal altijd blijven.", "O anı her zaman kalacak.", "Wat zal altijd blijven?", "Ne her zaman kalacak?")),
S(("Na een paar weken is Bram weer op het werk.", "Birkaç hafta sonra Bram yine işte.", "Wanneer is Bram weer op het werk?", "Bram ne zaman işe dönüyor?"),
  ("Papa vroeg hoe het met hem ging.", "Babam onun nasıl olduğunu sordu.", "Wat vroeg papa?", "Babası ne sordu?"),
  ("Hij gaat met hem een keer lunchen.", "Onunla bir gün öğle yemeğine çıkacak.", "Wat gaat hij doen?", "Ne yapacak?")),
]))
B.append(("Ev işi paylaşımı: {de taakverdeling}", W("""
de taakverdeling = görev dağılımı
het huishouden = ev işleri
verdelen = paylaştırmak
eerlijk = adil
de beurt = sıra
het rooster = çizelge
om de beurt = sırayla
zich ergeren aan = -den rahatsız olmak
afspreken = kararlaştırmak
"""), [
S(("Bij ons verdelen we het huishouden.", "Bizde ev işlerini paylaşıyoruz.", "Wat verdelen ze?", "Neyi paylaşıyorlar?"),
  ("In Turkije deed mama bijna alles.", "Türkiye'de annem neredeyse her şeyi yapardı.", "Wie deed in Turkije bijna alles?", "Türkiye'de neredeyse her şeyi kim yapardı?"),
  ("Nu mama werkt, gaat papa meer doen.", "Annem çalıştığına göre babam daha çok iş yapacak.", "Wie gaat meer doen?", "Kim daha çok yapacak?")),
S(("Op de koelkast hangt een rooster.", "Buzdolabında bir çizelge asılı.", "Wat hangt op de koelkast?", "Buzdolabında ne asılı?"),
  ("Deniz maakte het rooster met kleuren.", "Deniz çizelgeyi renklerle yaptı.", "Wie maakte het rooster?", "Çizelgeyi kim yaptı?"),
  ("Elke zondag maken we een nieuw rooster.", "Her pazar yeni bir çizelge yapacağız.", "Wanneer maken ze een nieuw rooster?", "Ne zaman yeni çizelge yapacaklar?")),
S(("We doen de afwas om de beurt.", "Bulaşığı sırayla yıkıyoruz.", "Hoe doen ze de afwas?", "Bulaşığı nasıl yıkıyorlar?"),
  ("Gisteren was het de beurt van Can.", "Dün Can'ın sırasıydı.", "Wiens beurt was het gisteren?", "Dün kimin sırasıydı?"),
  ("Morgen is het mijn beurt.", "Yarın benim sıram.", "Wiens beurt is het morgen?", "Yarın kimin sırası?")),
S(("Mama ergert zich aan sokken op de vloer.", "Annem yerdeki çoraplardan rahatsız oluyor.", "Waaraan ergert mama zich?", "Annesi neden rahatsız oluyor?"),
  ("Papa liet ze weer in de badkamer liggen.", "Babam onları yine banyoda bıraktı.", "Waar liet papa ze liggen?", "Babası onları nerede bıraktı?"),
  ("Hij gaat er beter op letten.", "Buna daha çok dikkat edecek.", "Waarop gaat hij letten?", "Neye dikkat edecek?")),
S(("Is dit eerlijk verdeeld?", "Bu adil paylaştırıldı mı?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Ze vond dat ze meer deed dan Can.", "Can'dan daha çok iş yaptığını düşündü.", "Wat vond Deniz?", "Deniz ne düşündü?"),
  ("Can krijgt er een taak bij.", "Can'a bir görev daha eklenecek.", "Wat krijgt Can?", "Can'a ne olacak?")),
S(("We spreken af wie wat doet.", "Kimin ne yapacağını kararlaştırıyoruz.", "Wat spreken ze af?", "Neyi kararlaştırıyorlar?"),
  ("Henk en zijn vrouw deden dat al vijftig jaar.", "Henk ve karısı bunu elli yıldır yapıyordu.", "Hoe lang deden Henk en zijn vrouw dat?", "Henk ve karısı bunu ne zamandır yapıyordu?"),
  ("Dan hoeft niemand ruzie te maken.", "O zaman kimsenin kavga etmesine gerek kalmayacak.", "Wat hoeft dan niet?", "O zaman neye gerek kalmayacak?")),
]))
B.append(("Sırt ağrısı: {de fysiotherapeut}, {de houding}", W("""
de rugpijn = sırt ağrısı
de fysiotherapeut = fizyoterapist
de oefening = egzersiz
de houding = duruş
rechtop zitten = dik oturmak
tillen = kaldırmak (ağır şey)
de nek = boyun
stijf = tutulmuş, sert
het bureau = çalışma masası
"""), [
S(("Papa heeft al weken rugpijn.", "Babamın haftalardır sırt ağrısı var.", "Wat heeft papa?", "Babasının neyi var?"),
  ("Het begon toen hij de kast tilde.", "Dolabı kaldırdığında başladı.", "Wanneer begon het?", "Ne zaman başladı?"),
  ("Morgen gaat hij naar de fysiotherapeut.", "Yarın fizyoterapiste gidecek.", "Waar gaat hij morgen naartoe?", "Yarın nereye gidecek?")),
S(("Je moet tillen met je benen, niet met je rug.", "Bacaklarınla kaldırmalısın, sırtınla değil.", "Hoe moet je tillen?", "Nasıl kaldırmalısın?"),
  ("Niemand had me dat ooit verteld.", "Bunu bana kimse söylememişti.", "Wat had niemand verteld?", "Kim ne söylememişti?"),
  ("Ik zal het voortaan goed doen.", "Bundan sonra doğru yapacağım.", "Wat zal papa voortaan doen?", "Babası bundan sonra ne yapacak?")),
S(("De fysiotherapeut geeft hem oefeningen.", "Fizyoterapist ona egzersizler veriyor.", "Wat geeft de fysiotherapeut?", "Fizyoterapist ne veriyor?"),
  ("Hij deed ze de eerste week elke dag.", "İlk hafta her gün yaptı.", "Wanneer deed hij ze?", "Ne zaman yaptı?"),
  ("Na zes weken is zijn rug weer sterk.", "Altı hafta sonra sırtı yine güçlü olacak.", "Hoe is zijn rug na zes weken?", "Altı hafta sonra sırtı nasıl olacak?")),
S(("Zit rechtop achter je bureau.", "Masanda dik otur.", "Hoe moet je zitten?", "Nasıl oturmalısın?"),
  ("Mijn nek was helemaal stijf na de vergadering.", "Toplantıdan sonra boynum tamamen tutulmuştu.", "Wat was stijf?", "Ne tutulmuştu?"),
  ("Ik ga een betere stoel vragen.", "Daha iyi bir sandalye isteyeceğim.", "Wat gaat hij vragen?", "Ne isteyecek?")),
S(("Elk uur sta ik even op.", "Her saat biraz ayağa kalkıyorum.", "Wat doet papa elk uur?", "Babası her saat ne yapıyor?"),
  ("Vroeger zat ik acht uur achter elkaar.", "Eskiden sekiz saat aralıksız otururdum.", "Hoe lang zat hij vroeger?", "Eskiden ne kadar otururdu?"),
  ("Mijn telefoon gaat me eraan herinneren.", "Telefonum bana hatırlatacak.", "Wat gaat hem eraan herinneren?", "Ona ne hatırlatacak?")),
S(("Een goede houding voorkomt veel pijn.", "İyi bir duruş çok ağrıyı önler.", "Wat voorkomt veel pijn?", "Çok ağrıyı ne önler?"),
  ("Opa had zijn hele leven last van zijn rug.", "Dede bütün hayatı boyunca sırtından çekti.", "Waarvan had opa last?", "Dede neyden çekti?"),
  ("Dat zal mij niet gebeuren.", "Bu benim başıma gelmeyecek.", "Wat zal papa niet gebeuren?", "Babasının başına ne gelmeyecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 304
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=305):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[304:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
