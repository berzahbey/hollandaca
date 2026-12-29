import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("4 ve 5 Mayıs: {de Dodenherdenking}, {Bevrijdingsdag}", W("""
de Tweede Wereldoorlog = İkinci Dünya Savaşı
de bezetting = işgal
de bevrijding = kurtuluş
de Dodenherdenking = Ölüleri Anma Günü (4 Mayıs)
Bevrijdingsdag = Kurtuluş Günü (5 Mayıs)
twee minuten stilte = iki dakika saygı duruşu
herdenken = anmak
de vrijheid = özgürlük
de vlag halfstok = yarıya indirilmiş bayrak
"""), [
S(("Op 4 mei herdenken we de doden van de oorlog.", "4 Mayıs'ta savaşta ölenleri anıyoruz.", "Wat doen we op 4 mei?", "4 Mayıs'ta ne yapıyoruz?"),
  ("Vorig jaar stond de hele familie bij het monument in de wijk.", "Geçen yıl bütün aile mahalledeki anıtın yanındaydı.", "Waar stond de familie vorig jaar?", "Aile geçen yıl neredeydi?"),
  ("Dit jaar legt Deniz met haar klas bloemen.", "Bu yıl Deniz sınıfıyla çiçek bırakacak.", "Wat doet Deniz dit jaar?", "Deniz bu yıl ne yapacak?")),
S(("Om acht uur is het in heel Nederland twee minuten stil.", "Saat sekizde bütün Hollanda'da iki dakika sessizlik oluyor.", "Wat gebeurt er om acht uur?", "Saat sekizde ne oluyor?"),
  ("Vorig jaar stopten zelfs de trams en de bussen.", "Geçen yıl tramvaylar ve otobüsler bile durdu.", "Wat stopte er vorig jaar?", "Geçen yıl ne durdu?"),
  ("Can zal dit jaar ook proberen stil te zijn.", "Can bu yıl da sessiz olmaya çalışacak.", "Wat zal Can proberen?", "Can ne yapmaya çalışacak?")),
S(("Nederland was vijf jaar bezet door Duitsland.", "Hollanda beş yıl Almanya tarafından işgal altındaydı.", "Hoe lang was Nederland bezet?", "Hollanda kaç yıl işgal altındaydı?"),
  ("In de winter van 1944 hadden veel mensen honger.", "1944 kışında birçok insan aç kaldı.", "Wat hadden mensen in 1944?", "1944'te insanlar ne yaşadı?"),
  ("Henk zal Deniz vertellen wat zijn moeder heeft meegemaakt.", "Henk Deniz'e annesinin neler yaşadığını anlatacak.", "Wat zal Henk vertellen?", "Henk ne anlatacak?")),
S(("Op 5 mei vieren we de bevrijding.", "5 Mayıs'ta kurtuluşu kutluyoruz.", "Wat vieren we op 5 mei?", "5 Mayıs'ta neyi kutluyoruz?"),
  ("Nederland werd op 5 mei 1945 bevrijd.", "Hollanda 5 Mayıs 1945'te kurtuldu.", "Wanneer werd Nederland bevrijd?", "Hollanda ne zaman kurtuldu?"),
  ("Dit jaar gaan we naar het bevrijdingsfestival in Utrecht.", "Bu yıl Utrecht'teki kurtuluş festivaline gideceğiz.", "Waar gaan ze dit jaar heen?", "Bu yıl nereye gidecekler?")),
S(("Op 4 mei hangt de vlag halfstok.", "4 Mayıs'ta bayrak yarıya indirilir.", "Hoe hangt de vlag op 4 mei?", "4 Mayıs'ta bayrak nasıl asılır?"),
  ("Vorig jaar hing Henk de vlag om zes uur halfstok.", "Geçen yıl Henk bayrağı saat altıda yarıya indirdi.", "Wat deed Henk vorig jaar?", "Henk geçen yıl ne yaptı?"),
  ("Morgen hangt hij de vlag helemaal bovenaan voor de bevrijding.", "Yarın kurtuluş için bayrağı en tepeye asacak.", "Hoe hangt hij de vlag morgen?", "Yarın bayrağı nasıl asacak?")),
S(("Vrijheid is niet vanzelfsprekend.", "Özgürlük kendiliğinden gelen bir şey değil.", "Wat is niet vanzelfsprekend?", "Ne kendiliğinden gelmiyor?"),
  ("Dat zei de burgemeester vorig jaar in zijn toespraak.", "Belediye başkanı bunu geçen yıl konuşmasında söyledi.", "Wie zei dat?", "Bunu kim söyledi?"),
  ("Papa zal dat aan Can uitleggen als hij ouder is.", "Babam Can büyüyünce bunu ona açıklayacak.", "Wanneer zal papa het uitleggen?", "Babam bunu ne zaman açıklayacak?")),
]))
B.append(("Altın Çağ: {de Gouden Eeuw}, {de VOC}", W("""
de Gouden Eeuw = Altın Çağ (1600'ler)
de eeuw = yüzyıl
de handel = ticaret
de VOC = Doğu Hindistan Şirketi
het schip = gemi
de schilder = ressam
het schilderij = tablo
de slavernij = kölelik
trots = gururlu
"""), [
S(("In de zeventiende eeuw was Nederland heel rijk.", "On yedinci yüzyılda Hollanda çok zengindi.", "Wanneer was Nederland heel rijk?", "Hollanda ne zaman çok zengindi?"),
  ("Dat kwam door de handel over zee.", "Bu deniz ticaretinden geliyordu.", "Waar kwam dat door?", "Bu nereden geliyordu?"),
  ("Volgende week leert Deniz erover op school.", "Gelecek hafta Deniz okulda bunu öğrenecek.", "Wanneer leert Deniz erover?", "Deniz bunu ne zaman öğrenecek?")),
S(("Die tijd heet de Gouden Eeuw.", "O döneme Altın Çağ denir.", "Hoe heet die tijd?", "O döneme ne denir?"),
  ("Schepen van de VOC voeren naar Azië voor specerijen.", "Doğu Hindistan Şirketi'nin gemileri baharat için Asya'ya gitti.", "Waarheen voeren de schepen?", "Gemiler nereye gitti?"),
  ("Henk zal Deniz een oud scheepsmodel laten zien.", "Henk Deniz'e eski bir gemi maketi gösterecek.", "Wat zal Henk laten zien?", "Henk ne gösterecek?")),
S(("Rembrandt is de bekendste schilder uit die tijd.", "Rembrandt o dönemin en ünlü ressamı.", "Wie is de bekendste schilder?", "En ünlü ressam kim?"),
  ("Vorige maand zag papa De Nachtwacht in Amsterdam.", "Geçen ay babam Amsterdam'da Gece Devriyesi'ni gördü.", "Wat zag papa vorige maand?", "Babam geçen ay ne gördü?"),
  ("Met de schoolreis gaat Deniz ook naar het Rijksmuseum.", "Deniz okul gezisiyle Rijksmuseum'a da gidecek.", "Waar gaat Deniz naartoe?", "Deniz nereye gidecek?")),
S(("Er is ook een donkere kant: de slavernij.", "Bir de karanlık yüzü var: kölelik.", "Wat is de donkere kant?", "Karanlık yüzü ne?"),
  ("Nederlandse schepen vervoerden toen ook tot slaaf gemaakte mensen.", "Hollanda gemileri o zaman köleleştirilmiş insanları da taşıdı.", "Wat vervoerden de schepen ook?", "Gemiler başka neyi taşıdı?"),
  ("Op 1 juli zal de stad Keti Koti herdenken.", "1 Temmuz'da şehir Keti Koti'yi anacak.", "Wat zal de stad op 1 juli herdenken?", "Şehir 1 Temmuz'da neyi anacak?")),
S(("Nederlanders zijn trots op hun geschiedenis, maar ook kritisch.", "Hollandalılar tarihleriyle gurur duyuyor ama eleştirel de bakıyorlar.", "Hoe kijken Nederlanders naar hun geschiedenis?", "Hollandalılar tarihlerine nasıl bakıyor?"),
  ("Vroeger zeiden schoolboeken alleen het mooie.", "Eskiden okul kitapları sadece güzel tarafı anlatırdı.", "Wat zeiden schoolboeken vroeger?", "Eskiden okul kitapları ne anlatırdı?"),
  ("Deniz leert straks beide kanten.", "Deniz birazdan iki tarafı da öğrenecek.", "Wat leert Deniz straks?", "Deniz birazdan ne öğrenecek?")),
S(("Nederland en Turkije handelen al eeuwen met elkaar.", "Hollanda ve Türkiye yüzyıllardır birbiriyle ticaret yapıyor.", "Hoe lang handelen ze al met elkaar?", "Ne zamandır birbirleriyle ticaret yapıyorlar?"),
  ("De tulp kwam al eerder uit het Ottomaanse Rijk naar Nederland.", "Lale daha önce Osmanlı İmparatorluğu'ndan Hollanda'ya gelmişti.", "Waar kwam de tulp vandaan?", "Lale nereden geldi?"),
  ("Dat zal Deniz trots vertellen in haar spreekbeurt.", "Deniz bunu sunumunda gururla anlatacak.", "Wat zal Deniz vertellen?", "Deniz ne anlatacak?")),
]))
B.append(("İkinci el ve tamir: {tweedehands}, {het repaircafé}", W("""
tweedehands = ikinci el
de kringloopwinkel = ikinci el eşya dükkânı
verkopen = satmak
het bod = teklif
bieden = teklif vermek
ophalen = gelip almak
het repaircafé = tamir kafe (gönüllü tamir)
weggooien = atmak
duurzaam = sürdürülebilir
"""), [
S(("Mama koopt kinderkleren vaak tweedehands.", "Annem çocuk kıyafetlerini çoğu zaman ikinci el alıyor.", "Hoe koopt mama kinderkleren?", "Annem çocuk kıyafetlerini nasıl alıyor?"),
  ("Vorige week vond ze een winterjas voor vijf euro.", "Geçen hafta beş avroya bir kışlık mont buldu.", "Wat vond ze vorige week?", "Geçen hafta ne buldu?"),
  ("Zaterdag gaat ze weer naar de kringloopwinkel.", "Cumartesi yine ikinci el dükkânına gidecek.", "Waar gaat ze zaterdag heen?", "Cumartesi nereye gidecek?")),
S(("Papa zet de oude fiets van Deniz online te koop.", "Babam Deniz'in eski bisikletini internette satışa koyuyor.", "Wat zet papa te koop?", "Babam neyi satışa koyuyor?"),
  ("Binnen een uur kreeg hij tien berichten.", "Bir saat içinde on mesaj aldı.", "Hoeveel berichten kreeg hij?", "Kaç mesaj aldı?"),
  ("Vanavond komt iemand hem ophalen.", "Bu akşam biri onu almaya gelecek.", "Wat gebeurt er vanavond?", "Bu akşam ne olacak?")),
S(("Iemand biedt dertig euro, maar papa vraagt vijftig.", "Biri otuz avro teklif ediyor ama babam elli istiyor.", "Hoeveel vraagt papa?", "Babam ne kadar istiyor?"),
  ("Op de markt in Istanbul leerde papa afdingen.", "Babam İstanbul'da pazarda pazarlık yapmayı öğrendi.", "Waar leerde papa afdingen?", "Babam pazarlığı nerede öğrendi?"),
  ("Ze zullen het eens worden op veertig.", "Kırkta anlaşacaklar.", "Waarop worden ze het eens?", "Kaçta anlaşacaklar?")),
S(("De broodrooster doet het niet meer.", "Ekmek kızartma makinesi artık çalışmıyor.", "Wat doet het niet meer?", "Ne artık çalışmıyor?"),
  ("Vroeger gooiden we zoiets meteen weg.", "Eskiden böyle bir şeyi hemen atardık.", "Wat deden ze vroeger?", "Eskiden ne yaparlardı?"),
  ("Zaterdag brengen we hem naar het repaircafé.", "Cumartesi onu tamir kafeye götüreceğiz.", "Waar brengen ze hem heen?", "Onu nereye götürecekler?")),
S(("In het repaircafé helpen vrijwilligers gratis met repareren.", "Tamir kafede gönüllüler ücretsiz tamir yardımı yapıyor.", "Wie helpt in het repaircafé?", "Tamir kafede kim yardım ediyor?"),
  ("Henk repareerde daar vorige maand twintig lampen.", "Henk geçen ay orada yirmi lamba tamir etti.", "Wat repareerde Henk?", "Henk ne tamir etti?"),
  ("Volgende keer neemt hij Murat mee als hulpje.", "Gelecek sefer Murat'ı yardımcı olarak götürecek.", "Wie neemt hij mee?", "Kimi götürecek?")),
S(("Duurzaam leven is ook goedkoper.", "Sürdürülebilir yaşamak daha ucuz da.", "Wat is duurzaam leven ook?", "Sürdürülebilir yaşamak başka ne?"),
  ("In het dorp van papa werd vroeger niets weggegooid.", "Babamın köyünde eskiden hiçbir şey atılmazdı.", "Wat gebeurde er vroeger in het dorp?", "Eskiden köyde ne olurdu?"),
  ("Misschien leren de kinderen dat weer van oma.", "Belki çocuklar bunu yine anneanneden öğrenecek.", "Van wie leren de kinderen het misschien?", "Çocuklar bunu belki kimden öğrenecek?")),
]))
B.append(("Okul sonrası bakım: {de BSO}, {de kinderopvangtoeslag}", W("""
de BSO = okul sonrası bakım evi
de kinderopvang = çocuk bakımı
de kinderopvangtoeslag = çocuk bakım yardımı (devletten)
het kinderdagverblijf = kreş (0-4 yaş)
de gastouder = evinde çocuk bakan kişi
de pedagogisch medewerker = çocuk bakıcısı (eğitimli)
de wachtlijst = bekleme listesi
ophalen = (çocuğu) almak
de vakantieopvang = tatil bakımı
"""), [
S(("Na school gaat Can twee middagen naar de BSO.", "Okuldan sonra Can iki öğleden sonra okul sonrası bakıma gidiyor.", "Waar gaat Can na school heen?", "Can okuldan sonra nereye gidiyor?"),
  ("Vorig jaar haalde mama hem altijd op.", "Geçen yıl annem onu hep okuldan alırdı.", "Wie haalde hem vorig jaar op?", "Geçen yıl onu kim alırdı?"),
  ("Volgend jaar gaat hij drie middagen.", "Gelecek yıl üç öğleden sonra gidecek.", "Hoe vaak gaat hij volgend jaar?", "Gelecek yıl kaç kez gidecek?")),
S(("Op de BSO speelt Can buiten en knutselt hij.", "Okul sonrası bakımda Can dışarıda oynuyor ve el işi yapıyor.", "Wat doet Can op de BSO?", "Can orada ne yapıyor?"),
  ("Gisteren bouwden ze een hut in het bos.", "Dün ormanda bir kulübe yaptılar.", "Wat bouwden ze gisteren?", "Dün ne yaptılar?"),
  ("Morgen gaan ze naar de kinderboerderij.", "Yarın çocuk çiftliğine gidecekler.", "Waar gaan ze morgen heen?", "Yarın nereye gidecekler?")),
S(("De opvang is duur, maar je krijgt kinderopvangtoeslag.", "Bakım pahalı ama çocuk bakım yardımı alıyorsun.", "Wat krijg je?", "Ne alıyorsun?"),
  ("Mama vroeg de toeslag aan toen ze ging werken.", "Annem işe başlayınca yardımı için başvurdu.", "Wanneer vroeg mama de toeslag aan?", "Annem ne zaman başvurdu?"),
  ("Vanaf volgend jaar wordt opvang bijna gratis, zegt het kabinet.", "Hükümet gelecek yıldan itibaren bakımın neredeyse ücretsiz olacağını söylüyor.", "Wat zegt het kabinet?", "Hükümet ne diyor?")),
S(("Er is een lange wachtlijst voor de BSO bij school.", "Okulun yanındaki bakım evi için uzun bir bekleme listesi var.", "Waarvoor is er een wachtlijst?", "Ne için bekleme listesi var?"),
  ("Karim zette Yusuf er een jaar geleden al op.", "Karim Yusuf'u bir yıl önce listeye yazdırdı.", "Wanneer zette Karim Yusuf op de lijst?", "Karim Yusuf'u ne zaman listeye yazdırdı?"),
  ("Over twee maanden mag Yusuf beginnen.", "İki ay sonra Yusuf başlayabilecek.", "Wanneer mag Yusuf beginnen?", "Yusuf ne zaman başlayabilecek?")),
S(("De pedagogisch medewerkers kennen alle kinderen bij naam.", "Bakıcılar bütün çocukları adıyla tanıyor.", "Wie kennen ze bij naam?", "Kimi adıyla tanıyorlar?"),
  ("Eén van hen sprak Can gisteren in het Turks aan.", "İçlerinden biri dün Can'la Türkçe konuştu.", "Hoe sprak ze Can aan?", "Can'la nasıl konuştu?"),
  ("Can zal haar morgen een tekening geven.", "Can yarın ona bir resim verecek.", "Wat zal Can haar geven?", "Can ona ne verecek?")),
S(("In de zomer is er vakantieopvang.", "Yazın tatil bakımı var.", "Wat is er in de zomer?", "Yazın ne var?"),
  ("Vorige zomer ging Deniz er drie weken heen.", "Geçen yaz Deniz oraya üç hafta gitti.", "Hoe lang ging Deniz?", "Deniz ne kadar gitti?"),
  ("Dit jaar gaan de kinderen liever naar opa en oma.", "Bu yıl çocuklar daha çok dedeyle anneanneye gidecek.", "Waar gaan de kinderen dit jaar liever heen?", "Çocuklar bu yıl nereye gitmeyi tercih edecek?")),
]))
B.append(("Fiil zincirleri: {komen eten}, {gaan wonen}, {laten maken}", W("""
gaan wonen = (bir yere) yerleşmek
blijven staan = durmaya devam etmek, kalakalmak
gaan zitten = oturmak (oturmaya geçmek)
laten maken = yaptırmak
leren zwemmen = yüzmeyi öğrenmek
komen eten = yemeğe gelmek
horen zingen = şarkı söylediğini duymak
zien aankomen = geldiğini görmek
het werkwoordcluster = fiil zinciri
"""), [
S(("Opa en oma komen zondag bij ons eten.", "Dedem ve anneannem pazar bize yemeğe geliyor.", "Wat doen opa en oma zondag?", "Dedem ve anneannem pazar ne yapıyor?"),
  ("Vorige week zijn ze ook al komen eten.", "Geçen hafta da yemeğe geldiler.", "Wat deden ze vorige week?", "Geçen hafta ne yaptılar?"),
  ("Volgende week komen ze weer eten.", "Gelecek hafta yine yemeğe gelecekler.", "Wanneer komen ze weer eten?", "Ne zaman yine yemeğe gelecekler?")),
S(("Priya gaat in een kleiner huis wonen.", "Priya daha küçük bir eve taşınıyor.", "Waar gaat Priya wonen?", "Priya nereye taşınıyor?"),
  ("Bram is vorig jaar in Amersfoort gaan wonen.", "Bram geçen yıl Amersfoort'a yerleşti.", "Waar is Bram gaan wonen?", "Bram nereye yerleşti?"),
  ("Omar zal later misschien in Utrecht gaan wonen.", "Omar ileride belki Utrecht'e yerleşecek.", "Waar zal Omar misschien gaan wonen?", "Omar belki nereye yerleşecek?")),
S(("Can leert zwemmen in het zwembad.", "Can havuzda yüzmeyi öğreniyor.", "Wat leert Can?", "Can ne öğreniyor?"),
  ("Papa heeft pas vorig jaar leren zwemmen.", "Babam ancak geçen yıl yüzmeyi öğrendi.", "Wanneer heeft papa leren zwemmen?", "Babam ne zaman yüzmeyi öğrendi?"),
  ("Na het gips gaat Deniz leren duiken.", "Alçıdan sonra Deniz dalmayı öğrenecek.", "Wat gaat Deniz leren?", "Deniz ne öğrenecek?")),
S(("Mama laat haar fiets maken.", "Annem bisikletini yaptırıyor.", "Wat laat mama maken?", "Annem neyi yaptırıyor?"),
  ("Ze heeft gisteren een nieuwe band laten zetten.", "Dün yeni bir lastik taktırdı.", "Wat heeft ze gisteren laten doen?", "Dün ne yaptırdı?"),
  ("Morgen laat ze ook de remmen nakijken.", "Yarın frenleri de kontrol ettirecek.", "Wat laat ze morgen nakijken?", "Yarın neyi kontrol ettirecek?")),
S(("Ik hoor Deniz zingen in de badkamer.", "Deniz'in banyoda şarkı söylediğini duyuyorum.", "Wat hoort hij?", "Ne duyuyor?"),
  ("Ik heb haar nog nooit zo hard horen zingen.", "Onu hiç bu kadar yüksek sesle şarkı söylerken duymamıştım.", "Hoe heeft hij haar horen zingen?", "Onu nasıl duymuş?"),
  ("Op het schoolfeest zullen we haar horen zingen.", "Okul şenliğinde onun şarkı söylediğini duyacağız.", "Waar zullen ze haar horen zingen?", "Onu nerede duyacaklar?")),
S(("In een cluster staat het laatste werkwoord helemaal achteraan.", "Fiil zincirinde son fiil en sondadır.", "Waar staat het laatste werkwoord?", "Son fiil nerede durur?"),
  ("Papa zei eerst 'ik heb gezwommen geleerd'.", "Babam önce yanlışlıkla 'ik heb gezwommen geleerd' dedi.", "Wat zei papa eerst?", "Babam önce ne dedi?"),
  ("Na deze les zal hij zeggen: 'ik heb leren zwemmen'.", "Bu dersten sonra 'ik heb leren zwemmen' diyecek.", "Wat zal hij na deze les zeggen?", "Bu dersten sonra ne diyecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 369
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=370):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[369:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
