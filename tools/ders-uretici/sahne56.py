# Sahne, hayal ve kalıplar: 305-309 (aşama 4).
import json, sys
H = {
305: {"de mantelzorg": "Perşembe sabahı Rotterdam treni. Kucağında bir çanta dolusu alışveriş ve bir ilaç kutusu.", "vergeetachtig": "Buzdolabında aynı süt kutusundan üç tane. Dede üç kere almış.", "de medicijnen": "Haftanın günleri yazılı küçük plastik kutu. Pazartesi gözü hâlâ dolu."},
306: {"de flitser": "Gece yolda bir an beyaz bir flaş. Ayağın gazdan kalkıyor. Çok geç.", "de rijles": "Direksiyonu iki elinle sıkıca tutuyorsun. Yanında biri, onun ayağı da frende.", "de APK": "Araba bir kaldırıcının üstünde. Altında el feneriyle bir adam. Sen bekliyorsun."},
307: {"de rouwkaart": "Siyah kenarlı bir kart. Bir isim, iki tarih. Uzun süre elinde tutuyorsun.", "condoleren": "Birinin elini sıkıyorsun. Ne diyeceğini bilmiyorsun. Sadece elini bırakmıyorsun.", "herinneren": "Gülen bir adamın eski bir fotoğrafı. Bir hikâye anlatılıyor, herkes hem ağlıyor hem gülüyor."},
308: {"het rooster": "Buzdolabında bir tablo. İsimler, günler, küçük yıldız çıkartmaları.", "om de beurt": "Lavabonun önünde biri yıkıyor, biri kuruluyor. Yarın yer değiştirecekler.", "zich ergeren aan": "Koridorda yine bir çorap. Tek bir çorap. Derin bir nefes alıyorsun."},
309: {"de rugpijn": "Eğiliyorsun ve belinden bir şimşek geçiyor. Olduğun yerde donuyorsun.", "de fysiotherapeut": "Bir masaya yüzüstü uzanmışsın. Biri sırtına bastırıyor: burası mı acıyor?", "rechtop zitten": "Bilgisayarın önünde kambur oturuyorsun. Birden hatırlıyorsun ve dikleşiyorsun."},
}
K = {
305: [("Heeft opa zijn medicijnen genomen?", "Dede ilaçlarını aldı mı?"), ("Bel me als er iets is!", "Bir şey olursa beni ara!"), ("Zal ik deze week naar Rotterdam gaan?", "Bu hafta Rotterdam'a ben gideyim mi?"), ("Misschien hebben ze thuiszorg nodig.", "Belki evde bakıma ihtiyaçları var."), ("Niet alles alleen doen!", "Her şeyi tek başına yapma!"), ("Nee, opa is niet ziek. Hij wordt alleen vergeetachtig.", "Hayır, dede hasta değil. Sadece unutkanlaşıyor."), ("Ik had niet gezien hoe moe je was.", "Ne kadar yorgun olduğunu görmemiştim."), ("Opa wist vandaag ieders naam. Een goede dag!", "Dede bugün herkesin adını bildi. İyi bir gün!")],
306: [("Ben je geflitst?", "Radara mı yakalandın?"), ("Rij hier niet harder dan dertig!", "Burada otuzdan hızlı gitme!"), ("Zal ik vandaag met je oefenen?", "Bugün seninle alıştırma yapayım mı?"), ("Over twee weken heb je examen.", "İki hafta sonra sınavın var."), ("Niet vergeten in je spiegel te kijken!", "Aynana bakmayı unutma!"), ("Nee, met een Turks rijbewijs mag je hier niet lang rijden.", "Hayır, Türk ehliyetiyle burada uzun süre süremezsin."), ("Ik had niet gezien dat het daar dertig was.", "Orada otuz olduğunu görmemiştim."), ("De auto is goedgekeurd!", "Araba muayeneden geçti!")],
307: [("Hoe gaat het met je?", "Nasılsın?"), ("Gecondoleerd met je vader.", "Babanın başı sağ olsun."), ("Zullen we samen een kaart sturen?", "Birlikte bir kart gönderelim mi?"), ("Ik denk dat hij het fijn vindt als we komen.", "Gelirsek sevineceğini düşünüyorum."), ("Niet zeggen: ik weet hoe je je voelt.", "'Nasıl hissettiğini biliyorum' deme."), ("Nee, je hoeft niets slims te zeggen. Er zijn is genoeg.", "Hayır, akıllıca bir şey söylemen gerekmiyor. Orada olmak yeter."), ("Ik had hem nooit verteld hoe aardig ik zijn vader vond.", "Babasını ne kadar sevdiğimi ona hiç söylememiştim."), ("Sterkte, Bram.", "Sabır diliyorum, Bram.")],
308: [("Wie is er vandaag aan de beurt?", "Bugün sıra kimde?"), ("Ruim je sokken op!", "Çoraplarını topla!"), ("Zullen we een rooster maken?", "Bir çizelge yapalım mı?"), ("Ik verwacht dat iedereen iets doet.", "Herkesin bir şey yapmasını bekliyorum."), ("Niet steeds dezelfde persoon de afwas laten doen!", "Bulaşığı hep aynı kişiye yaptırma!"), ("Nee, de vuilnis buitenzetten telt niet als drie taken.", "Hayır, çöpü dışarı çıkarmak üç görev sayılmaz."), ("Ik had gedacht dat het eerlijk verdeeld was.", "Adil paylaşıldığını sanmıştım."), ("Een hele week zonder ruzie over de afwas!", "Bulaşık yüzünden kavgasız koca bir hafta!")],
309: [("Waar doet het pijn?", "Neresi acıyor?"), ("Til met je benen, niet met je rug!", "Bacaklarınla kaldır, sırtınla değil!"), ("Zal ik die kast voor je tillen?", "O dolabı senin yerine kaldırayım mı?"), ("Over zes weken voel je je beter.", "Altı hafta sonra daha iyi hissedeceksin."), ("Niet de hele dag stilzitten!", "Bütün gün kıpırdamadan oturma!"), ("Nee, rust alleen helpt niet. Je moet bewegen.", "Hayır, sadece dinlenmek yardımcı olmuyor. Hareket etmelisin."), ("Ik had die kast niet alleen moeten tillen.", "O dolabı tek başıma kaldırmamalıydım."), ("Ik kan mijn schoenen weer zelf strikken!", "Ayakkabılarımı yine kendim bağlayabiliyorum!")],
}
S = {
305: {"giris": "Perşembe. Elif bir aydır her hafta Rotterdam'a gidiyor. Bugün Murat da onunla geliyor. İlk kez görecek.",
      "satirlar": [
 ("anlatici", "", "Rotterdam. Dedenin evi. Kapıyı anneanne açıyor. Yorgun görünüyor."),
 ("oma", "Fijn dat jullie er zijn. Opa slaapt nog.", "İyi ki geldiniz. Dede hâlâ uyuyor."),
 ("anlatici", "", "Elif mutfağa giriyor. Buzdolabını açıyor. Üç süt kutusu. Hepsi yeni."),
 ("mama", "Mam, waarom staat er zoveel melk?", "Anne, neden bu kadar çok süt var?"),
 ("oma", "Opa gaat elke ochtend naar de winkel. Hij weet niet meer dat hij gisteren al ging.", "Dede her sabah markete gidiyor. Dün de gittiğini artık hatırlamıyor."),
 ("anlatici", "", "Elif ilaç kutusunu açıyor. Pazartesi gözü dolu. Salı gözü dolu."),
 ("mama", "Hij neemt zijn medicijnen niet.", "İlaçlarını almıyor."),
 ("oma", "Hij zegt dat hij ze al genomen heeft. Ik kan niet de hele dag op hem letten. Mijn knie...", "Zaten aldığını söylüyor. Bütün gün onu kollayamam. Dizim..."),
 ("anlatici", "", "Dede salona giriyor. Murat'ı görünce yüzü aydınlanıyor."),
 ("opa", "Murat! Hoe is het met de brug?", "Murat! Köprü ne âlemde?"),
 ("papa", "Goed, opa. Klaar sinds vorig jaar.", "İyi, dede. Geçen yıldan beri bitti."),
 ("opa", "Vorig jaar? Ja... ja, natuurlijk.", "Geçen yıl mı? Evet... evet, tabii."),
 ("anlatici", "", "Dönüş treni. Elif camdan dışarı bakıyor. Murat elini tutuyor."),
 ("papa", "Je doet dit al een maand alleen. Waarom heb je niets gezegd?", "Bir aydır bunu tek başına yapıyorsun. Neden bir şey söylemedin?"),
 ("mama", "Jij had het druk. En het zijn mijn ouders.", "Senin işin vardı. Ve onlar benim annem babam."),
 ("papa", "Het zijn ook de opa en oma van mijn kinderen. Volgende week ga ik. Jij rust uit.", "Onlar benim çocuklarımın da dedesi ve anneannesi. Gelecek hafta ben gidiyorum. Sen dinlen."),
 ("anlatici", "", "Elif bir süre susuyor. Sonra çok sessiz bir cümle."),
 ("mama", "Misschien gaan oma en opa dichterbij wonen.", "Belki anneannem ve dedem daha yakına taşınır.")]},
306: {"giris": "Elif sürücü kursunda. Murat ona pazar günleri boş bir otoparkta alıştırma yaptırıyor. Kendisi de geçen hafta radara yakalandı.",
      "satirlar": [
 ("papa", "Spiegel. Richting aangeven. En rustig optrekken.", "Ayna. Sinyal. Ve sakince kalk."),
 ("anlatici", "", "Araba bir sıçrayışla durdu. Motor sustu."),
 ("mama", "Je maakt me nerveus.", "Beni geriyorsun."),
 ("papa", "Ik zeg alleen wat de instructeur zegt.", "Ben sadece hocanın dediğini söylüyorum."),
 ("mama", "De instructeur schreeuwt niet.", "Hoca bağırmıyor."),
 ("papa", "Ik schreeuw niet. Ik praat met passie.", "Bağırmıyorum. Tutkuyla konuşuyorum."),
 ("anlatici", "", "Elif motoru tekrar çalıştırıyor. Bu sefer yumuşak bir kalkış. Otoparkın bir ucundan öbür ucuna."),
 ("mama", "Zie je? Het gaat prima als jij stil bent.", "Gördün mü? Sen sessiz olunca gayet iyi gidiyor."),
 ("anlatici", "", "Eve dönüşte posta kutusunda bir zarf. Merkezi Tahsilat Ajansı. Elif zarfı açıyor."),
 ("mama", "Een boete. Zevenenveertig euro. Achtenveertig kilometer per uur waar je dertig mocht.", "Bir ceza. Kırk yedi avro. Otuz olan yerde saatte kırk sekiz kilometre."),
 ("papa", "Dat bord stond achter een boom!", "O tabela bir ağacın arkasındaydı!"),
 ("mama", "Spiegel. Richting aangeven. En rustig rijden, meneer de instructeur.", "Ayna. Sinyal. Ve sakin sür, sayın hocam."),
 ("anlatici", "", "Murat sessizce zarfı alıp çekmeceye koyuyor."),
 ("papa", "Toen ik hier kwam, mocht ik met mijn Turkse rijbewijs niet rijden. Ik moest opnieuw examen doen. Ik zakte de eerste keer.", "Buraya geldiğimde Türk ehliyetimle süremiyordum. Yeniden sınava girmem gerekti. İlk seferde kaldım."),
 ("mama", "Dat heb je me nooit verteld.", "Bunu bana hiç söylememiştin."),
 ("papa", "Rotonde. Ik reed er twee keer omheen.", "Göbekli kavşak. Etrafında iki kere döndüm."),
 ("mama", "Dan ben ik misschien beter dan jij.", "O zaman belki ben senden iyiyim."),
 ("papa", "Dat zien we over twee weken.", "İki hafta sonra göreceğiz.")]},
307: {"giris": "Pazartesi sabahı. Bram'ın masası boş. Willem ekibi topluyor. Bram'ın babası hafta sonu vefat etmiş.",
      "satirlar": [
 ("baas", "Bram is deze week niet op kantoor. Zijn vader is zaterdag overleden.", "Bram bu hafta ofiste değil. Babası cumartesi vefat etti."),
 ("anlatici", "", "Sessizlik. Murat Bram'ın masasına bakıyor. Bir kahve fincanı. Babasıyla bir fotoğraf, bir balık tutarken."),
 ("mevrouw", "We sturen bloemen. En een kaart. Wie wil tekenen?", "Çiçek gönderiyoruz. Ve bir kart. Kim imzalamak ister?"),
 ("papa", "Wanneer is de begrafenis?", "Cenaze ne zaman?"),
 ("baas", "Volgende week vrijdag.", "Gelecek hafta cuma."),
 ("papa", "Pas over twaalf dagen?", "On iki gün sonra mı?"),
 ("anlatici", "", "Akşam. Murat Elif'e anlatıyor."),
 ("papa", "Bij ons wordt iemand binnen een dag begraven. Hier wachten ze twee weken.", "Bizde biri bir gün içinde gömülür. Burada iki hafta bekliyorlar."),
 ("mama", "Toen de broer van mijn vader in Turkije overleed, vlogen we meteen. Toch waren we te laat. Hij lag al onder de grond.", "Babamın kardeşi Türkiye'de vefat ettiğinde hemen uçtuk. Yine de geç kaldık. Çoktan toprağın altındaydı."),
 ("papa", "Dat herinner ik me. Opa sprak een maand niet.", "Hatırlıyorum. Dede bir ay konuşmadı."),
 ("anlatici", "", "Cenaze günü. Bir kilise. Murat arka sırada oturuyor. Bir sürü insan bir sürü hikâye anlatıyor. Bazıları komik. Herkes hem ağlıyor hem gülüyor."),
 ("anlatici", "", "Sonra kahve ve kek. Bram Murat'ı görüyor. Yanına geliyor."),
 ("papa", "Gecondoleerd, Bram. Ik weet niet goed wat ik moet zeggen.", "Başın sağ olsun, Bram. Ne söyleyeceğimi pek bilmiyorum."),
 ("meneer", "Je bent gekomen. Dat is genoeg.", "Geldin. Bu yeter."),
 ("papa", "Je vader viste graag, toch? Die foto op je bureau.", "Baban balık tutmayı severdi, değil mi? Masandaki o fotoğraf."),
 ("meneer", "Elke zaterdag. Veertig jaar. Hij ving bijna nooit iets.", "Her cumartesi. Kırk yıl. Neredeyse hiçbir şey tutmadı."),
 ("anlatici", "", "Bram gülüyor. Sonra gözleri doluyor. Murat bir şey demiyor. Sadece yanında duruyor.")]},
308: {"giris": "Elif okulda işe başlayacak. Ev işlerini kim yapacak? Aile toplantısı. Murat ilk kez kendi listesini görüyor.",
      "satirlar": [
 ("mama", "Na de zomer werk ik vier dagen. Het huishouden moet anders verdeeld worden.", "Yazdan sonra dört gün çalışacağım. Ev işleri farklı paylaşılmalı."),
 ("papa", "Ik doe toch al veel?", "Ben zaten çok şey yapmıyor muyum?"),
 ("mama", "Noem eens drie dingen.", "Üç şey say bakalım."),
 ("papa", "De vuilnis. Het gras. En... de vuilnis.", "Çöp. Çimen. Ve... çöp."),
 ("deniz", "Die laatste telt niet.", "Sonuncusu sayılmaz."),
 ("anlatici", "", "Elif bir kâğıt çıkarıyor. İki sütun. Solda kendi işleri, uzun bir liste. Sağda Murat'ınkiler, üç satır."),
 ("papa", "Oké. Dat is... niet eerlijk.", "Tamam. Bu... adil değil."),
 ("mama", "Nee.", "Değil."),
 ("anlatici", "", "Yarım saat sonra buzdolabında renkli bir çizelge. Herkesin adı, her gün."),
 ("mama", "Koken doen papa en ik om de beurt. Afwas: Deniz en papa om de beurt.", "Yemeği babamla ben sırayla yapıyoruz. Bulaşık: Deniz ve babam sırayla."),
 ("can", "En ik?", "Peki ben?"),
 ("mama", "Jij dekt de tafel. En je ruimt je eigen kamer op.", "Sen sofrayı kuruyorsun. Ve kendi odanı topluyorsun."),
 ("can", "Krijg ik een sticker?", "Çıkartma alacak mıyım?"),
 ("mama", "Elke dag een sticker. Bij zeven stickers een ijsje.", "Her gün bir çıkartma. Yedi çıkartmada bir dondurma."),
 ("papa", "Krijg ik ook een sticker?", "Ben de çıkartma alacak mıyım?"),
 ("mama", "Jij krijgt een vrouw die zich niet meer ergert aan sokken op de vloer.", "Sen yerdeki çoraplara artık sinirlenmeyen bir eş alacaksın."),
 ("anlatici", "", "Bir hafta sonra. Can'ın satırında yedi yıldız. Murat'ın satırında da yedi, ama hepsini Can yapıştırmış."),
 ("can", "Papa heeft het goed gedaan. Hij verdient ook een ijsje.", "Babam iyi yaptı. O da dondurmayı hak ediyor.")]},
309: {"giris": "Cumartesi. Murat Henk'e yeni bir dolap taşımasında yardım ediyor. Tek başına kaldırmak istiyor.",
      "satirlar": [
 ("henk", "Wacht, ik pak de andere kant.", "Bekle, öbür tarafı ben tutayım."),
 ("papa", "Nee, nee. Ik kan het alleen. Jij hebt een slecht hart.", "Yok, yok. Tek başıma yaparım. Senin kalbin iyi değil."),
 ("anlatici", "", "Murat eğiliyor. Sırtıyla kaldırıyor. Dolap havada. Sonra bir ses: belinden."),
 ("papa", "Au. Au, au, au.", "Ah. Ah, ah, ah."),
 ("anlatici", "", "Murat donuyor. Dolabı yavaşça yere bırakıyor. Doğrulamıyor."),
 ("henk", "Met je benen tillen, jongen. Niet met je rug. Dat leerde ik op het schip toen ik zestien was.", "Bacaklarınla kaldıracaksın, evlat. Sırtınla değil. Bunu on altı yaşında gemide öğrendim."),
 ("anlatici", "", "İki hafta sonra. Murat hâlâ ayakkabılarını bağlayamıyor. Elif onu fizyoterapiste gönderiyor."),
 ("mevrouw", "Waar doet het pijn?", "Neresi acıyor?"),
 ("papa", "Hier. Onderin. En mijn nek is stijf.", "Burası. Aşağısı. Ve boynum tutuk."),
 ("mevrouw", "Hoe zit u op uw werk?", "İşte nasıl oturuyorsunuz?"),
 ("anlatici", "", "Murat gösteriyor. Kambur, burnu ekrana neredeyse değiyor."),
 ("mevrouw", "Dat dacht ik al. De kast was niet het probleem. De kast was de laatste druppel.", "Ben de öyle düşünmüştüm. Sorun dolap değildi. Dolap bardağı taşıran son damlaydı."),
 ("papa", "Moet ik dan rusten?", "O zaman dinlenmeli miyim?"),
 ("mevrouw", "Nee. Bewegen. Elke dag deze drie oefeningen. En rechtop zitten.", "Hayır. Hareket edin. Her gün bu üç egzersiz. Ve dik oturun."),
 ("anlatici", "", "Akşam. Murat salonun ortasında yerde, bir bacağı havada. Can yanına uzanıyor ve onu taklit ediyor."),
 ("can", "Is dit sport, papa?", "Bu spor mu, baba?"),
 ("papa", "Dit is wat er gebeurt als je niet naar Henk luistert.", "Bu, Henk'i dinlemeyince olan şey."),
 ("anlatici", "", "Altı hafta sonra. Murat bir sabah eğiliyor ve ayakkabısını kendisi bağlıyor. Mutfaktan herkes alkışlıyor.")]},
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
