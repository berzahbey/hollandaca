# Sahne, hayal ve kalıplar: 410-414 (aşama 4).
import json, sys
H = {
410: {"de dienstplicht": "Elli yıl önceki siyah beyaz bir fotoğraf. Kısacık saçlı, üniformalı, çok genç bir adam.", "de spanning": "Bir haber spikeri. Arkasında bir harita. Kırmızı oklar.", "de oefening": "Öğlen on iki. Bütün şehrin üstünde uzun, dalgalanan bir siren. Kimse başını kaldırmıyor."},
411: {"de echo": "Karanlık bir ekran. Gri bir leke. İçinde hızlı hızlı atan küçük bir nokta.", "beschuit met muisjes": "Yuvarlak bir peksimet. Tereyağı. Üstünde pembe ve beyaz anasonlu şekerler.", "de kraamzorg": "Yeni doğmuş bir bebeğin olduğu bir ev. Kapıda önlüklü, güler yüzlü bir kadın."},
412: {"best": "Biri yemeğini tadıyor. Başını hafifçe sallıyor. Hollanda usulü en büyük iltifat.", "ontzettend": "Kollarını iki yana açıp kocaman bir şey anlatan biri.", "helemaal niet": "Bir çocuk başını hızlı hızlı iki yana sallıyor. Hiç. Asla."},
413: {"de houdbaarheidsdatum": "Bir yoğurt kabının kenarında küçük rakamlar. Dünün tarihi.", "het keurmerk": "Bir et paketinin üstünde küçük yeşil bir damga.", "de voedselverspilling": "Bir marketin arkasında bir çöp konteyneri. İçinde hâlâ iyi görünen ekmekler."},
414: {"Geachte heer/mevrouw": "Beyaz bir zarf. Belediyenin logosu. Her kelime ütülenmiş gibi.", "Hoi": "Bir arkadaşın mesajı. Bir el sallama emojisi.", "de toon": "Aynı cümle iki kez söyleniyor. Bir kere gülümseyerek, bir kere kaşları çatık."},
}
K = {
410: [("Komt er oorlog?", "Savaş çıkacak mı?"), ("Kijk niet de hele dag naar het nieuws!", "Bütün gün haberlere bakma!"), ("Zullen we het journaal samen kijken?", "Haberleri birlikte izleyelim mi?"), ("Volgend jaar gaat er meer geld naar defensie.", "Seneye savunmaya daha fazla para gidecek."), ("Niet bang worden van het luchtalarm! Het is een oefening!", "Hava saldırısı sireninden korkma! Bu bir tatbikat!"), ("Nee, er is in Nederland geen dienstplicht meer. Al sinds negentienzesennegentig niet.", "Hayır, Hollanda'da artık zorunlu askerlik yok. Bin dokuz yüz doksan altıdan beri yok."), ("Ik had gedacht dat het echt was.", "Gerçek olduğunu sanmıştım."), ("Hij was rustig! Hij wist dat het een oefening was!", "Sakindi! Tatbikat olduğunu biliyordu!")],
411: [("Wanneer ben je uitgerekend?", "Doğum ne zaman bekleniyor?"), ("Ga eerst naar de verloskundige!", "Önce ebeye git!"), ("Zal ik meegaan naar de echo?", "Ultrasona seninle geleyim mi?"), ("Na de geboorte komt de kraamzorg een week.", "Doğumdan sonra lohusa bakımı bir hafta gelir."), ("Niet te veel tegelijk op kraamvisite!", "Lohusa ziyaretine aynı anda çok kişi gitme!"), ("Nee, in Nederland bevallen veel vrouwen thuis. Dat is normaal.", "Hayır, Hollanda'da birçok kadın evde doğurur. Bu normal."), ("We hadden het hartje nog nooit gehoord.", "Kalbini daha hiç duymamıştık."), ("Het hartje klopt! Heel snel!", "Kalbi atıyor! Çok hızlı!")],
412: [("Hoe vond je het eten?", "Yemeği nasıl buldun?"), ("Zeg eens eerlijk wat je ervan vindt!", "Dürüstçe ne düşündüğünü söyle!"), ("Zal ik nog een stuk voor je snijden?", "Sana bir parça daha keseyim mi?"), ("Ik denk dat het behoorlijk moeilijk wordt.", "Bence epey zor olacak."), ("Niet 'best' verkeerd begrijpen!", "'Best'i yanlış anlama!"), ("Nee, het was helemaal niet slecht. Het was ontzettend lekker.", "Hayır, hiç de kötü değildi. Müthiş lezzetliydi."), ("Ik had gedacht dat hij het niet lekker vond.", "Beğenmediğini sanmıştım."), ("Best lekker! Van een Nederlander! Dat is een tien!", "Gayet lezzetli! Bir Hollandalıdan! Bu on numara!")],
413: [("Is dit vlees halal?", "Bu et helal mi?"), ("Kijk eerst naar het keurmerk!", "Önce etikete bak!"), ("Zullen we vanavond vegetarisch eten?", "Bu akşam vejetaryen yiyelim mi?"), ("Morgen is deze yoghurt over de datum.", "Yarın bu yoğurdun tarihi geçecek."), ("Niet weggooien! Eerst ruiken!", "Atma! Önce kokla!"), ("Nee, 'ten minste houdbaar tot' betekent niet dat het daarna slecht is.", "Hayır, 'en az şu tarihe kadar dayanıklı' sonra bozuk demek değil."), ("Ik had alles weggegooid wat over de datum was.", "Tarihi geçen her şeyi atmıştım."), ("Een hele week niks weggegooid!", "Koca bir hafta hiçbir şey atmadık!")],
414: [("Schrijf je 'u' of 'je'?", "'U' mu yazıyorsun, 'je' mi?"), ("Begin met 'Geachte'!", "'Geachte' ile başla!"), ("Zal ik je mail even lezen?", "Mailini bir okuyayım mı?"), ("Als je de persoon niet kent, schrijf je formeel.", "Kişiyi tanımıyorsan resmi yazarsın."), ("Niet 'Hoi' schrijven naar de gemeente!", "Belediyeye 'Hoi' yazma!"), ("Nee, 'Groetjes' is niet onbeleefd. Maar wel voor vrienden.", "Hayır, 'Groetjes' kaba değil. Ama arkadaşlar için."), ("Ik had 'Doei' geschreven aan de directeur.", "Müdüre 'Doei' yazmıştım."), ("Ze antwoordde binnen een uur! Heel vriendelijk!", "Bir saat içinde cevap verdi! Çok nazik!")],
}
S = {
410: {"giris": "Ayın ilk pazartesisi. Saat on iki. Elif'in okulunda teneffüs. Bütün şehirde siren çalıyor. Hollandalı çocuklar oynamaya devam ediyor. Ama yeni gelen bir çocuk, Amir, yere çömeliyor.",
      "satirlar": [
 ("anlatici", "", "Amir başını kollarının arasına alıyor. Titriyor. Elif koşarak yanına gidiyor. Diz çöküyor."),
 ("mama", "Amir. Kijk naar mij. Het is een oefening. Elke maand. Er komt niks.", "Amir. Bana bak. Bu bir tatbikat. Her ay. Hiçbir şey gelmiyor."),
 ("anlatici", "", "Siren bir buçuk dakika sürüyor. Elif Amir'in elini tutuyor. Sayıyor. Hollandaca. Yavaşça. Siren duruyor."),
 ("mama", "Klaar. Hoor je? Stil. Volgende maand weer. En jij weet het dan.", "Bitti. Duyuyor musun? Sessiz. Gelecek ay yine. Ve sen o zaman biliyor olacaksın."),
 ("anlatici", "", "Akşam. Elif Murat'a anlatıyor. Deniz dinliyor. Haberlerde NATO, bütçe, gerginlik."),
 ("deniz", "Komt er oorlog? Hier?", "Savaş çıkacak mı? Burada?"),
 ("papa", "Er is spanning in de wereld. Maar Nederland is veilig. Daarom zijn er de NAVO en het leger.", "Dünyada gerginlik var. Ama Hollanda güvende. NATO ve ordu bu yüzden var."),
 ("deniz", "Moet jij dan in het leger?", "O zaman sen orduya mı gideceksin?"),
 ("papa", "Ik heb mijn dienstplicht al gedaan. In Turkije. Vijftien maanden. Lang geleden.", "Askerliğimi çoktan yaptım. Türkiye'de. On beş ay. Uzun zaman önce."),
 ("anlatici", "", "Ertesi gün. Henk'in mutfağı. Murat Deniz'in sorusunu anlatıyor. Henk eski bir fotoğraf çıkarıyor. Siyah beyaz. Kısacık saçlı bir genç adam."),
 ("henk", "Achttien maanden. Negentienvijfenzestig. Toen moest iedereen. Ik was negentien.", "On sekiz ay. Bin dokuz yüz altmış beş. O zaman herkes zorundaydı. On dokuz yaşındaydım."),
 ("papa", "Was je bang?", "Korkuyor muydun?"),
 ("henk", "Nee. Ik verveelde me. Achttien maanden poetsen. Daarna ging ik snel terug naar zee.", "Hayır. Sıkılıyordum. On sekiz ay temizlik. Sonra hemen denize geri döndüm."),
 ("anlatici", "", "Murat gülüyor. Henk ciddileşiyor."),
 ("henk", "Mijn vader was wel bang. Hij kende de oorlog. Echte oorlog. Hij zei altijd: wees blij met elke saaie dag.", "Babam korkuyordu ama. Savaşı biliyordu. Gerçek savaşı. Hep derdi ki: her sıkıcı güne şükret."),
 ("anlatici", "", "Bir ay sonra. Ayın ilk pazartesisi. Saat on iki. Siren. Elif teneffüs bahçesine bakıyor. Amir oynuyor. Bir an duruyor. Sonra Elif'e bakıyor. Ve top oynamaya devam ediyor.")]},
411: {"giris": "Teyze hamile, doğum nisanda bekleniyor. Bugün ebede ultrason var. Kees işten çıkamadı. Elif onunla gidiyor. Teyze biraz korkuyor.",
      "satirlar": [
 ("tante", "Ik ben achtendertig. De verloskundige zei vorige keer: alles is goed. Maar ik geloof het pas als ik het zie.", "Otuz sekiz yaşındayım. Ebe geçen sefer her şey iyi dedi. Ama görmeden inanmıyorum."),
 ("anlatici", "", "Küçük bir oda. Karanlık bir ekran. Ebe jeli sürüyor. Gri bir leke. Sonra bir ses. Hızlı. Çok hızlı."),
 ("mevrouw", "Hoor je dat? Dat is het hartje. Honderdveertig slagen per minuut. Precies goed.", "Duyuyor musun? Bu kalbi. Dakikada yüz kırk atış. Tam olması gerektiği gibi."),
 ("anlatici", "", "Teyze bir şey söyleyemiyor. Elif onun elini sıkıyor. İkisi de ağlıyor."),
 ("mevrouw", "Wilt u weten of het een jongen of een meisje is?", "Oğlan mı kız mı bilmek ister misiniz?"),
 ("tante", "Nee. Kees en ik willen een verrassing.", "Hayır. Kees ile ben sürpriz istiyoruz."),
 ("mevrouw", "Dan nog iets anders. Wilt u thuis bevallen of in het ziekenhuis?", "O zaman başka bir şey. Evde mi doğurmak istersiniz, hastanede mi?"),
 ("anlatici", "", "Akşam. Rotterdam. Anneanne telefonda. Elif hoparlörü açmış."),
 ("oma", "Thuis bevallen? Is ze gek geworden? We zijn niet in het dorp van vijftig jaar geleden!", "Evde doğurmak mı? Aklını mı kaçırdı? Elli yıl önceki köyde değiliz!"),
 ("mama", "In Nederland is dat normaal, mam. Maar ze kiest het ziekenhuis. En daarna komt er een week kraamzorg.", "Hollanda'da bu normal, anne. Ama hastaneyi seçiyor. Sonra bir hafta lohusa bakımı geliyor."),
 ("oma", "Kraamzorg? Een vreemde vrouw in huis? Daar is de familie voor.", "Lohusa bakımı mı? Evde yabancı bir kadın mı? Aile bunun için var."),
 ("mama", "De kraamzorg helpt met borstvoeding, wegen, slapen. En de familie brengt soep.", "Lohusa bakımı emzirmede, tartmada, uykuda yardım ediyor. Aile de çorba getiriyor."),
 ("oma", "Ik breng soep. Elke dag.", "Ben çorba getiririm. Her gün."),
 ("mama", "Niet elke dag, mam. Kraamvisite is kort. En niet met z'n twaalven tegelijk.", "Her gün değil, anne. Lohusa ziyareti kısa olur. Ve on iki kişi aynı anda değil."),
 ("oma", "Wat eten ze daar dan, op kraamvisite?", "Peki orada lohusa ziyaretinde ne yiyorlar?"),
 ("mama", "Beschuit met muisjes.", "Anasonlu şekerli peksimet."),
 ("anlatici", "", "Telefonda uzun bir sessizlik."),
 ("oma", "Ik breng soep.", "Ben çorba getiririm.")]},
412: {"giris": "Murat işe Türk yemeği getiriyor. Kendi yaptığı mercimek köftesi ve börek. Bütün ekip deniyor. Bram tadıyor. Ve sadece iki kelime söylüyor.",
      "satirlar": [
 ("meneer", "Best lekker.", "Gayet lezzetli."),
 ("anlatici", "", "Murat'ın yüzü düşüyor. Best? Sadece best? Üç saat uğraştı."),
 ("papa", "Best? Vind je het niet echt lekker?", "Best mi? Gerçekten beğenmedin mi?"),
 ("meneer", "Wat? Nee! Ik zei toch: best lekker!", "Ne? Hayır! Söyledim ya: gayet lezzetli!"),
 ("anlatici", "", "Bram üçüncü köfteyi alıyor. Sonra dördüncüyü. Sophie gülüyor. Murat'ı bir kenara çekiyor."),
 ("mevrouw", "Murat. Bram is Limburger. Als een Limburger 'best lekker' zegt, is het ontzettend lekker. Hij zegt nooit meer dan dat.", "Murat. Bram Limburglu. Bir Limburglu 'best lekker' diyorsa bu müthiş lezzetli demek. Bundan fazlasını asla söylemez."),
 ("papa", "En als het echt slecht is?", "Peki gerçekten kötüyse?"),
 ("mevrouw", "Dan zegt hij: 'Het is nogal apart.' Of: 'Interessant.' Dan moet je je zorgen maken.", "O zaman 'biraz farklı' der. Ya da 'ilginç.' O zaman endişelenmen lazım."),
 ("anlatici", "", "Willem geliyor. Bir börek alıyor. Çiğniyor. Düşünüyor."),
 ("baas", "Hm. Behoorlijk goed. Vrij zout misschien. Maar behoorlijk goed.", "Hm. Epey iyi. Biraz tuzlu belki. Ama epey iyi."),
 ("anlatici", "", "Murat Sophie'ye bakıyor. Sophie başparmağını kaldırıyor."),
 ("mevrouw", "Behoorlijk goed van Willem. Dat is een promotie.", "Willem'den epey iyi. Bu bir terfi."),
 ("anlatici", "", "Akşam. Evde. Elif Murat'ın yaptığı çorbayı tadıyor."),
 ("mama", "Best lekker.", "Gayet lezzetli."),
 ("papa", "Elif. Jij bent geen Limburger.", "Elif. Sen Limburglu değilsin."),
 ("mama", "Nee. Daarom zeg ik het eerlijk. Een beetje te zout.", "Hayır. O yüzden dürüstçe söylüyorum. Biraz fazla tuzlu."),
 ("papa", "Dat zei Willem ook!", "Willem de öyle dedi!"),
 ("mama", "Dan heb je twee eerlijke mensen. Dat is ontzettend veel.", "O zaman iki dürüst insanın var. Bu müthiş fazla.")]},
413: {"giris": "Cuma. Deniz'in arkadaşı Lotte yatıya kalıyor. Lotte vejetaryen. Elif ve Deniz markette. Ve Elif bugün gıda bankasında bir şey öğrendi.",
      "satirlar": [
 ("deniz", "Lotte eet geen vlees. Wat maken we dan?", "Lotte et yemiyor. O zaman ne yapacağız?"),
 ("mama", "Mercimek. Linzensoep. Dat is al vegetarisch. Al duizend jaar.", "Mercimek. Mercimek çorbası. O zaten vejetaryen. Bin yıldır."),
 ("anlatici", "", "Et reyonu. Elif bir paket alıyor. Deniz arkasını çeviriyor."),
 ("deniz", "Waarom kijk je altijd zo lang naar het vlees?", "Neden ete hep bu kadar uzun bakıyorsun?"),
 ("mama", "Ik zoek het keurmerk. Halal. Hier staat het niet op. Dan halen we het bij de Turkse slager. Zoals altijd.", "Etiketi arıyorum. Helal. Burada yok. O zaman Türk kasaptan alırız. Her zamanki gibi."),
 ("anlatici", "", "Süt reyonu. Elif bir yoğurdu alıyor. İndirimli. Yarın tarihi geçiyor. Sepete koyuyor."),
 ("deniz", "Mama! Die is morgen over de datum!", "Anne! Bunun yarın tarihi geçiyor!"),
 ("mama", "Lees wat er staat. 'Ten minste houdbaar tot.' Ten minste. Daarna is het nog goed. Ruiken, proeven, eten.", "Ne yazdığını oku. 'En az şu tarihe kadar dayanıklı.' En az. Sonra da hâlâ iyi. Kokla, tat, ye."),
 ("deniz", "Wie zegt dat?", "Kim diyor bunu?"),
 ("mama", "De voedselbank. Vandaag kregen we vijfhonderd kilo van een supermarkt. Allemaal over de datum. Allemaal goed.", "Gıda bankası. Bugün bir marketten beş yüz kilo geldi. Hepsinin tarihi geçmiş. Hepsi iyi."),
 ("anlatici", "", "Akşam. Lotte masada. Mercimek çorbası. Limon. Kırmızı biber. Lotte iki tabak yiyor."),
 ("sanne", "Dit is het lekkerste vegetarische eten ooit. Mijn moeder koopt altijd vleesvervangers. Die smaken naar karton.", "Bu gelmiş geçmiş en lezzetli vejetaryen yemek. Annem hep et ikamesi alıyor. Karton tadında."),
 ("deniz", "Dit is gewoon Turks eten. Wij eten het al heel lang. Wij wisten niet dat het vegetarisch was.", "Bu sadece Türk yemeği. Biz uzun zamandır yiyoruz. Vejetaryen olduğunu bilmiyorduk."),
 ("anlatici", "", "Elif buzdolabını açıyor. İndirimli yoğurt. Tarihi geçti bugün. Kokluyor. Tadıyor. Kâselere koyuyor. Üstüne bal."),
 ("sanne", "Mag ik nog een beetje?", "Biraz daha alabilir miyim?"),
 ("mama", "Natuurlijk. Hij is ten minste houdbaar tot gisteren.", "Tabii. En az düne kadar dayanıklı."),
 ("anlatici", "", "Lotte kaşığını bırakıyor. Deniz gülüyor. Lotte de. Sonra yemeye devam ediyor.")]},
414: {"giris": "Murat belediyeye bir mail atmış. Park izni için. Cevap gelmiyor. İki hafta. Elif mailine bakıyor. İlk kelimesi: Hoi.",
      "satirlar": [
 ("mama", "'Hoi, ik wil graag een parkeervergunning. Groetjes, Murat.' Murat! Aan de gemeente!", "'Selam, park izni istiyorum. Sevgiler, Murat.' Murat! Belediyeye!"),
 ("papa", "Wat is het probleem? Nederlanders zijn toch informeel? Mijn baas zegt ook 'hoi'.", "Sorun ne? Hollandalılar samimi değil mi? Patronum da 'hoi' diyor."),
 ("mama", "Je baas kent je. De gemeente niet. Als je iemand niet kent, schrijf je formeel. 'Geachte heer of mevrouw.' En aan het eind: 'Met vriendelijke groet.'", "Patronun seni tanıyor. Belediye tanımıyor. Birini tanımıyorsan resmi yazarsın. 'Sayın bay veya bayan.' Ve sonunda: 'Saygılarımla.'"),
 ("anlatici", "", "Murat maili yeniden yazıyor. Resmi. Tam cümleler. Ertesi gün bir cevap. Kibar. Bir form. Bir tarih."),
 ("papa", "Eén dag! Twee weken niks, en nu één dag!", "Bir gün! İki hafta hiçbir şey, şimdi bir gün!"),
 ("anlatici", "", "O akşam Deniz mutfağa geliyor. Yüzü kırmızı."),
 ("deniz", "Ik heb de directeur gemaild. Over het schoolkamp. Ik schreef: 'Hoi! Doei! Groetjes, Deniz.'", "Müdüre mail attım. Okul kampı hakkında. Şöyle yazdım: 'Selam! Görüşürüz! Sevgiler, Deniz.'"),
 ("mama", "En?", "Ee?"),
 ("deniz", "Ze antwoordde: 'Beste Deniz. Bedankt voor je bericht.' Beste. Niet Hoi. Ik voel me heel dom.", "Cevap verdi: 'Sevgili Deniz. Mesajın için teşekkürler.' Sevgili. Selam değil. Kendimi çok aptal hissediyorum."),
 ("papa", "Welkom in de club.", "Kulübe hoş geldin."),
 ("anlatici", "", "Telefon titriyor. Aile grubu. Dededen bir mesaj."),
 ("mama", "'Geachte familie. Hierbij deel ik u mede dat ik morgen om vijftien uur in Utrecht arriveer. Met vriendelijke groet, Ahmet.'", "'Sayın aile. İşbu mesajla yarın saat on beşte Utrecht'e varacağımı bildiririm. Saygılarımla, Ahmet.'"),
 ("anlatici", "", "Deniz kahkaha atıyor. Murat da. Elif de, ama sessizce."),
 ("deniz", "Opa is precies het andersom. Hij schrijft naar zijn familie alsof het de gemeente is.", "Dede tam tersi. Ailesine belediyeye yazıyormuş gibi yazıyor."),
 ("mama", "Schrijf hem terug. Informeel. Leer het hem.", "Ona cevap yaz. Samimi. Öğret ona."),
 ("deniz", "'Hoi opa! Leuk! Tot morgen! Groetjes, Deniz.'", "'Selam dede! Süper! Yarın görüşürüz! Sevgiler, Deniz.'"),
 ("anlatici", "", "Bir dakika sonra. Dededen cevap."),
 ("mama", "'Geachte Deniz. Hoi. Met vriendelijke groetjes, opa.'", "'Sayın Deniz. Selam. Saygılı sevgilerimle, deden.'")]},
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
