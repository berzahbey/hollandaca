# Sahne, hayal ve kalıplar: 41, 42, 43, 44, 45, 46 (aşama 4, grup 2).
import json, sys
H = {
41: {"pinnen": "Kartı makineye yaklaştırıyorsun. Bip. Ödendi.", "blokkeren": "Ekranda kırmızı bir yazı: kart bloke edildi.", "het tikkie": "Telefonuna bir mesaj: kahve için 2,30 avro ödeme isteği."},
42: {"de voicemail": "Bip sesi. Sessizlik. Mesajını bırakman gerekiyor.", "spellen": "Adını harf harf söylüyorsun. Karşıdaki yazıyor.", "het bereik": "Tünelde konuşuyorsun. Ses kesiliyor, cızırtı."},
43: {"de bezichtiging": "Küçük bir daire. İçeride kırk kişi, herkes aynı mutfağa bakıyor.", "de wachtlijst": "Bir liste. Senin adın en altta. Önünde binlerce isim.", "de verwarming": "Kaloriferin üstüne elini koyuyorsun. Buz gibi."},
44: {"beschadigd": "Kutuyu açıyorsun. Kanepenin ayağı kırık, kumaşı yırtık.", "de klantenservice": "Bekleme müziği. Sıradaki müşteri sizsiniz. Yirmi dakikadır.", "excuses aanbieden": "Karşındaki başını eğiyor: çok özür dileriz."},
45: {"het terras": "Güneşli bir kaldırım, küçük masalar, kahve kokusu.", "pittig": "Bir lokma. Dilinde hafif bir yanma. Hepsi bu mu?", "de fooi": "Hesabın üstüne birkaç bozuk para bırakıyorsun."},
46: {"de kapper": "Makas sesi, saç kurutma makinesi, aynada kendi yüzün.", "kort": "Kafanın arkasına elini atıyorsun. Saç yok gibi.", "er netjes uitzien": "Ütülü gömlek, taranmış saç. Aynada derli toplu biri."},
}
K = {
41: [("Kan ik pinnen?", "Kartla ödeyebilir miyim?"), ("Maak het geld over!", "Parayı havale et!"), ("Zullen we sparen voor de vakantie?", "Tatil için para biriktirelim mi?"), ("Ik denk dat mijn pas geblokkeerd is.", "Bence kartım bloke oldu."), ("Niet je pincode vergeten!", "Şifreni unutma!"), ("Nee, ik betaal niet contant. Ik pin.", "Hayır, nakit ödemiyorum. Kartla ödüyorum."), ("Ik heb drie keer de verkeerde pincode ingetoetst.", "Üç kere yanlış şifre girdim."), ("Betaald! Het saldo klopt weer.", "Ödendi! Bakiye yine doğru.")],
42: [("Kunt u dat spellen?", "Bunu kodlayabilir misiniz?"), ("Bel me even terug!", "Beni bir geri ara!"), ("Zal ik een bericht inspreken?", "Bir mesaj bırakayım mı?"), ("Ik denk dat hij in gesprek is.", "Bence hattı meşgul."), ("Niet ophangen!", "Kapatma!"), ("Nee, ik versta u niet. U valt weg.", "Hayır, sizi anlamıyorum. Ses kesiliyor."), ("Ik had geen bereik.", "Telefonum çekmiyordu."), ("Eindelijk verbonden!", "Sonunda bağlandım!")],
43: [("Is de woning nog vrij?", "Ev hâlâ boş mu?"), ("Kom op tijd voor de bezichtiging!", "Ev gezmesine zamanında gel!"), ("Zullen we ons inschrijven?", "Kaydolalım mı?"), ("Ik hoop dat de borg niet te hoog is.", "Umarım depozito çok yüksek değildir."), ("Niet tekenen voordat je alles hebt gelezen!", "Her şeyi okumadan imzalama!"), ("Nee, het is niet ruim. Het is piepklein.", "Hayır, geniş değil. Minicik."), ("We stonden twaalf jaar op de wachtlijst.", "On iki yıl bekleme listesindeydik."), ("We hebben een huis!", "Bir evimiz var!")],
44: [("Heeft u de bon nog?", "Fiş hâlâ sizde mi?"), ("Breng het terug!", "Geri götür!"), ("Zullen we de klantenservice bellen?", "Müşteri hizmetlerini arayalım mı?"), ("Ik verwacht mijn geld terug.", "Paramın iadesini bekliyorum."), ("Niet zomaar accepteren!", "Öylece kabul etme!"), ("Nee, dit is niet wat ik heb besteld.", "Hayır, bu sipariş ettiğim şey değil."), ("De bestelling kwam beschadigd aan.", "Sipariş hasarlı geldi."), ("Ik krijg mijn geld terug! Tevreden.", "Paramı geri alıyorum! Memnunum.")],
45: [("Heeft u gereserveerd?", "Rezervasyonunuz var mı?"), ("Mag ik de rekening?", "Hesabı alabilir miyim?"), ("Zullen we op het terras zitten?", "Terasta oturalım mı?"), ("Ik hoop dat het pittig is.", "Umarım acılıdır."), ("Niet te veel bestellen!", "Çok fazla sipariş verme!"), ("Nee, dit is niet halal. Dat is varkensvlees.", "Hayır, bu helal değil. Bu domuz eti."), ("We hebben apart betaald.", "Ayrı ayrı ödedik."), ("Heerlijk gegeten!", "Çok güzel yedik!")],
46: [("Hoe wilt u het hebben?", "Nasıl istersiniz?"), ("Een beetje korter, alstublieft.", "Biraz daha kısa lütfen."), ("Zal ik uw baard ook bijwerken?", "Sakalınızı da düzelteyim mi?"), ("Ik hoop dat het niet te kort wordt.", "Umarım çok kısa olmaz."), ("Niet te kort!", "Çok kısa değil!"), ("Nee, niet verven. Alleen knippen.", "Hayır, boyama yok. Sadece kesim."), ("Hij heeft er te veel afgeknipt.", "Çok fazla kesti."), ("Je ziet er netjes uit!", "Derli toplu görünüyorsun!")],
}
S = {
41: {"giris": "Süpermarket kasası. Arkada uzun bir kuyruk. Murat kartını okutuyor ve şifresini giriyor.",
     "satirlar": [
 ("mevrouw", "Uw pincode, alstublieft.", "Şifreniz lütfen."),
 ("anlatici", "", "Murat şifreyi giriyor. Bip. Yanlış şifre."),
 ("papa", "Sorry. Nog een keer.", "Pardon. Bir daha."),
 ("anlatici", "", "Bip. Yine yanlış. Arkadaki kuyruk iç çekiyor."),
 ("papa", "Is het 1975 of 1957?", "1975 mi 1957 mi?"),
 ("mevrouw", "Dat weet ik niet, meneer.", "Onu ben bilemem beyefendi."),
 ("anlatici", "", "Üçüncü deneme. Bip. Ekranda kırmızı bir yazı."),
 ("mevrouw", "Uw pas is geblokkeerd.", "Kartınız bloke oldu."),
 ("papa", "Geblokkeerd? En ik heb geen contant geld.", "Bloke mi? Ve hiç nakit param yok."),
 ("anlatici", "", "Kuyrukta, arkadan tanıdık bir ses."),
 ("henk", "Ik betaal wel. Geen probleem.", "Ben öderim. Sorun değil."),
 ("papa", "Henk! Dank je. Ik maak het vanavond over.", "Henk! Teşekkürler. Bu akşam havale ederim."),
 ("anlatici", "", "Akşam. Murat'ın telefonu titriyor. Henk'ten bir mesaj."),
 ("papa", "Henk heeft me een tikkie gestuurd. Drieënveertig euro en vijftig cent.", "Henk bana ödeme isteği gönderdi. Kırk üç avro elli sent."),
 ("mama", "Dat is Nederland. Vriendschap is vriendschap. Maar geld is geld.", "Burası Hollanda. Dostluk dostluktur. Ama para paradır."),
 ("papa", "En de vijftig cent?", "Ya elli sent?"),
 ("mama", "Ook geld.", "O da para.")]},
42: {"giris": "Murat trende. Can'ın okulu arıyor, ama ses sürekli kesiliyor. Sonra okula geri dönmeye çalışıyor.",
     "satirlar": [
 ("juf", "Meneer Yılmaz? U spreekt met de juf van Can. Hij...", "Bay Yılmaz? Ben Can'ın öğretmeniyim. Can..."),
 ("papa", "Hallo? Ik versta u niet. U valt weg.", "Alo? Sizi anlamıyorum. Ses kesiliyor."),
 ("anlatici", "", "Tren tünele giriyor. Hat düşüyor. Murat geri arıyor. Meşgul. Bir daha. Telesekreter."),
 ("papa", "Goedemiddag, met Murat Yılmaz. Ik word teruggebeld. Nee, ik bel terug. Bel me terug, alstublieft.", "İyi günler, ben Murat Yılmaz. Beni geri arıyorlar. Hayır, ben geri arıyorum. Lütfen beni geri arayın."),
 ("anlatici", "", "Beş dakika sonra telefon çalıyor. Okulun sekreteri."),
 ("mevrouw", "Wat is uw achternaam? Kunt u dat spellen?", "Soyadınız ne? Harf harf söyleyebilir misiniz?"),
 ("papa", "Y, i zonder puntje, l, m, a, z.", "Y, noktasız i, l, m, a, z."),
 ("mevrouw", "Een i zonder puntje? Die heb ik niet op mijn toetsenbord.", "Noktasız i mi? Klavyemde öyle bir harf yok."),
 ("papa", "Gewoon een i dan. Wat is er met Can?", "Normal bir i o zaman. Can'a ne oldu?"),
 ("mevrouw", "Niks ergs. Hij heeft zijn tas op school laten liggen. Met zijn sleutelhanger.", "Kötü bir şey yok. Çantasını okulda unutmuş. Anahtarlığıyla birlikte."),
 ("papa", "De sleutelhanger van Henk. Natuurlijk.", "Henk'in anahtarlığı. Tabii ki."),
 ("mevrouw", "Hij is morgen bereikbaar bij de balie.", "Yarın danışmadan alınabilir."),
 ("papa", "Dank u wel. En sorry voor mijn voicemail.", "Çok teşekkürler. Ve sesli mesajım için özür dilerim."),
 ("mevrouw", "Die was heel duidelijk. Een beetje.", "Çok açıktı. Biraz.")]},
43: {"giris": "Teyze ve Kees'in taşındığı evin kira sözleşmesi geçiciydi ve yakında bitiyor. Kalıcı bir kiralık ev arıyorlar. Bugün bir ev gezmesi var. Murat da yardıma geldi.",
     "satirlar": [
 ("tante", "Kijk hoeveel mensen er zijn.", "Bak ne kadar çok insan var."),
 ("oom", "Veertig. Voor één huurwoning.", "Kırk kişi. Tek bir kiralık ev için."),
 ("anlatici", "", "İçeride. Küçük bir oda, minicik bir mutfak, eski bir kalorifer."),
 ("meneer", "Welkom. De woning is gemeubileerd. Huur: veertienhonderd euro.", "Hoş geldiniz. Ev eşyalı. Kira: bin dört yüz avro."),
 ("papa", "Veertienhonderd? Voor één kamer?", "Bin dört yüz mü? Tek oda için mi?"),
 ("meneer", "Het is heel ruim voor Amsterdam.", "Amsterdam için çok geniş."),
 ("tante", "Werkt de verwarming?", "Kalorifer çalışıyor mu?"),
 ("meneer", "Bijna altijd. En de borg is twee maanden huur.", "Neredeyse her zaman. Depozito da iki aylık kira."),
 ("anlatici", "", "Dışarıda. Kees derin bir nefes alıyor."),
 ("oom", "We staan al twaalf jaar op de wachtlijst van de woningbouwvereniging.", "On iki yıldır konut kooperatifinin bekleme listesindeyiz."),
 ("papa", "Twaalf jaar? Dan is jullie kind straks twaalf.", "On iki yıl mı? O zaman çocuğunuz birazdan on iki yaşında olur."),
 ("anlatici", "", "Teyzenin telefonu çalıyor. Bir mesaj. Gözleri kocaman açılıyor."),
 ("tante", "De woningbouwvereniging! We hebben een huis. Drie kamers. In Utrecht.", "Konut kooperatifi! Bir evimiz var. Üç oda. Utrecht'te."),
 ("oom", "Na twaalf jaar. Vandaag.", "On iki yıl sonra. Bugün."),
 ("papa", "In Utrecht? Dan worden we buren. Ik haal mijn gereedschap.", "Utrecht'te mi? O zaman komşu oluyoruz. Aletlerimi getiririm."),
 ("tante", "Nee! Geen gereedschap. Eerst de monteur.", "Hayır! Alet yok. Önce tamirci.")]},
44: {"giris": "İnternetten yeni bir kanepe sipariş ettiler. Gri. Üç hafta beklediler. Bugün geldi.",
     "satirlar": [
 ("anlatici", "", "Kocaman bir kutu. Murat ve Henk açıyor."),
 ("henk", "Eh, Murat. Hij is roze.", "Şey, Murat. Bu pembe."),
 ("papa", "Roze? We hebben grijs besteld.", "Pembe mi? Gri sipariş ettik."),
 ("mama", "En kijk. De poot is kapot. De bank is beschadigd.", "Ve bak. Ayağı kırık. Kanepe hasarlı."),
 ("anlatici", "", "Murat müşteri hizmetlerini arıyor. Bekleme müziği. Yirmi dakika."),
 ("mevrouw", "Klantenservice, goedemiddag. Hoe kan ik u helpen?", "Müşteri hizmetleri, iyi günler. Size nasıl yardımcı olabilirim?"),
 ("papa", "Ik heb een klacht. Ik heb een grijze bank besteld. Ik heb een roze bank gekregen. Met drie poten.", "Bir şikâyetim var. Gri bir kanepe sipariş ettim. Pembe bir kanepe geldi. Üç ayaklı."),
 ("mevrouw", "Dat spijt me. Mag ik uw bestelnummer?", "Bunun için üzgünüm. Sipariş numaranızı alabilir miyim?"),
 ("anlatici", "", "Murat numarayı söylüyor. Kadın klavyede yazıyor."),
 ("mevrouw", "Ik zie het. Wij bieden onze excuses aan. U krijgt een nieuwe bank. En twintig procent korting.", "Görüyorum. Özür dileriz. Size yeni bir kanepe gelecek. Ve yüzde yirmi indirim."),
 ("papa", "Grijs?", "Gri mi?"),
 ("mevrouw", "Grijs. Met vier poten. Volgende week bezorgd.", "Gri. Dört ayaklı. Gelecek hafta teslim."),
 ("anlatici", "", "Murat telefonu kapatıyor. Can pembe kanepenin üstünde zıplıyor."),
 ("can", "Mag deze blijven? Hij is mooi!", "Bu kalabilir mi? Çok güzel!"),
 ("mama", "Nee, Can. Hij gaat terug.", "Hayır Can. Geri gidiyor."),
 ("henk", "Jammer. Hij past bij het huis dat de gemeente roze wil verven.", "Yazık. Belediyenin pembeye boyamak istediği eve uyardı.")]},
45: {"giris": "Murat ve Elif iş arkadaşı Bram ve eşiyle bir restorana gidiyor. Bram'ın seçtiği yer. Hollanda usulü bir akşam.",
     "satirlar": [
 ("meneer", "Goedenavond. Heeft u gereserveerd?", "İyi akşamlar. Rezervasyonunuz var mı?"),
 ("mama", "Ja, op naam van Bram. Voor vier personen.", "Evet, Bram adına. Dört kişilik."),
 ("anlatici", "", "Menü. Murat dikkatle okuyor."),
 ("papa", "Is de kip halal?", "Tavuk helal mi?"),
 ("meneer", "Ja, de kip is halal. En de kipcurry is pittig.", "Evet, tavuk helal. Ve tavuklu köri acılı."),
 ("papa", "Pittig? Goed. Die neem ik.", "Acılı mı? Güzel. Onu alıyorum."),
 ("anlatici", "", "Yemekler geliyor. Bram köriden bir lokma alıyor ve hemen suya uzanıyor. Murat bir lokma alıyor. Bir lokma daha."),
 ("papa", "Hm. Waar is het pittige?", "Hmm. Acısı nerede?"),
 ("meneer", "Dit is heel pittig, Murat! Mijn mond brandt!", "Bu çok acı Murat! Ağzım yanıyor!"),
 ("papa", "Bram, je moet een keer bij mijn moeder eten.", "Bram, bir gün benim annemin yemeğini yemelisin."),
 ("anlatici", "", "Hesap geliyor. Murat cüzdanını çıkarıyor."),
 ("papa", "Ik betaal. Jullie zijn onze gasten.", "Ben ödüyorum. Siz bizim misafirimizsiniz."),
 ("meneer", "Nee, nee. We betalen gewoon apart. Iedereen zijn eigen deel.", "Hayır, hayır. Ayrı ayrı öderiz. Herkes kendi payını."),
 ("papa", "Apart? Maar dat is...", "Ayrı mı? Ama bu..."),
 ("mama", "Nederlands. Pin maar, Murat. En laat een fooi achter.", "Hollanda usulü. Kartla öde Murat. Bir de bahşiş bırak."),
 ("papa", "Dan betaal ik tenminste de fooi voor iedereen.", "O zaman en azından herkesin bahşişini ben öderim.")]},
46: {"giris": "Yarın Murat'ın ekip lideri olarak ilk büyük toplantısı var. Kuaföre gidiyor. Bir sorun var: Murat Hollandaca saç terimlerini bilmiyor.",
     "satirlar": [
 ("meneer", "Goedemiddag! Hoe wilt u het hebben?", "İyi günler! Nasıl istersiniz?"),
 ("papa", "Een beetje korter. Netjes. Ik heb morgen een belangrijke vergadering.", "Biraz daha kısa. Derli toplu. Yarın önemli bir toplantım var."),
 ("meneer", "Een beetje korter. Komt goed.", "Biraz daha kısa. Tamamdır."),
 ("anlatici", "", "Makas sesi. Tıkır tıkır. Sonra makine sesi. Vızzzz. Murat gözlerini kapatmış, telefonuna bakıyor."),
 ("meneer", "En de baard? Zal ik die ook bijwerken?", "Ya sakal? Onu da düzelteyim mi?"),
 ("papa", "Ja, graag.", "Evet, lütfen."),
 ("anlatici", "", "On dakika sonra. Murat aynaya bakıyor. Saçı neredeyse yok. Sakalı da."),
 ("papa", "Dat is... heel kort.", "Bu... çok kısa."),
 ("meneer", "U zei: een beetje korter. Dat is mijn een beetje.", "Biraz daha kısa dediniz. Benim biraz bu."),
 ("anlatici", "", "Akşam. Murat eve giriyor. Can ona bakıyor ve gülmeye başlıyor."),
 ("can", "Papa! Je hoofd is een ei!", "Baba! Kafan yumurta gibi!"),
 ("deniz", "Ik herken je bijna niet.", "Seni neredeyse tanıyamıyorum."),
 ("mama", "Ik vind het mooi. Je ziet er netjes uit. En tien jaar jonger.", "Bence güzel. Derli toplu görünüyorsun. Ve on yaş genç."),
 ("papa", "Echt?", "Gerçekten mi?"),
 ("mama", "Echt. En nu hoef je nooit meer te föhnen.", "Gerçekten. Ve artık hiç fön çekmene gerek yok.")]},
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
