import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Evde dağınıklık: {de rotzooi}, {de troep}, {in hemelsnaam}", W("""
de rotzooi = dağınıklık, pislik (günlük dil)
de troep = karmaşa, ıvır zıvır
de puinhoop = darmadağınık yer
opruimen = toplamak, düzenlemek
rondslingeren = ortalıkta dağınık durmak
in hemelsnaam = Allah aşkına, ne diye
het geduld = sabır
de sukkel = sersem, beceriksiz (kaba)
balen = canı sıkılmak, bıkmak
"""), [
S(("Wat een rotzooi is het hier!", "Burası ne kadar dağınık!", "Hoe ziet het eruit?", "Ortalık nasıl görünüyor?"),
  ("Gisteren was de kamer nog netjes.", "Dün oda daha tertemizdi.", "Hoe was de kamer gisteren?", "Dün oda nasıldı?"),
  ("Na het eten ruimen we samen op.", "Yemekten sonra birlikte toplayacağız.", "Wanneer ruimen ze op?", "Ne zaman toplayacaklar?")),
S(("Overal slingeren speelgoed en sokken rond.", "Her yerde oyuncaklar ve çoraplar ortalıkta.", "Wat slingert er rond?", "Ortalıkta ne var?"),
  ("Mama stapte vanochtend op een legoblokje.", "Annem bu sabah bir lego parçasına bastı.", "Waarop stapte mama?", "Annem neye bastı?"),
  ("Voortaan gaat al het speelgoed in de bak.", "Bundan sonra bütün oyuncaklar kutuya girecek.", "Waar gaat het speelgoed voortaan?", "Oyuncaklar bundan sonra nereye girecek?")),
S(("Waarom ligt je jas in hemelsnaam op de grond?", "Montun ne diye yerde duruyor, Allah aşkına?", "Waar ligt de jas?", "Mont nerede duruyor?"),
  ("Ik vroeg het je gisteren ook al.", "Bunu sana dün de sormuştum.", "Wanneer vroeg mama het ook al?", "Annem bunu ne zaman da sormuştu?"),
  ("Morgen hangt hij aan de kapstok, toch?", "Yarın askıda olacak, değil mi?", "Waar hangt de jas morgen?", "Mont yarın nerede olacak?")),
S(("Papa verliest zijn geduld.", "Babamın sabrı tükeniyor.", "Wat verliest papa?", "Babam neyi kaybediyor?"),
  ("Hij zocht een half uur naar zijn sleutels in die troep.", "O karmaşada yarım saat anahtarlarını aradı.", "Hoe lang zocht hij?", "Ne kadar aradı?"),
  ("Hij zal ze voortaan aan het haakje hangen.", "Bundan sonra onları çengele asacak.", "Waar hangt hij ze voortaan?", "Bundan sonra onları nereye asacak?")),
S(("Ik baal ervan dat ik alles alleen moet doen.", "Her şeyi tek başıma yapmak zorunda olmaktan bıktım.", "Waarvan baalt mama?", "Annem neden bıkmış?"),
  ("Vorige week deed ik de hele was alleen.", "Geçen hafta bütün çamaşırı tek başıma yıkadım.", "Wat deed mama vorige week alleen?", "Annem geçen hafta neyi tek başına yaptı?"),
  ("Vanaf nu maken we een schema.", "Bundan sonra bir çizelge yapacağız.", "Wat maken ze vanaf nu?", "Bundan sonra ne yapacaklar?")),
S(("Sukkel zeg je niet tegen je broer.", "Kardeşine sersem demezsin.", "Wat zeg je niet tegen je broer?", "Kardeşine ne demezsin?"),
  ("Deniz noemde Can gisteren een sukkel.", "Deniz dün Can'a sersem dedi.", "Wat zei Deniz gisteren?", "Deniz dün ne dedi?"),
  ("Ze gaat sorry zeggen en hem helpen opruimen.", "Özür dileyip toplamasına yardım edecek.", "Wat gaat Deniz doen?", "Deniz ne yapacak?")),
]))
B.append(("Takas ve aynı: {ruilen}, {dezelfde}, {hetzelfde}", W("""
ruilen = değiş tokuş etmek
de ruil = takas
dezelfde = aynı (de kelimeleriyle)
hetzelfde = aynı (het kelimeleriyle)
precies hetzelfde = tıpatıp aynı
anders = farklı
een ander = başka biri, başka bir
omruilen = (mağazada) değiştirmek
het bonnetje = fiş
"""), [
S(("Wil je ruilen? Mijn appel voor jouw koek.", "Değişelim mi? Benim elmam senin kurabiyene.", "Wat wil hij ruilen?", "Neyi değişmek istiyor?"),
  ("Can ruilde gisteren zijn kaartjes met Yusuf.", "Can dün kartlarını Yusuf'la değişti.", "Met wie ruilde Can?", "Can kiminle değişti?"),
  ("Morgen ruilen ze weer op het schoolplein.", "Yarın okul bahçesinde yine değişecekler.", "Waar ruilen ze morgen?", "Yarın nerede değişecekler?")),
S(("Deniz en Lotte hebben dezelfde jas.", "Deniz ve Lotte'nin montu aynı.", "Wat hebben ze?", "Neleri aynı?"),
  ("Ze kochten hem in dezelfde winkel.", "Onu aynı dükkândan aldılar.", "Waar kochten ze hem?", "Onu nereden aldılar?"),
  ("Morgen trekken ze expres dezelfde jas aan.", "Yarın bile bile aynı montu giyecekler.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
S(("Papa en Henk lezen hetzelfde boek.", "Babam ve Henk aynı kitabı okuyor.", "Wat lezen ze?", "Ne okuyorlar?"),
  ("Henk las het vorige maand al uit.", "Henk onu geçen ay bitirdi.", "Wanneer las Henk het uit?", "Henk onu ne zaman bitirdi?"),
  ("Volgende week praten ze erover.", "Gelecek hafta onun hakkında konuşacaklar.", "Wanneer praten ze erover?", "Ne zaman konuşacaklar?")),
S(("Deze broek is te klein. Ik wil hem omruilen.", "Bu pantolon çok küçük. Onu değiştirmek istiyorum.", "Wat wil mama doen?", "Annem ne yapmak istiyor?"),
  ("Ik kocht hem vorige week, hier is het bonnetje.", "Onu geçen hafta aldım, işte fişi.", "Wanneer kocht ze hem?", "Onu ne zaman aldı?"),
  ("U kunt een andere maat kiezen.", "Başka bir beden seçebilirsiniz.", "Wat kan ze kiezen?", "Ne seçebilir?")),
S(("Het is niet hetzelfde als in Turkije.", "Türkiye'deki gibi değil.", "Is het hetzelfde?", "Aynı mı?"),
  ("In het begin vond papa alles anders.", "Başta babam her şeyi farklı buldu.", "Hoe vond papa alles in het begin?", "Başta babam her şeyi nasıl buldu?"),
  ("Over een paar jaar is dit gewoon thuis.", "Birkaç yıl sonra burası düpedüz yuva olacak.", "Wat is dit over een paar jaar?", "Birkaç yıl sonra burası ne olacak?")),
S(("Elke dag hetzelfde: werken, eten, slapen.", "Her gün aynı: çalış, ye, uyu.", "Hoe is elke dag?", "Her gün nasıl?"),
  ("Vorige maand voelde Sophie zich zo.", "Geçen ay Sophie kendini böyle hissetti.", "Wie voelde zich zo?", "Kim kendini böyle hissetti?"),
  ("Daarom gaat ze in het weekend iets anders doen.", "Bu yüzden hafta sonu farklı bir şey yapacak.", "Wat gaat ze in het weekend doen?", "Hafta sonu ne yapacak?")),
]))
B.append(("Güvenlik haberleri: {tegenhouden}, {de bedreiging}", W("""
tegenhouden = durdurmak, engel olmak
voorkomen = önlemek
beschermen = korumak
de bedreiging = tehdit
bedreigen = tehdit etmek
de beveiliging = güvenlik (görevlileri)
de verdachte = şüpheli
aanhouden = gözaltına almak
het cameratoezicht = kamerayla izleme
"""), [
S(("De beveiliging houdt een man tegen bij de ingang.", "Güvenlik girişte bir adamı durduruyor.", "Wie houdt de man tegen?", "Adamı kim durduruyor?"),
  ("De man probeerde zonder kaartje naar binnen te gaan.", "Adam biletsiz içeri girmeye çalıştı.", "Wat probeerde de man?", "Adam ne yapmaya çalıştı?"),
  ("Hij zal een boete krijgen.", "Ceza alacak.", "Wat zal hij krijgen?", "Ne alacak?")),
S(("De politie houdt twee verdachten aan.", "Polis iki şüpheliyi gözaltına alıyor.", "Hoeveel verdachten houdt de politie aan?", "Polis kaç şüpheliyi gözaltına alıyor?"),
  ("Ze werden herkend op beelden van een camera.", "Bir kameranın görüntülerinde tanındılar.", "Waar werden ze herkend?", "Nerede tanındılar?"),
  ("Morgen worden ze voorgeleid bij de rechter.", "Yarın hâkim karşısına çıkarılacaklar.", "Wat gebeurt er morgen?", "Yarın ne olacak?")),
S(("De burgemeester wordt bedreigd via sociale media.", "Belediye başkanı sosyal medyada tehdit ediliyor.", "Hoe wordt de burgemeester bedreigd?", "Belediye başkanı nasıl tehdit ediliyor?"),
  ("Vorige week kreeg hij een bedreiging per brief.", "Geçen hafta mektupla bir tehdit aldı.", "Wat kreeg hij vorige week?", "Geçen hafta ne aldı?"),
  ("Voorlopig krijgt hij extra beveiliging.", "Şimdilik ek koruma alacak.", "Wat krijgt hij voorlopig?", "Şimdilik ne alacak?")),
S(("Een slot op je fiets voorkomt veel diefstal.", "Bisikletine kilit takmak birçok hırsızlığı önler.", "Wat voorkomt diefstal?", "Hırsızlığı ne önler?"),
  ("Henk vergat vorig jaar zijn slot en zijn fiets was weg.", "Henk geçen yıl kilidi unuttu ve bisikleti gitti.", "Wat vergat Henk?", "Henk neyi unuttu?"),
  ("Hij zal het nooit meer vergeten.", "Onu bir daha asla unutmayacak.", "Zal hij het weer vergeten?", "Bir daha unutacak mı?")),
S(("Er komt cameratoezicht in de winkelstraat.", "Alışveriş caddesine kamerayla izleme geliyor.", "Wat komt er in de winkelstraat?", "Caddeye ne geliyor?"),
  ("Er waren daar dit jaar veel inbraken.", "Bu yıl orada çok hırsızlık oldu.", "Wat was er dit jaar?", "Bu yıl ne oldu?"),
  ("De camera's moeten nieuwe inbraken voorkomen.", "Kameralar yeni hırsızlıkları önleyecek.", "Wat moeten de camera's doen?", "Kameralar ne yapacak?")),
S(("Ouders willen hun kinderen beschermen.", "Ebeveynler çocuklarını korumak istiyor.", "Wie willen ouders beschermen?", "Ebeveynler kimi korumak istiyor?"),
  ("Toch lieten ze Deniz vorige week alleen naar school fietsen.", "Yine de geçen hafta Deniz'in okula tek başına bisikletle gitmesine izin verdiler.", "Wat mocht Deniz vorige week?", "Deniz geçen hafta neye izin aldı?"),
  ("Als haar pols beter is, fietst ze weer alleen.", "Bileği iyileşince yine tek başına bisiklete binecek.", "Wanneer fietst ze weer alleen?", "Ne zaman yine tek başına binecek?")),
]))
B.append(("Borç ve ödeme: {de schuld}, {verschuldigd}, {de aanmaning}", W("""
de schuld = borç
schulden hebben = borcu olmak
verschuldigd zijn = borçlu olmak
afbetalen = taksitle ödemek
de aanmaning = ihtar, ödeme hatırlatması
de incasso = tahsilat
de betalingsregeling = ödeme planı
de schuldhulp = borç danışmanlığı
achterstand = gecikmiş ödeme
"""), [
S(("Veel gezinnen hebben schulden door de hoge prijzen.", "Yüksek fiyatlar yüzünden birçok ailenin borcu var.", "Waarom hebben gezinnen schulden?", "Aileler neden borçlu?"),
  ("Vorig jaar groeide het aantal mensen met schulden.", "Geçen yıl borçlu insan sayısı arttı.", "Wat groeide vorig jaar?", "Geçen yıl ne arttı?"),
  ("De gemeente gaat meer schuldhulp geven.", "Belediye daha fazla borç danışmanlığı verecek.", "Wat gaat de gemeente geven?", "Belediye ne verecek?")),
S(("Ik krijg een aanmaning van de energiemaatschappij.", "Enerji şirketinden bir ihtar alıyorum.", "Van wie komt de aanmaning?", "İhtar kimden geliyor?"),
  ("Ik vergat de rekening van vorige maand.", "Geçen ayın faturasını unuttum.", "Wat vergat hij?", "Neyi unuttu?"),
  ("Ik betaal hem vandaag nog, anders komt er incasso.", "Bugün hemen ödeyeceğim, yoksa tahsilat gelir.", "Wanneer betaalt hij?", "Ne zaman ödeyecek?")),
S(("U bent ons nog tweehonderd euro verschuldigd.", "Bize hâlâ iki yüz avro borçlusunuz.", "Hoeveel is hij verschuldigd?", "Ne kadar borçlu?"),
  ("De laatste betaling kwam te laat binnen.", "Son ödeme geç geldi.", "Wat kwam te laat?", "Ne geç geldi?"),
  ("U krijgt nog veertien dagen om te betalen.", "Ödemek için on dört gün daha alacaksınız.", "Hoeveel dagen krijgt hij nog?", "Kaç gün daha alacak?")),
S(("Je kunt de schuld in delen afbetalen.", "Borcu taksitlerle ödeyebilirsin.", "Hoe kun je de schuld betalen?", "Borcu nasıl ödeyebilirsin?"),
  ("Priya belde gisteren voor een betalingsregeling.", "Priya dün bir ödeme planı için aradı.", "Waarvoor belde Priya?", "Priya ne için aradı?"),
  ("Ze betaalt voortaan vijftig euro per maand.", "Bundan sonra ayda elli avro ödeyecek.", "Hoeveel betaalt ze voortaan?", "Bundan sonra ne kadar ödeyecek?")),
S(("Schaam je niet, vraag op tijd om hulp.", "Utanma, zamanında yardım iste.", "Wat moet je op tijd doen?", "Zamanında ne yapmalısın?"),
  ("Henk wachtte vroeger te lang met hulp vragen.", "Henk eskiden yardım istemek için çok uzun bekledi.", "Wat deed Henk vroeger?", "Henk eskiden ne yaptı?"),
  ("Een vrijwilliger zal je helpen met je papieren.", "Bir gönüllü evraklarında sana yardım edecek.", "Wie zal je helpen?", "Sana kim yardım edecek?")),
S(("In Turkije leen je geld van familie, hier van de bank.", "Türkiye'de aileden borç alırsın, burada bankadan.", "Waarvan leen je hier geld?", "Burada nereden borç alırsın?"),
  ("Papa leende vroeger geld aan zijn broer voor een tractor.", "Babam eskiden kardeşine traktör için borç verdi.", "Waarvoor leende papa geld?", "Babam ne için borç verdi?"),
  ("Zijn broer betaalt het na de oogst terug.", "Kardeşi hasattan sonra geri ödeyecek.", "Wanneer betaalt zijn broer terug?", "Kardeşi ne zaman geri ödeyecek?")),
]))
B.append(("Çocuklarla haber: {het Jeugdjournaal}, {geruststellen}", W("""
het Jeugdjournaal = çocuk haber bülteni
eng = korkutucu, ürkütücü
het nieuws uitleggen = haberi açıklamak
geruststellen = içini rahatlatmak
bezorgd = endişeli
de oorlog = savaş
ver weg = uzakta
veilig = güvenli
vragen stellen = soru sormak
"""), [
S(("Om zeven uur kijken we samen naar het Jeugdjournaal.", "Saat yedide birlikte çocuk haberlerini izliyoruz.", "Waarnaar kijken ze?", "Neyi izliyorlar?"),
  ("Gisteren ging het over de aardbeving.", "Dün depremle ilgiliydi.", "Waarover ging het gisteren?", "Dün ne hakkındaydı?"),
  ("Morgen gaat het over de verkiezingen.", "Yarın seçimlerle ilgili olacak.", "Waarover gaat het morgen?", "Yarın ne hakkında olacak?")),
S(("Can vindt het nieuws over de oorlog eng.", "Can savaş haberlerini korkutucu buluyor.", "Wat vindt Can eng?", "Can neyi korkutucu buluyor?"),
  ("Hij kon gisteren niet slapen.", "Dün uyuyamadı.", "Wat kon Can gisteren niet?", "Can dün ne yapamadı?"),
  ("Vanavond kijkt hij alleen het begin.", "Bu akşam sadece başını izleyecek.", "Wat kijkt hij vanavond?", "Bu akşam neyi izleyecek?")),
S(("Mama stelt hem gerust: die oorlog is heel ver weg.", "Annem onu rahatlatıyor: o savaş çok uzakta.", "Wat zegt mama?", "Annem ne diyor?"),
  ("Ze legde het uit met de kaart van Europa.", "Bunu Avrupa haritasıyla açıkladı.", "Hoe legde ze het uit?", "Nasıl açıkladı?"),
  ("Hier blijft het veilig, belooft ze.", "Burası güvenli kalacak, diye söz veriyor.", "Wat belooft mama?", "Annem neye söz veriyor?")),
S(("Deniz stelt veel vragen na het nieuws.", "Deniz haberlerden sonra çok soru soruyor.", "Wat doet Deniz na het nieuws?", "Deniz haberlerden sonra ne yapıyor?"),
  ("Ze vroeg gisteren waarom mensen vluchten.", "Dün insanların neden kaçtığını sordu.", "Wat vroeg ze gisteren?", "Dün ne sordu?"),
  ("Papa zal het haar straks rustig uitleggen.", "Babam ona birazdan sakince açıklayacak.", "Wie zal het uitleggen?", "Kim açıklayacak?")),
S(("Het Jeugdjournaal gebruikt makkelijke woorden.", "Çocuk haberleri kolay kelimeler kullanıyor.", "Wat voor woorden gebruikt het?", "Ne tür kelimeler kullanıyor?"),
  ("Daarom keek papa het in het begin ook elke dag.", "Bu yüzden babam başta onu her gün izledi.", "Waarom keek papa het ook?", "Babam neden onu da izledi?"),
  ("Over een jaar begrijpt hij het gewone journaal ook helemaal.", "Bir yıl sonra normal haberleri de tamamen anlayacak.", "Wat begrijpt hij over een jaar?", "Bir yıl sonra ne anlayacak?")),
S(("Als kinderen bezorgd zijn, moet je erover praten.", "Çocuklar endişeliyse bunun hakkında konuşmalısın.", "Wat moet je doen als kinderen bezorgd zijn?", "Çocuklar endişeliyse ne yapmalısın?"),
  ("Na het gesprek sliep Can eindelijk rustig.", "Konuşmadan sonra Can nihayet huzurla uyudu.", "Hoe sliep Can na het gesprek?", "Can konuşmadan sonra nasıl uyudu?"),
  ("Morgen tekent hij een vredesduif voor school.", "Yarın okul için bir barış güvercini çizecek.", "Wat tekent hij morgen?", "Yarın ne çizecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 349
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=350):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[349:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
