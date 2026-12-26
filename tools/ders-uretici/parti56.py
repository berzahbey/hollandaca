import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Beden dili: {de lichaamstaal}, {een gebaar}", W("""
de lichaamstaal = beden dili
het gebaar = el hareketi, jest
knikken = başını sallamak (evet)
nee schudden = başını sallamak (hayır)
de schouders ophalen = omuz silkmek
knipogen = göz kırpmak
zwaaien = el sallamak
fronsen = kaşlarını çatmak
de duim omhoog = başparmak yukarı
"""), [
S(("Opa knikt, dus hij vindt het goed.", "Dede başını sallıyor, yani onaylıyor.", "Wat doet opa?", "Dede ne yapıyor?"),
  ("Toen ik het vroeg, schudde mama nee.", "Sorduğumda annem başını hayır diye salladı.", "Wat deed mama?", "Annesi ne yaptı?"),
  ("Als je het niet weet, ga je je schouders ophalen.", "Bilmezsen omuz silkeceksin.", "Wat doe je als je het niet weet?", "Bilmezsen ne yaparsın?")),
S(("In Turkije betekent je hoofd omhoog: nee.", "Türkiye'de başı yukarı kaldırmak hayır demek.", "Wat betekent het hoofd omhoog?", "Başı yukarı kaldırmak ne demek?"),
  ("Yusufs vader begreep het Nederlandse gebaar niet.", "Yusuf'un babası Hollanda jestini anlamadı.", "Wat begreep Karim niet?", "Karim neyi anlamadı?"),
  ("Deniz gaat hem de gebaren uitleggen.", "Deniz ona jestleri anlatacak.", "Wat gaat Deniz uitleggen?", "Deniz neyi anlatacak?")),
S(("Henk knipoogt naar Can.", "Henk Can'a göz kırpıyor.", "Wat doet Henk?", "Henk ne yapıyor?"),
  ("Hij gaf hem stiekem een snoepje.", "Ona gizlice bir şeker verdi.", "Wat gaf Henk?", "Henk ne verdi?"),
  ("Mama zal het niet merken.", "Annesi fark etmeyecek.", "Wat zal mama niet doen?", "Annesi neyi yapmayacak?")),
S(("De juf fronst als het te druk is.", "Sınıf çok gürültülü olunca öğretmen kaşlarını çatıyor.", "Wat doet de juf?", "Öğretmen ne yapıyor?"),
  ("Gisteren keek ze ons zonder iets te zeggen aan.", "Dün hiçbir şey demeden bize baktı.", "Wat deed de juf gisteren?", "Öğretmen dün ne yaptı?"),
  ("Dan wordt iedereen vanzelf stil.", "O zaman herkes kendiliğinden susacak.", "Wat gebeurt er dan?", "O zaman ne olacak?")),
S(("Can steekt zijn duim omhoog: alles goed!", "Can başparmağını kaldırıyor: her şey yolunda!", "Wat betekent de duim omhoog?", "Başparmak yukarı ne demek?"),
  ("Bij het afscheid zwaaide oma tot de auto weg was.", "Vedalaşırken anneanne araba gidene kadar el salladı.", "Wat deed oma?", "Anneanne ne yaptı?"),
  ("Op het vliegveld zal ik naar dede zwaaien.", "Havalimanında dedeme el sallayacağım.", "Naar wie zal ze zwaaien?", "Kime el sallayacak?")),
S(("Lichaamstaal zegt soms meer dan woorden.", "Beden dili bazen kelimelerden çok şey söyler.", "Wat zegt soms meer dan woorden?", "Kelimelerden çok ne söyler?"),
  ("Toen papa net in Nederland was, praatte hij veel met zijn handen.", "Babam Hollanda'ya yeni geldiğinde elleriyle çok konuşurdu.", "Hoe praatte papa toen?", "Babası o zaman nasıl konuşurdu?"),
  ("Met meer woorden heb je minder gebaren nodig.", "Daha çok kelimeyle daha az jeste ihtiyacın olacak.", "Wat heb je met meer woorden nodig?", "Daha çok kelimeyle neye ihtiyaç duyarsın?")),
]))
B.append(("Barışmak: {sorry zeggen}, {het goedmaken}", W("""
het goedmaken = barışmak, telafi etmek
zijn excuses aanbieden = özür dilemek
vergeven = affetmek
het spijt me = üzgünüm
expres = bilerek
per ongeluk = yanlışlıkla
de schuld = suç, kabahat
een hand geven = el sıkışmak
"""), [
S(("Het spijt me dat ik boos werd.", "Kızdığım için üzgünüm.", "Wat spijt Deniz?", "Deniz neden üzgün?"),
  ("Ik riep gisteren lelijke dingen.", "Dün kötü şeyler bağırdım.", "Wat deed Deniz gisteren?", "Deniz dün ne yaptı?"),
  ("Ik zal het nooit meer zeggen.", "Bir daha asla söylemeyeceğim.", "Wat belooft Deniz?", "Deniz ne söz veriyor?")),
S(("Can wil het goedmaken met Yusuf.", "Can Yusuf'la barışmak istiyor.", "Met wie wil Can het goedmaken?", "Can kiminle barışmak istiyor?"),
  ("Hij had per ongeluk zijn tekening gescheurd.", "Yanlışlıkla onun resmini yırtmıştı.", "Wat had Can gedaan?", "Can ne yapmıştı?"),
  ("Hij gaat een nieuwe tekening voor hem maken.", "Ona yeni bir resim yapacak.", "Wat gaat Can maken?", "Can ne yapacak?")),
S(("Deed je het expres of per ongeluk?", "Bilerek mi yaptın, yanlışlıkla mı?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("Het was echt per ongeluk.", "Gerçekten yanlışlıkla oldu.", "Hoe gebeurde het?", "Nasıl oldu?"),
  ("Ik ga voortaan beter opletten.", "Bundan sonra daha dikkatli olacağım.", "Wat gaat Can doen?", "Can ne yapacak?")),
S(("Het is niet alleen jouw schuld.", "Bu sadece senin suçun değil.", "Wiens schuld is het?", "Kimin suçu?"),
  ("We hadden allebei te hard geschreeuwd.", "İkimiz de çok yüksek sesle bağırmıştık.", "Wat hadden ze gedaan?", "Ne yapmışlardı?"),
  ("Laten we het morgen samen oplossen.", "Yarın birlikte çözelim.", "Wat stelt Lotte voor?", "Lotte ne öneriyor?")),
S(("Ik vergeef je.", "Seni affediyorum.", "Wat zegt Yusuf?", "Yusuf ne diyor?"),
  ("Ze gaven elkaar een hand en lachten.", "El sıkıştılar ve güldüler.", "Wat deden ze?", "Ne yaptılar?"),
  ("Morgen spelen ze weer samen.", "Yarın yine birlikte oynayacaklar.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
S(("Papa biedt zijn excuses aan aan de buurman.", "Babam komşudan özür diliyor.", "Wat doet papa?", "Babası ne yapıyor?"),
  ("Onze bal brak gisteren zijn raam.", "Topumuz dün onun camını kırdı.", "Wat brak de bal?", "Top neyi kırdı?"),
  ("We zullen het nieuwe raam betalen.", "Yeni camın parasını ödeyeceğiz.", "Wat zullen ze betalen?", "Neyi ödeyecekler?")),
]))
B.append(("Sosyal medya: {een bericht plaatsen}, {privé}", W("""
de sociale media = sosyal medya
een foto plaatsen = fotoğraf paylaşmak
het account = hesap
privé = özel
openbaar = herkese açık
de volger = takipçi
het wachtwoord = şifre
delen = paylaşmak
toestemming vragen = izin istemek
"""), [
S(("Noor heeft sinds kort een eigen account.", "Noor'un kısa süredir kendi hesabı var.", "Wat heeft Noor?", "Noor'un neyi var?"),
  ("Ze plaatste een foto van haar nieuwe fiets.", "Yeni bisikletinin fotoğrafını paylaştı.", "Wat plaatste Noor?", "Noor ne paylaştı?"),
  ("Vanaf nu zet ze haar account op privé.", "Bundan sonra hesabını gizli yapacak.", "Wat doet ze vanaf nu?", "Bundan sonra ne yapacak?")),
S(("Een openbaar account kan iedereen zien.", "Herkese açık bir hesabı herkes görebilir.", "Wie kan een openbaar account zien?", "Açık hesabı kim görebilir?"),
  ("Een vreemde man stuurde haar een berichtje.", "Yabancı bir adam ona mesaj attı.", "Wie stuurde een berichtje?", "Kim mesaj attı?"),
  ("Ze zal het meteen aan haar ouders vertellen.", "Hemen annesiyle babasına anlatacak.", "Aan wie zal ze het vertellen?", "Kime anlatacak?")),
S(("Je wachtwoord deel je met niemand.", "Şifreni kimseyle paylaşmazsın.", "Met wie deel je je wachtwoord?", "Şifreni kiminle paylaşırsın?"),
  ("Emre gaf zijn wachtwoord aan een vriend.", "Emre şifresini bir arkadaşına verdi.", "Wat gaf Emre?", "Emre ne verdi?"),
  ("Hij gaat vandaag een nieuw wachtwoord maken.", "Bugün yeni bir şifre oluşturacak.", "Wat gaat Emre maken?", "Emre ne oluşturacak?")),
S(("Vraag toestemming voordat je een foto deelt.", "Bir fotoğrafı paylaşmadan önce izin iste.", "Wat moet je eerst doen?", "Önce ne yapmalısın?"),
  ("Lotte deelde een gekke foto van Deniz.", "Lotte Deniz'in komik bir fotoğrafını paylaştı.", "Wat deelde Lotte?", "Lotte ne paylaştı?"),
  ("Ze haalt hem straks weg.", "Birazdan onu kaldıracak.", "Wat doet Lotte straks?", "Lotte birazdan ne yapacak?")),
S(("Hoeveel volgers heb jij?", "Kaç takipçin var?", "Wat vraagt Ece?", "Ece ne soruyor?"),
  ("Vroeger hadden we geen sociale media.", "Eskiden sosyal medyamız yoktu.", "Wat hadden ze vroeger niet?", "Eskiden neleri yoktu?"),
  ("Over tien jaar is alles weer anders.", "On yıl sonra her şey yine farklı olacak.", "Hoe is het over tien jaar?", "On yıl sonra nasıl olacak?")),
S(("Wat je online zet, blijft daar staan.", "İnternete koyduğun şey orada kalır.", "Wat blijft online staan?", "İnternette ne kalır?"),
  ("Mama legde het uit tijdens het eten.", "Annem yemekte bunu anlattı.", "Wanneer legde mama het uit?", "Annesi bunu ne zaman anlattı?"),
  ("Deniz krijgt pas op haar twaalfde een account.", "Deniz ancak on iki yaşında bir hesap alacak.", "Wanneer krijgt Deniz een account?", "Deniz ne zaman hesap alacak?")),
]))
B.append(("Ders çalışmak: {plannen}, {de stress}", W("""
plannen = planlamak
de planning = plan, program
het proefwerk = sınav (ortaokul)
de stress = stres
uitstellen = ertelemek
de agenda = ajanda
samenvatten = özetlemek
overhoren = soru sorup dinlemek (ezber kontrolü)
op tijd = zamanında
"""), [
S(("Noor heeft drie proefwerken in één week.", "Noor'un bir haftada üç sınavı var.", "Hoeveel proefwerken heeft Noor?", "Noor'un kaç sınavı var?"),
  ("Ze had alles uitgesteld tot het laatste moment.", "Her şeyi son ana kadar ertelemişti.", "Wat had Noor gedaan?", "Noor ne yapmıştı?"),
  ("De volgende keer begint ze eerder.", "Gelecek sefer daha erken başlayacak.", "Wat doet ze de volgende keer?", "Gelecek sefer ne yapacak?")),
S(("Ze heeft veel stress.", "Çok stresi var.", "Wat heeft Noor?", "Noor'un neyi var?"),
  ("Ze sliep slecht en at bijna niets.", "Kötü uyudu ve neredeyse hiç yemedi.", "Hoe sliep ze?", "Nasıl uyudu?"),
  ("Na de proefwerken gaat ze lekker uitrusten.", "Sınavlardan sonra güzelce dinlenecek.", "Wat doet ze na de proefwerken?", "Sınavlardan sonra ne yapacak?")),
S(("Een goede planning helpt.", "İyi bir plan yardımcı olur.", "Wat helpt?", "Ne yardımcı olur?"),
  ("De mentor maakte samen met haar een planning.", "Rehber öğretmen onunla birlikte bir plan yaptı.", "Wat maakte de mentor?", "Rehber öğretmen ne yaptı?"),
  ("Elke dag gaat ze een klein stukje leren.", "Her gün küçük bir parça çalışacak.", "Hoeveel leert ze elke dag?", "Her gün ne kadar çalışacak?")),
S(("Ze schrijft alles in haar agenda.", "Her şeyi ajandasına yazıyor.", "Waar schrijft ze alles in?", "Her şeyi nereye yazıyor?"),
  ("Ze vergat een keer haar huiswerk.", "Bir keresinde ödevini unuttu.", "Wat vergat ze?", "Neyi unuttu?"),
  ("Dat zal haar niet meer gebeuren.", "Bu onun başına bir daha gelmeyecek.", "Wat zal niet meer gebeuren?", "Ne bir daha olmayacak?")),
S(("Vat elk hoofdstuk kort samen.", "Her bölümü kısaca özetle.", "Wat moet je doen met elk hoofdstuk?", "Her bölümle ne yapmalısın?"),
  ("Noor vatte de geschiedenis in tien regels samen.", "Noor tarihi on satırda özetledi.", "Wat vatte Noor samen?", "Noor neyi özetledi?"),
  ("Lotte gaat haar vanavond overhoren.", "Lotte bu akşam ona soru soracak.", "Wie gaat haar overhoren?", "Ona kim soru soracak?")),
S(("Als je op tijd begint, heb je minder stress.", "Zamanında başlarsan daha az stresin olur.", "Wanneer heb je minder stress?", "Ne zaman daha az stresin olur?"),
  ("Ze haalde voor alle drie een voldoende.", "Üçünden de geçer not aldı.", "Wat haalde Noor?", "Noor ne aldı?"),
  ("Volgend jaar wordt het nog moeilijker.", "Seneye daha da zor olacak.", "Hoe wordt het volgend jaar?", "Seneye nasıl olacak?")),
]))
B.append(("Taşınmak: {verhuizen}, {de verhuisdozen}", W("""
verhuizen = taşınmak
de verhuisdoos = taşınma kutusu
inpakken = paketlemek
uitpakken = paketi açmak
de verhuiswagen = nakliye kamyonu
het nieuwe adres = yeni adres
de nieuwe buren = yeni komşular
missen = özlemek
"""), [
S(("Er komen nieuwe buren naast Henk wonen.", "Henk'in yanına yeni komşular taşınıyor.", "Wie komen er naast Henk wonen?", "Henk'in yanına kim taşınıyor?"),
  ("Vijf jaar geleden verhuisden wij uit Turkije.", "Beş yıl önce biz Türkiye'den taşındık.", "Wanneer verhuisde de familie?", "Aile ne zaman taşındı?"),
  ("Morgen verhuizen Karim en Fatima naar onze straat.", "Yarın Karim ve Fatima bizim sokağa taşınacak.", "Wie verhuizen er morgen?", "Yarın kim taşınacak?")),
S(("De verhuiswagen staat voor de deur.", "Nakliye kamyonu kapının önünde.", "Wat staat er voor de deur?", "Kapının önünde ne var?"),
  ("Hij kwam om acht uur 's ochtends.", "Sabah saat sekizde geldi.", "Hoe laat kwam hij?", "Saat kaçta geldi?"),
  ("Vanavond is hij weer leeg.", "Bu akşam yine boş olacak.", "Hoe is hij vanavond?", "Bu akşam nasıl olacak?")),
S(("Papa en oom Kees dragen de zware kast.", "Babam ve Kees amca ağır dolabı taşıyor.", "Wie dragen de kast?", "Dolabı kim taşıyor?"),
  ("Henk bracht koffie voor iedereen.", "Henk herkese kahve getirdi.", "Wat bracht Henk?", "Henk ne getirdi?"),
  ("Mama gaat straks soep brengen.", "Annem birazdan çorba götürecek.", "Wat gaat mama brengen?", "Annesi ne götürecek?")),
S(("Fatima pakt de keuken uit.", "Fatima mutfağı açıyor, eşyaları yerleştiriyor.", "Wat pakt Fatima uit?", "Fatima neyi açıyor?"),
  ("Gisteren pakten ze alles in.", "Dün her şeyi paketlediler.", "Wanneer pakten ze alles in?", "Her şeyi ne zaman paketlediler?"),
  ("Het uitpakken gaat nog weken duren.", "Paketleri açmak daha haftalar sürecek.", "Hoe lang gaat het uitpakken duren?", "Paketleri açmak ne kadar sürecek?")),
S(("Wat is jullie nieuwe adres?", "Yeni adresiniz ne?", "Wat vraagt de juf?", "Öğretmen ne soruyor?"),
  ("Yusuf schreef het op een briefje.", "Yusuf onu bir kâğıda yazdı.", "Waar schreef Yusuf het op?", "Yusuf onu nereye yazdı?"),
  ("Hij zal het snel uit zijn hoofd kennen.", "Yakında ezbere bilecek.", "Wat zal hij snel kennen?", "Neyi yakında bilecek?")),
S(("Yusuf mist zijn oude stad.", "Yusuf eski şehrini özlüyor.", "Wat mist Yusuf?", "Yusuf neyi özlüyor?"),
  ("Daar woonde hij zijn hele leven.", "Orada bütün hayatı boyunca yaşadı.", "Hoe lang woonde hij daar?", "Orada ne kadar yaşadı?"),
  ("Maar hier gaat hij nieuwe vrienden maken.", "Ama burada yeni arkadaşlar edinecek.", "Wat gaat hij hier doen?", "Burada ne yapacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 289
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=290):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[289:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
