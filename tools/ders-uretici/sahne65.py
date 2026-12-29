# Sahne, hayal ve kalıplar: 350-354 (aşama 4).
import json, sys
H = {
350: {"de rotzooi": "Salonun ortasında bir çorap, bir tabak, bir lego, bir okul çantası. Ayağını basacak yer yok.", "het geduld": "Derin bir nefes alıyorsun. Ona kadar sayıyorsun. Yediye geldiğinde bitiyor.", "de puinhoop": "Mutfak tezgâhında üç günlük bulaşık. Lavabo dolu. Kimse görmüyor sanki."},
351: {"omruilen": "Elinde bir poşet ve bir kazak. Kasadaki genç kıza bakıyorsun. Fişi yok.", "het bonnetje": "Cebinde buruşmuş, solmuş küçük bir kâğıt. Rakamlar neredeyse okunmuyor.", "hetzelfde": "Bir bankta iki adam, ellerinde aynı kitap, aynı sayfada."},
352: {"de beveiliging": "Havaalanında gri bir kutu. Kemerin, telefonun, ayakkabıların. Bir adam ekrana bakıyor.", "tegenhouden": "Bantta çantan duruyor. Geri geliyor. Bir eldiven sana işaret ediyor.", "het cameratoezicht": "Bir sokak lambasının üstünde küçük siyah bir göz. Hep açık."},
353: {"de aanmaning": "Posta kutusunda sarı bir zarf. Üstünde kırmızı harflerle: hatırlatma.", "afbetalen": "Bir defterde her ay bir çizgi. On iki çizgiden üçü çizilmiş.", "de schuld": "Masada bir kâğıt. Bir rakam. Odada bir sessizlik, ikisi arasında."},
354: {"het Jeugdjournaal": "Akşam yedi. Kanepede iki çocuk. Ekranda kısa cümlelerle konuşan bir sunucu.", "geruststellen": "Bir el omzuna konuyor. Yumuşak bir ses: buradasın, güvendesin.", "ver weg": "Bir dünya haritası. Parmağın Hollanda'da. Öbür parmağın çok, çok uzakta."},
}
K = {
350: [("Waarom ligt dit in hemelsnaam hier?", "Bu neden burada, Allah aşkına?"), ("Ruim je troep op!", "Pisliklerini topla!"), ("Zullen we samen een kwartier opruimen?", "Birlikte bir çeyrek saat toplayalım mı?"), ("Ik verwacht dat iedereen zijn eigen spullen opruimt.", "Herkesin kendi eşyasını toplamasını bekliyorum."), ("Niet sukkel zeggen tegen je broer!", "Kardeşine salak deme!"), ("Nee, het is niet alleen mijn taak.", "Hayır, bu sadece benim görevim değil."), ("Ik had het rooster helemaal vergeten.", "Çizelgeyi tamamen unutmuştum."), ("Het huis is schoon! En niemand heeft geholpen... behalve iedereen!", "Ev tertemiz! Kimse yardım etmedi... herkes hariç!")],
351: [("Wil je ruilen?", "Değişmek ister misin?"), ("Bewaar het bonnetje!", "Fişi sakla!"), ("Zal ik hem omruilen voor een maat groter?", "Bir beden büyüğüyle değiştireyim mi?"), ("Je kunt hem binnen dertig dagen omruilen.", "Otuz gün içinde değiştirebilirsin."), ("Niet hetzelfde cadeau als vorig jaar kopen!", "Geçen yılki hediyenin aynısını alma!"), ("Nee, dit is niet dezelfde trui. Deze is blauw.", "Hayır, bu aynı kazak değil. Bu mavi."), ("Ik had het bonnetje in de wasmachine gestopt.", "Fişi çamaşır makinesine sokmuştum."), ("Precies hetzelfde boek! Wat een toeval!", "Tamamen aynı kitap! Ne tesadüf!")],
352: [("Waarom houden ze je tegen?", "Seni neden durduruyorlar?"), ("Leg je telefoon in de bak!", "Telefonunu kutuya koy!"), ("Zal ik je tas openmaken?", "Çantanızı açayım mı?"), ("Er komen camera's in onze straat.", "Sokağımıza kameralar gelecek."), ("Niet grappen over bommen op het vliegveld!", "Havaalanında bomba şakası yapma!"), ("Nee, u bent geen verdachte. Het is een routinecontrole.", "Hayır, şüpheli değilsiniz. Bu rutin bir kontrol."), ("Ik had de pot honing in mijn handbagage gestopt.", "Bal kavanozunu el bagajıma koymuştum."), ("Door de beveiliging! Op tijd voor het vliegtuig!", "Güvenlikten geçtim! Uçağa zamanında!")],
353: [("Hoeveel zijn we nog verschuldigd?", "Daha ne kadar borcumuz var?"), ("Betaal de rekening op tijd!", "Faturayı zamanında öde!"), ("Zullen we een betalingsregeling vragen?", "Ödeme planı isteyelim mi?"), ("Over een jaar is de schuld afbetaald.", "Bir yıl sonra borç ödenmiş olacak."), ("Niet schamen, vraag om hulp!", "Utanma, yardım iste!"), ("Nee, je broer hoeft niet alles in één keer terug te betalen.", "Hayır, kardeşinin hepsini bir kerede geri ödemesi gerekmiyor."), ("Ons bankrekeningnummer was veranderd en de incasso was mislukt.", "Banka hesap numaramız değişmişti ve otomatik ödeme başarısız olmuştu."), ("De laatste betaling! Schuldenvrij!", "Son ödeme! Borçsuz!")],
354: [("Waarom is er oorlog?", "Neden savaş var?"), ("Stel maar je vragen!", "Sorularını sor!"), ("Zullen we samen het Jeugdjournaal kijken?", "Jeugdjournaal'ı birlikte izleyelim mi?"), ("Ik denk dat je hier veilig bent.", "Bence burada güvendesin."), ("Niet zeggen dat er niks aan de hand is!", "Hiçbir şey yok deme!"), ("Nee, dat gebeurt niet in Nederland. Het is ver weg.", "Hayır, bu Hollanda'da olmuyor. Çok uzakta."), ("Ik had het nieuws te hard aangezet. Ze hoorden alles.", "Haberleri çok yüksek açmıştım. Her şeyi duydular."), ("Ze is niet meer bang. Ze wil helpen.", "Artık korkmuyor. Yardım etmek istiyor.")],
}
S = {
350: {"giris": "Cuma akşamı. Elif okuldan yorgun geliyor. Salon bir savaş alanı. Buzdolabındaki çizelge hâlâ orada ama kimse bakmıyor. Elif bir karar veriyor.",
      "satirlar": [
 ("mama", "Wat een rotzooi. Waarom ligt je jas in hemelsnaam op de grond, Deniz?", "Ne dağınıklık. Montun neden yerde, Allah aşkına, Deniz?"),
 ("deniz", "Can heeft hem daar gelegd.", "Onu oraya Can koydu."),
 ("can", "Niet waar!", "Yalan!"),
 ("deniz", "Wel waar, sukkel!", "Doğru, salak!"),
 ("anlatici", "", "Sessizlik. Can'ın dudağı titriyor. Elif çantasını yere bırakıyor."),
 ("mama", "Sukkel zeg je niet tegen je broer. Nooit.", "Kardeşine salak denmez. Asla."),
 ("anlatici", "", "Elif mutfağa giriyor. Üç günlük bulaşık. Tezgâhta ekmek kırıntıları. Murat'ın laptop'u sofrada."),
 ("mama", "Ik baal ervan. Ik baal ervan dat ik alles alleen doe. Het rooster hangt daar al maanden. Niemand kijkt ernaar.", "Bıktım. Her şeyi tek başıma yapmaktan bıktım. Çizelge aylardır orada asılı. Kimse bakmıyor."),
 ("papa", "Ik had het rooster helemaal vergeten.", "Çizelgeyi tamamen unutmuştum."),
 ("mama", "Dat weet ik. Daarom staak ik. Vanaf nu. Tot zondag.", "Biliyorum. O yüzden grevdeyim. Şu andan itibaren. Pazara kadar."),
 ("anlatici", "", "Elif kanepeye oturuyor. Bir kitap açıyor. Ve hiçbir şey yapmıyor."),
 ("anlatici", "", "Cumartesi sabahı. Murat kahvaltı hazırlıyor. Yumurtalar yanık. Deniz bulaşık yıkıyor, isteksizce. Can çorapları topluyor, tek tek, bir sepete."),
 ("deniz", "Can... sorry dat ik sukkel zei. Dat was gemeen.", "Can... salak dediğim için özür dilerim. Kötüydü."),
 ("can", "Oké. Maar jij doet de sokken van papa. Die stinken.", "Tamam. Ama babamın çoraplarını sen topluyorsun. Onlar kokuyor."),
 ("anlatici", "", "Pazar akşamı. Ev temiz. Herkes yorgun. Elif kitabını kapatıyor."),
 ("mama", "Ik zie dat het kan. Dus het moet.", "Yapılabildiğini görüyorum. O zaman yapılmalı."),
 ("papa", "Elke dag een kwartier. Iedereen. Ik zet een wekker.", "Her gün bir çeyrek saat. Herkes. Alarm kuruyorum."),
 ("mama", "En als iemand het vergeet?", "Peki biri unutursa?"),
 ("can", "Dan gaat mama weer staken!", "O zaman annem yine greve gider!")]},
351: {"giris": "Elif'in doğum günü. Murat ona bir kazak aldı. Elif deniyor. Çok küçük. Murat fişi arıyor.",
      "satirlar": [
 ("mama", "Hij is mooi. Maar ik kan mijn armen niet bewegen.", "Çok güzel. Ama kollarımı oynatamıyorum."),
 ("papa", "Geen probleem. Ik ruil hem om. Ik heb het bonnetje.", "Sorun değil. Değiştiririm. Fişi bende."),
 ("anlatici", "", "Murat bütün ceplerine bakıyor. Pantolon. Ceket. Cüzdan. Sonra çamaşır makinesinin içinde, gri bir kâğıt parçası."),
 ("papa", "Het bonnetje heeft ook gewassen.", "Fiş de yıkanmış."),
 ("anlatici", "", "Mağaza. Kasada genç bir kız. Murat kazağı ve gri kâğıt parçasını masaya koyuyor."),
 ("mevrouw", "Zonder bonnetje kan ik helaas niet omruilen.", "Maalesef fiş olmadan değiştiremem."),
 ("papa", "Hier is het bonnetje. Hij heeft gezwommen.", "İşte fiş. Yüzmeye gitmiş."),
 ("anlatici", "", "Kız gülmemeye çalışıyor. Kâğıda bakıyor. Hiçbir şey okunmuyor."),
 ("mevrouw", "Heeft u met de pin betaald?", "Kartla mı ödediniz?"),
 ("papa", "Ja.", "Evet."),
 ("mevrouw", "Dan kan ik het opzoeken. Welke dag?", "O zaman arayıp bulabilirim. Hangi gün?"),
 ("anlatici", "", "Beş dakika sonra. Bulundu. Murat bir beden büyüğünü alıyor."),
 ("mevrouw", "Wilt u dezelfde kleur? Of een andere?", "Aynı rengi mi istersiniz? Yoksa başka mı?"),
 ("anlatici", "", "Murat duruyor. Elif'in yüzünü düşünüyor, kazağı açtığı anki yüzünü. Kırmızıya bakmıştı ama mavi elbisesini düşünmüştü."),
 ("papa", "Dezelfde trui. Maar dan blauw.", "Aynı kazak. Ama mavisi."),
 ("anlatici", "", "Akşam. Elif mavi kazağı giyiyor. Kolları hareket ediyor."),
 ("mama", "Hoe wist je dat ik blauw liever had?", "Maviyi daha çok sevdiğimi nereden bildin?"),
 ("papa", "Achttien jaar getrouwd. Ik kijk. Ik zeg alleen niks.", "On sekiz yıllık evliyiz. Bakıyorum. Sadece bir şey söylemiyorum.")]},
352: {"giris": "Murat Danimarka'daki proje için ilk kez Kopenhag'a uçuyor. Schiphol, sabah altı. Annesi Türkiye'den bir kavanoz bal göndermiş, iş arkadaşına hediye.",
      "satirlar": [
 ("anlatici", "", "Güvenlik kontrolü. Uzun bir kuyruk. Gri kutular. Murat kemerini, telefonunu, laptop'unu koyuyor."),
 ("mevrouw", "Vloeistoffen in een apart zakje, alstublieft.", "Sıvılar ayrı bir poşete lütfen."),
 ("papa", "Ik heb geen vloeistoffen.", "Sıvım yok."),
 ("anlatici", "", "Çanta bantta ilerliyor. Duruyor. Geri geliyor. Bir eldiven Murat'a işaret ediyor."),
 ("meneer", "Is dit uw tas, meneer? Mag ik hem openmaken?", "Bu sizin çantanız mı, beyefendi? Açabilir miyim?"),
 ("papa", "Natuurlijk.", "Tabii."),
 ("anlatici", "", "Görevli çantayı açıyor. İçinde gazeteye sarılmış bir kavanoz. Yarım kilo bal."),
 ("meneer", "Honing is een vloeistof, meneer.", "Bal bir sıvıdır, beyefendi."),
 ("papa", "Honing? Honing is... honing. Het stroomt niet. Nou ja, een beetje.", "Bal mı? Bal... baldır. Akmaz. Yani, biraz."),
 ("meneer", "Alles wat stroomt, smeert of spuit. Meer dan honderd milliliter mag niet mee.", "Akan, sürülen ya da püskürtülen her şey. Yüz mililitreden fazlası alınamaz."),
 ("papa", "Het is van mijn moeder. Uit het dorp. Haar eigen bijen.", "Annemin. Köyden. Kendi arıları."),
 ("anlatici", "", "Görevli kavanoza bakıyor. Etiket el yazısıyla, Türkçe. Bir süre düşünüyor."),
 ("meneer", "U kunt hem in uw koffer doen. Als u terug gaat naar de incheckbalie.", "Bavulunuza koyabilirsiniz. Check-in bankosuna geri dönerseniz."),
 ("papa", "Hoe laat is het?", "Saat kaç?"),
 ("meneer", "Tien over zes. Uw vlucht gaat om zeven uur.", "Altıyı on geçiyor. Uçağınız saat yedide."),
 ("anlatici", "", "Murat koşuyor. Banko. Kuyruk. Bal bavula. Tekrar güvenlik. Tekrar kuyruk. Kapıya son çağrı."),
 ("anlatici", "", "Kopenhag. Ofis. Danimarkalı iş arkadaşı Mads bal kavanozunu açıyor, tadına bakıyor."),
 ("meneer", "Dit is de lekkerste honing die ik ooit heb geproefd. Was het moeilijk om mee te nemen?", "Bu hayatımda tattığım en lezzetli bal. Getirmesi zor muydu?"),
 ("papa", "Helemaal niet.", "Hiç de değil.")]},
353: {"giris": "Posta kutusunda sarı bir zarf. Sağlık sigortasından ihtar. İki ay ödenmemiş. Aynı akşam Türkiye'den kardeş arıyor: traktör kredisi.",
      "satirlar": [
 ("mama", "Een aanmaning. Van de zorgverzekering. We zijn tweehonderdveertig euro verschuldigd.", "Bir ihtar. Sağlık sigortasından. İki yüz kırk avro borcumuz var."),
 ("papa", "Dat kan niet. Dat gaat automatisch. Incasso.", "Olamaz. Bu otomatik çekiliyor. Otomatik ödeme."),
 ("anlatici", "", "Elif bilgisayarı açıyor. Banka. Sonra sigorta sitesi. Sonra bir kaşı kalkıyor."),
 ("mama", "We hebben in maart een nieuwe bankrekening geopend. De oude staat nog op het formulier. De incasso is twee keer mislukt.", "Martta yeni bir banka hesabı açtık. Formda hâlâ eskisi yazıyor. Otomatik ödeme iki kez başarısız olmuş."),
 ("papa", "Wiens taak was dat?", "Bu kimin göreviydi?"),
 ("mama", "Van degene die de nieuwe rekening heeft geopend.", "Yeni hesabı açanın."),
 ("papa", "... Oké. Ik betaal het nu.", "... Tamam. Şimdi ödüyorum."),
 ("anlatici", "", "On dakika. Ödendi. Yeni hesap numarası girildi. Sorun bitti."),
 ("anlatici", "", "Telefon çalıyor. Türkiye. Murat'ın kardeşi. Sesi utangaç."),
 ("papa", "Mijn broer. Hij kan dit jaar de lening voor de trekker niet terugbetalen. De oogst was slecht.", "Kardeşim. Bu yıl traktör borcunu geri ödeyemiyor. Hasat kötüymüş."),
 ("mama", "Hoeveel was het?", "Ne kadardı?"),
 ("papa", "Vierduizend euro. Hij heeft er duizend afbetaald.", "Dört bin avro. Bin avrosunu ödedi."),
 ("anlatici", "", "Murat bir süre sessiz."),
 ("papa", "In Turkije leen je van familie. Hier ga je naar de bank. Bij de bank weet je waar je staat. Bij familie niet.", "Türkiye'de aileden borç alırsın. Burada bankaya gidersin. Bankada nerede durduğunu bilirsin. Ailede bilmezsin."),
 ("mama", "Maak een betalingsregeling. Zoals de bank. Honderd euro per maand. Dan weet hij waar hij staat. En jij ook.", "Bir ödeme planı yap. Banka gibi. Ayda yüz avro. O zaman o nerede durduğunu bilir. Sen de."),
 ("anlatici", "", "Murat kardeşini geri arıyor. Uzun bir konuşma. Sonunda kardeşi gülüyor."),
 ("papa", "Hij zei: 'Je bent een echte Nederlander geworden.' Ik weet niet of dat een compliment was.", "'Tam bir Hollandalı olmuşsun' dedi. Bunun iltifat mı olduğunu bilmiyorum."),
 ("mama", "Dat was het. Geloof me.", "İltifattı. İnan bana.")]},
354: {"giris": "Akşam yedi. Jeugdjournaal. Bu akşam uzak bir ülkedeki savaşla başlıyor. Deniz ilk kez çok soru soruyor. Murat haberleri çok yüksek açmıştı.",
      "satirlar": [
 ("meneer", "In een land ver weg wordt al maanden gevochten. Veel kinderen zijn met hun ouders gevlucht.", "Çok uzak bir ülkede aylardır savaşılıyor. Pek çok çocuk aileleriyle birlikte kaçtı."),
 ("deniz", "Kan dat hier ook gebeuren?", "Bu burada da olabilir mi?"),
 ("anlatici", "", "Murat ve Elif birbirine bakıyor. Kolay cevap ve doğru cevap aynı değil."),
 ("papa", "Het is ver weg. Nederland is veilig. Er zijn veel landen die elkaar beschermen.", "Çok uzakta. Hollanda güvenli. Birbirini koruyan pek çok ülke var."),
 ("deniz", "Maar die kinderen dachten ook dat ze veilig waren.", "Ama o çocuklar da güvende olduklarını düşünüyordu."),
 ("anlatici", "", "Sessizlik. Elif televizyonu kısıyor. Deniz'in yanına oturuyor."),
 ("mama", "Dat is waar. En je mag bang zijn. Ik zeg niet dat er niks aan de hand is.", "Bu doğru. Ve korkabilirsin. Hiçbir şey yok demiyorum."),
 ("deniz", "Wat moet je doen als je bang bent?", "Korkunca ne yapmak lazım?"),
 ("mama", "Erover praten. Vragen stellen. En kijken wat je kunt doen.", "Konuşmak. Soru sormak. Ve ne yapabileceğine bakmak."),
 ("deniz", "Wat kan ik doen? Ik ben negen.", "Ben ne yapabilirim? Dokuz yaşındayım."),
 ("anlatici", "", "Elif bir an düşünüyor. Sonra gıda bankasını hatırlıyor. Geçen hafta İngilizce konuşan anneyi ve iki çocuğunu."),
 ("mama", "Bij de voedselbank komt een meisje van jouw leeftijd. Ze is gevlucht. Ze spreekt nog geen Nederlands. Ze heeft geen vriendinnen.", "Gıda bankasına senin yaşında bir kız geliyor. Kaçıp gelmiş. Henüz Hollandaca konuşmuyor. Hiç arkadaşı yok."),
 ("deniz", "Ik spreek Engels. Een beetje.", "Ben İngilizce konuşuyorum. Biraz."),
 ("anlatici", "", "Cumartesi. Gıda bankası. Bir köşede iki kız. Biri dokuz, biri on. Ortalarında bir kutu renkli kalem. Az kelime. Çok gülme."),
 ("papa", "Ik had het nieuws te hard aangezet. Ik dacht dat het slecht was dat ze het hoorde.", "Haberleri çok yüksek açmıştım. Duymasının kötü olduğunu düşündüm."),
 ("mama", "Ze moest het horen. Nu is ze niet meer bang. Nu wil ze helpen.", "Duyması gerekiyordu. Şimdi artık korkmuyor. Şimdi yardım etmek istiyor."),
 ("deniz", "Ze heet Mila. Ze vindt mijn tekeningen mooi. Volgende week leer ik haar 'lekker weertje, hè'.", "Adı Mila. Resimlerimi beğeniyor. Gelecek hafta ona 'güzel havacık, değil mi' öğreteceğim.")]},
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
