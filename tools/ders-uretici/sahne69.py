# Sahne, hayal ve kalıplar: 370-374 (aşama 4).
import json, sys
H = {
370: {"twee minuten stilte": "Akşam sekiz. Bir tramvay duruyor. Bisikletliler iniyor. Bütün şehir nefesini tutuyor.", "de bevrijding": "Bir parkta müzik, turuncu bayraklar, dans eden yaşlılar ve çocuklar. Herkes dışarıda.", "de vlag halfstok": "Bir evin cephesinde direğin ortasına kadar indirilmiş bir bayrak. Rüzgârda yavaşça dalgalanıyor."},
371: {"de Gouden Eeuw": "Büyük bir tablo. Karanlık bir sahnede ışıkta duran bir adam. Etrafında kalabalık, mızraklar, bir davul.", "de VOC": "Bir limanda yelkenli gemiler. Baharat çuvalları. Uzaklara giden ve dönmeyen insanlar.", "de slavernij": "Bir müzede ağır demir bir zincir. Yanında küçük bir tabela. Kimse konuşmuyor."},
372: {"het repaircafé": "Bir mahalle evinde uzun masalar. Tornavidalar, lehim makineleri, kırık lambalar ve gülümseyen yaşlılar.", "tweedehands": "Bir rafta biri tarafından sevilmiş eski bir fincan. Şimdi senin için bekliyor.", "weggooien": "Çöp kutusunun önünde bir tost makinesi. Elinde tutuyorsun. Bir an duruyorsun."},
373: {"de BSO": "Okulun yanındaki bir oda. Lego masası, boya, dışarıda kaykaylar. Saat dört, ebeveynler geliyor.", "de pedagogisch medewerker": "Genç bir kadın yerde oturuyor, yanında üç çocuk. Herkesin adını biliyor.", "ophalen": "Kapıda durup çocuğunu arıyorsun. O seni görüyor ve oyuna devam ediyor."},
374: {"horen zingen": "Banyo kapısının arkasından bir ses. Bir şarkı. Kapının önünde duruyorsun ve sadece dinliyorsun.", "laten maken": "Bir tamirci arabanın kaputunu açıyor. Sen sadece anahtarını veriyorsun.", "komen eten": "Pazar akşamı. Masa uzatılmış. Kapı çalıyor ve misafirler tencerelerle giriyor."},
}
K = {
370: [("Waarom is het zo stil?", "Neden bu kadar sessiz?"), ("Blijf even staan, het is acht uur!", "Bir an dur, saat sekiz!"), ("Zullen we morgen naar het bevrijdingsfestival gaan?", "Yarın kurtuluş festivaline gidelim mi?"), ("Om acht uur is iedereen stil.", "Saat sekizde herkes sessiz olacak."), ("Niet praten tijdens de twee minuten!", "İki dakika boyunca konuşma!"), ("Nee, het is geen feestdag. Het is een herdenking.", "Hayır, bu bir bayram değil. Bir anma."), ("Ik had niet geweten dat de tram ook stopte.", "Tramvayın da durduğunu bilmiyordum."), ("Vrijheid! Vandaag vieren we het allemaal!", "Özgürlük! Bugün hepimiz kutluyoruz!")],
371: [("Waar was Nederland zo rijk door?", "Hollanda neyle bu kadar zengindi?"), ("Kijk eens naar de Nachtwacht!", "Gece Devriyesi'ne bir bak!"), ("Zullen we naar Keti Koti gaan?", "Keti Koti'ye gidelim mi?"), ("Ik denk dat je trots en kritisch tegelijk kunt zijn.", "Bence aynı anda hem gururlu hem eleştirel olabilirsin."), ("Niet alleen de mooie kant vertellen!", "Sadece güzel tarafı anlatma!"), ("Nee, de tulp komt niet uit Nederland. Hij komt uit het Osmaanse Rijk.", "Hayır, lale Hollanda'dan gelmiyor. Osmanlı İmparatorluğu'ndan geliyor."), ("Ik had nooit gehoord van Keti Koti.", "Keti Koti'yi hiç duymamıştım."), ("Nu begrijp ik de geschiedenis beter.", "Şimdi tarihi daha iyi anlıyorum.")],
372: [("Kan dit nog gemaakt worden?", "Bu hâlâ tamir edilebilir mi?"), ("Gooi het niet meteen weg!", "Hemen atma!"), ("Zal ik je helpen met repareren?", "Tamirde sana yardım edeyim mi?"), ("Volgende maand is er weer een repaircafé.", "Gelecek ay yine bir tamir kafe var."), ("Niet zelf een stopcontact openmaken!", "Prizi kendin açma!"), ("Nee, het hoeft niet nieuw te zijn. Tweedehands is ook goed.", "Hayır, yeni olması gerekmiyor. İkinci el de iyi."), ("Ik had hem bijna weggegooid.", "Az kalsın atıyordum."), ("Hij doet het weer! Na veertig jaar!", "Yine çalışıyor! Kırk yıl sonra!")],
373: [("Hoe laat moet ik hem ophalen?", "Onu saat kaçta almalıyım?"), ("Haal Can om vijf uur op!", "Can'ı saat beşte al!"), ("Zullen we Yusuf ook op de lijst zetten?", "Yusuf'u da listeye yazalım mı?"), ("In de zomer gaat hij naar de vakantieopvang.", "Yazın tatil bakımına gidecek."), ("Niet te laat komen, de BSO sluit om zes uur!", "Geç kalma, okul sonrası bakım saat altıda kapanıyor!"), ("Nee, ik wil nog niet naar huis. Ik ben nog niet klaar!", "Hayır, daha eve gitmek istemiyorum. Daha bitirmedim!"), ("Ik had gedacht dat hij het eng zou vinden.", "Ondan korkacağını sanmıştım."), ("Hij heeft een nieuwe vriend! En een kasteel gebouwd!", "Yeni bir arkadaşı var! Ve bir kale yaptı!")],
374: [("Heb je haar horen zingen?", "Onun şarkı söylediğini duydun mu?"), ("Kom eens luisteren!", "Gel bir dinle!"), ("Zullen we oma en opa laten komen eten?", "Anneanneyle dedeyi yemeğe çağıralım mı?"), ("Ik ga de auto laten maken.", "Arabayı tamir ettireceğim."), ("Niet blijven staan in de deur!", "Kapıda durup kalma!"), ("Nee, het is niet 'gelaten maken'. Het is 'laten maken'.", "Hayır, 'gelaten maken' değil. 'Laten maken'."), ("Ik had haar nog nooit zo horen zingen.", "Onun böyle şarkı söylediğini hiç duymamıştım."), ("Ze heeft de solo gekregen! Ik heb het zien aankomen!", "Soloyu aldı! Geleceğini görmüştüm!")],
}
S = {
370: {"giris": "4 Mayıs. Murat işten geç çıktı. Saat sekize beş var. Tramvayda. Daha önce hiç bu saatte dışarıda olmamıştı.",
      "satirlar": [
 ("anlatici", "", "Utrecht. Tramvay ağzına kadar dolu. İnsanlar telefonlarında. Saat yedi elli dokuz."),
 ("anlatici", "", "Tramvay yavaşlıyor. İstasyon değil. Yolun ortasında duruyor. Kapılar açılmıyor."),
 ("papa", "Wat is er? Een storing?", "Ne oldu? Arıza mı?"),
 ("anlatici", "", "Yanındaki yaşlı kadın parmağını dudağına götürüyor. Yavaşça."),
 ("anlatici", "", "Saat sekiz. Sessizlik. Tramvayda kimse konuşmuyor. Dışarıda bisikletliler duruyor, iniyor. Bir araba duruyor. Bir köpek bile havlamıyor."),
 ("anlatici", "", "Murat camdan bakıyor. Kaldırımda bir genç adam, kulaklığını çıkarmış, başı eğik. Bütün şehir donmuş."),
 ("anlatici", "", "İki dakika. Uzun iki dakika. Sonra bir yerden bir boru sesi. Ve tramvay yeniden hareket ediyor."),
 ("mevrouw", "Mijn vader zat in het verzet. Elk jaar sta ik stil voor hem.", "Babam direniş hareketindeydi. Her yıl onun için sessiz duruyorum."),
 ("papa", "Ik wist niet dat de tram ook stopte.", "Tramvayın da durduğunu bilmiyordum."),
 ("mevrouw", "Alles stopt. Twee minuten per jaar. Dat is niet te veel gevraagd.", "Her şey durur. Yılda iki dakika. Bu fazla bir şey değil."),
 ("anlatici", "", "Eve varınca Murat Elif'e anlatıyor. Deniz dinliyor."),
 ("deniz", "Op school stonden we ook stil. Gisteren al. Juf vertelde over Anne Frank.", "Okulda biz de sessiz durduk. Dün zaten. Öğretmen Anne Frank'ı anlattı."),
 ("anlatici", "", "5 Mayıs. Park. Kurtuluş festivali. Müzik, bayraklar, dondurma. Karim'in ailesi, Henk ve karısı, bütün mahalle."),
 ("anlatici", "", "Henk'in karısı yaşlı bir adamla dans ediyor. Can ve Yusuf çimenlerde koşuyor."),
 ("papa", "Gisteren was alles stil. Vandaag danst iedereen.", "Dün her şey sessizdi. Bugün herkes dans ediyor."),
 ("henk", "Zo hoort het. Eerst herdenken. Dan vieren. Anders weet je niet wat je viert.", "Böyle olmalı. Önce anmak. Sonra kutlamak. Yoksa neyi kutladığını bilmezsin.")]},
371: {"giris": "1 Temmuz. Utrecht'te Keti Koti kutlaması: köleliğin kaldırılması. Murat ilk kez duyuyor. Henk de hiç gitmemiş. İkisi birlikte gidiyor.",
      "satirlar": [
 ("henk", "Op school leerden wij alleen over de Gouden Eeuw. Rembrandt. De VOC. Schepen. Rijk, rijk, rijk.", "Okulda biz sadece Altın Çağ'ı öğrendik. Rembrandt. VOC. Gemiler. Zengin, zengin, zengin."),
 ("papa", "En de slavernij?", "Peki kölelik?"),
 ("henk", "Eén zin. Misschien twee. Ik was zeventig toen ik er echt over hoorde.", "Bir cümle. Belki iki. Gerçekten duyduğumda yetmiş yaşındaydım."),
 ("anlatici", "", "Bir park. Renkli kıyafetler. Davullar. Yemek tezgâhları. Bir sahnede yaşlı bir kadın konuşuyor."),
 ("mevrouw", "Mijn overgrootmoeder werd in slavernij geboren. In Suriname. Toen het in achttien drieënzestig werd afgeschaft, moest ze nog tien jaar werken. Zonder loon.", "Büyük büyükannem kölelik içinde doğdu. Surinam'da. Bin sekiz yüz altmış üçte kaldırıldığında, daha on yıl çalışmak zorunda kaldı. Ücretsiz."),
 ("anlatici", "", "Henk hiçbir şey söylemiyor. Şapkasını çıkarıyor."),
 ("papa", "Henk, ben je nu minder trots op Nederland?", "Henk, şimdi Hollanda'yla daha az mı gurur duyuyorsun?"),
 ("henk", "Nee. Ik ben trots op de dijken. Op de vrijheid. Maar ik moet ook dit kennen. Anders is mijn trots niet eerlijk.", "Hayır. Setlerle gurur duyuyorum. Özgürlükle. Ama bunu da bilmeliyim. Yoksa gururum dürüst olmaz."),
 ("anlatici", "", "Murat bir süre düşünüyor."),
 ("papa", "Bij ons is het hetzelfde. Wij zijn trots op het Osmaanse Rijk. Op de moskeeën, op Istanbul. Maar er zijn ook dingen waar op school niemand over praat.", "Bizde de aynı. Osmanlı İmparatorluğu'yla gurur duyuyoruz. Camilerle, İstanbul'la. Ama okulda kimsenin konuşmadığı şeyler de var."),
 ("henk", "Elk land heeft een kelder.", "Her ülkenin bir bodrumu var."),
 ("anlatici", "", "Bir tezgâhtan kadın onlara yemek uzatıyor. Pom. Surinam yemeği."),
 ("mevrouw", "Keti Koti betekent 'gebroken ketenen'. Vandaag eten we samen. Iedereen.", "Keti Koti 'kırılmış zincirler' demek. Bugün birlikte yiyoruz. Herkes."),
 ("henk", "Dit is lekker. Waarom heb ik dit nooit gegeten? Tachtig jaar.", "Bu lezzetli. Bunu neden hiç yemedim? Seksen yıl."),
 ("papa", "Het is nooit te laat. Dat zeg jij altijd tegen mij.", "Hiçbir zaman geç değil. Sen bana hep bunu söylüyorsun."),
 ("anlatici", "", "Eve dönüşte Henk bir şey söylüyor. Kendi kendine, yarı sesle."),
 ("henk", "Volgend jaar neem ik mijn kleinkinderen mee.", "Seneye torunlarımı getireceğim.")]},
372: {"giris": "Ayın ilk cumartesisi. Mahalle evinde tamir kafe. Henk orada gönüllü tamirci. Bugün Murat'ı yardımcı olarak götürüyor.",
      "satirlar": [
 ("henk", "Regel één: we maken het samen. De eigenaar kijkt mee. Regel twee: nooit iets weggooien voordat we het geprobeerd hebben.", "Bir numaralı kural: birlikte tamir ederiz. Sahibi de izler. İki numaralı kural: denemeden asla bir şeyi atmayız."),
 ("anlatici", "", "Uzun masalar. Kırık lambalar, bir dikiş makinesi, bir oyuncak robot. Kapıda kuyruk."),
 ("anlatici", "", "Yaşlı bir kadın geliyor. Elinde eski, krom bir tost makinesi."),
 ("mevrouw", "Hij doet het niet meer. Mijn kinderen zeggen: gooi weg, koop een nieuwe. Maar ik kreeg hem op mijn bruiloft. In negentienvierentachtig.", "Artık çalışmıyor. Çocuklarım diyor ki: at, yenisini al. Ama bunu düğünümde almıştım. Bin dokuz yüz seksen dörtte."),
 ("henk", "Murat, jij bent ingenieur. Wat denk jij?", "Murat, sen mühendissin. Ne düşünüyorsun?"),
 ("papa", "Ik bouw bruggen, Henk. Geen broodroosters.", "Ben köprü yapıyorum, Henk. Tost makinesi değil."),
 ("henk", "Een broodrooster is een kleine brug. Stroom van de ene kant naar de andere.", "Tost makinesi küçük bir köprüdür. Elektrik bir yandan öbür yana."),
 ("anlatici", "", "Murat makineyi açıyor. Yavaşça. Kadın yanında oturuyor, dikkatle izliyor. Henk ölçüm aletini uzatıyor."),
 ("papa", "Hier. Het draadje is los. Gewoon los. Veertig jaar en alleen één draadje.", "Burada. Tel gevşemiş. Sadece gevşemiş. Kırk yıl ve sadece bir tel."),
 ("anlatici", "", "Henk lehim yapıyor. Murat tutuyor. Kadın nefesini tutuyor. Fişe takıyorlar. Bir tık. Sonra sıcaklık. Sonra kokusu."),
 ("mevrouw", "Hij doet het! Hij doet het weer!", "Çalışıyor! Yine çalışıyor!"),
 ("anlatici", "", "Kadın Murat'ın elini tutuyor. Sonra Henk'in. Sonra bir şey çıkarıyor çantasından: bir kutu kurabiye."),
 ("mevrouw", "Ik had hem bijna weggegooid. Mijn man maakte er elke zondag tosti's mee. Hij is twee jaar geleden overleden.", "Az kalsın atıyordum. Kocam her pazar bununla tost yapardı. İki yıl önce vefat etti."),
 ("anlatici", "", "Kimse bir şey söylemiyor. Henk kurabiyeyi alıyor. Murat makineyi kadına geri veriyor. Dikkatle. Bir hazine gibi."),
 ("henk", "Zie je? Je repareert geen broodrooster. Je repareert een zondag.", "Gördün mü? Bir tost makinesi tamir etmiyorsun. Bir pazar gününü tamir ediyorsun."),
 ("papa", "Volgende maand kom ik weer.", "Gelecek ay yine geleceğim.")]},
373: {"giris": "Altı ay bekledikten sonra Can sonunda okul sonrası bakıma başladı. Pazartesi ve perşembe öğleden sonraları. Bugün Murat onu ilk kez almaya gidiyor.",
      "satirlar": [
 ("anlatici", "", "Saat beş. Okulun yanındaki bina. Lego masası, boya kutuları, dışarıda bir oyun alanı. Murat kapıda Can'ı arıyor."),
 ("mevrouw", "U bent de vader van Can? Ik ben Lisa. Pedagogisch medewerker. Hij zit buiten.", "Can'ın babası siz misiniz? Ben Lisa. Pedagojik çalışan. Dışarıda."),
 ("anlatici", "", "Dışarıda, kum havuzunda, Can ve kızıl saçlı bir çocuk. Kocaman bir kum kalesi. Can babasını görüyor. El sallıyor. Ve oynamaya devam ediyor."),
 ("papa", "Can! Kom, we gaan naar huis.", "Can! Gel, eve gidiyoruz."),
 ("can", "Nee! Ik ben nog niet klaar! De toren moet nog!", "Hayır! Daha bitirmedim! Kulesi kaldı!"),
 ("papa", "Je zat toch zes maanden op de wachtlijst? En je wilde niet eens.", "Altı ay bekleme listesinde değil miydin? Gitmek bile istemiyordun."),
 ("can", "Dat was vroeger. Nu heb ik Lucas.", "O eskidendi. Şimdi Lucas var."),
 ("anlatici", "", "Lisa Murat'ın yanına geliyor. Gülümsüyor."),
 ("mevrouw", "Dat zien we vaak. De eerste week huilen ze als ze komen. De tweede week huilen ze als ze weg moeten.", "Bunu sık görüyoruz. İlk hafta gelirken ağlıyorlar. İkinci hafta giderken ağlıyorlar."),
 ("papa", "Hij is al gewend? Na drie keer?", "Alıştı mı bile? Üç seferden sonra mı?"),
 ("mevrouw", "Hij praat veel. In het Nederlands en soms in het Turks. Lucas leert nu 'kale'. Dat betekent kasteel, zegt hij.", "Çok konuşuyor. Hollandaca ve bazen Türkçe. Lucas şimdi 'kale' öğreniyor. Kasteel demekmiş, diyor."),
 ("anlatici", "", "Murat gülüyor. Kum havuzunun kenarına oturuyor. Ve bekliyor. Kule bitene kadar."),
 ("anlatici", "", "Eve dönüş yolu. Can'ın elinde bir çizim. Bir kale, iki çocuk, bir bayrak."),
 ("can", "Papa, kan Yusuf ook naar de BSO? Dan zijn we met z'n drieën.", "Baba, Yusuf da okul sonrası bakıma gelebilir mi? O zaman üç kişi oluruz."),
 ("papa", "Yusuf staat op de wachtlijst. Net als jij.", "Yusuf bekleme listesinde. Tıpkı senin gibi."),
 ("can", "Hoe lang?", "Ne kadar?"),
 ("papa", "Lang. Maar je weet nu: wachten is het waard.", "Uzun. Ama artık biliyorsun: beklemeye değer.")]},
374: {"giris": "Deniz, şehrin çocuk korosunun büyük konserinde solo için seçmelere hazırlanıyor. Her akşam banyoda şarkı söylüyor. Kapı kapalı. Ailede herkes kapının önünde durup dinliyor.",
      "satirlar": [
 ("anlatici", "", "Akşam sekiz. Banyodan bir ses geliyor. Bir şarkı. Murat koridorda, elinde çamaşır sepeti, duruyor."),
 ("papa", "Elif. Kom eens. Luister.", "Elif. Gel bir. Dinle."),
 ("anlatici", "", "Elif geliyor. Sonra Can. Üçü kapının önünde. Kimse konuşmuyor."),
 ("mama", "Ik heb haar nog nooit zo horen zingen.", "Onun böyle şarkı söylediğini hiç duymamıştım."),
 ("can", "Mag ik naar binnen?", "İçeri girebilir miyim?"),
 ("papa", "Nee. Blijf staan. Anders stopt ze.", "Hayır. Dur. Yoksa durur."),
 ("anlatici", "", "Şarkı bitiyor. Bir sessizlik. Kapı açılıyor. Deniz, havlu kafasında, üç kişiyi görüyor."),
 ("deniz", "Hebben jullie... staan jullie hier al de hele tijd?", "Siz... baştan beri burada mı duruyordunuz?"),
 ("mama", "We hebben je horen zingen. Het was prachtig.", "Şarkı söylediğini duyduk. Harikaydı."),
 ("deniz", "Dat is privé! Ik oefen!", "Bu özel! Pratik yapıyorum!"),
 ("anlatici", "", "Kapı tekrar kapanıyor. Ama biraz sonra, şarkı yine başlıyor. Biraz daha yüksek sesle."),
 ("anlatici", "", "Pazar. Anneanne ve dede yemeğe geliyor. Murat arabayı tamire bıraktı, Elif onları istasyondan aldı."),
 ("opa", "Ik heb gehoord dat Deniz gaat zingen. Mag ik haar horen zingen?", "Deniz'in şarkı söyleyeceğini duydum. Onun şarkı söylediğini duyabilir miyim?"),
 ("deniz", "Opa, ik ga nu niet zingen. Iedereen kijkt.", "Dede, şimdi söylemeyeceğim. Herkes bakıyor."),
 ("opa", "Dan ga ik in de badkamer zitten. Met de deur dicht.", "O zaman ben banyoya oturayım. Kapı kapalı."),
 ("anlatici", "", "Herkes gülüyor. Deniz de. Sonra, masada, yavaşça, şarkıyı söylüyor. Dede gözlerini kapatıyor."),
 ("anlatici", "", "İki hafta sonra. Koronun panosunda bir liste. Deniz'in adı en üstte."),
 ("deniz", "Ik heb de solo! Ik heb de solo gekregen!", "Soloyu aldım! Soloyu aldım!"),
 ("papa", "Ik heb het zien aankomen. Al die avonden in de badkamer.", "Geleceğini gördüm. Banyodaki bütün o akşamlar.")]},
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
