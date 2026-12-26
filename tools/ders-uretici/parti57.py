import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Vergi beyanı: {de belastingaangifte}, {DigiD}", W("""
de belasting = vergi
de belastingaangifte = vergi beyannamesi
aangifte doen = beyanda bulunmak
de Belastingdienst = vergi dairesi
DigiD = devletin dijital kimliği
inloggen = giriş yapmak
terugkrijgen = geri almak
bijbetalen = üstüne ödemek
de deadline = son tarih
het formulier = form
"""), [
S(("Elk voorjaar doen we belastingaangifte.", "Her ilkbahar vergi beyannamesi veriyoruz.", "Wanneer doen ze aangifte?", "Ne zaman beyanname veriyorlar?"),
  ("Vorig jaar deed papa het voor het eerst zelf.", "Geçen yıl babam ilk kez kendisi yaptı.", "Wat deed papa vorig jaar?", "Babası geçen yıl ne yaptı?"),
  ("Dit jaar gaat mama het doen.", "Bu yıl annem yapacak.", "Wie gaat het dit jaar doen?", "Bu yıl kim yapacak?")),
S(("Je logt in met je DigiD.", "DigiD'inle giriş yaparsın.", "Waarmee log je in?", "Neyle giriş yaparsın?"),
  ("Papa was zijn wachtwoord vergeten.", "Babam şifresini unutmuştu.", "Wat was papa vergeten?", "Babası neyi unutmuştu?"),
  ("Hij krijgt binnen vijf dagen een brief met een nieuwe code.", "Beş gün içinde yeni kodlu bir mektup alacak.", "Wat krijgt hij?", "Ne alacak?")),
S(("Het formulier is al grotendeels ingevuld.", "Form büyük ölçüde zaten doldurulmuş.", "Hoe is het formulier?", "Form nasıl?"),
  ("De Belastingdienst had alles al klaargezet.", "Vergi dairesi her şeyi önceden hazırlamıştı.", "Wat had de Belastingdienst gedaan?", "Vergi dairesi ne yapmıştı?"),
  ("We hoeven alleen nog te controleren.", "Sadece kontrol etmemiz gerekecek.", "Wat moeten ze nog doen?", "Ne yapmaları gerekecek?")),
S(("We krijgen tweehonderd euro terug.", "İki yüz avro geri alıyoruz.", "Hoeveel krijgen ze terug?", "Ne kadar geri alıyorlar?"),
  ("Vorig jaar moesten we juist bijbetalen.", "Geçen yıl tam tersine üstüne ödememiz gerekti.", "Wat moesten ze vorig jaar?", "Geçen yıl ne yapmaları gerekti?"),
  ("Het geld komt over een paar weken op de rekening.", "Para birkaç hafta sonra hesaba gelecek.", "Wanneer komt het geld?", "Para ne zaman gelecek?")),
S(("De deadline is één mei.", "Son tarih bir mayıs.", "Wanneer is de deadline?", "Son tarih ne zaman?"),
  ("Henk deed zijn aangifte altijd op het laatste moment.", "Henk beyannamesini hep son anda verirdi.", "Wanneer deed Henk zijn aangifte?", "Henk beyannamesini ne zaman verirdi?"),
  ("Als je te laat bent, kun je een boete krijgen.", "Geç kalırsan ceza alabilirsin.", "Wat gebeurt er als je te laat bent?", "Geç kalırsan ne olur?")),
S(("Snap je dit formulier?", "Bu formu anlıyor musun?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Fatima vroeg of mama haar kon helpen.", "Fatima annemin ona yardım edip edemeyeceğini sordu.", "Wat vroeg Fatima?", "Fatima ne sordu?"),
  ("Zaterdag gaan ze het samen invullen.", "Cumartesi birlikte dolduracaklar.", "Wat doen ze zaterdag?", "Cumartesi ne yapacaklar?")),
]))
B.append(("Enerji faturası: {de energierekening}, {besparen}", W("""
de energierekening = enerji faturası
het gas = doğalgaz
de stroom = elektrik akımı
de meterstand = sayaç değeri
het voorschot = avans (aylık ödeme)
de jaarafrekening = yıllık hesap
besparen = tasarruf etmek
de verwarming lager zetten = kaloriferi kısmak
het contract = sözleşme
overstappen = (başka firmaya) geçmek
"""), [
S(("De energierekening is dit jaar heel hoog.", "Enerji faturası bu yıl çok yüksek.", "Hoe is de energierekening?", "Enerji faturası nasıl?"),
  ("We betaalden vorig jaar honderdtwintig euro per maand.", "Geçen yıl ayda yüz yirmi avro ödedik.", "Hoeveel betaalden ze per maand?", "Ayda ne kadar ödediler?"),
  ("Het voorschot gaat omhoog naar honderdzestig.", "Avans yüz altmışa çıkacak.", "Hoe hoog wordt het voorschot?", "Avans ne kadar olacak?")),
S(("Papa geeft de meterstand door.", "Babam sayaç değerini bildiriyor.", "Wat geeft papa door?", "Babası neyi bildiriyor?"),
  ("Hij had een foto van de meter gemaakt.", "Sayacın fotoğrafını çekmişti.", "Waarvan had hij een foto gemaakt?", "Neyin fotoğrafını çekmişti?"),
  ("Over een week krijgen we de jaarafrekening.", "Bir hafta sonra yıllık hesabı alacağız.", "Wat krijgen ze over een week?", "Bir hafta sonra ne alacaklar?")),
S(("We moeten besparen.", "Tasarruf etmemiz gerekiyor.", "Wat moeten ze doen?", "Ne yapmaları gerekiyor?"),
  ("Mama zette de verwarming een graad lager.", "Annem kaloriferi bir derece kıstı.", "Wat deed mama?", "Annesi ne yaptı?"),
  ("We gaan korter douchen.", "Daha kısa duş alacağız.", "Hoe gaan ze douchen?", "Nasıl duş alacaklar?")),
S(("Doe het licht uit als je de kamer uitgaat.", "Odadan çıkınca ışığı kapat.", "Wat moet je doen?", "Ne yapmalısın?"),
  ("Can liet de hele nacht zijn lamp aan.", "Can bütün gece lambasını açık bıraktı.", "Wat liet Can aan?", "Can neyi açık bıraktı?"),
  ("Hij zal er voortaan aan denken.", "Bundan sonra aklında tutacak.", "Wat zal hij voortaan doen?", "Bundan sonra ne yapacak?")),
S(("Ons contract loopt volgende maand af.", "Sözleşmemiz gelecek ay bitiyor.", "Wanneer loopt het contract af?", "Sözleşme ne zaman bitiyor?"),
  ("Henk is vorig jaar overgestapt.", "Henk geçen yıl başka firmaya geçti.", "Wat deed Henk vorig jaar?", "Henk geçen yıl ne yaptı?"),
  ("Wij gaan de prijzen vergelijken.", "Biz fiyatları karşılaştıracağız.", "Wat gaan ze vergelijken?", "Neyi karşılaştıracaklar?")),
S(("Zonnepanelen zijn duur, maar ze besparen veel.", "Güneş panelleri pahalı ama çok tasarruf sağlıyor.", "Wat besparen zonnepanelen?", "Güneş panelleri ne sağlıyor?"),
  ("De buren hebben er vorig jaar tien laten leggen.", "Komşular geçen yıl on tane taktırdı.", "Hoeveel lieten de buren leggen?", "Komşular kaç tane taktırdı?"),
  ("Misschien kopen wij ze ook, als we het huis kopen.", "Belki biz de alırız, evi satın alırsak.", "Wanneer kopen ze misschien zonnepanelen?", "Belki ne zaman güneş paneli alacaklar?")),
]))
B.append(("Sigorta: {de verzekering}, {het eigen risico}", W("""
de verzekering = sigorta
verzekerd zijn = sigortalı olmak
de zorgverzekering = sağlık sigortası
het eigen risico = muafiyet (kendi ödediğin kısım)
de premie = prim
de schade = hasar
schade melden = hasar bildirmek
vergoeden = karşılamak, ödemek
de inboedelverzekering = ev eşyası sigortası
"""), [
S(("Iedereen in Nederland moet een zorgverzekering hebben.", "Hollanda'da herkesin sağlık sigortası olmak zorunda.", "Wat moet iedereen hebben?", "Herkesin neyi olmalı?"),
  ("Toen we net hier waren, wisten we dat niet.", "Buraya yeni geldiğimizde bunu bilmiyorduk.", "Wat wisten ze niet?", "Neyi bilmiyorlardı?"),
  ("In december gaan we een nieuwe verzekering kiezen.", "Aralıkta yeni bir sigorta seçeceğiz.", "Wat gaan ze in december doen?", "Aralıkta ne yapacaklar?")),
S(("Het eigen risico is vierhonderd euro.", "Muafiyet dört yüz avro.", "Hoe hoog is het eigen risico?", "Muafiyet ne kadar?"),
  ("Mama moest de bril zelf betalen.", "Annem gözlüğü kendisi ödemek zorunda kaldı.", "Wat moest mama zelf betalen?", "Annesi neyi kendisi ödedi?"),
  ("Volgend jaar nemen we een aanvullende verzekering.", "Seneye ek sigorta yaptıracağız.", "Wat nemen ze volgend jaar?", "Seneye ne yaptıracaklar?")),
S(("De huisarts wordt altijd vergoed.", "Aile hekimi her zaman karşılanır.", "Wat wordt altijd vergoed?", "Her zaman ne karşılanır?"),
  ("De tandarts werd niet vergoed.", "Diş hekimi karşılanmadı.", "Wat werd niet vergoed?", "Ne karşılanmadı?"),
  ("De verzekering zal de operatie vergoeden.", "Sigorta ameliyatı karşılayacak.", "Wat zal de verzekering vergoeden?", "Sigorta neyi karşılayacak?")),
S(("Er is waterschade in de badkamer.", "Banyoda su hasarı var.", "Waar is waterschade?", "Nerede su hasarı var?"),
  ("De wasmachine was in de nacht gaan lekken.", "Çamaşır makinesi gece akmaya başlamıştı.", "Wat was er gebeurd?", "Ne olmuştu?"),
  ("Papa gaat de schade vandaag melden.", "Babam hasarı bugün bildirecek.", "Wat gaat papa doen?", "Babası ne yapacak?")),
S(("Zijn we daarvoor verzekerd?", "Buna karşı sigortalı mıyız?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Gelukkig hadden we een inboedelverzekering afgesloten.", "Neyse ki ev eşyası sigortası yaptırmıştık.", "Welke verzekering hadden ze?", "Hangi sigortaları vardı?"),
  ("Er komt morgen iemand kijken.", "Yarın biri bakmaya gelecek.", "Wie komt er morgen?", "Yarın kim gelecek?")),
S(("De premie gaat elk jaar omhoog.", "Prim her yıl artıyor.", "Wat gaat elk jaar omhoog?", "Her yıl ne artıyor?"),
  ("In Turkije betaalden we veel minder.", "Türkiye'de çok daha az ödüyorduk.", "Hoeveel betaalden ze in Turkije?", "Türkiye'de ne kadar ödüyorlardı?"),
  ("We zullen goed vergelijken voordat we kiezen.", "Seçmeden önce iyice karşılaştıracağız.", "Wat zullen ze eerst doen?", "Önce ne yapacaklar?")),
]))
B.append(("İş görüşmesi: {het sollicitatiegesprek}", W("""
solliciteren = iş başvurusu yapmak
het sollicitatiegesprek = iş görüşmesi
de vacature = açık pozisyon
de motivatiebrief = niyet mektubu
het cv = özgeçmiş
de ervaring = deneyim
de sterke kant = güçlü yön
het salaris = maaş
uitgenodigd worden = davet edilmek
aangenomen worden = işe alınmak
"""), [
S(("Mama solliciteert op een baan als onderwijsassistent.", "Annem öğretmen yardımcılığı işine başvuruyor.", "Waarop solliciteert mama?", "Annesi neye başvuruyor?"),
  ("Ze schreef een motivatiebrief van één pagina.", "Bir sayfalık niyet mektubu yazdı.", "Wat schreef ze?", "Ne yazdı?"),
  ("Ze stuurt haar cv vanavond op.", "Bu akşam özgeçmişini gönderecek.", "Wanneer stuurt ze haar cv op?", "Özgeçmişini ne zaman gönderecek?")),
S(("Ze is uitgenodigd voor een gesprek.", "Görüşmeye davet edildi.", "Waarvoor is ze uitgenodigd?", "Neye davet edildi?"),
  ("Papa oefende gisteren de vragen met haar.", "Babam dün onunla soruları çalıştı.", "Wat deed papa gisteren?", "Babası dün ne yaptı?"),
  ("Het gesprek is morgen om tien uur.", "Görüşme yarın saat onda.", "Wanneer is het gesprek?", "Görüşme ne zaman?")),
S(("Vertel eens iets over uzelf.", "Biraz kendinizden bahsedin.", "Wat vraagt de directeur?", "Müdür ne istiyor?"),
  ("Ik heb twaalf jaar lesgegeven in Turkije.", "Türkiye'de on iki yıl ders verdim.", "Hoe lang gaf ze les?", "Ne kadar ders verdi?"),
  ("Hier wil ik weer voor de klas staan.", "Burada yeniden sınıfın önünde durmak istiyorum.", "Wat wil ze hier?", "Burada ne istiyor?")),
S(("Wat zijn uw sterke kanten?", "Güçlü yönleriniz nelerdir?", "Wat vraagt hij?", "Ne soruyor?"),
  ("Ik heb altijd veel geduld gehad met kinderen.", "Çocuklara karşı hep çok sabırlı oldum.", "Waarmee had ze geduld?", "Kime karşı sabırlıydı?"),
  ("En ik zal snel leren hoe het hier werkt.", "Ve burada işlerin nasıl yürüdüğünü çabucak öğreneceğim.", "Wat zal ze snel leren?", "Neyi çabucak öğrenecek?")),
S(("Heeft u nog vragen voor ons?", "Bize sormak istediğiniz bir şey var mı?", "Wat vraagt de directeur aan het eind?", "Müdür sonunda ne soruyor?"),
  ("Ze vroeg naar het salaris en de uren.", "Maaşı ve saatleri sordu.", "Waarnaar vroeg ze?", "Neyi sordu?"),
  ("Ze horen het binnen een week.", "Bir hafta içinde haber alacaklar.", "Wanneer horen ze het?", "Ne zaman haber alacaklar?")),
S(("Mama is aangenomen!", "Annem işe alındı!", "Wat is er met mama?", "Annesine ne oldu?"),
  ("Ze had het niet verwacht.", "Bunu beklemiyordu.", "Had ze het verwacht?", "Bunu bekliyor muydu?"),
  ("Na de zomer begint ze op een basisschool.", "Yazdan sonra bir ilkokulda başlayacak.", "Wanneer begint ze?", "Ne zaman başlayacak?")),
]))
B.append(("Devlet desteği: {de toeslag}, {de kinderbijslag}", W("""
de toeslag = (devlet) yardım, ödenek
de huurtoeslag = kira yardımı
de zorgtoeslag = sağlık sigortası yardımı
de kinderbijslag = çocuk parası
aanvragen = başvurmak
het inkomen = gelir
terugbetalen = geri ödemek
recht hebben op = hakkı olmak
de wijziging doorgeven = değişikliği bildirmek
"""), [
S(("Elke drie maanden krijgen we kinderbijslag.", "Her üç ayda bir çocuk parası alıyoruz.", "Wat krijgen ze elke drie maanden?", "Her üç ayda ne alıyorlar?"),
  ("We vroegen het aan toen Can werd ingeschreven.", "Can kaydedildiğinde başvurduk.", "Wanneer vroegen ze het aan?", "Ne zaman başvurdular?"),
  ("We blijven het krijgen tot hun achttiende.", "On sekiz yaşlarına kadar almaya devam edeceğiz.", "Tot wanneer krijgen ze het?", "Ne zamana kadar alacaklar?")),
S(("Heb je recht op zorgtoeslag?", "Sağlık sigortası yardımına hakkın var mı?", "Wat vraagt Fatima?", "Fatima ne soruyor?"),
  ("Toen papa minder verdiende, kregen we zorgtoeslag.", "Babam daha az kazanırken sağlık yardımı alıyorduk.", "Wanneer kregen ze zorgtoeslag?", "Sağlık yardımını ne zaman alıyorlardı?"),
  ("Nu papa teamleider is, gaan we het niet meer krijgen.", "Babam artık ekip lideri olduğu için bundan sonra almayacağız.", "Waarom krijgen ze het straks niet meer?", "Neden artık almayacaklar?")),
S(("Je moet een wijziging in je inkomen doorgeven.", "Gelirindeki değişikliği bildirmelisin.", "Wat moet je doorgeven?", "Neyi bildirmelisin?"),
  ("Een collega had dat vergeten.", "Bir iş arkadaşı bunu unutmuştu.", "Wat had de collega vergeten?", "İş arkadaşı neyi unutmuştu?"),
  ("Hij moet nu duizend euro terugbetalen.", "Şimdi bin avro geri ödemek zorunda.", "Wat moet hij terugbetalen?", "Ne geri ödemek zorunda?")),
S(("Karim en Fatima vragen huurtoeslag aan.", "Karim ve Fatima kira yardımına başvuruyor.", "Wat vragen ze aan?", "Neye başvuruyorlar?"),
  ("Mama hielp hen met de website.", "Annem onlara internet sitesinde yardım etti.", "Waarmee hielp mama?", "Annesi neye yardım etti?"),
  ("Binnen acht weken krijgen ze antwoord.", "Sekiz hafta içinde cevap alacaklar.", "Wanneer krijgen ze antwoord?", "Ne zaman cevap alacaklar?")),
S(("Het hangt af van je inkomen.", "Gelirine bağlı.", "Waarvan hangt het af?", "Neye bağlı?"),
  ("Vroeger moest je alles op papier invullen.", "Eskiden her şeyi kâğıtta doldurmak gerekiyordu.", "Hoe ging het vroeger?", "Eskiden nasıldı?"),
  ("Straks kan alles via de app.", "Yakında her şey uygulamadan yapılabilecek.", "Hoe kan het straks?", "Yakında nasıl yapılabilecek?")),
S(("Twijfel je? Bel dan de Belastingdienst.", "Emin değil misin? O zaman vergi dairesini ara.", "Wat moet je doen als je twijfelt?", "Emin değilsen ne yapmalısın?"),
  ("Papa hing een half uur in de wacht.", "Babam yarım saat hatta bekledi.", "Hoe lang hing papa in de wacht?", "Babası ne kadar bekledi?"),
  ("De volgende keer belt hij 's ochtends vroeg.", "Gelecek sefer sabah erkenden arayacak.", "Wanneer belt hij de volgende keer?", "Gelecek sefer ne zaman arayacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 294
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=295):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[294:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
