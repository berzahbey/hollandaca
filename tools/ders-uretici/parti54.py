import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Sosyal medya: {de groepsapp}, {een berichtje}", W("""
de groepsapp = mesaj grubu
het berichtje = kısa mesaj
een berichtje sturen = mesaj atmak
reageren op = -e cevap vermek, tepki vermek
toevoegen = eklemek
verwijderen = silmek, çıkarmak
de emoji = emoji
online = çevrimiçi
negeren = görmezden gelmek
"""), [
S(("Onze klas heeft een groepsapp.", "Sınıfımızın bir mesaj grubu var.", "Wat heeft de klas?", "Sınıfın neyi var?"),
  ("Ece werd uit de groepsapp verwijderd.", "Ece mesaj grubundan çıkarıldı.", "Wat gebeurde er met Ece?", "Ece'ye ne oldu?"),
  ("De mentor gaat met de klas praten.", "Rehber öğretmen sınıfla konuşacak.", "Wat gaat de mentor doen?", "Rehber öğretmen ne yapacak?")),
S(("Ik stuur je straks een berichtje.", "Sana birazdan mesaj atacağım.", "Wat doet Ece straks?", "Ece birazdan ne yapacak?"),
  ("Ze stuurde wel tien berichtjes.", "Neredeyse on mesaj attı.", "Hoeveel berichtjes stuurde ze?", "Kaç mesaj attı?"),
  ("Ik zet mijn telefoon vanavond uit.", "Bu akşam telefonumu kapatacağım.", "Wat doet ze vanavond?", "Bu akşam ne yapacak?")),
S(("Waarom reageert niemand op mijn bericht?", "Neden kimse mesajıma cevap vermiyor?", "Wat vraagt Ece zich af?", "Ece ne merak ediyor?"),
  ("Ze negeerden haar de hele dag.", "Bütün gün onu görmezden geldiler.", "Wat deden ze?", "Ne yaptılar?"),
  ("Morgen praat ze erover met haar moeder.", "Yarın bunu annesiyle konuşacak.", "Met wie praat ze erover?", "Bunu kiminle konuşacak?")),
S(("Mag ik je toevoegen?", "Seni ekleyebilir miyim?", "Wat vraagt Noor?", "Noor ne soruyor?"),
  ("Ze voegde me meteen toe.", "Beni hemen ekledi.", "Wat deed ze?", "Ne yaptı?"),
  ("Straks zit de hele klas in de groep.", "Birazdan bütün sınıf grupta olacak.", "Wie zit straks in de groep?", "Birazdan grupta kim olacak?")),
S(("Je ziet dat hij online is.", "Çevrimiçi olduğunu görüyorsun.", "Wat zie je?", "Ne görüyorsun?"),
  ("Hij was tot middernacht online.", "Gece yarısına kadar çevrimiçiydi.", "Hoe lang was hij online?", "Ne kadar çevrimiçiydi?"),
  ("Zijn ouders zullen dat niet goed vinden.", "Annesi babası bunu onaylamayacak.", "Wat vinden zijn ouders?", "Annesi babası ne düşünüyor?")),
S(("Een emoji kan ook verkeerd overkomen.", "Bir emoji de yanlış anlaşılabilir.", "Wat kan verkeerd overkomen?", "Ne yanlış anlaşılabilir?"),
  ("Lotte dacht dat ik boos was.", "Lotte kızgın olduğumu sandı.", "Wat dacht Lotte?", "Lotte ne sandı?"),
  ("Voortaan bel ik haar gewoon.", "Bundan sonra onu doğrudan arayacağım.", "Wat doet ze voortaan?", "Bundan sonra ne yapacak?")),
]))
B.append(("Türkiye'de tatil: {het dorp}, {de familie}", W("""
het dorp = köy
de familie = akrabalar, aile
het vliegveld = havalimanı
de tante = teyze, hala
de oom = amca, dayı
de neef = kuzen (erkek), yeğen
de nicht = kuzen (kız), yeğen
het heimwee = hasret
de geur = koku
"""), [
S(("We gaan in de zomer naar Turkije.", "Yazın Türkiye'ye gidiyoruz.", "Waar gaan ze in de zomer heen?", "Yazın nereye gidiyorlar?"),
  ("We zijn er vijf jaar niet geweest.", "Beş yıldır oraya gitmedik.", "Hoe lang zijn ze er niet geweest?", "Ne zamandır oraya gitmediler?"),
  ("Dit jaar blijven we drie weken.", "Bu yıl üç hafta kalacağız.", "Hoe lang blijven ze dit jaar?", "Bu yıl ne kadar kalacaklar?")),
S(("Mijn opa en oma wonen in een dorp.", "Dedem ve babaannem bir köyde oturuyor.", "Waar wonen ze?", "Nerede oturuyorlar?"),
  ("In het dorp plukten we vijgen van de boom.", "Köyde ağaçtan incir topladık.", "Wat plukten ze?", "Ne topladılar?"),
  ("Dit jaar help ik met de oogst.", "Bu yıl hasada yardım edeceğim.", "Waarmee helpt hij?", "Neye yardım edecek?")),
S(("Ik heb heel veel neven en nichten.", "Çok fazla kuzenim var.", "Wat heeft Can?", "Can'ın neyi var?"),
  ("Ik speelde de hele dag met mijn neven.", "Bütün gün kuzenlerimle oynadım.", "Met wie speelde hij?", "Kiminle oynadı?"),
  ("Mijn neef komt volgend jaar naar Nederland.", "Kuzenim seneye Hollanda'ya gelecek.", "Wie komt naar Nederland?", "Hollanda'ya kim gelecek?")),
S(("Op het vliegveld wacht de hele familie.", "Havalimanında bütün akrabalar bekliyor.", "Wie wacht er op het vliegveld?", "Havalimanında kim bekliyor?"),
  ("Mijn tante huilde van blijdschap.", "Teyzem sevinçten ağladı.", "Waarom huilde de tante?", "Teyze neden ağladı?"),
  ("Bij het afscheid zal iedereen weer huilen.", "Vedalaşırken herkes yine ağlayacak.", "Wat gebeurt er bij het afscheid?", "Vedalaşırken ne olacak?")),
S(("Papa ruikt de geur van de zee en lacht.", "Babam denizin kokusunu alıp gülüyor.", "Wat ruikt papa?", "Babası neyin kokusunu alıyor?"),
  ("Hij had heimwee naar zijn land.", "Ülkesini özlemişti.", "Waarnaar had hij heimwee?", "Neyi özlemişti?"),
  ("Hij zal het straks weer missen.", "Birazdan yine özleyecek.", "Wat zal hij missen?", "Neyi özleyecek?")),
S(("In Turkije spreek ik Turks, hier Nederlands.", "Türkiye'de Türkçe, burada Hollandaca konuşuyorum.", "Welke talen spreekt Deniz?", "Deniz hangi dilleri konuşuyor?"),
  ("Mijn neef lachte om mijn accent.", "Kuzenim aksanıma güldü.", "Waarom lachte de neef?", "Kuzen neden güldü?"),
  ("Ik ga hem wat Nederlands leren.", "Ona biraz Hollandaca öğreteceğim.", "Wat gaat Deniz doen?", "Deniz ne yapacak?")),
]))
B.append(("Büyümek: {de puberteit}, {groeien}", W("""
de puberteit = ergenlik dönemi
groeien = büyümek, uzamak
de lengte = boy
de stem = ses
veranderen = değişmek
het puistje = sivilce
zich zorgen maken = endişelenmek
normaal = normal
"""), [
S(("Mijn lichaam verandert.", "Vücudum değişiyor.", "Wat verandert er?", "Ne değişiyor?"),
  ("Ece groeide tien centimeter in één jaar.", "Ece bir yılda on santim uzadı.", "Hoeveel groeide Ece?", "Ece ne kadar uzadı?"),
  ("Misschien word ik langer dan papa.", "Belki babamdan daha uzun olurum.", "Wat wordt hij misschien?", "Belki ne olur?")),
S(("De stem van zijn neef wordt lager.", "Kuzeninin sesi kalınlaşıyor.", "Wat gebeurt er met zijn stem?", "Sesine ne oluyor?"),
  ("Zijn stem sloeg over tijdens het zingen.", "Şarkı söylerken sesi çatladı.", "Wat gebeurde er?", "Ne oldu?"),
  ("Over een jaar is het voorbij.", "Bir yıl sonra geçecek.", "Wanneer is het voorbij?", "Ne zaman geçecek?")),
S(("Ik heb een puistje op mijn neus.", "Burnumda bir sivilce var.", "Wat heeft Ece?", "Ece'nin neyi var?"),
  ("Ik schaamde me de hele dag.", "Bütün gün utandım.", "Hoe voelde ze zich?", "Kendini nasıl hissetti?"),
  ("Morgen is hij vast kleiner.", "Yarın kesin küçülür.", "Hoe is hij morgen?", "Yarın nasıl olur?")),
S(("Maak je geen zorgen, het is normaal.", "Endişelenme, bu normal.", "Wat zegt mama?", "Annesi ne diyor?"),
  ("Mama vertelde over haar eigen puberteit.", "Annem kendi ergenliğini anlattı.", "Waarover vertelde mama?", "Annesi ne anlattı?"),
  ("We zullen er samen over praten.", "Birlikte bunun hakkında konuşacağız.", "Wat zullen ze doen?", "Ne yapacaklar?")),
S(("In de puberteit wil je soms alleen zijn.", "Ergenlikte bazen yalnız olmak istersin.", "Wat wil je soms?", "Bazen ne istersin?"),
  ("Noor was vaak chagrijnig.", "Noor sık sık huysuzdu.", "Hoe was Noor vaak?", "Noor sık sık nasıldı?"),
  ("Het gaat vanzelf weer over.", "Kendiliğinden geçecek.", "Wat gebeurt er vanzelf?", "Kendiliğinden ne olacak?")),
S(("Jongeren hebben veel slaap nodig.", "Gençlerin çok uykuya ihtiyacı var.", "Wat hebben jongeren nodig?", "Gençlerin neye ihtiyacı var?"),
  ("Ece sliep in het weekend tot twaalf uur.", "Ece hafta sonu saat on ikiye kadar uyudu.", "Hoe lang sliep Ece?", "Ece ne kadar uyudu?"),
  ("Vanavond gaat ze op tijd naar bed.", "Bu akşam zamanında yatacak.", "Wat doet ze vanavond?", "Bu akşam ne yapacak?")),
]))
B.append(("Boş zaman: {de bioscoop}, {de kermis}", W("""
de bioscoop = sinema
de kermis = lunapark, panayır
de achtbaan = hız treni
het kaartje = bilet
uitgaan = dışarı çıkmak, eğlenmeye gitmek
afspreken met = ile buluşmak
de film draait = film gösterimde
de voorstelling = gösterim, seans
"""), [
S(("Zullen we naar de bioscoop gaan?", "Sinemaya gidelim mi?", "Wat stelt Ece voor?", "Ece ne öneriyor?"),
  ("We zagen een film over een draak.", "Bir ejderha hakkında film izledik.", "Wat zagen ze?", "Ne izlediler?"),
  ("Volgende week draait er een nieuwe film.", "Gelecek hafta yeni bir film gösterime girecek.", "Wat draait er volgende week?", "Gelecek hafta ne gösterime girecek?")),
S(("De kermis is in de stad.", "Lunapark şehirde.", "Wat is er in de stad?", "Şehirde ne var?"),
  ("Can ging in de achtbaan en gilde.", "Can hız trenine bindi ve çığlık attı.", "Wat deed Can?", "Can ne yaptı?"),
  ("Morgen gaan we in het reuzenrad.", "Yarın dönme dolaba bineceğiz.", "Waarin gaan ze morgen?", "Yarın neye binecekler?")),
S(("Hoe laat begint de voorstelling?", "Seans saat kaçta başlıyor?", "Wat vraagt Noor?", "Noor ne soruyor?"),
  ("We kwamen net op tijd.", "Tam zamanında geldik.", "Kwamen ze op tijd?", "Zamanında geldiler mi?"),
  ("Ik koop de kaartjes vooraf online.", "Biletleri önceden internetten alacağım.", "Hoe koopt ze de kaartjes?", "Biletleri nasıl alacak?")),
S(("Ik spreek met Lotte af in de stad.", "Lotte ile şehirde buluşuyorum.", "Met wie spreekt Deniz af?", "Deniz kiminle buluşuyor?"),
  ("We dronken iets bij het café.", "Kafede bir şeyler içtik.", "Wat deden ze?", "Ne yaptılar?"),
  ("Om vijf uur moet ik thuis zijn.", "Saat beşte evde olmam lazım.", "Hoe laat moet ze thuis zijn?", "Saat kaçta evde olmalı?")),
S(("Noor mag op zaterdag uitgaan.", "Noor cumartesi dışarı çıkabiliyor.", "Wanneer mag Noor uitgaan?", "Noor ne zaman dışarı çıkabiliyor?"),
  ("Ze kwam om elf uur thuis.", "Saat on birde eve geldi.", "Hoe laat kwam ze thuis?", "Saat kaçta eve geldi?"),
  ("Als ze zestien is, mag ze later.", "On altısında daha geç kalabilecek.", "Wanneer mag ze later?", "Ne zaman daha geç kalabilecek?")),
S(("Een kaartje kost tien euro.", "Bir bilet on euro.", "Hoeveel kost een kaartje?", "Bir bilet ne kadar?"),
  ("Papa betaalde voor iedereen.", "Babam herkes için ödedi.", "Wie betaalde?", "Kim ödedi?"),
  ("Volgende keer betaal ik zelf.", "Gelecek sefer kendim ödeyeceğim.", "Wie betaalt de volgende keer?", "Gelecek sefer kim ödeyecek?")),
]))
B.append(("Aktarmak: {hij vroeg of}, {ze zei dat}", W("""
vragen of = ... mı diye sormak
zeggen dat = ... dediğini söylemek
vertellen dat = ... olduğunu anlatmak
antwoorden dat = ... diye cevap vermek
willen weten = bilmek istemek
waar / wanneer / waarom = (dolaylı soruda) nerede / ne zaman / neden
"""), [
S(("Mama vraagt of ik honger heb.", "Annem aç olup olmadığımı soruyor.", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Ze vroeg of ik honger had.", "Aç olup olmadığımı sordu.", "Wat vroeg ze?", "Ne sordu?"),
  ("Ze zal vragen of ik mee wil.", "Gelmek isteyip istemediğimi soracak.", "Wat zal ze vragen?", "Ne soracak?")),
S(("Can zegt dat hij moe is.", "Can yorgun olduğunu söylüyor.", "Wat zegt Can?", "Can ne diyor?"),
  ("Hij zei dat hij moe was.", "Yorgun olduğunu söyledi.", "Wat zei hij?", "Ne dedi?"),
  ("Hij zal zeggen dat hij geen zin heeft.", "Canının istemediğini söyleyecek.", "Wat zal hij zeggen?", "Ne diyecek?")),
S(("Ik wil weten waar je bent.", "Nerede olduğunu bilmek istiyorum.", "Wat wil papa weten?", "Babası ne bilmek istiyor?"),
  ("Papa vroeg waar ik was geweest.", "Babam nerede olduğumu sordu.", "Wat vroeg papa?", "Babası ne sordu?"),
  ("Ik laat voortaan weten waar ik ben.", "Bundan sonra nerede olduğumu haber vereceğim.", "Wat doet ze voortaan?", "Bundan sonra ne yapacak?")),
S(("De juf vraagt wanneer je jarig bent.", "Öğretmen doğum gününün ne zaman olduğunu soruyor.", "Wat vraagt de juf?", "Öğretmen ne soruyor?"),
  ("Ik antwoordde dat het in mei was.", "Mayısta olduğunu cevapladım.", "Wat antwoordde ze?", "Ne cevap verdi?"),
  ("Ze schrijft het straks op de kalender.", "Birazdan takvime yazacak.", "Wat doet de juf straks?", "Öğretmen birazdan ne yapacak?")),
S(("Lotte vertelt dat haar zus verliefd is.", "Lotte ablasının âşık olduğunu anlatıyor.", "Wat vertelt Lotte?", "Lotte ne anlatıyor?"),
  ("Noor zei dat het niet waar was.", "Noor bunun doğru olmadığını söyledi.", "Wat zei Noor?", "Noor ne dedi?"),
  ("Lotte belooft dat ze niks meer zegt.", "Lotte artık bir şey söylemeyeceğine söz veriyor.", "Wat belooft Lotte?", "Lotte neye söz veriyor?")),
S(("Weet jij waarom de bus te laat is?", "Otobüsün neden geciktiğini biliyor musun?", "Wat vraagt Ece?", "Ece ne soruyor?"),
  ("De chauffeur zei dat er een ongeluk was gebeurd.", "Şoför bir kaza olduğunu söyledi.", "Wat zei de chauffeur?", "Şoför ne dedi?"),
  ("Ik zal mama zeggen dat ik later kom.", "Anneme geç geleceğimi söyleyeceğim.", "Wat zal Ece zeggen?", "Ece ne söyleyecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 279
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=280):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[279:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
