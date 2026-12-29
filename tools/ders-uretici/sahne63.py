# Sahne, hayal ve kalıplar: 340-344 (aşama 4).
import json, sys
H = {
340: {"het gerucht": "Kahve makinesinin başında iki kişi fısıldaşıyor. Sen yaklaşınca susuyorlar.", "de bron": "Gazetede bir cümle: adını vermek istemeyen bir kaynağa göre. Kim bu kişi?", "nog niet bevestigd": "Ekranın altında kayan yazı: doğrulanmadı. Yine de herkes paylaşıyor."},
341: {"in de studio": "Kırmızı bir ışık yanıyor: yayında. Önünde büyük bir mikrofon. Ağzın kuru.", "de luisteraar": "Arabasında trafikte bekleyen biri radyonun sesini açıyor. Senin sesini duyuyor.", "de podcast": "Kulaklıkta bir ses, yarı hızda, kelime kelime. Sen bisiklette dinliyorsun."},
342: {"de recessie": "Ekranda aşağı inen kırmızı bir çizgi. Sunucunun yüzü ciddi.", "de export": "Limanda üst üste konteynerler. Bir vinç duruyor. Bugün az gemi var.", "herstellen": "Kırmızı çizgi bir yerde duruyor. Sonra yavaşça, çok yavaşça, yukarı."},
343: {"daar zit wat in": "Biri bir fikir söylüyor. Sen başını yavaşça sallıyorsun, düşünerek.", "ik zie het anders": "Masanın etrafında farklı yüzler. Herkes kendi haritasını tutuyor.", "het eens worden": "Uzun bir tartışmadan sonra herkes aynı anda gülüyor. Karar verildi."},
344: {"de huisartsenpost": "Gece yarısı bir bekleme salonu. Floresan ışık. Kucağında havluya sarılı elin.", "hechten": "Uyuşturulmuş bir parmak. Bir iğne, bir iplik. Beş dikiş. Hiçbir şey hissetmiyorsun.", "de triage": "Bir hemşire sana üç soru soruyor ve bir renk yazıyor: sarı. Bekleyeceksin."},
}
K = {
340: [("Is het al bevestigd?", "Doğrulandı mı?"), ("Wacht eerst op de bevestiging!", "Önce doğrulamayı bekle!"), ("Zal ik het Willem gewoon vragen?", "Willem'e düpedüz sorayım mı?"), ("Morgen weten we meer.", "Yarın daha fazlasını bileceğiz."), ("Niet een gerucht doorsturen!", "Söylenti iletme!"), ("Nee, het bedrijf is niet verkocht. Er wordt alleen gepraat.", "Hayır, şirket satılmadı. Sadece konuşuluyor."), ("Ik had het al tegen Elif gezegd voordat het waar was.", "Daha doğru olmadan Elif'e söylemiştim bile."), ("Het was maar een gerucht. Gelukkig!", "Sadece bir söylentiymiş. Çok şükür!")],
341: [("Wie hebben we aan de lijn?", "Hatta kim var?"), ("Spreek iets langzamer, de luisteraars willen je verstaan!", "Biraz daha yavaş konuş, dinleyiciler seni anlamak istiyor!"), ("Zal ik de uitzending terugluisteren?", "Yayını tekrar dinleyeyim mi?"), ("Om acht uur ben je in de studio.", "Saat sekizde stüdyodasın."), ("Niet in de microfoon blazen!", "Mikrofona üfleme!"), ("Nee, het is niet live. Het wordt opgenomen.", "Hayır, canlı değil. Kaydediliyor."), ("Ik had de podcast op halve snelheid gezet.", "Podcast'i yarım hıza almıştım."), ("Een luisteraar belde in om papa te bedanken!", "Bir dinleyici babama teşekkür etmek için aradı!")],
342: [("Komt er een recessie?", "Durgunluk gelecek mi?"), ("Bespaar een beetje, maar raak niet in paniek!", "Biraz tasarruf et ama paniğe kapılma!"), ("Zullen we eerst de cijfers bekijken?", "Önce rakamlara bakalım mı?"), ("Volgend jaar herstelt de economie waarschijnlijk.", "Seneye ekonomi muhtemelen toparlanır."), ("Niet zeggen dat er ontslagen komen!", "İşten çıkarmalar olacak deme!"), ("Nee, er wordt niemand ontslagen. Er komt alleen niemand bij.", "Hayır, kimse kovulmuyor. Sadece kimse eklenmiyor."), ("We hadden te veel op Duitsland gerekend.", "Almanya'ya fazla güvenmiştik."), ("Een nieuw project in Denemarken! We zijn gered!", "Danimarka'da yeni bir proje! Kurtulduk!")],
343: [("Wat vind jij ervan?", "Sen ne düşünüyorsun?"), ("Laat haar eerst uitpraten!", "Önce lafını bitirsin!"), ("Zullen we het een beetje van allebei doen?", "İkisinden de biraz yapalım mı?"), ("Of het lukt, dat valt te bezien.", "Olur mu, orası belli değil."), ("Niet meteen nee zeggen!", "Hemen hayır deme!"), ("Nee, ik zie het anders. Maar ik snap je punt.", "Hayır, ben farklı görüyorum. Ama ne demek istediğini anlıyorum."), ("Ik moet toegeven dat ik het verkeerd had.", "Yanıldığımı kabul etmeliyim."), ("We zijn het eens! Iedereen!", "Anlaştık! Herkes!")],
344: [("Moeten we 112 bellen?", "112'yi aramalı mıyız?"), ("Druk een schone doek op de wond!", "Yaraya temiz bir bez bastır!"), ("Zal ik de huisartsenpost bellen?", "Nöbetçi doktoru arayayım mı?"), ("Het moet waarschijnlijk gehecht worden.", "Muhtemelen dikilmesi gerekecek."), ("Niet zelf rijden met die hand!", "O elle kendin sürme!"), ("Nee, dit is geen levensgevaar. Geen 112.", "Hayır, bu hayati tehlike değil. 112 yok."), ("Ik had het mes niet goed vastgehouden.", "Bıçağı düzgün tutmamıştım."), ("Vijf hechtingen. En ik heb niet eens gehuild.", "Beş dikiş. Ve ağlamadım bile.")],
}
S = {
340: {"giris": "Pazartesi sabahı. Ofiste bir söylenti dolaşıyor: şirket bir Alman firmasına satılacakmış. Murat kahve makinesinin başında duyuyor.",
      "satirlar": [
 ("meneer", "Heb je het gehoord? Het bedrijf zou verkocht worden. Aan een Duits bedrijf.", "Duydun mu? Şirket satılacakmış. Bir Alman şirketine."),
 ("papa", "Wie zegt dat?", "Kim söylüyor?"),
 ("meneer", "Iemand van de administratie. Willem zou het al weken weten.", "Muhasebeden biri. Willem haftalardır biliyormuş."),
 ("anlatici", "", "Öğlene kadar bütün kat biliyor. Sophie Murat'ın masasına geliyor."),
 ("mevrouw", "Klopt het dat er ontslagen komen? Iemand zei dat de helft weg zou moeten.", "İşten çıkarmalar olacağı doğru mu? Biri yarısının gitmesi gerekeceğini söyledi."),
 ("papa", "Ik weet het niet, Sophie.", "Bilmiyorum, Sophie."),
 ("anlatici", "", "Murat telefonunu alıyor. Elif'e bir mesaj yazmaya başlıyor. Sonra duruyor. Mesajı siliyor."),
 ("anlatici", "", "Öğleden sonra. Murat Willem'in kapısını çalıyor."),
 ("papa", "Willem, er gaat een gerucht. Het team is bang. Klopt het?", "Willem, bir söylenti dolaşıyor. Ekip korkuyor. Doğru mu?"),
 ("anlatici", "", "Willem iç çekiyor. Kapıyı kapatıyor."),
 ("baas", "Er is een Duits bedrijf dat interesse heeft. Dat is waar. Maar er is niets beslist. En er komen geen ontslagen. Dat beloof ik.", "İlgilenen bir Alman şirketi var. Bu doğru. Ama hiçbir şey kararlaştırılmadı. Ve işten çıkarma olmayacak. Söz veriyorum."),
 ("papa", "Mag ik dat zeggen?", "Bunu söyleyebilir miyim?"),
 ("baas", "Ik zeg het zelf. Om vier uur. Iedereen.", "Ben kendim söyleyeceğim. Saat dörtte. Herkese."),
 ("anlatici", "", "Akşam. Elif mutfakta. Murat anlatıyor."),
 ("papa", "Om negen uur was het bedrijf verkocht. Om twaalf uur ging de helft eruit. Om vier uur was er niks.", "Saat dokuzda şirket satılmıştı. Saat on ikide yarısı gidiyordu. Saat dörtte hiçbir şey yoktu."),
 ("mama", "En jij hebt het mij niet gestuurd.", "Ve sen bana göndermedin."),
 ("papa", "Bijna. Toen dacht ik aan het nieuws. 'Het bedrijf zou verkocht zijn. Nog niet bevestigd.' Zou. Dat woord is belangrijk.", "Az kalsın. Sonra haberleri düşündüm. 'Şirketin satıldığı iddia ediliyor. Henüz doğrulanmadı.' 'Zou'. O kelime önemli.")]},
341: {"giris": "Yerel bir radyo programı, Hollandaca öğrenen göçmenler hakkında bir dizi yapıyor. Bayan Jansen Murat'ı önermiş. Murat stüdyoya davet edildi.",
      "satirlar": [
 ("anlatici", "", "Sabah sekiz. Küçük bir stüdyo. Kırmızı bir ışık. Murat'ın karşısında sunucu, yanında Bayan Jansen."),
 ("meneer", "Goedemorgen luisteraars. Vandaag twee gasten in de studio. Juf Jansen, taaldocent. En haar oud-cursist Murat.", "Günaydın dinleyiciler. Bugün stüdyoda iki konuk var. Dil öğretmeni Bayan Jansen. Ve eski kursiyeri Murat."),
 ("juf", "Murat kwam vijf jaar geleden bij mij. Hij kon alleen 'dank u wel' zeggen. En 'waar is de wc'.", "Murat beş yıl önce bana geldi. Sadece 'teşekkür ederim' diyebiliyordu. Bir de 'tuvalet nerede'."),
 ("papa", "Dat tweede was het belangrijkst.", "İkincisi en önemlisiydi."),
 ("anlatici", "", "Sunucu gülüyor. Murat'ın elleri artık biraz daha az terli."),
 ("meneer", "Murat, hoe heb jij Nederlands geleerd?", "Murat, Hollandacayı nasıl öğrendin?"),
 ("papa", "Door te luisteren. Elke dag. In de auto, op de fiets. Podcasts op halve snelheid. Eerst begreep ik niks. Na een jaar de helft. Nu bijna alles.", "Dinleyerek. Her gün. Arabada, bisiklette. Yarım hızda podcast'ler. Önce hiçbir şey anlamadım. Bir yıl sonra yarısını. Şimdi neredeyse hepsini."),
 ("meneer", "Op halve snelheid?", "Yarım hızda mı?"),
 ("papa", "Jullie praten heel snel. Vooral op de radio.", "Siz çok hızlı konuşuyorsunuz. Özellikle radyoda."),
 ("anlatici", "", "Evde. Elif, Deniz, Can ve Henk radyonun etrafında. Henk sesi sonuna kadar açmış."),
 ("henk", "Hij praat beter dan de presentator!", "Sunucudan daha iyi konuşuyor!"),
 ("meneer", "We hebben een luisteraar aan de lijn. Mevrouw, u wilde iets zeggen?", "Hatta bir dinleyicimiz var. Hanımefendi, bir şey söylemek istiyordunuz?"),
 ("mevrouw", "Ja. Ik ben Fatima. Ik ben de buurvrouw van Henk. Ik luister nu ook podcasts op halve snelheid. Door Murat.", "Evet. Ben Fatima. Henk'in komşusuyum. Ben de artık yarım hızda podcast dinliyorum. Murat sayesinde."),
 ("anlatici", "", "Stüdyoda Murat bir an konuşamıyor."),
 ("papa", "Fatima... Dank je.", "Fatima... Teşekkür ederim."),
 ("meneer", "Dat was het voor vandaag. Na het nieuws: de verkeersinformatie.", "Bugünlük bu kadar. Haberlerden sonra: trafik bilgileri."),
 ("anlatici", "", "Akşam Deniz yayını tekrar dinliyor. Tam hızda. Sonra yarım hızda. Gülüyor."),
 ("deniz", "Op halve snelheid klink je als opa.", "Yarım hızda dede gibi konuşuyorsun.")]},
342: {"giris": "Haberler durgunluktan bahsediyor. Murat'ın şirketi Almanya'ya çok iş yapıyordu. Almanya'da siparişler düştü. Willem ekip liderlerini topluyor.",
      "satirlar": [
 ("baas", "De export naar Duitsland is met een derde gedaald. We nemen dit jaar niemand nieuw aan.", "Almanya'ya ihracat üçte bir düştü. Bu yıl kimseyi yeni almıyoruz."),
 ("papa", "Mijn team heeft al te veel werk. We hadden twee nieuwe mensen nodig.", "Ekibimin zaten çok işi var. İki yeni kişiye ihtiyacımız vardı."),
 ("baas", "Dat weet ik. Maar als we nu aannemen en volgend jaar krimpt het weer, moet ik mensen ontslaan. Dat wil ik niet.", "Biliyorum. Ama şimdi alırsak ve seneye yine küçülürse, insanları kovmak zorunda kalırım. Bunu istemiyorum."),
 ("anlatici", "", "Murat ekibine söylüyor. Sessizlik. Bram masaya bakıyor."),
 ("meneer", "In twee duizend acht was het ook zo. Toen gingen er twintig mensen weg. Mijn eerste baas ook.", "İki bin sekizde de böyleydi. O zaman yirmi kişi gitti. İlk patronum da."),
 ("mevrouw", "Moeten we bang zijn?", "Korkmalı mıyız?"),
 ("papa", "Nee. Willem heeft beloofd: geen ontslagen. We moeten alleen slimmer werken.", "Hayır. Willem söz verdi: işten çıkarma yok. Sadece daha akıllıca çalışmamız lazım."),
 ("anlatici", "", "Akşam. Elif ve Murat mutfak masasında hesap yapıyor."),
 ("mama", "Het consumentenvertrouwen is laag, zeggen ze. Iedereen houdt zijn geld vast.", "Tüketici güveni düşük diyorlar. Herkes parasını tutuyor."),
 ("papa", "Dan doen wij dat ook. Een beetje. Geen nieuwe auto dit jaar.", "O zaman biz de yapalım. Biraz. Bu yıl yeni araba yok."),
 ("mama", "We hadden geen nieuwe auto gepland.", "Yeni araba planlamamıştık ki."),
 ("papa", "Dan is het makkelijk om te besparen.", "O zaman tasarruf etmek kolay."),
 ("anlatici", "", "Üç ay sonra. Willem'in odası. Willem gülümsüyor, ki bu nadir."),
 ("baas", "Een nieuw project. In Denemarken. Drie bruggen. Ze willen een ingenieur die ervaring heeft met slappe grond.", "Yeni bir proje. Danimarka'da. Üç köprü. Yumuşak zemin deneyimi olan bir mühendis istiyorlar."),
 ("papa", "Slappe grond is mijn specialiteit. Heel Nederland is slappe grond.", "Yumuşak zemin benim uzmanlığım. Bütün Hollanda yumuşak zemin."),
 ("baas", "Dan neem je die twee nieuwe mensen toch aan. Volgende maand.", "O zaman o iki yeni kişiyi yine de alıyorsun. Gelecek ay."),
 ("anlatici", "", "Akşam haberlerinde: ekonomi toparlanıyor gibi görünüyor. Yavaşça. Murat televizyonu kapatıyor. Bugün buna haberlerden ihtiyacı yok.")]},
343: {"giris": "Yaz tatili planı. Aile masada. Herkesin bir fikri var. Elif bir kural koyuyor: herkes konuşur, kimse hemen hayır demez.",
      "satirlar": [
 ("papa", "Ik wil naar Turkije. Naar het dorp. Mijn broer heeft de boerderij net overgenomen.", "Türkiye'ye gitmek istiyorum. Köye. Kardeşim çiftliği daha yeni devraldı."),
 ("deniz", "Ik snap je punt, maar ik zie het anders. Elke zomer Turkije. Ik wil eens kamperen. In Frankrijk.", "Ne demek istediğini anlıyorum ama ben farklı görüyorum. Her yaz Türkiye. Bir kere de kamp yapmak istiyorum. Fransa'da."),
 ("can", "Ik wil naar zee!", "Ben denize gitmek istiyorum!"),
 ("mama", "Op zich zijn dat allemaal goede ideeën.", "Aslında bunların hepsi iyi fikirler."),
 ("papa", "Kamperen? In een tent? Ik heb rugpijn.", "Kamp mı? Çadırda mı? Benim sırtım ağrıyor."),
 ("mama", "Murat. Niet meteen nee zeggen. Dat was de regel.", "Murat. Hemen hayır deme. Kural buydu."),
 ("papa", "... Daar zit wat in. Misschien.", "... Bunda bir şey var. Belki."),
 ("anlatici", "", "Elif bir harita açıyor. Hollanda. Fransa. Türkiye."),
 ("mama", "Aan de ene kant wil opa zijn kleinkinderen zien. Aan de andere kant is Turkije in augustus veertig graden.", "Bir yandan dede torunlarını görmek istiyor. Öte yandan Türkiye ağustosta kırk derece."),
 ("deniz", "En in Frankrijk zijn er bergen. En meren. En croissants.", "Fransa'da da dağlar var. Ve göller. Ve kruvasanlar."),
 ("can", "En zee?", "Ya deniz?"),
 ("deniz", "Ook zee. Aan de andere kant.", "Deniz de var. Öbür tarafta."),
 ("anlatici", "", "Bir saat sürüyor. Sonra Murat bir şey söylüyor."),
 ("papa", "Ik moet toegeven: ik ben moe van het vliegveld. Elk jaar dezelfde rij, dezelfde koffers. Wat als we eerst twee weken kamperen? En dan in de herfst een week naar het dorp? Dan is het niet zo heet.", "Kabul etmeliyim: havaalanından yoruldum. Her yıl aynı kuyruk, aynı valizler. Önce iki hafta kamp yapsak? Sonra sonbaharda bir hafta köye gitsek? O zaman o kadar sıcak olmaz."),
 ("mama", "Daar ben ik het helemaal mee eens.", "Buna tamamen katılıyorum."),
 ("deniz", "Ik ook.", "Ben de."),
 ("can", "Is daar zee?", "Orada deniz var mı?"),
 ("mama", "Of er zee is in de bergen? Dat valt te bezien. Maar er is een meer.", "Dağlarda deniz var mı? Orası belli değil. Ama bir göl var."),
 ("can", "Een meer is een kleine zee. Ik ben het eens!", "Göl küçük bir denizdir. Ben de katılıyorum!")]},
344: {"giris": "Cumartesi gecesi, saat on bir. Murat misafirler için soğan doğruyor. Bıçak kayıyor. Çok kan var.",
      "satirlar": [
 ("papa", "Au! Elif! Elif, kom eens!", "Ah! Elif! Elif, gel buraya!"),
 ("anlatici", "", "Elif mutfağa koşuyor. Murat'ın elinde bir havlu. Havlu kırmızı."),
 ("mama", "Druk erop. Hard. Laat zien.", "Bastır. Sıkıca. Göster."),
 ("anlatici", "", "Başparmak ile işaret parmağı arasında derin bir kesik."),
 ("papa", "Moeten we 112 bellen?", "112'yi aramalı mıyız?"),
 ("mama", "Nee. Dit is geen levensgevaar. Maar het moet gehecht worden. Ik bel de huisartsenpost.", "Hayır. Bu hayati tehlike değil. Ama dikilmesi lazım. Nöbetçi doktoru arıyorum."),
 ("anlatici", "", "Telefon. Birkaç soru. Ne kadar derin, kanama duruyor mu, parmaklarını oynatabiliyor mu."),
 ("mama", "We mogen komen. Over een half uur.", "Gelebiliriz. Yarım saat sonra."),
 ("papa", "Ik rij.", "Ben sürerim."),
 ("mama", "Met die hand? Nee. Ik rij. Ik heb tenslotte een rijbewijs.", "O elle mi? Hayır. Ben sürüyorum. Ne de olsa ehliyetim var."),
 ("anlatici", "", "Elif sürüyor. Yavaş, dikkatli, ayna, sinyal. Murat yan koltukta, elinde havlu."),
 ("papa", "Je rijdt heel goed.", "Çok iyi sürüyorsun."),
 ("mama", "Ik weet het. Niet praten, ik concentreer me.", "Biliyorum. Konuşma, odaklanıyorum."),
 ("anlatici", "", "Nöbetçi doktor. Bekleme salonu. Bir çocuk ateşli, bir adam bileği şişmiş. Bir hemşire Murat'a bakıyor."),
 ("mevrouw", "Triage: geel. U moet even wachten. De dokter heeft eerst het kindje met koorts.", "Triyaj: sarı. Biraz beklemeniz lazım. Doktor önce ateşli çocuğa bakacak."),
 ("anlatici", "", "Kırk dakika sonra. Bir doktor. Bir iğne, uyuşturma. Sonra beş dikiş."),
 ("mevrouw", "Tien dagen droog houden. Geen uien snijden.", "On gün kuru tutun. Soğan doğramak yok."),
 ("papa", "Hoorde je dat, Elif? Dokter zegt: geen uien. Tien dagen.", "Duydun mu, Elif? Doktor diyor ki: soğan yok. On gün."),
 ("mama", "Dan kook jij tien dagen niet. En doe je tien dagen de afwas niet. Wat een geluk heb jij.", "O zaman on gün yemek yapmıyorsun. Ve on gün bulaşık yıkamıyorsun. Ne şanslısın."),
 ("anlatici", "", "Eve dönüş. Gece yarısı. Misafirler çoktan gitmiş. Masada bir not: 'Beterschap! We hebben de soep zelf afgemaakt.'")]},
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
