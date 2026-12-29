# Sahne, hayal ve kalıplar: 345-349 (aşama 4).
import json, sys
H = {
345: {"het puin": "Bir sokak artık sokak değil. Beton parçaları, bükülmüş demirler, toz. Bir yerde bir çocuk ayakkabısı.", "de reddingswerker": "Kasklı biri elini kaldırıyor. Herkes susuyor. Molozun altından bir ses dinliyorlar.", "inzamelen": "Bir caminin avlusunda yığılmış battaniyeler, montlar, bebek bezleri. Gelenler hiç durmuyor."},
346: {"de afkorting": "Bir kâğıtta büyük harfler: NS, GGD, UWV. Her birinin yanında bir soru işareti.", "het KNMI": "Telefonunda sarı bir uyarı. Dışarıda yollar buz gibi parlıyor.", "de NS": "Peronda sarı mavi bir tren. Ekranda: arıza, tren yok."},
347: {"samengesteld": "Lego parçaları. Bir, iki, üç, dört. Birbirine takıyorsun. Uzun bir kelime oluyor.", "het laatste woord": "Uzun bir trenin son vagonu. Trenin adı onun üstünde yazıyor.", "de kinderopvang": "Renkli bir oda. Küçük ayakkabılar bir sırada. Biri ağlıyor, biri şarkı söylüyor."},
348: {"Brussel": "Cam binalar, yan yana yirmi yedi bayrak, koridorlarda koşturan çevirmenler.", "de grens": "Bir yolda küçük bir tabela: België. Ne polis, ne kuyruk. Sadece bir tabela.", "de euro": "Avucunda bir bozuk para. Bir yüzünde Hollanda kralı, öbür yüzünde bütün Avrupa."},
349: {"inchecken": "Kartını okuyucuya tutuyorsun. Bir bip ve yeşil bir ışık.", "de deelauto": "Bir otoparkta beyaz bir araba. Telefonunu tutuyorsun, kapı kendiliğinden açılıyor.", "de spits": "Sabah sekizde bir trende ayakta, birinin sırt çantası yüzünde."},
}
K = {
345: [("Heb je al iets van haar gehoord?", "Ondan bir haber aldın mı?"), ("Breng dekens naar de moskee!", "Camiye battaniye götür!"), ("Zullen we geld doneren?", "Para bağışlayalım mı?"), ("Ik hoop dat ze nog meer overlevenden vinden.", "Umarım daha fazla hayatta kalan bulurlar."), ("Niet de hele nacht naar het nieuws kijken!", "Bütün gece haberleri izleme!"), ("Nee, ze heeft niet opgenomen. Maar het netwerk ligt plat.", "Hayır, açmadı. Ama şebeke çökmüş."), ("Ik had haar al een jaar niet gebeld.", "Onu bir yıldır aramamıştım."), ("Ze leeft! Ze heeft een bericht gestuurd!", "Hayatta! Mesaj gönderdi!")],
346: [("Wat betekent UWV?", "UWV ne demek?"), ("Kijk eerst op de site van de NS!", "Önce NS'in sitesine bak!"), ("Zal ik de GGD bellen?", "GGD'yi arayayım mı?"), ("Morgen geeft het KNMI misschien code oranje.", "Yarın KNMI belki turuncu uyarı verecek."), ("Niet alle afkortingen tegelijk leren!", "Bütün kısaltmaları birden öğrenme!"), ("Nee, het CBS is geen televisiezender. Het telt dingen.", "Hayır, CBS bir televizyon kanalı değil. Bir şeyleri sayıyor."), ("Ik had OM en UWV door elkaar gehaald.", "OM ile UWV'yi karıştırmıştım."), ("Ik ken ze nu allemaal!", "Artık hepsini biliyorum!")],
347: [("Wat is het laatste woord?", "Son kelime hangisi?"), ("Knip het woord in stukken!", "Kelimeyi parçalara ayır!"), ("Zullen we het samen ontleden?", "Birlikte çözümleyelim mi?"), ("Het lidwoord komt van het laatste stuk.", "Artikel son parçadan gelir."), ("Niet bang zijn voor lange woorden!", "Uzun kelimelerden korkma!"), ("Nee, het is niet 'het' kinderopvang. Opvang is 'de'.", "Hayır, 'het kinderopvang' değil. Opvang 'de'."), ("Ik had het formulier niet begrepen door één woord.", "Tek bir kelime yüzünden formu anlamamıştım."), ("Kinderopvangtoeslag! Ik kan het zeggen!", "Kinderopvangtoeslag! Söyleyebiliyorum!")],
348: [("Mag jij stemmen voor Europa?", "Avrupa için oy verebiliyor musun?"), ("Neem je paspoort mee naar België!", "Belçika'ya pasaportunu yanına al!"), ("Zullen we een dagje naar Antwerpen gaan?", "Bir günlüğüne Antwerp'e gidelim mi?"), ("Ik denk dat er een akkoord komt over plastic.", "Bence plastik konusunda bir anlaşma çıkacak."), ("Niet zeggen dat Brussel alles bepaalt!", "Brüksel her şeye karar veriyor deme!"), ("Nee, met een Turks paspoort mag ik niet stemmen voor het Europees Parlement.", "Hayır, Türk pasaportuyla Avrupa Parlamentosu için oy veremem."), ("Destijds had ik uren voor een visum moeten wachten.", "O zamanlar vize için saatlerce beklemem gerekirdi."), ("We zijn de grens over! Zonder te stoppen!", "Sınırı geçtik! Durmadan!")],
349: [("Heb je ingecheckt?", "Kart okuttun mu?"), ("Vergeet niet uit te checken!", "Çıkışta okutmayı unutma!"), ("Zullen we een deelauto nemen?", "Paylaşımlı araba alalım mı?"), ("Over een uur is de auto weer opgeladen.", "Bir saat sonra araba yeniden şarj olacak."), ("Niet in de spits reizen als het niet hoeft!", "Gerekmiyorsa yoğun saatte yolculuk etme!"), ("Nee, deze auto heeft geen benzine nodig. Hij is elektrisch.", "Hayır, bu arabanın benzine ihtiyacı yok. Elektrikli."), ("Ik was vergeten uit te checken. Twintig euro!", "Çıkışta okutmayı unutmuştum. Yirmi avro!"), ("Onze eigen auto is terug!", "Kendi arabamız geri geldi!")],
}
S = {
345: {"giris": "Gece üçte bir haber. Türkiye'de büyük bir deprem. Elif'in kuzeni o şehirde yaşıyor. Elif aramaya başlıyor. Telefon açılmıyor.",
      "satirlar": [
 ("anlatici", "", "Salon karanlık. Sadece televizyonun ışığı. Elif kanepede, elinde telefon. Murat yanında."),
 ("mama", "Ze neemt niet op. Tien keer gebeld.", "Açmıyor. On kere aradım."),
 ("papa", "Het netwerk ligt plat. Dat zeggen ze op de Turkse zender. Het betekent niets.", "Şebeke çökmüş. Türk kanalında öyle söylüyorlar. Bu bir şey ifade etmiyor."),
 ("meneer", "Reddingswerkers zoeken onder het puin naar overlevenden. Het aantal slachtoffers stijgt.", "Kurtarma ekipleri molozun altında hayatta kalanları arıyor. Ölü sayısı artıyor."),
 ("anlatici", "", "Elif kanalı değiştirmiyor. Saat dört. Saat beş. Murat çay yapıyor. Kimse içmiyor."),
 ("mama", "Ik had haar al een jaar niet gebeld. Een jaar. Altijd dacht ik: volgende week.", "Onu bir yıldır aramamıştım. Bir yıl. Hep gelecek hafta diye düşündüm."),
 ("papa", "Ze weet dat je van haar houdt.", "Onu sevdiğini biliyor."),
 ("anlatici", "", "Sabah yedi. Deniz uyanıyor. Annesinin yüzüne bakıyor ve hiçbir şey sormadan yanına oturuyor."),
 ("anlatici", "", "Sabah sekiz. Henk kapıda. Elinde kalın bir mont."),
 ("henk", "Ik hoorde het op de radio. De moskee in Lombok zamelt in. Dekens, jassen. Dit is de warmste jas die ik heb.", "Radyoda duydum. Lombok'taki cami yardım topluyor. Battaniye, mont. Bu elimdeki en sıcak mont."),
 ("papa", "Henk, dat is jouw winterjas.", "Henk, bu senin kışlık montun."),
 ("henk", "Ik heb er nog een. Daar is het nu min vijf en ze slapen buiten.", "Bir tane daha var. Orada şimdi eksi beş ve dışarıda uyuyorlar."),
 ("anlatici", "", "Öğlen on iki. Elif'in telefonu titriyor. Bir sesli mesaj. Kısık, yorgun bir ses."),
 ("mama", "Ze leeft. Ze leeft! Ze zit bij haar buren in een tent. Haar huis is weg. Maar ze leeft.", "Hayatta. Hayatta! Komşularıyla bir çadırda. Evi yok. Ama hayatta."),
 ("anlatici", "", "Elif ilk kez o gece ağlıyor. Murat onu tutuyor. Deniz ikisini birden."),
 ("anlatici", "", "Akşam. Caminin avlusu. Battaniye yığınları. Kuyrukta Hollandalılar, Faslılar, Türkler. Bakker, köpeği Bobbie'yle, elinde iki poşet."),
 ("mama", "Ik ga haar elke week bellen. Elke week.", "Onu her hafta arayacağım. Her hafta.")]},
346: {"giris": "Salı sabahı. Murat'ın telefonunda dört bildirim, hepsi kısaltma. Henk mutfak penceresinden kahvesini içerken izliyor.",
      "satirlar": [
 ("papa", "KNMI: code geel. NS: storing. GGD: afspraak opa. CBS: prijzen. Wat is dit? Een geheime taal?", "KNMI: sarı kod. NS: arıza. GGD: dede randevusu. CBS: fiyatlar. Bu ne? Gizli bir dil mi?"),
 ("henk", "Nederland is een land van afkortingen, jongen. Eén voor één. KNMI is het weer.", "Hollanda kısaltmalar ülkesidir, evlat. Tek tek. KNMI hava durumu."),
 ("papa", "Code geel. Dus gladheid.", "Sarı kod. Yani buzlanma."),
 ("henk", "NS zijn de treinen. Storing betekent: jij gaat vandaag niet met de trein.", "NS trenler. Arıza şu demek: bugün trenle gitmiyorsun."),
 ("papa", "En GGD?", "Peki GGD?"),
 ("henk", "Gezondheidsdienst. Prikken, vaccins. Opa's griepprik.", "Sağlık hizmeti. İğneler, aşılar. Dedenin grip aşısı."),
 ("anlatici", "", "Murat bir kâğıda yazıyor. Liste uzuyor."),
 ("papa", "En UWV? Ik zag een brief op het bureau van Bram.", "Peki UWV? Bram'ın masasında bir mektup gördüm."),
 ("henk", "UWV is als je je baan verliest. Of als je ziek bent. Een uitkering.", "UWV, işini kaybedersen. Ya da hastaysan. İşsizlik parası."),
 ("anlatici", "", "Murat donup kalıyor."),
 ("papa", "Gaat Bram weg?", "Bram gidiyor mu?"),
 ("henk", "Misschien is het voor iemand anders. Vraag het hem. Niet raden.", "Belki başka biri için. Ona sor. Tahmin etme."),
 ("anlatici", "", "Öğleden sonra. Ofis. Murat Bram'ın masasına gidiyor."),
 ("papa", "Bram, ik zag een brief van het UWV. Is alles goed?", "Bram, UWV'den bir mektup gördüm. Her şey yolunda mı?"),
 ("meneer", "O, dat! Mijn buurman. Zijn winkel is failliet. Ik help hem met de aanvraag.", "Ha, o mu! Komşum. Dükkânı iflas etti. Başvurusunda ona yardım ediyorum."),
 ("papa", "Gelukkig. Ik bedoel: niet gelukkig voor je buurman. Maar...", "Çok şükür. Yani: komşun için çok şükür değil. Ama..."),
 ("meneer", "Ik snap het. Jij dacht dat ik wegging. Murat, ik ga pas weg als ik met pensioen ga. En dat is over twintig jaar. Afkorting: AOW.", "Anlıyorum. Gittiğimi sandın. Murat, ben ancak emekli olunca giderim. O da yirmi yıl sonra. Kısaltması: AOW."),
 ("papa", "Nog één afkorting. Mijn lijst is vol.", "Bir kısaltma daha. Listem doldu.")]},
347: {"giris": "Belediyede bir gişe. Murat bir form dolduruyor. Formda tek bir kelime onu durduruyor. Yirmi beş harf.",
      "satirlar": [
 ("papa", "Kinderopvangtoeslagaanvraagformulier. Is dat één woord?", "Kinderopvangtoeslagaanvraagformulier. Bu tek bir kelime mi?"),
 ("mevrouw", "Eén woord. Welkom in Nederland.", "Tek kelime. Hollanda'ya hoş geldiniz."),
 ("anlatici", "", "Arkadaki kuyrukta yaşlı bir kadın gülüyor."),
 ("mevrouw", "Knip het in stukken. Van achter naar voren. Wat is het laatste stuk?", "Parçalara ayırın. Sondan başa doğru. Son parça ne?"),
 ("papa", "Formulier. Het is een formulier.", "Formulier. Bu bir form."),
 ("mevrouw", "Goed. Wat voor formulier?", "Güzel. Ne tür bir form?"),
 ("papa", "Aanvraag. Een formulier voor een aanvraag.", "Aanvraag. Bir başvuru formu."),
 ("mevrouw", "Een aanvraag voor wat?", "Ne için bir başvuru?"),
 ("papa", "Toeslag. Voor... kinderopvang. Kinderen, opvang. Voor de kinderen.", "Toeslag. İçin... kinderopvang. Çocuklar, bakım. Çocuklar için."),
 ("mevrouw", "Ziet u wel? Een formulier om een toeslag aan te vragen voor de opvang van kinderen.", "Gördünüz mü? Çocukların bakımı için destek başvurusu yapma formu."),
 ("papa", "Waarom zeggen jullie dat niet gewoon zo?", "Neden bunu düpedüz öyle söylemiyorsunuz?"),
 ("mevrouw", "Omdat het dan niet op het formulier past.", "Çünkü o zaman forma sığmaz."),
 ("anlatici", "", "Akşam. Murat Deniz'e anlatıyor. Deniz yeni bir oyun icat ediyor."),
 ("deniz", "Papa, wat is dit: huiswerkbegeleidingsuur?", "Baba, bu ne: huiswerkbegeleidingsuur?"),
 ("papa", "Uur. Het is een uur. Begeleiding: hulp. Huiswerk. Een uur hulp met huiswerk.", "Uur. Bu bir saat. Begeleiding: yardım. Huiswerk: ödev. Ödev yardımı saati."),
 ("deniz", "En het lidwoord?", "Peki artikel?"),
 ("papa", "Het uur. Dus het huiswerkbegeleidingsuur.", "Het uur. Yani het huiswerkbegeleidingsuur."),
 ("can", "Mijn beurt! Wat is: chocoladetaartfeestje?", "Sıra bende! Bu ne: chocoladetaartfeestje?"),
 ("papa", "Een feestje met chocoladetaart. En dat is het beste woord van vandaag.", "Çikolatalı pastalı bir parti. Ve bugünün en iyi kelimesi bu.")]},
348: {"giris": "Avrupa Parlamentosu seçimleri. Henk her gün Brüksel'e kızıyor ama oy vermeye gidiyor. Elif gidemiyor. Bir günlüğüne Belçika'ya gidiyorlar.",
      "satirlar": [
 ("henk", "Brussel bemoeit zich overal mee. Met de kromming van komkommers. Met de lampen in mijn huis.", "Brüksel her şeye karışıyor. Salatalıkların eğriliğine. Evimdeki ampullere."),
 ("papa", "Dus je stemt niet?", "Yani oy vermiyor musun?"),
 ("henk", "Natuurlijk stem ik. Juist daarom.", "Tabii ki veriyorum. Tam da bu yüzden."),
 ("anlatici", "", "Elif kapıda duruyor. Belediye seçiminde oy kullanmıştı. Bu sefer hayır."),
 ("mama", "Ik mag nu niet stemmen. Voor Europa moet je de Nederlandse nationaliteit hebben. Of van een ander EU-land.", "Bu sefer oy veremiyorum. Avrupa için Hollanda vatandaşlığı lazım. Ya da başka bir AB ülkesinin."),
 ("deniz", "Waarom vraag je dan geen Nederlands paspoort aan?", "O zaman neden Hollanda pasaportu başvurusu yapmıyorsun?"),
 ("mama", "Dat kan. Maar dan moet ik misschien mijn Turkse opgeven. Dat is een grote beslissing.", "Yapılabilir. Ama o zaman belki Türk pasaportumdan vazgeçmem gerekir. Bu büyük bir karar."),
 ("anlatici", "", "Cumartesi. Aile arabada. Antwerp'e gidiyorlar. Otoyol. Sonra küçük mavi bir tabela: België."),
 ("can", "Waar is de grens?", "Sınır nerede?"),
 ("papa", "Hier. We zijn er net overheen.", "Burada. Az önce geçtik."),
 ("can", "Maar er was niks!", "Ama hiçbir şey yoktu!"),
 ("anlatici", "", "Murat bir an sessiz. Elleri direksiyonda."),
 ("papa", "Toen ik voor het eerst naar Europa wilde, stond ik zes uur in de rij voor een visum. Met een map vol papieren. En ze zeiden nee.", "Avrupa'ya ilk gitmek istediğimde, vize için altı saat kuyrukta bekledim. Bir dosya dolusu kâğıtla. Ve hayır dediler."),
 ("deniz", "En nu rij je er gewoon doorheen.", "Ve şimdi düpedüz içinden geçiyorsun."),
 ("papa", "Met een verblijfsvergunning, ja. Elke keer bij dat blauwe bordje denk ik daaraan.", "Oturma izniyle, evet. O mavi tabelayı her gördüğümde bunu düşünüyorum."),
 ("anlatici", "", "Akşam. Seçim sonuçları. Henk'in partisi bir sandalye kazanıyor. Henk telefonda."),
 ("henk", "Eén zetel! Nu gaan we ze in Brussel eens vertellen hoe het moet!", "Bir sandalye! Şimdi Brüksel'de onlara nasıl yapılacağını bir anlatalım!"),
 ("mama", "Over twee jaar wil ik ook kunnen stemmen. Ik ga erover nadenken. Over het paspoort.", "İki yıl sonra ben de oy verebilmek istiyorum. Düşüneceğim. Pasaport konusunu.")]},
349: {"giris": "Ailenin arabası bir hafta tamirde. Murat her şeyi deniyor: tren, otobüs, paylaşımlı araba. Birinci gün pazartesi, yoğun saat.",
      "satirlar": [
 ("anlatici", "", "Sabah sekiz. Utrecht Merkez. Yüzlerce insan. Murat'ın kartı elinde. Okuyucuya tutuyor. Bip."),
 ("papa", "Ingecheckt. Makkelijk.", "Giriş yaptım. Kolay."),
 ("anlatici", "", "Tren ağzına kadar dolu. Murat ayakta. Birinin sırt çantası yüzünde. Bir kadın kitap okuyor, nasıl yapıyorsa."),
 ("mevrouw", "Eerste keer in de spits?", "Yoğun saatte ilk sefer mi?"),
 ("papa", "Is het zo duidelijk?", "Bu kadar belli mi?"),
 ("mevrouw", "Je houdt je tas vast alsof iemand hem wil stelen. Niemand wil je tas. We willen alleen ruimte.", "Çantanı biri çalacakmış gibi tutuyorsun. Kimse çantanı istemiyor. Sadece yer istiyoruz."),
 ("anlatici", "", "Akşam. Ev. Murat'ın telefonuna bir bildirim. OV-chipkaart: yirmi avro."),
 ("papa", "Twintig euro? Voor één rit?", "Yirmi avro mu? Tek yolculuk için mi?"),
 ("deniz", "Heb je uitgecheckt?", "Çıkışta okuttun mu?"),
 ("papa", "... Uitchecken?", "... Çıkışta okutmak mı?"),
 ("deniz", "Als je niet uitcheckt, betaal je de verste rit. Tot Maastricht ofzo.", "Okutmazsan en uzak yolculuğu ödersin. Maastricht'e kadar falan."),
 ("anlatici", "", "Çarşamba. Paylaşımlı araba. Murat bir uygulama indiriyor. Otoparkta beyaz bir araba. Telefonunu tutuyor. Kapı açılıyor."),
 ("papa", "Hij gaat open met mijn telefoon! Dit is de toekomst.", "Telefonumla açılıyor! Bu gelecek."),
 ("anlatici", "", "Elektrikli. Sessiz. Murat gaza basıyor. Hiçbir ses yok. Araba atılıyor."),
 ("papa", "Hij is snel. Veel te snel.", "Hızlı. Çok fazla hızlı."),
 ("anlatici", "", "Akşam bir uyarı: batarya yüzde on. Murat şehirde bir şarj noktası arıyor. Hepsi dolu. Üçüncüsü boş. Yarım saat bekliyor. Bir bankta, bir dönerle."),
 ("anlatici", "", "Cuma. Garajdan bir telefon. Kendi arabaları hazır. Murat neredeyse sevinçten zıplıyor."),
 ("mama", "En? Wat heb je geleerd deze week?", "Ee? Bu hafta ne öğrendin?"),
 ("papa", "Uitchecken. Opladen. En dat ik onze oude auto met zijn lawaai heel erg mis.", "Çıkışta okutmayı. Şarj etmeyi. Ve gürültüsüyle eski arabamızı çok özlediğimi.")]},
}
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
for no in H:
    les = L[no - 1]; assert les["bolum"] == no
    for key, img in H[no].items():
        hits = [w for w in les["kelimeler"] if w["nl"] == key] or \
               [w for w in les["kelimeler"] if key in [p.strip() for p in w["nl"].replace("–", "/").split("/")]]
        assert len(hits) == 1, (no, key)
        hits[0]["hayal"] = img
    les["kaliplar"] = [{"nl": a, "tr": b} for a, b in K[no]]
    les["sahne"] = {"giris": S[no]["giris"], "satirlar": [{"rol": r, "nl": n, "tr": t} for r, n, t in S[no]["satirlar"]]}
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(L))
