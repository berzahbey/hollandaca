import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Küçük kaza: {de aanrijding}, {het schadeformulier}, {de getuige}", W("""
de aanrijding = çarpışma (trafik)
de blikschade = kaporta hasarı
het schadeformulier = kaza tespit tutanağı
de getuige = tanık
de verzekering = sigorta
de schuld = kusur, suç
achteruitrijden = geri geri gitmek
de deuk = göçük
invullen = doldurmak
"""), [
S(("Op de parkeerplaats rijdt een auto tegen de onze aan.", "Otoparkta bir araba bizimkine çarpıyor.", "Wat gebeurt er op de parkeerplaats?", "Otoparkta ne oluyor?"),
  ("De bestuurder reed achteruit en keek niet goed.", "Sürücü geri geri gitti ve iyi bakmadı.", "Wat deed de bestuurder?", "Sürücü ne yaptı?"),
  ("De garage zal de deuk volgende week repareren.", "Tamirhane göçüğü gelecek hafta düzeltecek.", "Wat zal de garage doen?", "Tamirhane ne yapacak?")),
S(("Bij blikschade vul je samen een schadeformulier in.", "Kaporta hasarında birlikte bir tutanak doldurursunuz.", "Wat vul je samen in?", "Birlikte ne doldurursunuz?"),
  ("Elif had nog nooit zo'n formulier gezien.", "Elif daha önce hiç böyle bir form görmemişti.", "Wat had Elif nog nooit gezien?", "Elif daha önce neyi görmemişti?"),
  ("Voortaan ligt er altijd een in het dashboardkastje.", "Bundan sonra torpidoda hep bir tane duracak.", "Waar ligt het formulier voortaan?", "Form bundan sonra nerede duracak?")),
S(("Een getuige kan zeggen wat hij heeft gezien.", "Bir tanık ne gördüğünü söyleyebilir.", "Wat kan een getuige zeggen?", "Bir tanık ne söyleyebilir?"),
  ("Een vrouw met een kinderwagen zag alles gebeuren.", "Bebek arabalı bir kadın her şeyi gördü.", "Wie zag alles gebeuren?", "Her şeyi kim gördü?"),
  ("Ze zal haar telefoonnummer op het formulier zetten.", "Telefon numarasını forma yazacak.", "Wat zal ze opschrijven?", "Ne yazacak?")),
S(("Maak altijd foto's van de schade.", "Hasarın her zaman fotoğrafını çek.", "Waarvan maak je foto's?", "Neyin fotoğrafını çekersin?"),
  ("De andere bestuurder zei eerst dat het Elifs schuld was.", "Diğer sürücü önce suçun Elif'te olduğunu söyledi.", "Wat zei de andere bestuurder eerst?", "Diğer sürücü önce ne dedi?"),
  ("Door de foto's zal de verzekering het snel begrijpen.", "Fotoğraflar sayesinde sigorta durumu hızla anlayacak.", "Waardoor zal de verzekering het begrijpen?", "Sigorta neden hızla anlayacak?")),
S(("Bij gewonden bel je altijd 112.", "Yaralı varsa her zaman 112'yi ararsın.", "Wanneer bel je 112?", "112'yi ne zaman ararsın?"),
  ("Gelukkig was er niemand gewond.", "Neyse ki kimse yaralanmadı.", "Was er iemand gewond?", "Yaralanan var mıydı?"),
  ("Elif zal die avond toch slecht slapen.", "Elif yine de o gece kötü uyuyacak.", "Hoe zal Elif slapen?", "Elif nasıl uyuyacak?")),
S(("De verzekering van de ander betaalt de schade.", "Hasarı diğerinin sigortası ödüyor.", "Wie betaalt de schade?", "Hasarı kim ödüyor?"),
  ("Murat belde gisteren met de verzekeraar.", "Murat dün sigorta şirketiyle konuştu.", "Met wie belde Murat?", "Murat kiminle konuştu?"),
  ("Over twee weken krijgen ze bericht.", "İki hafta sonra haber alacaklar.", "Wanneer krijgen ze bericht?", "Ne zaman haber alacaklar?")),
]))
B.append(("Uyku: {in slaap vallen}, {doorslapen}, {de nachtmerrie}", W("""
in slaap vallen = uykuya dalmak
doorslapen = deliksiz uyumak
wakker liggen = uyuyamamak
wakker worden = uyanmak
de nachtmerrie = kâbus
snurken = horlamak
het dutje = şekerleme, kestirme
uitgerust = dinlenmiş
het slaapritme = uyku düzeni
"""), [
S(("Murat ligt wakker door zorgen over zijn werk.", "Murat iş kaygıları yüzünden uyuyamıyor.", "Waarom ligt Murat wakker?", "Murat neden uyuyamıyor?"),
  ("Vannacht viel hij pas om drie uur in slaap.", "Bu gece ancak saat üçte uykuya daldı.", "Hoe laat viel hij in slaap?", "Saat kaçta uykuya daldı?"),
  ("Vanavond legt hij zijn telefoon in de keuken.", "Bu akşam telefonunu mutfağa bırakacak.", "Waar legt hij zijn telefoon?", "Telefonunu nereye bırakacak?")),
S(("Can heeft een nachtmerrie en komt bij ons in bed.", "Can kâbus görüyor ve bizim yatağa geliyor.", "Waarom komt Can in bed?", "Can neden yatağa geliyor?"),
  ("Hij droomde over een monster onder zijn bed.", "Yatağının altında bir canavar gördü rüyasında.", "Waarover droomde hij?", "Rüyasında ne gördü?"),
  ("Morgen kijkt papa samen met hem onder het bed.", "Yarın babam onunla birlikte yatağın altına bakacak.", "Wat doet papa morgen?", "Babam yarın ne yapacak?")),
S(("Opa snurkt zo hard dat oma niet kan slapen.", "Dede o kadar yüksek horluyor ki anneanne uyuyamıyor.", "Waarom kan oma niet slapen?", "Anneanne neden uyuyamıyor?"),
  ("Vorige week sliep oma op de bank.", "Geçen hafta anneanne kanepede uyudu.", "Waar sliep oma?", "Anneanne nerede uyudu?"),
  ("De huisarts zal opa doorverwijzen naar een slaapcentrum.", "Aile hekimi dedeyi bir uyku merkezine sevk edecek.", "Waarnaar zal de huisarts hem doorverwijzen?", "Hekim onu nereye sevk edecek?")),
S(("Een kort dutje na de lunch helpt.", "Öğleden sonra kısa bir şekerleme yardımcı olur.", "Wat helpt na de lunch?", "Öğle yemeğinden sonra ne yardımcı olur?"),
  ("Op het schip deed Henk dat elke middag.", "Henk gemide bunu her öğleden sonra yapardı.", "Waar deed Henk dat?", "Henk bunu nerede yapardı?"),
  ("Hij zal het thuis ook proberen.", "Bunu evde de deneyecek.", "Wat zal hij proberen?", "Ne deneyecek?")),
S(("Tieners hebben een ander slaapritme.", "Ergenlerin uyku düzeni farklıdır.", "Wie heeft een ander slaapritme?", "Kimin uyku düzeni farklı?"),
  ("Noor sliep in de vakantie tot twaalf uur.", "Noor tatilde saat on ikiye kadar uyudu.", "Tot hoe laat sliep Noor?", "Noor saat kaça kadar uyudu?"),
  ("Op maandag moet ze weer om zeven uur op.", "Pazartesi yine saat yedide kalkması gerekecek.", "Hoe laat moet ze maandag op?", "Pazartesi saat kaçta kalkması gerekecek?")),
S(("Na een goede nacht ben je uitgerust.", "İyi bir geceden sonra dinlenmiş olursun.", "Hoe ben je na een goede nacht?", "İyi bir geceden sonra nasıl olursun?"),
  ("Zonder telefoon sliep Murat eindelijk door.", "Telefonsuz Murat sonunda deliksiz uyudu.", "Hoe sliep Murat zonder telefoon?", "Murat telefonsuz nasıl uyudu?"),
  ("Hij zal het elke avond zo doen.", "Her akşam böyle yapacak.", "Wat zal hij elke avond doen?", "Her akşam ne yapacak?")),
]))
B.append(("Kelime türetmek: {-heid}, {-ing}, {-baar}, {on-}", W("""
-heid = -lik (sıfattan isim): vrij -> de vrijheid
-ing = -me, -ma (fiilden isim): verwachten -> de verwachting
-baar = -ebilir: eten -> eetbaar
on- = -siz, olumsuz: mogelijk -> onmogelijk
-loos = -siz: werk -> werkloos
-lijk = -ce, -sel: vriend -> vriendelijk
de vrijheid = özgürlük
de oplossing = çözüm
onbetaalbaar = ödenemez, paha biçilemez
"""), [
S(("Uit 'gezond' maak je 'de gezondheid'.", "'Sağlıklı'dan 'sağlık'ı yaparsın.", "Wat maak je uit 'gezond'?", "'Gezond'dan ne yaparsın?"),
  ("Murat leerde die regel van mevrouw Jansen.", "Murat bu kuralı Bayan Jansen'den öğrendi.", "Van wie leerde Murat de regel?", "Murat kuralı kimden öğrendi?"),
  ("Hiermee zal je honderden woorden begrijpen.", "Bununla yüzlerce kelimeyi anlayacaksın.", "Hoeveel woorden zal je begrijpen?", "Kaç kelimeyi anlayacaksın?")),
S(("'Oplossen' wordt 'de oplossing'.", "'Çözmek' 'çözüm' olur.", "Wat wordt 'oplossen'?", "'Oplossen' ne olur?"),
  ("In de vergadering zocht iedereen een oplossing.", "Toplantıda herkes bir çözüm aradı.", "Wat zocht iedereen?", "Herkes ne aradı?"),
  ("Willem zal morgen zijn beslissing vertellen.", "Willem yarın kararını söyleyecek.", "Wat zal Willem vertellen?", "Willem ne söyleyecek?")),
S(("Deze paddenstoel is niet eetbaar.", "Bu mantar yenmez.", "Is de paddenstoel eetbaar?", "Mantar yenir mi?"),
  ("Can wilde er in het bos een plukken.", "Can ormanda bir tane koparmak istedi.", "Wat wilde Can doen?", "Can ne yapmak istedi?"),
  ("Papa zal hem uitleggen welke giftig zijn.", "Babam ona hangilerinin zehirli olduğunu açıklayacak.", "Wat zal papa uitleggen?", "Babam ne açıklayacak?")),
S(("Met 'on-' zeg je het tegenovergestelde: duidelijk, onduidelijk.", "'On-' ile tersini söylersin: açık, belirsiz.", "Wat doe je met 'on-'?", "'On-' ile ne yaparsın?"),
  ("De brief van de gemeente was erg onduidelijk.", "Belediyenin mektubu çok belirsizdi.", "Hoe was de brief?", "Mektup nasıldı?"),
  ("Papa zal bellen, want het is onmogelijk te begrijpen.", "Babam arayacak çünkü anlamak imkânsız.", "Waarom zal papa bellen?", "Babam neden arayacak?")),
S(("Wie geen werk heeft, is werkloos.", "İşi olmayan işsizdir.", "Wat ben je zonder werk?", "İşsiz olan nedir?"),
  ("Een buurman was vorig jaar een half jaar werkloos.", "Bir komşu geçen yıl altı ay işsizdi.", "Hoe lang was hij werkloos?", "Ne kadar işsizdi?"),
  ("In januari begint hij bij een nieuwe werkgever.", "Ocakta yeni bir işverende başlayacak.", "Wanneer begint hij?", "Ne zaman başlayacak?")),
S(("Henks hulp is onbetaalbaar.", "Henk'in yardımı paha biçilemez.", "Hoe is Henks hulp?", "Henk'in yardımı nasıl?"),
  ("Toen we hier kwamen, was hij meteen vriendelijk.", "Buraya geldiğimizde hemen dostça davrandı.", "Hoe was Henk meteen?", "Henk hemen nasıldı?"),
  ("We zullen dat nooit vergeten.", "Bunu asla unutmayacağız.", "Wat zullen ze nooit vergeten?", "Neyi asla unutmayacaklar?")),
]))
B.append(("Buz ve paten: {schaatsen}, {het natuurijs}, {de Elfstedentocht}", W("""
schaatsen = paten kaymak
de schaatsen = patenler
het natuurijs = doğal buz
de ijsbaan = buz pisti
dooien = (buz) çözülmek
vriezen = donmak
het ijs is sterk genoeg = buz yeterince sağlam
de Elfstedentocht = On Bir Şehir Turu (efsane paten yarışı)
de koek-en-zopie = buz kenarındaki atıştırmalık tezgâhı
"""), [
S(("Het vriest al vijf dagen.", "Beş gündür don var.", "Hoe lang vriest het al?", "Kaç gündür don var?"),
  ("De laatste keer dat er natuurijs lag, was in 2021.", "En son doğal buz 2021'de olmuştu.", "Wanneer lag er natuurijs?", "En son ne zaman doğal buz vardı?"),
  ("Morgen mag iedereen op de vaart schaatsen, zegt de gemeente.", "Belediyeye göre yarın herkes kanalda paten kayabilecek.", "Wat mag morgen?", "Yarın ne yapılabilecek?")),
S(("Henk haalt zijn oude schaatsen van zolder.", "Henk eski patenlerini çatı katından indiriyor.", "Wat haalt Henk van zolder?", "Henk çatı katından ne indiriyor?"),
  ("Hij reed in 1963 een stuk van de Elfstedentocht mee.", "1963'te On Bir Şehir Turu'nun bir kısmına katıldı.", "Wat deed hij in 1963?", "1963'te ne yaptı?"),
  ("Dit keer zal hij alleen kijken, met warme chocolademelk.", "Bu sefer sıcak çikolatayla sadece seyredecek.", "Wat zal hij dit keer doen?", "Bu sefer ne yapacak?")),
S(("Ga alleen op het ijs als het sterk genoeg is.", "Buz sadece yeterince sağlamsa buza çık.", "Wanneer ga je op het ijs?", "Buza ne zaman çıkarsın?"),
  ("Vorig jaar zakte een jongen door het ijs.", "Geçen yıl bir çocuk buzun içine düştü.", "Wat gebeurde vorig jaar?", "Geçen yıl ne oldu?"),
  ("Murat zal Can goed vasthouden.", "Murat Can'ı sıkıca tutacak.", "Wat zal Murat doen?", "Murat ne yapacak?")),
S(("Deniz leert schaatsen op de ijsbaan.", "Deniz buz pistinde paten kaymayı öğreniyor.", "Waar leert Deniz schaatsen?", "Deniz nerede öğreniyor?"),
  ("De eerste keer viel ze wel tien keer.", "İlk seferinde on kere düştü.", "Hoe vaak viel ze?", "Kaç kere düştü?"),
  ("Na een paar weken zal ze rondjes rijden.", "Birkaç hafta sonra tur atacak.", "Wat zal ze na een paar weken doen?", "Birkaç hafta sonra ne yapacak?")),
S(("Op het ijs staat een koek-en-zopie met erwtensoep.", "Buzda bezelye çorbalı bir tezgâh var.", "Wat staat er op het ijs?", "Buzda ne var?"),
  ("Elif proefde gisteren voor het eerst snert.", "Elif dün ilk kez bezelye çorbası tattı.", "Wat proefde Elif?", "Elif ne tattı?"),
  ("Ze zal het thuis ook eens maken, zonder worst.", "Evde de bir kez sucuksuz yapacak.", "Hoe zal ze het maken?", "Nasıl yapacak?")),
S(("Na drie dagen begint het te dooien.", "Üç gün sonra buz çözülmeye başlıyor.", "Wat gebeurt na drie dagen?", "Üç gün sonra ne oluyor?"),
  ("Het hele land was even gek van schaatsen.", "Bütün ülke bir süre patene çıldırdı.", "Waarvan was het land gek?", "Ülke neye çıldırdı?"),
  ("Misschien komt er volgend jaar weer ijs.", "Belki gelecek yıl yine buz olacak.", "Komt er volgend jaar ijs?", "Gelecek yıl buz olacak mı?")),
]))
B.append(("Kamp tatili: {kamperen}, {de tent}, {de caravan}", W("""
kamperen = kamp yapmak
de camping = kamp alanı
de tent = çadır
de caravan = karavan
de slaapzak = uyku tulumu
het luchtbed = şişme yatak
het sanitair = tuvalet-duş binası
opzetten = kurmak
reserveren = rezervasyon yapmak
"""), [
S(("Deze zomer gaan we kamperen in Frankrijk.", "Bu yaz Fransa'da kamp yapacağız.", "Waar gaan ze kamperen?", "Nerede kamp yapacaklar?"),
  ("Vorig jaar gingen we naar Turkije, maar de vlucht was duur.", "Geçen yıl Türkiye'ye gittik ama uçuş pahalıydı.", "Hoe was de vlucht?", "Uçuş nasıldı?"),
  ("Papa reserveert de camping al in januari.", "Babam kamp alanını daha ocakta rezerve edecek.", "Wanneer reserveert papa?", "Babam ne zaman rezervasyon yapacak?")),
S(("Henk leent ons zijn grote tent.", "Henk bize büyük çadırını ödünç veriyor.", "Wat leent Henk?", "Henk ne ödünç veriyor?"),
  ("Vroeger ging hij er elk jaar mee naar Zeeland.", "Eskiden onunla her yıl Zeeland'a giderdi.", "Waarheen ging hij elk jaar?", "Her yıl nereye giderdi?"),
  ("Zaterdag oefenen we in de tuin met opzetten.", "Cumartesi bahçede kurmayı deneyeceğiz.", "Wat oefenen ze zaterdag?", "Cumartesi ne deneyecekler?")),
S(("Veel Nederlanders gaan met de caravan op vakantie.", "Birçok Hollandalı karavanla tatile gider.", "Hoe gaan veel Nederlanders op vakantie?", "Birçok Hollandalı nasıl tatile gider?"),
  ("Op de snelweg zag Can wel vijftig caravans.", "Can otoyolda elli tane karavan gördü.", "Hoeveel caravans zag Can?", "Can kaç karavan gördü?"),
  ("Hij wil later ook een caravan.", "O da ileride bir karavan isteyecek.", "Wat wil hij later?", "İleride ne isteyecek?")),
S(("Neem een warme slaapzak mee; 's nachts is het koud.", "Sıcak bir uyku tulumu al; geceleri soğuk.", "Wat moet je meenemen?", "Ne almalısın?"),
  ("Het luchtbed van Bram liep 's nachts leeg.", "Bram'ın şişme yatağı gece sönmüş.", "Wat gebeurde er met het luchtbed?", "Şişme yatağa ne oldu?"),
  ("Wij nemen een pomp en een reparatiesetje mee.", "Biz bir pompa ve bir tamir seti götüreceğiz.", "Wat nemen ze mee?", "Ne götürecekler?")),
S(("Het sanitair is een eindje lopen van de tent.", "Tuvalet-duş binası çadırdan biraz yürüme mesafesinde.", "Waar is het sanitair?", "Tuvalet-duş binası nerede?"),
  ("Can moest 's nachts plassen en durfde niet alleen.", "Can'ın gece çişi geldi ve yalnız gitmeye cesaret edemedi.", "Wat durfde Can niet?", "Can neye cesaret edemedi?"),
  ("Dit jaar neemt hij een zaklamp mee.", "Bu yıl yanına bir el feneri alacak.", "Wat neemt hij mee?", "Yanına ne alacak?")),
S(("Op de camping maak je snel vrienden.", "Kamp alanında çabuk arkadaş edinirsin.", "Wat maak je snel op de camping?", "Kamp alanında ne çabuk edinirsin?"),
  ("Deniz speelde de hele week met een Duits meisje.", "Deniz bütün hafta bir Alman kızla oynadı.", "Met wie speelde Deniz?", "Deniz kiminle oynadı?"),
  ("Ze zullen elkaar brieven schrijven.", "Birbirlerine mektup yazacaklar.", "Wat zullen ze doen?", "Ne yapacaklar?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 414
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=415):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[414:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
