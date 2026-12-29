import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Sağlık sigortası seçmek: {overstappen}, {de aanvullende verzekering}", W("""
de zorgverzekering = sağlık sigortası
de basisverzekering = temel sigorta
de aanvullende verzekering = ek sigorta
de premie = prim
overstappen = (sigorta) değiştirmek
vergelijken = karşılaştırmak
de tandarts = diş hekimi
vergoeden = karşılamak, ödemek
de polis = poliçe
"""), [
S(("In december kun je overstappen naar een andere zorgverzekering.", "Aralıkta başka bir sağlık sigortasına geçebilirsin.", "Wanneer kun je overstappen?", "Ne zaman geçebilirsin?"),
  ("Vorig jaar stapten wij over naar een goedkopere.", "Geçen yıl daha ucuz birine geçtik.", "Wat deden ze vorig jaar?", "Geçen yıl ne yaptılar?"),
  ("Dit jaar vergelijken we eerst goed.", "Bu yıl önce iyice karşılaştıracağız.", "Wat doen ze dit jaar eerst?", "Bu yıl önce ne yapacaklar?")),
S(("De basisverzekering is verplicht voor iedereen.", "Temel sigorta herkes için zorunlu.", "Wat is verplicht?", "Ne zorunlu?"),
  ("Papa wist dat in het begin niet en kreeg een boete.", "Babam başta bunu bilmiyordu ve ceza aldı.", "Wat kreeg papa?", "Babam ne aldı?"),
  ("Dat zal hem niet nog eens gebeuren.", "Bu onun başına bir daha gelmeyecek.", "Gebeurt het nog eens?", "Bir daha olacak mı?")),
S(("De tandarts wordt niet vergoed uit de basisverzekering.", "Diş hekimi temel sigortadan karşılanmıyor.", "Wat wordt niet vergoed?", "Ne karşılanmıyor?"),
  ("Mama betaalde vorig jaar tweehonderd euro voor een kroon.", "Annem geçen yıl bir kron için iki yüz avro ödedi.", "Wat betaalde mama?", "Annem ne ödedi?"),
  ("Daarom neemt ze een aanvullende verzekering.", "Bu yüzden ek sigorta yaptıracak.", "Wat neemt ze?", "Ne yaptıracak?")),
S(("Kinderen tot achttien zijn gratis verzekerd.", "On sekiz yaşına kadar çocuklar ücretsiz sigortalı.", "Wie zijn gratis verzekerd?", "Kim ücretsiz sigortalı?"),
  ("Deniz kreeg vorig jaar een beugel, deels vergoed.", "Deniz geçen yıl diş teli taktırdı, kısmen karşılandı.", "Wat kreeg Deniz?", "Deniz ne taktırdı?"),
  ("Can krijgt er misschien ook een.", "Can da belki bir tane taktıracak.", "Wie krijgt er misschien ook een?", "Kim de belki taktıracak?")),
S(("De premie stijgt volgend jaar weer.", "Prim gelecek yıl yine artacak.", "Wat stijgt volgend jaar?", "Gelecek yıl ne artacak?"),
  ("Vorig jaar steeg hij met tien euro per maand.", "Geçen yıl ayda on avro arttı.", "Hoeveel steeg hij vorig jaar?", "Geçen yıl ne kadar arttı?"),
  ("Met zorgtoeslag zullen we een deel terugkrijgen.", "Sağlık yardımıyla bir kısmını geri alacağız.", "Hoe krijgen ze een deel terug?", "Bir kısmını nasıl geri alacaklar?")),
S(("Lees je polis goed voordat je tekent.", "İmzalamadan önce poliçeni iyice oku.", "Wat moet je goed lezen?", "Neyi iyice okumalısın?"),
  ("Bram zag te laat dat fysiotherapie er niet in zat.", "Bram fizik tedavinin dahil olmadığını çok geç fark etti.", "Wat zag Bram te laat?", "Bram neyi geç fark etti?"),
  ("Volgend jaar kiest hij een andere polis.", "Gelecek yıl başka bir poliçe seçecek.", "Wat kiest hij volgend jaar?", "Gelecek yıl ne seçecek?")),
]))
B.append(("Gazeteye mektup: {de ingezonden brief}, {de mening}", W("""
de ingezonden brief = okur mektubu
de opinie = görüş yazısı
de redactie = yazı işleri
reageren op = -e yanıt vermek
het artikel = makale
eens zijn met = katılmak
oneens zijn met = katılmamak
het argument = argüman, gerekçe
publiceren = yayımlamak
"""), [
S(("Papa schrijft een ingezonden brief aan de krant.", "Babam gazeteye bir okur mektubu yazıyor.", "Wat schrijft papa?", "Babam ne yazıyor?"),
  ("Vorig jaar plaatste de krant al eens een brief van hem.", "Gazete geçen yıl da onun bir mektubunu yayımlamıştı.", "Wat deed de krant vorig jaar?", "Gazete geçen yıl ne yaptı?"),
  ("Hij stuurt hem morgen naar de redactie.", "Yarın yazı işlerine gönderecek.", "Wanneer stuurt hij hem?", "Ne zaman gönderecek?")),
S(("Hij reageert op een artikel over migranten.", "Göçmenler hakkındaki bir makaleye yanıt veriyor.", "Waarop reageert hij?", "Neye yanıt veriyor?"),
  ("In het artikel stond dat migranten niet willen integreren.", "Makalede göçmenlerin uyum sağlamak istemediği yazıyordu.", "Wat stond er in het artikel?", "Makalede ne yazıyordu?"),
  ("Papa zal zijn eigen verhaal als voorbeeld geven.", "Babam kendi hikâyesini örnek olarak verecek.", "Wat zal papa als voorbeeld geven?", "Babam neyi örnek verecek?")),
S(("Hij is het oneens met de schrijver.", "Yazara katılmıyor.", "Is hij het eens met de schrijver?", "Yazara katılıyor mu?"),
  ("Eerst schreef hij een boze brief van twee pagina's.", "Önce iki sayfalık kızgın bir mektup yazdı.", "Wat schreef hij eerst?", "Önce ne yazdı?"),
  ("Hij maakt hem korter en rustiger.", "Onu daha kısa ve daha sakin yapacak.", "Hoe maakt hij hem?", "Onu nasıl yapacak?")),
S(("Een goed argument is sterker dan boosheid.", "İyi bir argüman öfkeden daha güçlüdür.", "Wat is sterker dan boosheid?", "Öfkeden daha güçlü olan ne?"),
  ("Dat zei Willem toen papa hem de eerste versie liet lezen.", "Babam ilk taslağı okuttuğunda Willem bunu söyledi.", "Wie zei dat?", "Bunu kim söyledi?"),
  ("Papa zal drie argumenten kiezen.", "Babam üç argüman seçecek.", "Hoeveel argumenten zal papa kiezen?", "Babam kaç argüman seçecek?")),
S(("Een ingezonden brief mag maximaal tweehonderd woorden zijn.", "Okur mektubu en fazla iki yüz kelime olabilir.", "Hoe lang mag de brief zijn?", "Mektup ne kadar uzun olabilir?"),
  ("Zijn eerste versie had vijfhonderd woorden.", "İlk taslağında beş yüz kelime vardı.", "Hoeveel woorden had de eerste versie?", "İlk taslakta kaç kelime vardı?"),
  ("Mama zal helpen met schrappen.", "Annem kısaltmaya yardım edecek.", "Waarmee zal mama helpen?", "Annem neyde yardım edecek?")),
S(("Op zaterdag staat zijn brief in de krant.", "Cumartesi mektubu gazetede.", "Wanneer staat de brief in de krant?", "Mektup ne zaman gazetede?"),
  ("Henk knipte hem uit en hing hem op zijn koelkast.", "Henk onu kesip buzdolabına astı.", "Wat deed Henk?", "Henk ne yaptı?"),
  ("Volgende week komen er vast reacties van andere lezers.", "Gelecek hafta kesin başka okurlardan yanıtlar gelecek.", "Wat komt er volgende week?", "Gelecek hafta ne gelecek?")),
]))
B.append(("İlkokul sonu: {de doorstroomtoets}, {het schooladvies}", W("""
de doorstroomtoets = ilkokul sonu sınavı
het schooladvies = okul tavsiyesi (ortaokul düzeyi)
groep acht = ilkokul son sınıfı
de middelbare school = ortaokul-lise
het niveau = seviye
bijstellen = düzeltmek, yukarı çekmek
de open dag = açık gün
het leerlingvolgsysteem = öğrenci takip sistemi
de mentor = sınıf rehber öğretmeni
"""), [
S(("In groep acht krijgen kinderen een schooladvies.", "Sekizinci sınıfta çocuklar bir okul tavsiyesi alır.", "Wat krijgen kinderen in groep acht?", "Çocuklar sekizinci sınıfta ne alır?"),
  ("Ece kreeg vorig jaar havo-advies.", "Ece geçen yıl havo tavsiyesi aldı.", "Welk advies kreeg Ece?", "Ece hangi tavsiyeyi aldı?"),
  ("Deniz krijgt haar advies over drie jaar.", "Deniz tavsiyesini üç yıl sonra alacak.", "Wanneer krijgt Deniz haar advies?", "Deniz tavsiyesini ne zaman alacak?")),
S(("Daarna maken ze de doorstroomtoets.", "Sonra ilkokul sonu sınavına giriyorlar.", "Wat maken ze daarna?", "Sonra ne yapıyorlar?"),
  ("Ece scoorde hoger dan haar advies.", "Ece tavsiyesinden daha yüksek puan aldı.", "Hoe scoorde Ece?", "Ece nasıl bir puan aldı?"),
  ("Daarom zal de school haar advies bijstellen naar vwo.", "Bu yüzden okul tavsiyesini vwo'ya yükseltecek.", "Wat zal de school doen?", "Okul ne yapacak?")),
S(("Het advies is gebaseerd op alle jaren, niet op één toets.", "Tavsiye tek sınava değil, bütün yıllara dayanır.", "Waarop is het advies gebaseerd?", "Tavsiye neye dayanır?"),
  ("Mama dacht vroeger dat één examen alles bepaalde, zoals in Turkije.", "Annem eskiden Türkiye'deki gibi tek sınavın her şeyi belirlediğini düşünürdü.", "Wat dacht mama vroeger?", "Annem eskiden ne düşünürdü?"),
  ("Nu zal ze ook naar de rapporten van groep vijf kijken.", "Şimdi beşinci sınıfın karnelerine de bakacak.", "Waarnaar zal ze kijken?", "Neye bakacak?")),
S(("Op de open dag bekijken ouders de middelbare scholen.", "Açık günde ebeveynler ortaokulları geziyor.", "Wat doen ouders op de open dag?", "Ebeveynler açık günde ne yapıyor?"),
  ("Vorig jaar ging Murat met Ece's ouders mee.", "Geçen yıl Murat Ece'nin ailesiyle birlikte gitti.", "Met wie ging Murat mee?", "Murat kiminle gitti?"),
  ("Over drie jaar gaan ze met Deniz.", "Üç yıl sonra Deniz'le gidecekler.", "Wanneer gaan ze met Deniz?", "Deniz'le ne zaman gidecekler?")),
S(("Op de middelbare school heeft elke klas een mentor.", "Ortaokulda her sınıfın bir rehber öğretmeni var.", "Wat heeft elke klas?", "Her sınıfın ne var?"),
  ("Noor vertelde dat haar mentor haar erg hielp in de brugklas.", "Noor rehber öğretmeninin ilk yılda ona çok yardım ettiğini anlattı.", "Wie hielp Noor?", "Noor'a kim yardım etti?"),
  ("Deniz zal ook een mentor krijgen.", "Deniz'in de bir rehber öğretmeni olacak.", "Wat zal Deniz krijgen?", "Deniz'in ne olacak?")),
S(("Een lager advies is geen ramp.", "Daha düşük bir tavsiye felaket değildir.", "Is een lager advies een ramp?", "Düşük tavsiye felaket mi?"),
  ("Bram begon op het vmbo en werd toch ingenieur.", "Bram vmbo'da başladı ama yine de mühendis oldu.", "Hoe begon Bram?", "Bram nasıl başladı?"),
  ("Je kunt later altijd nog doorstromen.", "İleride her zaman bir üst düzeye geçebilirsin.", "Wat kun je later altijd nog?", "İleride her zaman ne yapabilirsin?")),
]))
B.append(("Sigara ve alkol: {roken}, {stoppen met}, {de preventie}", W("""
roken = sigara içmek
stoppen met roken = sigarayı bırakmak
de verslaving = bağımlılık
de alcohol = alkol
de preventie = önleme
het rookverbod = sigara yasağı
de accijns = özel tüketim vergisi
afkicken = (bağımlılıktan) kurtulmak
de e-sigaret = elektronik sigara
"""), [
S(("Bram probeert te stoppen met roken.", "Bram sigarayı bırakmaya çalışıyor.", "Wat probeert Bram?", "Bram ne yapmaya çalışıyor?"),
  ("Hij rookte twintig jaar lang een pakje per dag.", "Yirmi yıl boyunca günde bir paket içti.", "Hoeveel rookte hij?", "Ne kadar içti?"),
  ("Over een maand is hij drie maanden rookvrij.", "Bir ay sonra üç aydır sigarasız olacak.", "Wat is hij over een maand?", "Bir ay sonra ne olacak?")),
S(("In cafés en op het werk geldt een rookverbod.", "Kafelerde ve iş yerinde sigara yasağı var.", "Waar geldt een rookverbod?", "Nerede sigara yasağı var?"),
  ("Vroeger rookte iedereen gewoon binnen.", "Eskiden herkes düpedüz içeride içerdi.", "Wat deed iedereen vroeger?", "Eskiden herkes ne yapardı?"),
  ("Vanaf volgend jaar mag je ook niet meer roken bij speeltuinen.", "Gelecek yıldan itibaren oyun parklarının yanında da sigara içilemeyecek.", "Waar mag je niet meer roken?", "Nerede artık içilemeyecek?")),
S(("De prijs van een pakje stijgt door de accijns.", "Vergi yüzünden bir paketin fiyatı artıyor.", "Waardoor stijgt de prijs?", "Fiyat neden artıyor?"),
  ("Vorig jaar kostte een pakje al twaalf euro.", "Geçen yıl bir paket zaten on iki avroydu.", "Hoeveel kostte een pakje?", "Bir paket ne kadardı?"),
  ("De regering wil dat in 2040 bijna niemand meer rookt.", "Hükümet 2040'ta neredeyse kimsenin sigara içmemesini istiyor.", "Wat wil de regering?", "Hükümet ne istiyor?")),
S(("Veel jongeren gebruiken een e-sigaret.", "Birçok genç elektronik sigara kullanıyor.", "Wat gebruiken veel jongeren?", "Birçok genç ne kullanıyor?"),
  ("Noor kreeg er een aangeboden op een feestje.", "Noor'a bir partide bir tane teklif edildi.", "Wat kreeg Noor aangeboden?", "Noor'a ne teklif edildi?"),
  ("Haar school geeft er volgende week een voorlichting over.", "Okulu gelecek hafta bu konuda bir bilgilendirme yapacak.", "Wat geeft de school volgende week?", "Okul gelecek hafta ne yapacak?")),
S(("Onze familie drinkt geen alcohol.", "Ailemiz alkol içmiyor.", "Wat drinkt de familie niet?", "Aile ne içmiyor?"),
  ("Op de borrel van het werk vroegen collega's eerst waarom.", "İş yerindeki içkili toplantıda meslektaşlar önce nedenini sordu.", "Wat vroegen collega's eerst?", "Meslektaşlar önce ne sordu?"),
  ("Nu zet Willem altijd ook alcoholvrij bier en sap neer.", "Şimdi Willem hep alkolsüz bira ve meyve suyu da koyuyor.", "Wat zet Willem nu neer?", "Willem şimdi ne koyuyor?")),
S(("Wie verslaafd is, kan hulp krijgen bij de verslavingszorg.", "Bağımlı olan, bağımlılık bakımından yardım alabilir.", "Waar kun je hulp krijgen?", "Nereden yardım alabilirsin?"),
  ("Henks broer kickte twintig jaar geleden af van de drank.", "Henk'in kardeşi yirmi yıl önce içkiyi bıraktı.", "Waarvan kickte hij af?", "Neyi bıraktı?"),
  ("Hij zal Bram vertellen hoe hij het volhield.", "Bram'a nasıl dayandığını anlatacak.", "Wat zal hij Bram vertellen?", "Bram'a ne anlatacak?")),
]))
B.append(("İnternette gizlilik: {de privacy}, {het wachtwoord}, {de nepmail}", W("""
de privacy = mahremiyet, gizlilik
de persoonsgegevens = kişisel veriler
het wachtwoord = şifre
de tweestapsverificatie = iki adımlı doğrulama
de nepmail = sahte e-posta
oplichten = dolandırmak
de cookies = çerezler
het datalek = veri sızıntısı
inloggen = giriş yapmak
"""), [
S(("Gebruik voor elke website een ander wachtwoord.", "Her site için farklı bir şifre kullan.", "Wat moet je gebruiken?", "Ne kullanmalısın?"),
  ("Papa had vroeger overal hetzelfde wachtwoord.", "Babamın eskiden her yerde aynı şifresi vardı.", "Wat had papa vroeger?", "Babamın eskiden neyi vardı?"),
  ("Hij zal vanavond een wachtwoordmanager installeren.", "Bu akşam bir şifre yöneticisi kuracak.", "Wat zal hij vanavond doen?", "Bu akşam ne yapacak?")),
S(("Mama krijgt een nepmail van 'de bank'.", "Annem 'bankadan' sahte bir e-posta alıyor.", "Wat krijgt mama?", "Annem ne alıyor?"),
  ("De mail vroeg haar om in te loggen via een link.", "E-posta ondan bir bağlantıyla giriş yapmasını istedi.", "Wat vroeg de mail?", "E-posta ne istedi?"),
  ("Ze zal hem melden bij de echte bank.", "Onu gerçek bankaya bildirecek.", "Wat zal ze doen?", "Ne yapacak?")),
S(("Een bank vraagt nooit om je pincode.", "Banka asla PIN kodunu sormaz.", "Wat vraagt een bank nooit?", "Banka neyi asla sormaz?"),
  ("Mevrouw Visser gaf vorig jaar haar code aan een oplichter.", "Bayan Visser geçen yıl kodunu bir dolandırıcıya verdi.", "Wat deed mevrouw Visser?", "Bayan Visser ne yaptı?"),
  ("Oma zal haar helpen om voorzichtig te zijn.", "Anneannem dikkatli olması için ona yardım edecek.", "Wat zal oma doen?", "Anneannem ne yapacak?")),
S(("Met tweestapsverificatie is je account veiliger.", "İki adımlı doğrulamayla hesabın daha güvenli.", "Wat maakt je account veiliger?", "Hesabını ne daha güvenli yapar?"),
  ("Bram zette het gisteren aan na een datalek.", "Bram dün bir veri sızıntısından sonra bunu açtı.", "Wanneer zette Bram het aan?", "Bram bunu ne zaman açtı?"),
  ("Papa zal het ook voor DigiD gebruiken.", "Babam bunu DigiD için de kullanacak.", "Waarvoor zal papa het gebruiken?", "Babam bunu ne için kullanacak?")),
S(("Op elke website moet je cookies accepteren of weigeren.", "Her sitede çerezleri kabul etmen ya da reddetmen gerekiyor.", "Wat moet je op elke website doen?", "Her sitede ne yapmalısın?"),
  ("Henk klikte altijd op 'alles accepteren'.", "Henk hep 'hepsini kabul et'e tıklardı.", "Waarop klikte Henk altijd?", "Henk hep neye tıklardı?"),
  ("Voortaan zal Ruben hem helpen met de instellingen.", "Bundan sonra Ruben ayarlarda ona yardım edecek.", "Wie zal hem helpen?", "Ona kim yardım edecek?")),
S(("Zet geen foto's van je kinderen openbaar online.", "Çocuklarının fotoğraflarını internette herkese açık koyma.", "Wat moet je niet doen?", "Ne yapmamalısın?"),
  ("De school vroeg vorig jaar toestemming voor foto's.", "Okul geçen yıl fotoğraflar için izin istedi.", "Wat vroeg de school?", "Okul ne istedi?"),
  ("Mama zal het formulier dit jaar beter lezen.", "Annem bu yıl formu daha iyi okuyacak.", "Wat zal mama doen?", "Annem ne yapacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 394
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=395):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[394:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
