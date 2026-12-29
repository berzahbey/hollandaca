# Sahne, hayal ve kalıplar: 330-334 (aşama 4, haberler).
import json, sys
H = {
330: {"de staking": "Lahey'de bir meydan. Binlerce insan, pankartlar, bir düdük sesi. Okullar boş.", "de vakbond": "Kırmızı bir yelek, bir megafon. Biri kalabalığa rakamlar okuyor.", "het akkoord": "Gece yarısı bir masada iki el sıkışıyor. Flaşlar patlıyor."},
331: {"isoleren": "Çatı katında pembe yünlü levhalar. Bir adam dizlerinin üstünde, maskeli.", "de zonnepanelen": "Komşu çatılarda güneşte parlayan mavi paneller. Senin çatın hâlâ kırmızı kiremit.", "de netcongestie": "Bir haritada kırmızı bölgeler: burada artık yeni bağlantı yok."},
332: {"de helft": "Bir pastanın tam ortasından bir bıçak geçiyor. İki eşit parça.", "ongeveer": "Bir kavanozun içinde fasulyeler. Kaç tane? Gözünü kısıp tahmin ediyorsun.", "het miljard": "Bir stadyum dolusu insan, her biri elinde bir avro. Yine de bir milyar değil."},
333: {"onderzoeken": "Bir sokak şeritle kapatılmış. Beyaz tulumlu biri yerde bir şey arıyor.", "redden": "Bir el sudan çıkıyor. Bir başka el onu yakalayıp yukarı çekiyor.", "afgelasten": "Bir festival alanında boş sahne. Rüzgâr çadırları sallıyor. Bir tabela: iptal."},
334: {"het schaatsen": "Donmuş bir kanal. Gri gökyüzü. Bıçak seslerinin sürtünmesi, nefesin buhar oluyor.", "de medaille": "Bir boyunda ağır, soğuk bir metal. Bir el onu tutuyor, bir yüz ağlıyor.", "het record": "Ekranda bir zaman. Sonra yanında kırmızı harflerle: dünya rekoru."},
}
K = {
330: [("Waarom staken de leraren?", "Öğretmenler neden grev yapıyor?"), ("Kom ook naar Den Haag!", "Sen de Lahey'e gel!"), ("Zal ik morgen thuisblijven met de kinderen?", "Yarın çocuklarla evde kalayım mı?"), ("Ik denk dat er snel een akkoord komt.", "Bence yakında bir anlaşma olur."), ("Niet zeggen dat leraren altijd vakantie hebben!", "Öğretmenler hep tatilde deme!"), ("Nee, als onderwijsassistent hoef ik niet te staken. Maar ik wil het wel.", "Hayır, öğretmen yardımcısı olarak grev yapmam gerekmiyor. Ama istiyorum."), ("Ik had niet gedacht dat er zoveel mensen zouden komen.", "Bu kadar çok insanın geleceğini düşünmemiştim."), ("Er is een akkoord! Kleinere klassen!", "Anlaşma var! Daha küçük sınıflar!")],
331: [("Hoe hoog is de gasprijs nu?", "Gaz fiyatı şimdi ne kadar?"), ("Zet de wasmachine nu aan, de stroom is gratis!", "Çamaşır makinesini şimdi çalıştır, elektrik bedava!"), ("Zullen we zonnepanelen vragen aan de verhuurder?", "Ev sahibinden güneş paneli isteyelim mi?"), ("Na het isoleren wordt de rekening lager.", "Yalıtımdan sonra fatura düşecek."), ("Niet alle apparaten tegelijk aanzetten!", "Bütün aletleri aynı anda açma!"), ("Nee, een warmtepomp kan hier nog niet. Het stroomnet is vol.", "Hayır, burada henüz ısı pompası olmaz. Elektrik şebekesi dolu."), ("We hadden de ramen nooit goed dichtgedaan.", "Pencereleri hiç düzgün kapatmamıştık."), ("De rekening is een derde lager!", "Fatura üçte bir daha düşük!")],
332: [("Hoeveel procent fietst elke dag?", "Yüzde kaçı her gün bisiklete biniyor?"), ("Raad maar, ongeveer is goed genoeg!", "Tahmin et, aşağı yukarı yeterli!"), ("Zullen we de helft nemen?", "Yarısını alalım mı?"), ("Ik denk dat het ruim een miljoen is.", "Bence bir milyonu biraz geçiyor."), ("Niet miljoen en miljard door elkaar halen!", "Milyonla milyarı karıştırma!"), ("Nee, een kwart is niet vijftig procent. Het is vijfentwintig.", "Hayır, çeyrek yüzde elli değil. Yüzde yirmi beş."), ("Ik had 'een derde' gezegd, maar ik bedoelde 'drie'.", "'Üçte bir' demiştim ama 'üç' demek istemiştim."), ("We hebben gewonnen! Met één punt!", "Kazandık! Bir puanla!")],
333: [("Door wie is hij gevonden?", "O kim tarafından bulundu?"), ("Schrijf het zoals in de krant!", "Gazetedeki gibi yaz!"), ("Zal ik de zin passief maken?", "Cümleyi edilgen yapayım mı?"), ("De weg wordt morgen weer geopend.", "Yol yarın tekrar açılacak."), ("Niet zeggen dat hij schuldig is. Hij wordt alleen verdacht!", "Suçlu olduğunu söyleme. Sadece şüpheleniliyor!"), ("Nee, hij is niet opgepakt. Hij heeft zich zelf gemeld.", "Hayır, yakalanmadı. Kendisi teslim oldu."), ("Het artikel was te snel geschreven.", "Makale çok hızlı yazılmıştı."), ("Het artikel wordt in de schoolkrant gezet!", "Makale okul gazetesine konuyor!")],
334: [("Wie heeft er gewonnen?", "Kim kazandı?"), ("Buig je knieën en kijk vooruit!", "Dizlerini bük ve ileri bak!"), ("Zullen we op het meer gaan schaatsen?", "Gölde paten kayalım mı?"), ("Morgen is het ijs dik genoeg.", "Yarın buz yeterince kalın olacak."), ("Niet op het ijs gaan als het kraakt!", "Buz çatırdıyorsa üstüne çıkma!"), ("Nee, Turkije heeft geen goud. Wel brons!", "Hayır, Türkiye'nin altını yok. Ama bronzu var!"), ("Ik was vergeten mijn knieën te buigen.", "Dizlerimi bükmeyi unutmuştum."), ("Tien meter zonder te vallen! Een record!", "Düşmeden on metre! Bir rekor!")],
}
S = {
330: {"giris": "Öğretmenler ulusal grev yapıyor. Talepler: daha küçük sınıflar, daha az iş yükü. Elif'in okulu kapalı. Elif Lahey'e gitmek istiyor.",
      "satirlar": [
 ("mama", "Morgen staken alle leraren. Ik ga mee naar Den Haag.", "Yarın bütün öğretmenler grev yapıyor. Ben de Lahey'e gidiyorum."),
 ("papa", "Jij bent toch geen leraar? Nog niet.", "Sen öğretmen değilsin ki? Henüz değil."),
 ("mama", "Ik zie elke dag klassen van dertig kinderen. Ik zie collega's huilen in de wc. Ik ga mee.", "Her gün otuz çocuklu sınıflar görüyorum. Tuvalette ağlayan meslektaşlar görüyorum. Gidiyorum."),
 ("anlatici", "", "Ertesi gün. Lahey. Malieveld. On binlerce insan. Pankartlar: 'Kleinere klassen.' 'Tijd voor elk kind.'"),
 ("anlatici", "", "Evde Murat'ın görüntülü toplantısı var. Can masanın altında. Deniz bir pankart çiziyor."),
 ("deniz", "Papa, hoe schrijf je 'werkdruk'?", "Baba, 'iş yükü' nasıl yazılır?"),
 ("papa", "W-e-r-k... Willem, sorry, mijn dochter maakt een spandoek.", "W-e-r-k... Willem, pardon, kızım pankart yapıyor."),
 ("baas", "Voor de staking? Zeg maar dat mijn vrouw ook lerares is. Ze staat daar nu.", "Grev için mi? Benim karımın da öğretmen olduğunu söyle. Şu an orada."),
 ("anlatici", "", "Akşam haberleri. Malieveld'den görüntüler. Kalabalığın arasında bir an Elif. Elinde bir pankart. Deniz'in yazısıyla."),
 ("can", "Mama is op televisie! Met ons bord!", "Annem televizyonda! Bizim tabelamızla!"),
 ("anlatici", "", "Üç hafta sonra. Gece yarısı haberi."),
 ("meneer", "Er is een akkoord tussen de vakbonden en het kabinet. De klassen worden kleiner. Er komt geld voor extra onderwijsassistenten.", "Sendikalar ve hükümet arasında bir anlaşma var. Sınıflar küçülüyor. Ek öğretmen yardımcıları için para geliyor."),
 ("mama", "Extra onderwijsassistenten. Dat zijn wij.", "Ek öğretmen yardımcıları. Bu biziz."),
 ("papa", "Dus je staakte voor je eigen baan.", "Yani kendi işin için grev yaptın."),
 ("mama", "Ik staakte voor dertig kinderen in één klas. Mijn baan is een bonus.", "Bir sınıftaki otuz çocuk için grev yaptım. İşim bir bonus.")]},
331: {"giris": "Ev sahibi nihayet çatıyı yalıttırıyor. Kış boyunca Murat'ların evi bir elek gibiydi. Murat bir adım daha istiyor: güneş panelleri.",
      "satirlar": [
 ("anlatici", "", "Çatı katında iki işçi. Pembe yalıtım levhaları. Toz. Murat yukarıda, mühendis meraklılığıyla her şeye bakıyor."),
 ("meneer", "Hier zat helemaal niks, meneer. Alleen dakpannen. Uw warmte ging zo de lucht in.", "Burada hiçbir şey yokmuş, beyefendi. Sadece kiremitler. Isınız doğrudan havaya gidiyormuş."),
 ("papa", "Vijf winters lang.", "Beş kış boyunca."),
 ("anlatici", "", "Ev sahibi geliyor. Kibar, biraz aceleci bir kadın."),
 ("mevrouw", "Zo. Nu bent u van de kou af.", "İşte. Artık soğuktan kurtuldunuz."),
 ("papa", "Dank u. Mag ik iets vragen? Kunnen er ook zonnepanelen op het dak?", "Teşekkür ederim. Bir şey sorabilir miyim? Çatıya güneş paneli de konabilir mi?"),
 ("mevrouw", "Dat heb ik geprobeerd. Maar in deze wijk is netcongestie. Het stroomnet is vol. Nieuwe aansluitingen pas over drie jaar.", "Denedim. Ama bu semtte şebeke tıkanıklığı var. Elektrik şebekesi dolu. Yeni bağlantılar ancak üç yıl sonra."),
 ("papa", "Het net is vol? Dat is een ingenieursprobleem.", "Şebeke dolu mu? Bu bir mühendislik sorunu."),
 ("mevrouw", "Dan mag u het oplossen.", "O zaman siz çözebilirsiniz."),
 ("anlatici", "", "Bir ay sonra. Enerji faturası. Elif rakamlara iki kez bakıyor."),
 ("mama", "Een derde lager. Een derde!", "Üçte bir daha düşük. Üçte bir!"),
 ("anlatici", "", "Mayısta güneşli bir pazar. Murat'ın telefonunda bir uygulama. Elektrik fiyatı eksiye düşmüş."),
 ("papa", "Negatief! We krijgen geld als we stroom gebruiken! Wasmachine aan! Vaatwasser aan! Droger!", "Eksi! Elektrik kullanırsak para alıyoruz! Çamaşır makinesi açık! Bulaşık makinesi açık! Kurutucu!"),
 ("mama", "Murat, we hebben niks vuil.", "Murat, kirli bir şeyimiz yok."),
 ("papa", "Dan wassen we de schone was nog een keer.", "O zaman temiz çamaşırları bir kez daha yıkarız."),
 ("anlatici", "", "Akşam. Uygulamada bir rakam: kazanç kırk iki sent. Murat mutlu. Elif yıkanmış temiz çarşafları ikinci kez katlıyor.")]},
332: {"giris": "Mahalle evinde aylık bilgi yarışması. Henk'in takımı her yıl son oluyor. Bu yıl Murat ve Elif de takımda. Henk'in planı: mühendis matematiği.",
      "satirlar": [
 ("meneer", "Vraag één. Hoeveel inwoners heeft Nederland? Ongeveer is goed genoeg.", "Birinci soru. Hollanda'nın kaç nüfusu var? Aşağı yukarı yeterli."),
 ("papa", "Bijna achttien miljoen.", "Neredeyse on sekiz milyon."),
 ("henk", "Schrijf op!", "Yaz!"),
 ("meneer", "Vraag twee. Welk deel van Nederland ligt onder de zeespiegel? De helft, een derde of een kwart?", "İkinci soru. Hollanda'nın ne kadarı deniz seviyesinin altında? Yarısı, üçte biri mi, çeyreği mi?"),
 ("anlatici", "", "Takım fısıldıyor. Henk eminim diyor: yarısı. Murat düşünüyor."),
 ("papa", "Een kwart. Ongeveer zesentwintig procent. Ik heb er een rapport over geschreven.", "Çeyreği. Yaklaşık yüzde yirmi altı. Bunun hakkında rapor yazdım."),
 ("henk", "Echt? Ik dacht altijd de helft.", "Gerçekten mi? Ben hep yarısı sanıyordum."),
 ("meneer", "Vraag drie. Hoeveel fietsen zijn er in Nederland? Per inwoner.", "Üçüncü soru. Hollanda'da kaç bisiklet var? Kişi başına."),
 ("mama", "Ruim één. Want Henk heeft er drie.", "Biri biraz geçiyor. Çünkü Henk'in üç tane var."),
 ("anlatici", "", "Son soru. İki takım eşit. Bütün salon sessiz."),
 ("meneer", "Laatste vraag. Hoeveel geeft Nederland per jaar uit aan dijken en water? Miljoenen of miljarden?", "Son soru. Hollanda setlere ve suya yılda ne kadar harcıyor? Milyonlar mı, milyarlar mı?"),
 ("henk", "Miljoenen. Een paar honderd miljoen.", "Milyonlar. Birkaç yüz milyon."),
 ("papa", "Nee. Ruim een miljard. Meer dan een miljard euro.", "Hayır. Bir milyarı biraz geçiyor. Bir milyar avrodan fazla."),
 ("anlatici", "", "Henk Murat'a bakıyor. Murat gülümsüyor. Henk kalemi Murat'a uzatıyor."),
 ("meneer", "Het goede antwoord is... ruim anderhalf miljard! Team Henk wint met één punt!", "Doğru cevap... bir buçuk milyarı biraz geçiyor! Henk'in takımı bir puanla kazanıyor!"),
 ("henk", "Vijfendertig jaar. Vijfendertig jaar was ik laatste. Murat, jij blijft in mijn team tot ik doodga.", "Otuz beş yıl. Otuz beş yıl sonuncuydum. Murat, ben ölene kadar benim takımımdasın."),
 ("mama", "Dan is dat nog ongeveer dertig jaar.", "O zaman bu daha aşağı yukarı otuz yıl.")]},
333: {"giris": "Deniz okul gazetesine bir makale yazıyor. Konu: sınıfın kobayı Koekje kayboldu. Öğretmen dedi ki: gerçek bir gazeteci gibi yaz.",
      "satirlar": [
 ("deniz", "Papa, hoe schrijven journalisten? Ik wil dat het echt klinkt.", "Baba, gazeteciler nasıl yazar? Gerçek gibi duyulmasını istiyorum."),
 ("papa", "Ze zeggen niet 'iemand heeft het gedaan'. Ze zeggen: 'het werd gedaan'.", "'Biri yaptı' demezler. 'Yapıldı' derler."),
 ("anlatici", "", "Deniz yazıyor. Yüksek sesle okuyor."),
 ("deniz", "'Op dinsdagochtend werd ontdekt dat de cavia van groep zes verdwenen was.'", "'Salı sabahı 6. sınıfın kobayının kaybolduğu fark edildi.'"),
 ("papa", "Goed! Verder.", "Güzel! Devam."),
 ("deniz", "'De kooi werd open aangetroffen. Een leerling wordt verdacht.'", "'Kafes açık bulundu. Bir öğrenciden şüpheleniliyor.'"),
 ("mama", "Welke leerling?", "Hangi öğrenci?"),
 ("deniz", "Dat mag ik niet zeggen. Hij wordt alleen verdacht.", "Bunu söyleyemem. Sadece şüpheleniliyor."),
 ("papa", "Heel professioneel.", "Çok profesyonel."),
 ("deniz", "'De school werd doorzocht. De gymzaal werd afgesloten. Het schoolreisje werd bijna afgelast.'", "'Okul arandı. Spor salonu kapatıldı. Okul gezisi neredeyse iptal ediliyordu.'"),
 ("can", "En toen?", "Sonra?"),
 ("deniz", "'Op woensdagmiddag werd de cavia gevonden. Door de conciërge. In een doos met kerstversiering.'", "'Çarşamba öğleden sonra kobay bulundu. Hademe tarafından. Bir kutu yılbaşı süsünün içinde.'"),
 ("mama", "In de kerstversiering? In mei?", "Yılbaşı süslerinde mi? Mayısta?"),
 ("deniz", "'De cavia werd gezond verklaard. De verdachte heeft zich gemeld.'", "'Kobayın sağlıklı olduğu açıklandı. Şüpheli kendisi itiraf etti.'"),
 ("papa", "Wie was het?", "Kim yapmıştı?"),
 ("deniz", "Daan. Hij wilde Koekje alleen even knuffelen.", "Daan. Koekje'ye sadece biraz sarılmak istemiş."),
 ("anlatici", "", "Deniz Daan'ın adını söylerken biraz kızarıyor. Murat bunu fark ediyor. Elif de. İkisi de bir şey demiyor."),
 ("deniz", "Laatste zin: 'De zaak wordt als gesloten beschouwd.'", "Son cümle: 'Dava kapanmış sayılıyor.'")]},
334: {"giris": "Ocak. On yıl sonra ilk kez doğal buz. Bütün Hollanda çıldırmış durumda. Henk aileyi polderdeki donmuş göle götürüyor. Murat hayatında hiç paten kaymadı.",
      "satirlar": [
 ("henk", "Natuurijs! Dit gebeurt maar een paar keer in je leven. Iedereen naar buiten!", "Doğal buz! Bu hayatta sadece birkaç kez olur. Herkes dışarı!"),
 ("anlatici", "", "Polder. Gri gökyüzü. Donmuş bir göl. Yüzlerce insan. Çocuklar, yaşlılar, bir köpek. Bir tezgâhta sıcak çikolata."),
 ("anlatici", "", "Henk'in elinde eski bir çanta. İçinde dört çift paten. Hepsi farklı on yıllardan."),
 ("henk", "Deze zijn van mijn vader. Negentienvierenvijftig. Murat, die zijn voor jou.", "Bunlar babamın. Bin dokuz yüz elli dört. Murat, bunlar senin için."),
 ("anlatici", "", "Murat buza adım atıyor. Bir saniye ayakta. Sonra iki bacağı farklı yönlere gidiyor."),
 ("papa", "Au. Is er iemand gewond? Ja. Ik.", "Ah. Yaralanan var mı? Evet. Ben."),
 ("henk", "Knieën buigen! Kijk vooruit, niet naar je voeten!", "Dizlerini bük! İleri bak, ayaklarına değil!"),
 ("anlatici", "", "Deniz ise ilk denemede kayıyor. Yavaş ama düzgün. Can bir sandalye itiyor, sandalyenin arkasında kayıyor."),
 ("deniz", "Kijk! Ik kan het!", "Bak! Yapabiliyorum!"),
 ("anlatici", "", "Murat'ın telefonu çalıyor. Türkiye. Babası. Sesi heyecanlı."),
 ("papa", "Mijn vader zegt dat Turkije brons heeft gewonnen. Bij het worstelen. Hij zag het in het koffiehuis.", "Babam Türkiye'nin bronz kazandığını söylüyor. Güreşte. Kahvede görmüş."),
 ("henk", "Brons! Gefeliciteerd! En wat doet zijn zoon? Op zijn billen op het ijs.", "Bronz! Tebrikler! Ya oğlu ne yapıyor? Buzda kıçının üstünde."),
 ("anlatici", "", "Murat telefonu Deniz'e veriyor. Deniz görüntülü aramada dedesine kaymayı gösteriyor. Dede köy kahvesinde, etrafında altı yaşlı adam. Hepsi ekrana bakıyor."),
 ("anlatici", "", "Bir saat sonra. Murat tekrar deniyor. Dizler bükük. Gözler ileride. Bir metre. Beş metre. On metre."),
 ("henk", "Tien meter zonder te vallen! Een record!", "Düşmeden on metre! Bir rekor!"),
 ("papa", "Voor de Olympische Spelen is het te laat. Maar voor de polder is het goud.", "Olimpiyatlar için çok geç. Ama polder için altın.")]},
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
