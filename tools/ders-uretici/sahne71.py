# Sahne, hayal ve kalıplar: 380-384 (aşama 4).
import json, sys
H = {
380: {"geannuleerd": "Kalkış ekranında kırmızı bir kelime. Etrafında bir anda yüz kişi telefonuna sarılıyor.", "de compensatie": "Bir formun sonunda bir rakam: altı yüz avro. Bir an inanamıyorsun.", "de gate": "Boş bir bekleme salonu. Camın arkasında uçak duruyor. Kapı kapalı."},
381: {"het etiket": "Bir şeker paketinin arkasında minicik harfler. Gözlüğünü takıp yaklaşıyorsun.", "houdbaar tot": "Bir yoğurdun kapağında bir tarih. Dün. Kokluyorsun.", "de ingrediënten": "Uzun bir liste. Şeker, şeker, bir harf ve bir rakam, sonra yine şeker."},
382: {"het dialect": "Bir pazar tezgâhında satıcı bir şey söylüyor. Kelimeler tanıdık ama hiçbirini anlamıyorsun.", "de zachte g": "Biri 'goedemorgen' diyor ve boğazından değil, ağzının içinden yumuşacık bir ses çıkıyor.", "verstaanbaar": "Biri yavaşlıyor, kelimeleri tek tek söylüyor. Birden her şey anlaşılıyor."},
383: {"dankzij": "Bir konuşmanın sonunda biri ekibini gösteriyor. Herkes alkışlıyor.", "vanwege": "Bir şantiyede su birikintileri. Takvimde iki hafta kırmızı çizgi.", "tijdens": "Bir toplantının ortasında biri telefonuna bakıyor. Bir anlık bir sessizlik."},
384: {"de rouwkaart": "Siyah kenarlı bir zarf. İçinde eski bir gemi fotoğrafı ve bir isim.", "troosten": "Küçük kollar yaşlı bir boyna sarılıyor. Kimse bir şey söylemiyor.", "herinneringen ophalen": "Bir masada eski fotoğraflar. Biri gülüyor, biri gözlerini siliyor. Herkes aynı hikâyeyi farklı anlatıyor."},
}
K = {
380: [("Is de vlucht vertraagd?", "Uçuş rötarlı mı?"), ("Ga meteen naar de balie!", "Hemen bankoya git!"), ("Zal ik compensatie aanvragen?", "Tazminat başvurusu yapayım mı?"), ("Morgenochtend vertrekt de volgende vlucht.", "Bir sonraki uçuş yarın sabah kalkıyor."), ("Niet te veel in je handbagage stoppen!", "El bagajına çok fazla şey koyma!"), ("Nee, bij slecht weer krijg je geen compensatie.", "Hayır, kötü havada tazminat alamazsın."), ("Ik had de mail over de annulering niet gelezen.", "İptal hakkındaki e-postayı okumamıştım."), ("Zeshonderd euro compensatie! Voor één nacht in een hotel!", "Altı yüz avro tazminat! Bir gecelik otel için!")],
381: [("Zit er varkensvlees in?", "İçinde domuz eti var mı?"), ("Lees eerst het etiket!", "Önce etiketi oku!"), ("Zal ik de ingrediënten even nakijken?", "İçindekilere bir bakayım mı?"), ("Dit is nog houdbaar tot volgende week.", "Bu daha gelecek haftaya kadar dayanıklı."), ("Niet alleen naar de voorkant kijken!", "Sadece ön yüzüne bakma!"), ("Nee, 'ten minste houdbaar tot' betekent niet dat het daarna slecht is.", "Hayır, 'en az şu tarihe kadar' sonrasında bozuk demek değil."), ("Ik had niet gezien dat er gelatine in zat.", "İçinde jelatin olduğunu görmemiştim."), ("Halal snoep gevonden! Can is blij!", "Helal şeker bulundu! Can mutlu!")],
382: [("Welk dialect is dat?", "Bu hangi lehçe?"), ("Praat eens wat langzamer!", "Biraz daha yavaş konuş!"), ("Zal ik het in het Nederlands vragen?", "Hollandaca mı sorayım?"), ("In Rotterdam praten ze sneller.", "Rotterdam'da daha hızlı konuşuyorlar."), ("Niet lachen om iemands accent!", "Birinin aksanına gülme!"), ("Nee, Vlaams is geen andere taal. Het is ook Nederlands.", "Hayır, Flamanca başka bir dil değil. O da Hollandaca."), ("Ik had geen woord van hem verstaan.", "Ondan tek kelime anlamamıştım."), ("Ik verstond hem! Een heel gesprek!", "Onu anladım! Koca bir sohbet!")],
383: [("Dankzij wie is het gelukt?", "Kimin sayesinde oldu?"), ("Bedank het hele team!", "Bütün ekibe teşekkür et!"), ("Zal ik een kort woordje doen?", "Kısa bir konuşma yapayım mı?"), ("Volgens de planning zijn we klaar in juni.", "Plana göre haziranda bitireceğiz."), ("Niet praten tijdens de speech!", "Konuşma sırasında konuşma!"), ("Nee, het kwam niet door ons. Het kwam door de regen.", "Hayır, bizim yüzümüzden değil. Yağmur yüzündendi."), ("Wegens de storm hadden we twee weken stilgelegen.", "Fırtına nedeniyle iki hafta durmuştuk."), ("Ondanks alles: op tijd klaar!", "Her şeye rağmen: zamanında bitti!")],
384: [("Hoe gaat het met je?", "Nasılsın?"), ("Schrijf iets in het condoleanceregister!", "Taziye defterine bir şey yaz!"), ("Zal ik je naar de uitvaart brengen?", "Seni cenazeye götüreyim mi?"), ("Dinsdag is de crematie.", "Salı yakma töreni var."), ("Niet zeggen dat hij het beter heeft nu!", "Artık daha iyi bir yerde olduğunu söyleme!"), ("Nee, je hoeft niks te zeggen. Er zijn is genoeg.", "Hayır, bir şey söylemen gerekmiyor. Orada olmak yeter."), ("Ik had hem nog willen bezoeken.", "Onu bir kez daha ziyaret etmek istemiştim."), ("We hebben gelachen om zijn verhalen. Dat had hij gewild.", "Hikâyelerine güldük. O bunu isterdi.")],
}
S = {
380: {"giris": "Murat Kopenhag'dan dönüyor. Projenin son toplantısıydı. Elif cumartesi kutlama yemeği planladı. Havaalanında kalkış ekranında bir kelime: iptal.",
      "satirlar": [
 ("anlatici", "", "Kopenhag havaalanı. Akşam yedi. Ekranda kırmızı bir kelime: Aflyst. Altında İngilizcesi. Sonra Murat'ın telefonuna Hollandaca bir mesaj: Uw vlucht is geannuleerd."),
 ("papa", "Geannuleerd. Waarom?", "İptal. Neden?"),
 ("anlatici", "", "Bankoda uzun bir kuyruk. Önünde yaşlı bir Hollandalı çift. Adam çok sakin."),
 ("meneer", "Tweede keer dit jaar. Personeelstekort, zeggen ze. Dan krijg je compensatie. Zeshonderd euro bij deze afstand.", "Bu yıl ikinci sefer. Personel eksikliği diyorlar. O zaman tazminat alırsın. Bu mesafede altı yüz avro."),
 ("papa", "Zeshonderd? Voor een vlucht van honderd euro?", "Altı yüz mü? Yüz avroluk bir uçuş için mi?"),
 ("meneer", "Europese regels. Behalve bij slecht weer. Of staking. Dan krijg je niks. Bewaar alle bonnetjes. Het hotel, het eten.", "Avrupa kuralları. Kötü hava hariç. Ya da grev. O zaman hiçbir şey alamazsın. Bütün fişleri sakla. Otel, yemek."),
 ("anlatici", "", "Banko. Yorgun bir kadın. Yarın sabah yedi buçukta bir uçuş. Bir otel kuponu. Bir yemek kuponu."),
 ("papa", "Elif, ik kom morgen pas. Om tien uur in Utrecht.", "Elif, ancak yarın geliyorum. Saat onda Utrecht'te."),
 ("mama", "Het etentje is pas om zeven uur. Dat haal je wel.", "Yemek ancak saat yedide. Yetişirsin."),
 ("anlatici", "", "Otel odası. Murat bir form dolduruyor. Uçuş numarası. Tarih. Neden. Fişin fotoğrafı."),
 ("anlatici", "", "Sabah. Kapı. El bagajı tartılıyor: dokuz kilo. Limit sekiz. İçinde Danimarka kurabiyeleri, çocuklar için."),
 ("mevrouw", "Eén kilo te zwaar. U kunt het in uw jaszak doen.", "Bir kilo fazla. Montunuzun cebine koyabilirsiniz."),
 ("anlatici", "", "Murat bir kutu kurabiyeyi montunun cebine sokuyor. Bir tane daha. Bir yürüyen kurabiye dükkânı gibi kapıdan geçiyor."),
 ("anlatici", "", "Altı hafta sonra. Bir e-posta. Murat okuyor. Elif'e gösteriyor."),
 ("papa", "Zeshonderd euro compensatie. Goedgekeurd.", "Altı yüz avro tazminat. Onaylandı."),
 ("mama", "Dan betaal jij het volgende etentje.", "O zaman bir sonraki yemeği sen ödüyorsun."),
 ("papa", "Dan zorg ik dat de volgende vlucht ook geannuleerd wordt.", "O zaman bir sonraki uçuşun da iptal olmasını sağlarım.")]},
381: {"giris": "Cumartesi. Elif ve Fatima birlikte süpermarkette. Can ve Yusuf da yanlarında. Çocuklar renkli jelibon istiyor. Elif paketi çeviriyor.",
      "satirlar": [
 ("can", "Mama, mag ik deze? De rode beertjes!", "Anne, bunu alabilir miyim? Kırmızı ayıcıklar!"),
 ("mama", "Even kijken. Eerst het etiket.", "Bir bakalım. Önce etiket."),
 ("anlatici", "", "Elif paketi çeviriyor. Minicik harfler. Gözlerini kısıyor."),
 ("mama", "Suiker, glucosestroop, gelatine... Gelatine. Dat is vaak van varkens.", "Şeker, glikoz şurubu, jelatin... Jelatin. Bu genelde domuzdan."),
 ("mevrouw", "Altijd de gelatine. In bijna alles. Snoep, yoghurt, taart.", "Hep jelatin. Neredeyse her şeyde. Şeker, yoğurt, pasta."),
 ("anlatici", "", "Can'ın dudağı titriyor. Yusuf da hayal kırıklığında."),
 ("mevrouw", "Wacht. Hier. Kijk. 'Zonder gelatine. Vegetarisch.' Die zijn goed.", "Bekle. Burada. Bak. 'Jelatinsiz. Vejetaryen.' Bunlar iyi."),
 ("can", "Ook rood?", "Kırmızı da var mı?"),
 ("mevrouw", "Ook rood.", "Kırmızı da var."),
 ("anlatici", "", "Sütlü ürünler rafı. Elif bir yoğurt alıyor. Tarihe bakıyor: dün."),
 ("mama", "Houdbaar tot gisteren. Weg ermee.", "Dünden beri son kullanma tarihi geçmiş. Atalım."),
 ("mevrouw", "Nee, kijk goed. 'Ten minste houdbaar tot.' Dat betekent: tot die dag is het zeker goed. Daarna waarschijnlijk ook nog. Ruik eraan.", "Hayır, iyi bak. 'En az şu tarihe kadar dayanıklı.' Yani: o güne kadar kesin iyi. Sonra da muhtemelen hâlâ iyi. Bir kokla."),
 ("mama", "En 'te gebruiken tot'?", "Peki 'şu tarihe kadar kullanılmalı'?"),
 ("mevrouw", "Dat is voor vlees en vis. Daarna niet meer eten.", "O et ve balık için. Sonra artık yenmez."),
 ("anlatici", "", "Elif şaşkın. On iki yıllık öğretmen, beş yıllık Hollanda. Ve bunu bilmiyordu."),
 ("mama", "Fatima, waar heb je dat geleerd?", "Fatima, bunu nereden öğrendin?"),
 ("mevrouw", "Van het voedselbank-gesprek. Jij nam me mee, weet je nog? Daar leerde ik ook lezen wat er op het etiket staat.", "Gıda bankası görüşmesinden. Sen beni götürmüştün, hatırlıyor musun? Orada etikette ne yazdığını okumayı da öğrendim."),
 ("anlatici", "", "Kasada Can ve Yusuf, ellerinde kırmızı jelatinsiz ayıcıklar. Mutlu. Elif bir şey düşünüyor: öğretmen öğrenciden öğreniyor.")]},
382: {"giris": "Pazar. Murat dedeyle birlikte Rotterdam'da Afrikaanderplein pazarında. Dede yıllarca limanda çalıştı. Satıcılarla Rotterdamca konuşuyor. Murat tek kelime anlamıyor.",
      "satirlar": [
 ("anlatici", "", "Kalabalık bir pazar. Balık, sebze, kumaş. Bir tezgâhta iri bir adam bağırıyor."),
 ("meneer", "Effe kijke, effe kijke! Lekker vissie, mooie prijssie! Kom maar, schat!", "Bir bakın, bir bakın! Güzel balıkçık, güzel fiyatçık! Gel bakalım, canım!"),
 ("papa", "Opa, wat zegt hij?", "Dede, ne diyor?"),
 ("opa", "Even kijken. Lekkere vis, mooie prijs. Rotterdammers eten de laatste letters op.", "Bir bakın. Güzel balık, güzel fiyat. Rotterdamlılar son harfleri yer."),
 ("anlatici", "", "Dede tezgâha yaklaşıyor. Adamla konuşmaya başlıyor. Hızlı. Aynı aksanla. Murat şaşkınlıkla dinliyor."),
 ("opa", "Doe mij effe twee van die makreeltjes, jong. Maar niet te duur, hè.", "Ver bana şu uskumruçuklardan iki tane, evlat. Ama çok pahalı olmasın, he."),
 ("meneer", "Voor u, meneer, de havenprijs.", "Size, beyefendi, liman fiyatı."),
 ("anlatici", "", "Murat dedeye bakıyor. Bu, Rotterdam'da yaşayan yaşlı bir Türk değil. Bu, bir Rotterdamlı."),
 ("papa", "Opa, waar heb je dit geleerd?", "Dede, bunu nereden öğrendin?"),
 ("opa", "In de haven. Twintig jaar. Niemand sprak daar het Nederlands van het boek. Iedereen sprak zo.", "Limanda. Yirmi yıl. Orada kimse kitap Hollandacası konuşmazdı. Herkes böyle konuşurdu."),
 ("anlatici", "", "Akşam. Murat eve dönüyor. Elif'e anlatıyor. Bram da o sırada arıyor, bir iş için."),
 ("meneer", "Goeiendag, Murat. Ich bel effe veur de vergadering.", "Günaydın, Murat. Toplantı için bir arıyorum."),
 ("anlatici", "", "Bram'ın Limburg aksanı. Yumuşak bir g. Şarkı gibi. Murat bu sefer gülümsüyor."),
 ("papa", "Bram, ik versta je. Langzaam, maar ik versta je.", "Bram, seni anlıyorum. Yavaş, ama anlıyorum."),
 ("mama", "Fries, Limburgs, Rotterdams, Vlaams. Hoeveel Nederlands zijn er eigenlijk?", "Frizce, Limburgca, Rotterdamca, Flamanca. Aslında kaç tane Hollandaca var?"),
 ("papa", "Eén meer nu. Turks-Utrechts. Met mijn accent.", "Artık bir tane daha. Türk-Utrechtçe. Benim aksanımla."),
 ("deniz", "Papa, jij hebt geen accent. Jij praat gewoon raar.", "Baba, senin aksanın yok. Sen sadece tuhaf konuşuyorsun."),
 ("papa", "Dat is precies wat een accent is.", "Aksan tam olarak budur.")]},
383: {"giris": "Danimarka projesinin son günü. Kopenhag'da üç köprü bitti. Willem küçük bir kutlama düzenledi. Murat'tan ekip adına kısa bir konuşma istedi.",
      "satirlar": [
 ("anlatici", "", "Ofisin kantini. Kek, şampanya, Danimarka bayrakları. Bütün ekip. Willem bardağına bir kaşıkla vuruyor."),
 ("baas", "Murat, een woordje. Namens het team.", "Murat, birkaç söz. Ekip adına."),
 ("anlatici", "", "Murat bir kâğıt çıkarıyor. Elleri biraz titriyor. Radyodan beri konuşmayı biraz daha az seviyor."),
 ("papa", "Twee jaar geleden begonnen we aan drie bruggen in Denemarken. Volgens de planning zouden we vorig jaar klaar zijn.", "İki yıl önce Danimarka'da üç köprüye başladık. Plana göre geçen yıl bitirecektik."),
 ("anlatici", "", "Biraz gülüşme. Herkes biliyor."),
 ("papa", "Wegens de storm in januari lagen we twee weken stil. Vanwege de slappe grond moesten we de fundering opnieuw berekenen. En door een fout in de AI-software...", "Ocaktaki fırtına nedeniyle iki hafta durduk. Yumuşak zemin yüzünden temeli yeniden hesaplamamız gerekti. Ve yapay zekâ yazılımındaki bir hata yüzünden..."),
 ("meneer", "Veertien ton, niet veertig!", "On dört ton, kırk değil!"),
 ("anlatici", "", "Büyük kahkaha. Bram kadehini kaldırıyor."),
 ("papa", "Maar ondanks alles zijn we klaar. Op tijd. En dat is dankzij jullie.", "Ama her şeye rağmen bitirdik. Zamanında. Ve bu sizin sayenizde."),
 ("papa", "Dankzij Sophie, die de berekeningen drie keer controleerde. Dankzij Bram, die tijdens elke crisis koffie zette. Dankzij de twee nieuwe collega's, die in plaats van te klagen gewoon begonnen.", "Hesapları üç kez kontrol eden Sophie sayesinde. Her krizde kahve yapan Bram sayesinde. Şikâyet etmek yerine düpedüz işe koyulan iki yeni meslektaş sayesinde."),
 ("anlatici", "", "Murat bir an duruyor. Kâğıdına bakmıyor artık."),
 ("papa", "En dankzij Willem. Die mij vijf jaar geleden aannam. Toen mijn Nederlands nog heel slecht was.", "Ve Willem sayesinde. Beni beş yıl önce işe alan. Hollandacam henüz çok kötüyken."),
 ("baas", "Het is nog steeds slecht. Maar je bruggen zijn goed.", "Hâlâ kötü. Ama köprülerin iyi."),
 ("anlatici", "", "Herkes gülüyor. Willem de. Ama gözlerinde başka bir şey var."),
 ("mevrouw", "Op Murat! En op de bruggen!", "Murat'a! Ve köprülere!"),
 ("anlatici", "", "Kadehler kalkıyor. Murat'ın telefonu titriyor. Kopenhag'dan, Mads'ten bir fotoğraf: ilk köprünün üstünde ilk bisikletliler.")]},
384: {"giris": "Bir pazartesi sabahı. Henk'in kapısında siyah kenarlı bir kart. Gerrit. Gemi arkadaşı. Bakımevindeydi. Seksen bir yaşında, geçen hafta vefat etti.",
      "satirlar": [
 ("anlatici", "", "Henk'in mutfağı. Masada kart. İçinde eski bir gemi fotoğrafı. Altı genç adam, güverte, güneş. Henk kartı elinde tutuyor."),
 ("henk", "Gerrit. Hij kookte op het schip. Slechtste kok van de Rijn. We aten elke dag aardappels met jus.", "Gerrit. Gemide yemek yapardı. Ren nehrinin en kötü aşçısı. Her gün soslu patates yerdik."),
 ("anlatici", "", "Murat yanında oturuyor. Ne diyeceğini bilmiyor. Hiçbir şey söylemiyor."),
 ("henk", "Na Dirk nu Gerrit. Nog twee over. Jan en Piet. En ik.", "Dirk'ten sonra şimdi Gerrit. İki kişi kaldı. Jan ve Piet. Ve ben."),
 ("papa", "Dat zijn er drie, Henk.", "Bu üç eder, Henk."),
 ("henk", "Zie je. Ik kan niet meer tellen. Verdriet doet dat.", "Görüyor musun. Artık sayamıyorum. Keder bunu yapar."),
 ("anlatici", "", "Kapı açılıyor. Can. Okula gitmeden önce Henk'e günaydın demeye gelmiş. Her sabah olduğu gibi. Henk'in yüzünü görüyor."),
 ("can", "Henk, waarom ben je verdrietig?", "Henk, neden üzgünsün?"),
 ("henk", "Mijn vriend is dood, jongen.", "Arkadaşım öldü, evlat."),
 ("anlatici", "", "Can bir şey söylemiyor. Henk'in sandalyesine tırmanıyor ve kollarını onun boynuna doluyor. Uzun süre. Henk gözlerini kapatıyor."),
 ("anlatici", "", "Akşam. Murat mutfakta Elif'le."),
 ("papa", "Toen mijn oom stierf, vorig jaar, wist ik ook niet wat ik moest zeggen. Henks vrouw kwam met soep. Ze zei niks. Ze bleef gewoon.", "Geçen yıl amcam öldüğünde ben de ne diyeceğimi bilmiyordum. Henk'in karısı çorbayla geldi. Bir şey söylemedi. Sadece kaldı."),
 ("mama", "Dan doe jij dat nu.", "O zaman şimdi sen öyle yap."),
 ("anlatici", "", "Salı. Rotterdam krematoryumu. Murat arabayı sürüyor. Henk yanında, en iyi takımıyla. Arkada Henk'in karısı."),
 ("henk", "Hoe zeg je het in het Turks? Als iemand dood is?", "Türkçe nasıl dersin? Biri öldüğünde?"),
 ("papa", "Başın sağ olsun. Je hoofd moge gezond blijven. Het betekent: jij moet nu sterk zijn. Voor ons.", "Başın sağ olsun. Başın sağlıklı kalsın. Şu anlama geliyor: şimdi güçlü olmalısın. Bizim için."),
 ("henk", "Dat is mooier dan 'gecondoleerd'.", "Bu 'gecondoleerd'den daha güzel."),
 ("anlatici", "", "Henk camdan dışarı bakıyor. Yavaşça, yarı sesle, Türkçe bir kelimeyi deniyor. Yanlış telaffuzla. Ama doğru kalple.")]},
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
