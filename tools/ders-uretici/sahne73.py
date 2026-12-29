# Sahne, hayal ve kalıplar: 390-394 (aşama 4).
import json, sys
H = {
390: {"de voorstelling": "Karanlık bir salon. Perde açılıyor. Sahnede tek bir sandalye ve tek bir adam.", "de pauze": "Fuayede bir bardak şarap, kalabalık, herkes aynı anda konuşuyor. Bir zil çalıyor.", "het applaus": "Işıklar yanıyor. Bütün salon ayağa kalkıyor. Avuçların yanıyor."},
391: {"de scheidsrechter": "Sarı bir yelek, ağzında bir düdük. Yirmi çocuk ve on beş veli ona bakıyor.", "de strafschop": "Beyaz noktada bir top. Kalede küçük bir kaleci, eldivenleri kocaman.", "het doelpunt": "Top ağlara çarpıyor. Bir an sessizlik. Sonra bir sürü küçük kol havada."},
392: {"vergeetachtig": "Ocağın üstünde bir tencere. Su çoktan buharlaşmış. Mutfakta yanık bir koku.", "geduld hebben": "Aynı soruyu üçüncü kez cevaplıyorsun. Aynı sakin sesle.", "verward": "Yaşlı bir adam torununa bakıyor ve başka bir ismi söylüyor. Yetmiş yıl öncesinden bir isim."},
393: {"in de krant staat dat": "Sabah gazetesinde bir fotoğraf. Altında senin adın. Ve hiç söylemediğin bir cümle.", "ze ontkent dat": "Biri başını sallıyor: hayır, ben bunu demedim. Asla.", "de woordvoerder": "Bir kürsü, bir mikrofon, çok dikkatli seçilmiş kelimeler."},
394: {"tochten": "Pencerenin kenarına bir mum tutuyorsun. Alev titriyor. Bir yerden rüzgâr giriyor.", "het dubbel glas": "Pencereye elini koyuyorsun. Dışarısı buz, cam ılık.", "de subsidie": "Bir formun sonunda bir rakam: belediye maliyetin yarısını karşılıyor."},
}
K = {
390: [("Heb jij een museumkaart?", "Senin müze kartın var mı?"), ("Koop de kaartjes op tijd!", "Biletleri zamanında al!"), ("Zullen we in de pauze iets drinken?", "Arada bir şey içelim mi?"), ("Ik denk dat het uitverkocht is.", "Bence biletler tükendi."), ("Niet klappen tijdens de stille stukken!", "Sessiz bölümlerde alkışlama!"), ("Nee, ik heb niet alle grappen begrepen. Maar wel de helft.", "Hayır, bütün şakaları anlamadım. Ama yarısını anladım."), ("Ik had gedacht dat het afgelopen was, maar het was de pauze.", "Bittiğini sanmıştım ama aradaydı."), ("Een staande ovatie! Iedereen stond!", "Ayakta alkış! Herkes ayağa kalktı!")],
391: [("Wie heeft het doelpunt gemaakt?", "Golü kim attı?"), ("Fluit nu!", "Şimdi düdüğü çal!"), ("Zal ik vandaag scheidsrechter zijn?", "Bugün hakem ben olayım mı?"), ("Volgende week spelen we tegen de kampioen.", "Gelecek hafta şampiyona karşı oynuyoruz."), ("Niet schreeuwen tegen de scheidsrechter!", "Hakeme bağırma!"), ("Nee, dat was geen strafschop. Hij viel zelf.", "Hayır, o penaltı değildi. Kendisi düştü."), ("Ik had de strafschop aan de verkeerde kant gegeven.", "Penaltıyı yanlış tarafa vermiştim."), ("Gelijkspel! En iedereen is blij!", "Beraberlik! Ve herkes mutlu!")],
392: [("Weet je nog wie ik ben?", "Benim kim olduğumu hatırlıyor musun?"), ("Heb geduld met hem!", "Ona karşı sabırlı ol!"), ("Zal ik dinsdag naar opa gaan?", "Salı dedeye ben gideyim mi?"), ("Volgende maand krijgt hij de uitslag van de test.", "Gelecek ay testin sonucunu alacak."), ("Niet boos worden als hij het vergeet!", "Unuttuğunda kızma!"), ("Nee, het is nog geen dementie. Maar we moeten opletten.", "Hayır, henüz demans değil. Ama dikkat etmemiz lazım."), ("Hij had het gas laten aanstaan.", "Ocağı açık bırakmıştı."), ("Hij wist mijn naam! De hele middag!", "Adımı bildi! Bütün öğleden sonra!")],
393: [("Wat staat er in de krant?", "Gazetede ne yazıyor?"), ("Lees eerst wat hij echt zei!", "Önce gerçekte ne dediğini oku!"), ("Zal ik de krant bellen?", "Gazeteyi arayayım mı?"), ("Volgens de krant heeft Henk gezegd dat de gemeente liegt.", "Gazeteye göre Henk belediyenin yalan söylediğini söylemiş."), ("Niet alles geloven wat in de krant staat!", "Gazetede yazan her şeye inanma!"), ("Nee, dat heb ik nooit gezegd. Ik ontken het.", "Hayır, bunu hiç söylemedim. Yalanlıyorum."), ("De journalist had mijn woorden door elkaar gehaald.", "Gazeteci sözlerimi karıştırmıştı."), ("Er staat een correctie in de krant! Met mijn echte woorden!", "Gazetede bir düzeltme var! Gerçek sözlerimle!")],
394: [("Tocht het hier?", "Burada cereyan var mı?"), ("Vraag subsidie aan bij de gemeente!", "Belediyeden sübvansiyon iste!"), ("Zal ik je helpen met de isolatie?", "Yalıtımda sana yardım edeyim mi?"), ("Na de isolatie wordt de rekening lager.", "Yalıtımdan sonra fatura düşecek."), ("Niet de verwarming hoger zetten als het tocht!", "Cereyan varsa kaloriferi yükseltme!"), ("Nee, zonnepanelen zijn niet meer zo duur als vroeger.", "Hayır, güneş panelleri eskisi kadar pahalı değil."), ("We hadden nooit gemerkt hoeveel het tochtte.", "Ne kadar cereyan olduğunu hiç fark etmemiştik."), ("De helft betaald door de gemeente!", "Yarısını belediye ödedi!")],
}
S = {
390: {"giris": "Elif'in doğum günü hediyesi: Murat iki kişilik bir tiyatro bileti almış. Bir kabare gösterisi. Tamamen Hollandaca. Murat biraz korkuyor.",
      "satirlar": [
 ("mama", "Cabaret? Murat, dat is heel snel Nederlands. Met woordgrappen.", "Kabare mi? Murat, bu çok hızlı Hollandaca. Kelime oyunlarıyla."),
 ("papa", "Ik weet het. Het was bijna uitverkocht. Laatste twee kaartjes. Achter een pilaar.", "Biliyorum. Neredeyse tükenmişti. Son iki bilet. Bir sütunun arkasında."),
 ("anlatici", "", "Stadsschouwburg Utrecht. Kırmızı koltuklar. Işıklar sönüyor. Sahnede tek bir sandalye ve tek bir adam."),
 ("anlatici", "", "Adam konuşmaya başlıyor. Hızlı. Salon gülüyor. Murat gülmüyor. Elif'e bakıyor. Elif de gülmüyor."),
 ("papa", "Wat zei hij?", "Ne dedi?"),
 ("mama", "Geen idee. Iets over de NS.", "Hiçbir fikrim yok. NS hakkında bir şey."),
 ("anlatici", "", "Sonra adam yavaşlıyor. Bir hikâye anlatıyor. Bir tren. Bir rötar. Yaşlı bir adam ve bir kahve makinesi. Murat anlıyor. Ve gülüyor. Yüksek sesle."),
 ("anlatici", "", "Işıklar yanıyor. Murat kalkıyor. Montunu alıyor."),
 ("papa", "Klaar? Het was kort.", "Bitti mi? Kısaydı."),
 ("mama", "Murat, het is de pauze.", "Murat, ara."),
 ("anlatici", "", "Fuaye. Bir bardak şarap. Yanlarında yaşlı bir çift. Kadın onlara dönüyor."),
 ("mevrouw", "U lachte heel hard bij dat stuk over de koffieautomaat. U begrijpt hem goed.", "Kahve makinesi kısmında çok gülüyordunuz. Onu iyi anlıyorsunuz."),
 ("papa", "De helft. Maar die helft was heel goed.", "Yarısını. Ama o yarısı çok iyiydi."),
 ("mevrouw", "Ik begrijp ook maar de helft. Ik ben vierenzeventig. Hij praat te snel voor iedereen.", "Ben de sadece yarısını anlıyorum. Yetmiş dört yaşındayım. Herkes için çok hızlı konuşuyor."),
 ("anlatici", "", "İkinci bölüm. Sonunda adam sessizleşiyor. Annesini anlatıyor. Bir hastane. Bir el. Salonda kimse gülmüyor. Herkes dinliyor."),
 ("anlatici", "", "Son. Işıklar. Bütün salon ayağa kalkıyor. Murat da. Elif de. Alkış dakikalarca sürüyor."),
 ("mama", "Dat laatste stuk begreep ik helemaal. Elk woord.", "O son kısmı tamamen anladım. Her kelimesini."),
 ("papa", "Ik ook. Verdriet heeft geen woordgrappen nodig.", "Ben de. Kederin kelime oyunlarına ihtiyacı yok.")]},
391: {"giris": "Can'ın futbol takımı. Cumartesi sabahı. Hakem hasta. Antrenör velilere bakıyor. Murat elini kaldırmadı ama Can kaldırdı, babası adına.",
      "satirlar": [
 ("meneer", "We hebben geen scheidsrechter. Wie wil?", "Hakemimiz yok. Kim ister?"),
 ("can", "Mijn papa! Hij weet alles van voetbal!", "Babam! O futbol hakkında her şeyi bilir!"),
 ("anlatici", "", "Murat'ın elinde bir düdük. Sarı bir yelek. Yirmi tane altı yaşında çocuk ve on beş veli ona bakıyor."),
 ("anlatici", "", "Maç başlıyor. İlk on dakika iyi. Sonra rakip takımdan bir çocuk ceza sahasında düşüyor. Kimse ona dokunmadı."),
 ("mevrouw", "Strafschop! Dat is een strafschop!", "Penaltı! Bu penaltı!"),
 ("anlatici", "", "Murat panikliyor. Düdük çalıyor. Beyaz noktayı gösteriyor."),
 ("anlatici", "", "Can'ın takımının velileri. Sessizlik. Sonra bir baba."),
 ("meneer", "Hij viel zelf! Niemand raakte hem!", "Kendisi düştü! Kimse ona dokunmadı!"),
 ("anlatici", "", "Penaltı. Gol. Rakip takım bir sıfır önde. Can sahada babasına bakıyor. Bakışı çok net."),
 ("can", "Papa! Dat was geen strafschop!", "Baba! O penaltı değildi!"),
 ("anlatici", "", "Devre arası. Murat rakip takımın antrenörüne gidiyor."),
 ("papa", "Ik heb een fout gemaakt. Die strafschop was niet terecht. Het spijt me.", "Bir hata yaptım. O penaltı haksızdı. Özür dilerim."),
 ("meneer", "Dat weet ik. Mijn speler zag het ook. Hij zei: ik viel zelf.", "Biliyorum. Oyuncum da gördü. Kendim düştüm, dedi."),
 ("anlatici", "", "İkinci yarı. Rakip takımın küçük çocuğu topu alıyor. Can'ın kalesine koşuyor. Ve topu kalecinin kucağına, yavaşça, yuvarlıyor. Bilerek."),
 ("anlatici", "", "Sonra yine Can'ın takımı. Bir atak. Bir şut. Gol. Bir bir."),
 ("anlatici", "", "Son düdük. Beraberlik. İki takım el sıkışıyor. Veliler alkışlıyor."),
 ("meneer", "Bij de F-jes gaat het niet om winnen. Het gaat om eerlijk spelen.", "Minikler kategorisinde mesele kazanmak değil. Mesele dürüst oynamak."),
 ("can", "Papa, je was een slechte scheidsrechter. Maar je zei sorry. Dat was goed.", "Baba, kötü bir hakemdin. Ama özür diledin. Bu iyiydi.")]},
392: {"giris": "Bir salı. Elif Rotterdam'da. Dede öğle yemeği için su koymuş. Sonra unutmuş. Anneanne komşudayken. Elif mutfağa girince yanık bir koku.",
      "satirlar": [
 ("mama", "Pap! Het gas staat aan! De pan is helemaal droog!", "Baba! Ocak açık! Tencere kupkuru!"),
 ("opa", "Gas? Ik heb niks aangezet.", "Ocak mı? Hiçbir şey açmadım."),
 ("anlatici", "", "Elif ocağı kapatıyor. Pencereyi açıyor. Elleri titriyor. Kara bir tencere."),
 ("mama", "Je wilde soep maken. Weet je dat niet meer?", "Çorba yapmak istedin. Hatırlamıyor musun?"),
 ("opa", "Soep? Ik heb toch al gegeten?", "Çorba mı? Ben zaten yemedim mi?"),
 ("anlatici", "", "Anneanne içeri giriyor. Kokuyu alıyor. Yüzü bembeyaz."),
 ("oma", "Tien minuten. Ik was maar tien minuten bij mevrouw Visser.", "On dakika. Bayan Visser'de sadece on dakikaydım."),
 ("anlatici", "", "Akşam. Elif Utrecht'te. Telefonda kız kardeşiyle."),
 ("tante", "Elif, je kunt het niet allemaal alleen. Ik neem de dinsdag. Vanaf volgende week.", "Elif, hepsini tek başına yapamazsın. Salıyı ben alıyorum. Gelecek haftadan itibaren."),
 ("mama", "En je werk? En de baby straks?", "Peki işin? Ya yakında bebek?"),
 ("tante", "Kees werkt dinsdag thuis. En de baby komt pas over vijf maanden. Ik ben ook zijn dochter.", "Kees salı evden çalışıyor. Ve bebek ancak beş ay sonra geliyor. Ben de onun kızıyım."),
 ("anlatici", "", "Pazar. Bütün aile Rotterdam'da. Can dedenin yanında oturuyor. Dede ona bakıyor, uzun uzun. Sonra gülümsüyor."),
 ("opa", "Mehmet. Mehmet, kom je mee naar de rivier?", "Mehmet. Mehmet, nehre benimle gelir misin?"),
 ("anlatici", "", "Masada sessizlik. Mehmet. Dedenin küçük kardeşi. Yetmiş yıl önce. Köyde."),
 ("can", "Opa, ik ben Can.", "Dede, ben Can'ım."),
 ("anlatici", "", "Dede bir an duruyor. Gözlerini kırpıyor. Sonra Can'ın yanağını okşuyor."),
 ("opa", "Can. Natuurlijk. Je lijkt zo op hem. Hij had ook zulke oren.", "Can. Tabii. Ona çok benziyorsun. Onun da böyle kulakları vardı."),
 ("mama", "Geduld. Dat zei de dokter. Geduld, en niet boos worden. Hij doet het niet expres.", "Sabır. Doktor öyle dedi. Sabır, ve kızmamak. Bilerek yapmıyor."),
 ("can", "Ik ben niet boos. Ik wil wel Mehmet zijn. Als we dan naar de rivier gaan.", "Kızgın değilim. Mehmet olabilirim. O zaman nehre gidersek.")]},
393: {"giris": "Park ağaçları kurtuldu. Yerel gazete bir haber yaptı. Henk'in fotoğrafı ön sayfada. Ama altındaki cümle Henk'in hiç söylemediği bir şey.",
      "satirlar": [
 ("henk", "Kijk. Kijk wat er staat.", "Bak. Bak ne yazıyor."),
 ("papa", "'Volgens buurtbewoner Henk (80) heeft de gemeente de bewoners bewust voorgelogen.' Heb je dat gezegd?", "'Mahalle sakini Henk'e (80) göre belediye sakinlere bilerek yalan söylemiş.' Bunu sen mi söyledin?"),
 ("henk", "Nooit! Ik zei dat de gemeente niet goed had geluisterd. Dat is iets heel anders.", "Asla! Belediyenin iyi dinlemediğini söyledim. Bu çok farklı bir şey."),
 ("anlatici", "", "Telefon çalıyor. Belediye. Henk hoparlörü açıyor."),
 ("mevrouw", "Goedemiddag, meneer. U beweert in de krant dat de wethouder heeft gelogen. De wethouder wil weten waarom.", "İyi günler, beyefendi. Gazetede belediye meclis üyesinin yalan söylediğini iddia ediyorsunuz. Meclis üyesi nedenini bilmek istiyor."),
 ("henk", "Ik beweer niks. Ik ontken het. Die journalist heeft mijn woorden door elkaar gehaald.", "Ben bir şey iddia etmiyorum. Yalanlıyorum. O gazeteci sözlerimi karıştırmış."),
 ("anlatici", "", "Telefon kapanıyor. Henk sinirli. Murat düşünüyor."),
 ("papa", "Henk, wat zei je precies? Woord voor woord?", "Henk, tam olarak ne dedin? Kelimesi kelimesine?"),
 ("henk", "Ik zei: 'De gemeente heeft niet goed geluisterd. Als ze goed hadden geluisterd, hadden ze nooit dit plan gemaakt. Ze dachten dat wij het niet zouden merken.'", "Dedim ki: 'Belediye iyi dinlemedi. İyi dinleselerdi bu planı asla yapmazlardı. Fark etmeyeceğimizi düşündüler.'"),
 ("papa", "'Ze dachten dat wij het niet zouden merken.' Daar maakte de journalist 'liegen' van.", "'Fark etmeyeceğimizi düşündüler.' Gazeteci bundan 'yalan söylemek' çıkarmış."),
 ("anlatici", "", "Murat bir e-posta yazıyor. Henk'in adına. Kısa. Kibar. Sadece gerçekler."),
 ("anlatici", "", "Üç gün sonra. Gazetede küçük bir kutu. Sayfa dört."),
 ("papa", "'Correctie. In het artikel over het park stond dat de heer Henk zou hebben gezegd dat de gemeente loog. Dat heeft hij niet gezegd. Hij zei dat de gemeente niet goed had geluisterd.'", "'Düzeltme. Park hakkındaki yazıda Bay Henk'in belediyenin yalan söylediğini söylediği yazıyordu. Bunu söylemedi. Belediyenin iyi dinlemediğini söyledi.'"),
 ("henk", "Pagina vier. De fout stond op pagina één.", "Dördüncü sayfa. Hata birinci sayfadaydı."),
 ("papa", "Zo werkt het altijd. De fout is groot. De correctie is klein.", "Hep böyle işler. Hata büyük. Düzeltme küçük."),
 ("anlatici", "", "Ertesi gün kapı çalıyor. Belediye meclis üyesi. Elinde bir buket çiçek."),
 ("meneer", "Ik las de correctie. En u had gelijk. We hadden niet goed geluisterd.", "Düzeltmeyi okudum. Ve haklıydınız. İyi dinlememiştik."),
 ("henk", "Kijk. Dat zou ik graag op pagina één zien.", "Bak. İşte bunu birinci sayfada görmek isterdim.")]},
394: {"giris": "Kasım. Karim'lerin evi soğuk. Çatı katı hiç yalıtılmamış. Belediye bir sübvansiyon veriyor ama form karışık. Murat yardım ediyor. Henk ise güneş panellerini gösteriyor.",
      "satirlar": [
 ("meneer", "Onze zolder is een koelkast. Yusuf slaapt daar. Hij slaapt met een muts op.", "Çatı katımız bir buzdolabı. Yusuf orada uyuyor. Bereyle uyuyor."),
 ("papa", "De gemeente geeft subsidie voor isolatie. De helft van de kosten.", "Belediye yalıtım için sübvansiyon veriyor. Maliyetin yarısı."),
 ("meneer", "Ik heb het formulier gezien. Twaalf pagina's. Rd-waarde, vierkante meters, offerte...", "Formu gördüm. On iki sayfa. Rd değeri, metrekare, teklif..."),
 ("papa", "Dat doen we samen. Ik ben ingenieur. Ik ben goed in moeilijke formulieren.", "Birlikte yaparız. Ben mühendisim. Zor formlarda iyiyim."),
 ("anlatici", "", "Pazar öğleden sonra. Karim'in mutfak masası. Murat bir hesap makinesiyle. Fatima nane çayı getiriyor."),
 ("anlatici", "", "Henk çitin üstünden bakıyor."),
 ("henk", "Isoleren? Goed zo. En daarna zonnepanelen.", "Yalıtım mı? Aferin. Sonra da güneş panelleri."),
 ("meneer", "Zonnepanelen kan niet. Het stroomnet is vol. Netcongestie.", "Güneş paneli olmaz. Elektrik şebekesi dolu. Şebeke tıkanıklığı."),
 ("henk", "Ik heb ze al sinds tweeduizend vijftien. Toen was het net nog leeg. Twaalf panelen. Mijn energierekening is bijna nul.", "Bende iki bin on beşten beri var. O zaman şebeke daha boştu. On iki panel. Enerji faturam neredeyse sıfır."),
 ("papa", "Jij was er vroeg bij.", "Sen erken davranmışsın."),
 ("henk", "Ik was oud. Oude mensen denken aan later. Jullie denken aan nu.", "Ben yaşlıydım. Yaşlılar sonrasını düşünür. Siz şimdiyi düşünüyorsunuz."),
 ("anlatici", "", "Üç hafta sonra. Bir mektup. Belediyeden. Karim okuyor."),
 ("meneer", "Goedgekeurd! De helft betaald door de gemeente!", "Onaylandı! Yarısını belediye ödüyor!"),
 ("anlatici", "", "İki hafta sonra. İki işçi çatı katında. Pembe yünlü levhalar. Yusuf merakla izliyor."),
 ("anlatici", "", "Ocakta bir gece. Eksi beş. Fatima Yusuf'un odasına bakıyor. Bere yok. Yorgan yarıda. Yusuf derin uyuyor."),
 ("mevrouw", "Karim. Kom kijken. Hij heeft zijn muts niet op.", "Karim. Gel bak. Beresi kafasında değil."),
 ("meneer", "Dan is het gelukt.", "O zaman başardık.")]},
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
