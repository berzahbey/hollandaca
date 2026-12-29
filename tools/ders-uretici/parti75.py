import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Küçük kelimeler: {maar}, {even}, {eens}, {toch}", W("""
even = bir (kısaca), şöyle bir
maar = haydi, rahatça (yumuşatır)
eens = bir (bak bakalım)
toch = ya, değil mi, yine de
wel = (vurgu) aslında, gerçekten
nou = eh, şey, peki
hoor = (rahatlatır) merak etme
gerust = rahatça, çekinmeden
ff = even'in kısaltması (yazışmada)
"""), [
S(("Kom maar binnen!", "Gel, buyur içeri!", "Wat zegt hij?", "Ne diyor?"),
  ("Henk zei gisteren ook: kom maar binnen.", "Henk dün de 'buyur içeri' dedi.", "Wat zei Henk gisteren?", "Henk dün ne dedi?"),
  ("Morgen zegt Can het tegen zijn vriendjes.", "Yarın Can bunu arkadaşlarına söyleyecek.", "Wie zegt het morgen?", "Yarın bunu kim söyleyecek?")),
S(("Mag ik even je pen lenen?", "Kaleminizi bir ödünç alabilir miyim?", "Wat vraagt hij?", "Ne istiyor?"),
  ("Ik moest gisteren even bellen.", "Dün kısaca bir telefon etmem gerekti.", "Wat moest hij gisteren?", "Dün ne yapması gerekti?"),
  ("Ik kom straks even langs.", "Birazdan şöyle bir uğrayacağım.", "Wat doet hij straks?", "Birazdan ne yapacak?")),
S(("Kijk eens, wat een mooie tekening!", "Bir bak, ne güzel bir resim!", "Wat zegt mama?", "Annem ne diyor?"),
  ("Probeer het nog eens, zei de juf gisteren.", "Bir daha dene, dedi öğretmen dün.", "Wat zei de juf?", "Öğretmen ne dedi?"),
  ("Ik zal er eens over nadenken.", "Bunu bir düşüneceğim.", "Wat zal hij doen?", "Ne yapacak?")),
S(("Je komt toch ook op het feest?", "Partiye sen de geliyorsun, değil mi?", "Wat vraagt hij?", "Ne soruyor?"),
  ("Ik had het je toch gezegd!", "Sana söylemiştim ya!", "Wat had hij gezegd?", "Ne söylemişti?"),
  ("Het zal toch wel goed komen.", "Herhalde yine de düzelecek.", "Komt het goed?", "Düzelecek mi?")),
S(("Het is niet erg, hoor.", "Önemli değil, merak etme.", "Is het erg?", "Önemli mi?"),
  ("Het viel gisteren best mee, hoor.", "Dün aslında o kadar kötü değildi, merak etme.", "Hoe was het gisteren?", "Dün nasıldı?"),
  ("Het komt wel goed, hoor.", "Düzelecek, merak etme.", "Komt het goed?", "Düzelecek mi?")),
S(("Je mag gerust bellen als je vragen hebt.", "Sorun varsa çekinmeden arayabilirsin.", "Wat mag je gerust doen?", "Çekinmeden ne yapabilirsin?"),
  ("Papa durfde vroeger nooit iets te vragen.", "Babam eskiden hiçbir şey sormaya cesaret edemezdi.", "Wat durfde papa vroeger niet?", "Babam eskiden neye cesaret edemezdi?"),
  ("Nu zal hij gewoon bellen.", "Şimdi düpedüz arayacak.", "Wat zal hij nu doen?", "Şimdi ne yapacak?")),
]))
B.append(("Ne kadar... o kadar: {hoe meer}, {steeds beter}", W("""
hoe meer ... hoe meer = ne kadar çok ... o kadar çok
hoe eerder hoe beter = ne kadar erken o kadar iyi
steeds = gittikçe, giderek
steeds beter = gittikçe daha iyi
steeds meer = gittikçe daha çok
net zo ... als = tıpkı ... kadar
lang niet zo ... als = ... kadar değil
veel = çok (karşılaştırmada: veel groter)
"""), [
S(("Hoe meer je luistert, hoe beter je het verstaat.", "Ne kadar çok dinlersen o kadar iyi anlarsın.", "Wat gebeurt er als je meer luistert?", "Daha çok dinlersen ne olur?"),
  ("Hoe meer papa luisterde, hoe minder hij hoefde na te denken.", "Babam ne kadar çok dinlediyse o kadar az düşünmek zorunda kaldı.", "Wat gebeurde er?", "Ne oldu?"),
  ("Hoe langer hij hier woont, hoe makkelijker het wordt.", "Burada ne kadar uzun yaşarsa o kadar kolaylaşacak.", "Wat wordt makkelijker?", "Ne kolaylaşacak?")),
S(("Papa spreekt steeds beter Nederlands.", "Babam gittikçe daha iyi Hollandaca konuşuyor.", "Hoe spreekt papa Nederlands?", "Babam nasıl Hollandaca konuşuyor?"),
  ("Vorig jaar ging het al steeds makkelijker.", "Geçen yıl zaten gittikçe kolaylaşıyordu.", "Hoe ging het vorig jaar?", "Geçen yıl nasıl gidiyordu?"),
  ("Volgend jaar zal hij nog vloeiender praten.", "Gelecek yıl daha da akıcı konuşacak.", "Hoe zal hij volgend jaar praten?", "Gelecek yıl nasıl konuşacak?")),
S(("Steeds meer mensen werken thuis.", "Gittikçe daha çok insan evden çalışıyor.", "Wie werken thuis?", "Kimler evden çalışıyor?"),
  ("Tien jaar geleden werkte bijna niemand thuis.", "On yıl önce neredeyse kimse evden çalışmıyordu.", "Hoe was het tien jaar geleden?", "On yıl önce nasıldı?"),
  ("Over tien jaar zal het heel normaal zijn.", "On yıl sonra çok normal olacak.", "Hoe zal het over tien jaar zijn?", "On yıl sonra nasıl olacak?")),
S(("Deniz is net zo groot als Lotte.", "Deniz tam Lotte kadar uzun.", "Hoe groot is Deniz?", "Deniz ne kadar uzun?"),
  ("Vorig jaar was ze nog lang niet zo groot als Lotte.", "Geçen yıl daha Lotte kadar uzun değildi.", "Hoe groot was ze vorig jaar?", "Geçen yıl ne kadar uzundu?"),
  ("Volgend jaar is ze misschien groter.", "Gelecek yıl belki daha uzun olacak.", "Hoe groot is ze volgend jaar misschien?", "Gelecek yıl belki ne kadar uzun olacak?")),
S(("Utrecht is veel kleiner dan Istanbul.", "Utrecht İstanbul'dan çok daha küçük.", "Hoe groot is Utrecht?", "Utrecht ne kadar büyük?"),
  ("In het begin vond mama het hier veel te stil.", "Başta annem burayı çok fazla sessiz buldu.", "Hoe vond mama het hier eerst?", "Annem burayı önce nasıl buldu?"),
  ("In de herfstvakantie zal ze Istanbul waarschijnlijk te druk vinden.", "Sonbahar tatilinde muhtemelen İstanbul'u fazla kalabalık bulacak.", "Hoe zal ze Istanbul vinden?", "İstanbul'u nasıl bulacak?")),
S(("Bij de huisarts geldt: hoe eerder, hoe beter.", "Aile hekiminde kural: ne kadar erken o kadar iyi.", "Wat geldt er bij de huisarts?", "Aile hekiminde ne geçerli?"),
  ("Opa wachtte te lang met zijn heup.", "Dedem kalçası için çok uzun bekledi.", "Wat deed opa?", "Dedem ne yaptı?"),
  ("Volgende keer zal hij eerder gaan.", "Gelecek sefer daha erken gidecek.", "Wat zal hij volgende keer doen?", "Gelecek sefer ne yapacak?")),
]))
B.append(("İş piyasası: {het personeelstekort}, {de vacature}", W("""
de arbeidsmarkt = iş piyasası
het personeelstekort = personel eksikliği
de vacature = açık pozisyon, iş ilanı
krap = sıkışık, dar
de werkloosheid = işsizlik
de sector = sektör
de zorg = sağlık ve bakım sektörü
het onderwijs = eğitim
de uitzendkracht = geçici işçi
"""), [
S(("Er is een groot personeelstekort in de zorg.", "Sağlık sektöründe büyük bir personel eksikliği var.", "Waar is een personeelstekort?", "Nerede personel eksikliği var?"),
  ("Vorig jaar stonden er duizenden vacatures open.", "Geçen yıl binlerce açık pozisyon vardı.", "Hoeveel vacatures stonden er open?", "Kaç açık pozisyon vardı?"),
  ("Over tien jaar zijn er nog meer verpleegkundigen nodig.", "On yıl sonra daha da fazla hemşireye ihtiyaç olacak.", "Wat is er over tien jaar nodig?", "On yıl sonra neye ihtiyaç olacak?")),
S(("De arbeidsmarkt is krap.", "İş piyasası sıkışık.", "Hoe is de arbeidsmarkt?", "İş piyasası nasıl?"),
  ("Willem vond vorig jaar maandenlang geen nieuwe ingenieur.", "Willem geçen yıl aylarca yeni bir mühendis bulamadı.", "Wat vond Willem niet?", "Willem neyi bulamadı?"),
  ("Daarom zal hij ook in het buitenland zoeken.", "Bu yüzden yurt dışında da arayacak.", "Waar zal hij ook zoeken?", "Başka nerede arayacak?")),
S(("Ook in het onderwijs zijn te weinig leraren.", "Eğitimde de çok az öğretmen var.", "Waar zijn te weinig leraren?", "Nerede çok az öğretmen var?"),
  ("Daarom kreeg mama snel een baan als onderwijsassistent.", "Bu yüzden annem hemen eğitim asistanı olarak iş buldu.", "Wat kreeg mama snel?", "Annem hemen ne buldu?"),
  ("Na haar opleiding wordt ze zelf leraar.", "Eğitiminden sonra kendisi öğretmen olacak.", "Wat wordt ze na haar opleiding?", "Eğitiminden sonra ne olacak?")),
S(("De werkloosheid is heel laag.", "İşsizlik çok düşük.", "Hoe is de werkloosheid?", "İşsizlik nasıl?"),
  ("Tijdens de crisis van 2008 verloor Bram bijna zijn baan.", "2008 krizinde Bram neredeyse işini kaybetti.", "Wat gebeurde er in 2008?", "2008'de ne oldu?"),
  ("Of het zo blijft, zal de economie laten zien.", "Bunun böyle kalıp kalmayacağını ekonomi gösterecek.", "Wat zal de economie laten zien?", "Ekonomi neyi gösterecek?")),
S(("Omar zoekt werk als wiskundeleraar.", "Omar matematik öğretmeni olarak iş arıyor.", "Wat zoekt Omar?", "Omar ne arıyor?"),
  ("Zijn diploma werd vorige maand eindelijk erkend.", "Diploması geçen ay nihayet tanındı.", "Wat gebeurde er vorige maand?", "Geçen ay ne oldu?"),
  ("Volgend schooljaar staat hij voor de klas.", "Gelecek öğretim yılı sınıfın önünde olacak.", "Wat doet hij volgend schooljaar?", "Gelecek öğretim yılı ne yapacak?")),
S(("Veel bedrijven werken met uitzendkrachten.", "Birçok şirket geçici işçilerle çalışıyor.", "Met wie werken veel bedrijven?", "Birçok şirket kimlerle çalışıyor?"),
  ("Karim werkte zijn eerste jaren via een uitzendbureau.", "Karim ilk yıllarında bir geçici iş ajansı üzerinden çalıştı.", "Hoe werkte Karim zijn eerste jaren?", "Karim ilk yıllarında nasıl çalıştı?"),
  ("Hij krijgt binnenkort een vast contract.", "Yakında kalıcı bir sözleşme alacak.", "Wat krijgt hij binnenkort?", "Yakında ne alacak?")),
]))
B.append(("Okuma kulübü: {de boekenclub}, {de roman}", W("""
de boekenclub = okuma kulübü
de roman = roman
de schrijver = yazar
het hoofdpersonage = baş karakter
het verhaal = hikâye
de bibliotheek = kütüphane
lenen = ödünç almak
uitlezen = sonuna kadar okumak
een mening hebben over = hakkında görüşü olmak
"""), [
S(("Mama zit in een boekenclub van de bibliotheek.", "Annem kütüphanenin okuma kulübünde.", "Waar zit mama in?", "Annem nerede?"),
  ("Ze begon er vorig jaar, met makkelijke boeken.", "Geçen yıl kolay kitaplarla başladı.", "Wanneer begon ze?", "Ne zaman başladı?"),
  ("Volgende maand leest ze haar eerste echte roman.", "Gelecek ay ilk gerçek romanını okuyacak.", "Wat leest ze volgende maand?", "Gelecek ay ne okuyacak?")),
S(("Elke maand lezen ze hetzelfde boek.", "Her ay aynı kitabı okuyorlar.", "Wat lezen ze elke maand?", "Her ay ne okuyorlar?"),
  ("Vorige keer las niemand het boek helemaal uit.", "Geçen sefer kimse kitabı sonuna kadar okumadı.", "Wie las het boek uit?", "Kitabı kim sonuna kadar okudu?"),
  ("Deze keer kiezen ze een dunner boek.", "Bu sefer daha ince bir kitap seçecekler.", "Wat kiezen ze deze keer?", "Bu sefer ne seçecekler?")),
S(("Het hoofdpersonage is een vrouw die alleen in Amsterdam woont.", "Baş karakter Amsterdam'da tek başına yaşayan bir kadın.", "Wie is het hoofdpersonage?", "Baş karakter kim?"),
  ("In het eerste hoofdstuk verloor ze haar baan.", "İlk bölümde işini kaybetti.", "Wat gebeurde er in het eerste hoofdstuk?", "İlk bölümde ne oldu?"),
  ("Mama weet nog niet hoe het afloopt.", "Annem nasıl biteceğini henüz bilmiyor.", "Wat weet mama nog niet?", "Annem neyi henüz bilmiyor?")),
S(("In de club heeft iedereen een andere mening over het boek.", "Kulüpte herkesin kitap hakkında farklı bir görüşü var.", "Wat heeft iedereen?", "Herkesin ne var?"),
  ("Een oudere meneer vond het boek gisteren saai.", "Yaşlı bir bey dün kitabı sıkıcı buldu.", "Hoe vond hij het boek?", "Kitabı nasıl buldu?"),
  ("Mama zal volgende keer ook haar mening geven.", "Annem gelecek sefer kendi görüşünü de söyleyecek.", "Wat zal mama volgende keer doen?", "Annem gelecek sefer ne yapacak?")),
S(("Papa leent luisterboeken bij de bibliotheek.", "Babam kütüphaneden sesli kitap ödünç alıyor.", "Wat leent papa?", "Babam ne ödünç alıyor?"),
  ("Hij luisterde er vorige maand drie in de trein.", "Geçen ay trende üç tane dinledi.", "Hoeveel luisterde hij?", "Kaç tane dinledi?"),
  ("Hij gaat de schrijver ontmoeten op een lezing.", "Yazarla bir söyleşide tanışacak.", "Wie gaat hij ontmoeten?", "Kiminle tanışacak?")),
S(("De bibliotheek is gratis voor kinderen.", "Kütüphane çocuklar için ücretsiz.", "Voor wie is de bibliotheek gratis?", "Kütüphane kimin için ücretsiz?"),
  ("Deniz leende vorige week tien boeken tegelijk.", "Deniz geçen hafta aynı anda on kitap ödünç aldı.", "Hoeveel boeken leende Deniz?", "Deniz kaç kitap aldı?"),
  ("Ze zal ze allemaal voor de vakantie uitlezen, zegt ze.", "Tatilden önce hepsini bitireceğini söylüyor.", "Wat zal ze doen?", "Ne yapacak?")),
]))
B.append(("Barış görüşmeleri: {het staakt-het-vuren}, {de humanitaire hulp}", W("""
het staakt-het-vuren = ateşkes
het vredesoverleg = barış görüşmesi
onderhandelen = müzakere etmek
de Verenigde Naties = Birleşmiş Milletler
de humanitaire hulp = insani yardım
de vluchteling = mülteci
de burgers = siviller
het conflict = çatışma
bemiddelen = arabuluculuk yapmak
"""), [
S(("Er is eindelijk een staakt-het-vuren.", "Nihayet bir ateşkes var.", "Wat is er eindelijk?", "Nihayet ne var?"),
  ("De onderhandelingen duurden drie weken.", "Müzakereler üç hafta sürdü.", "Hoe lang duurden de onderhandelingen?", "Müzakereler ne kadar sürdü?"),
  ("Morgen begint het vredesoverleg.", "Yarın barış görüşmesi başlıyor.", "Wat begint er morgen?", "Yarın ne başlıyor?")),
S(("Turkije en Qatar bemiddelen tussen de partijen.", "Türkiye ve Katar taraflar arasında arabuluculuk yapıyor.", "Wie bemiddelen er?", "Kim arabuluculuk yapıyor?"),
  ("Vorige maand mislukte een eerdere poging.", "Geçen ay önceki bir deneme başarısız oldu.", "Wat gebeurde er vorige maand?", "Geçen ay ne oldu?"),
  ("Deze keer zullen ook de Verenigde Naties aan tafel zitten.", "Bu sefer Birleşmiş Milletler de masada oturacak.", "Wie zal er ook aan tafel zitten?", "Masada başka kim oturacak?")),
S(("Humanitaire hulp kan nu het gebied in.", "İnsani yardım artık bölgeye girebiliyor.", "Wat kan het gebied in?", "Bölgeye ne girebiliyor?"),
  ("Maandenlang kwam er bijna geen voedsel binnen.", "Aylarca neredeyse hiç yiyecek girmedi.", "Wat kwam er maandenlang niet binnen?", "Aylarca ne girmedi?"),
  ("Vandaag rijden de eerste vrachtwagens de grens over.", "Bugün ilk kamyonlar sınırı geçecek.", "Wat gebeurt er vandaag?", "Bugün ne olacak?")),
S(("De meeste slachtoffers zijn burgers.", "Kurbanların çoğu sivil.", "Wie zijn de meeste slachtoffers?", "Kurbanların çoğu kim?"),
  ("Duizenden mensen vluchtten naar het buurland.", "Binlerce insan komşu ülkeye kaçtı.", "Waarheen vluchtten mensen?", "İnsanlar nereye kaçtı?"),
  ("Veel vluchtelingen willen terug als het veilig is.", "Birçok mülteci güvenli olunca geri dönmek istiyor.", "Wat willen veel vluchtelingen?", "Birçok mülteci ne istiyor?")),
S(("Op het nieuws hoor je vaak: 'de partijen'.", "Haberlerde sık sık 'taraflar' duyarsın.", "Wat hoor je vaak?", "Sık sık ne duyarsın?"),
  ("Papa begreep eerst niet wie er bedoeld werd.", "Babam önce kimin kastedildiğini anlamadı.", "Wat begreep papa eerst niet?", "Babam önce neyi anlamadı?"),
  ("Nu zal hij beter luisteren naar de namen.", "Şimdi isimlere daha iyi kulak verecek.", "Waar zal hij beter naar luisteren?", "Neye daha iyi kulak verecek?")),
S(("Mila vraagt of ze ooit terug kan naar haar land.", "Mila bir gün ülkesine dönüp dönemeyeceğini soruyor.", "Wat vraagt Mila?", "Mila ne soruyor?"),
  ("Haar familie vluchtte twee jaar geleden.", "Ailesi iki yıl önce kaçtı.", "Wanneer vluchtte haar familie?", "Ailesi ne zaman kaçtı?"),
  ("Niemand weet nog wat er zal gebeuren.", "Ne olacağını henüz kimse bilmiyor.", "Weet iemand wat er zal gebeuren?", "Ne olacağını bilen var mı?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 384
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=385):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[384:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
