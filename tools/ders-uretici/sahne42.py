# Sahne, hayal ve kalıplar: 240-244 (aşama 2, kısa satırlar).
import json, sys
H = {
240: {"schrikken": "Biri arkandan birden 'böö' diyor. Kalbin ağzına geliyor.", "trots": "Göğsün kabarıyor. Yüzünde kocaman bir gülümseme. Herkes sana bakıyor.", "jaloers": "Herkes bebeğin etrafında. Kimse sana bakmıyor. İçinde bir şey sıkışıyor."},
241: {"het deeg": "Ellerin hamurun içinde. Yumuşak, yapışkan, ılık.", "roeren": "Tahta kaşık kâsede dönüyor. Un ve yumurta birbirine karışıyor.", "de oven": "Fırının camından bakıyorsun. Kurabiyeler yavaş yavaş kabarıyor, altın rengi oluyor."},
242: {"klimmen": "Ellerin ipi kavrıyor. Ayakların itiyor. Yukarı, biraz daha yukarı.", "glijden": "Kaydıraktan aşağı uçuyorsun. Rüzgâr yüzünde. Kahkahan arkanda kalıyor.", "de gymzaal": "Yüksek tavan, kalın minderler, ter ve lastik ayakkabı kokusu."},
243: {"het lukt niet": "Bisiklet sallanıyor. Ayağın yere değiyor. Yine. Yine.", "het is gelukt": "Kimse tutmuyor. Bisiklet dümdüz gidiyor. Rüzgâr kulaklarında.", "proberen": "Dizinde yara bandı. Gözlerinde kararlılık. Bir kez daha binmeye hazırsın."},
244: {"het Suikerfeest": "Sabah erkenden yeni elbiseler, şeker kâseleri, kapı kapı ziyaretler.", "de hand kussen": "Dedenin buruşuk elini öpüp alnına koyuyorsun. Avucuna bir şey sıkıştırıyor.", "het snoepgoed": "Kâse kâse lokum, akide şekeri, çikolata. Cepler doluyor."},
}
K = {
240: [("Ben je geschrokken?", "Korktun mu?"), ("Niet zo verlegen, zeg eens hallo!", "Bu kadar utanma, bir merhaba de!"), ("Zullen we de baby samen vasthouden?", "Bebeği birlikte tutalım mı?"), ("Straks ben je niet meer zenuwachtig.", "Birazdan artık heyecanlı olmayacaksın."), ("Laat me niet zo schrikken!", "Beni böyle korkutma!"), ("Nee, ik ben niet jaloers.", "Hayır, kıskanmıyorum."), ("Ik schrok me rot.", "Ödüm koptu."), ("Ik ben zo trots op je!", "Seninle çok gurur duyuyorum!")],
241: [("Mag ik helpen?", "Yardım edebilir miyim?"), ("Roer maar goed!", "İyice karıştır!"), ("Zullen we koekjes bakken?", "Kurabiye yapalım mı?"), ("Straks gaan ze in de oven.", "Birazdan fırına girecekler."), ("Niet aan de oven komen! Heet!", "Fırına dokunma! Sıcak!"), ("Nee, eerst het meel. Dan de eieren.", "Hayır, önce un. Sonra yumurtalar."), ("Ik had suiker en zout verwisseld.", "Şekerle tuzu karıştırmıştım."), ("Lekker! Zelf gebakken!", "Nefis! Kendimiz yaptık!")],
242: [("Hoe hoog kun je springen?", "Ne kadar yükseğe zıplayabilirsin?"), ("Klim maar naar boven!", "Hadi yukarı tırman!"), ("Zullen we een wedstrijdje rennen?", "Koşu yarışı yapalım mı?"), ("Straks gaan we naar de gymzaal.", "Birazdan spor salonuna gideceğiz."), ("Niet duwen op de glijbaan!", "Kaydırakta itme!"), ("Nee, ik ben niet gevallen. Ik ging zitten.", "Hayır, düşmedim. Oturdum."), ("Ik was uitgegleden.", "Kaymıştım."), ("Ik ben bovenaan! Helemaal boven!", "En tepedeyim! Ta yukarıda!")],
243: [("Kun je me helpen?", "Bana yardım edebilir misin?"), ("Probeer het nog een keer!", "Bir kez daha dene!"), ("Zal ik je vasthouden?", "Seni tutayım mı?"), ("Straks lukt het wel.", "Birazdan olur."), ("Niet opgeven!", "Vazgeçme!"), ("Nee, het is niet moeilijk. Het is makkelijk.", "Hayır, zor değil. Kolay."), ("Het lukte gisteren niet.", "Dün olmadı."), ("Het is gelukt!", "Başardım!")],
244: [("Wanneer is het Suikerfeest?", "Şeker Bayramı ne zaman?"), ("Kus opa's hand!", "Dedenin elini öp!"), ("Zullen we bij Henk op bezoek gaan?", "Henk'e ziyarete gidelim mi?"), ("Morgen is het feest.", "Yarın bayram."), ("Niet al het snoepgoed in één keer!", "Bütün şekerleri bir kerede yeme!"), ("Nee, kinderen hoeven niet te vasten.", "Hayır, çocukların oruç tutması gerekmez."), ("Ik had mijn nieuwe kleren vies gemaakt.", "Yeni elbiselerimi kirletmiştim."), ("Fijn feest!", "İyi bayramlar!")],
}
S = {
240: {"giris": "Henk'in kızı yeni doğan bebeğiyle ziyarete geliyor. Herkes bebeğin etrafında. Can kenarda duruyor.",
      "satirlar": [
 ("henk", "Kijk, Can. Dit is mijn kleindochter.", "Bak, Can. Bu benim torunum."),
 ("can", "Ze is klein.", "Küçük."),
 ("anlatici", "", "Henk bebeği öpüyor. Elif bebeği kucağına alıyor. Deniz bebeği seviyor. Can'a kimse bakmıyor."),
 ("can", "Ik kan op één been staan.", "Tek ayak üstünde durabiliyorum."),
 ("anlatici", "", "Kimse duymuyor. Bebek hapşırıyor. Herkes 'ahh' diyor."),
 ("deniz", "Jij bent jaloers.", "Sen kıskanıyorsun."),
 ("can", "Nee. Ik ben niet jaloers.", "Hayır. Kıskanmıyorum."),
 ("anlatici", "", "Henk Can'ın yanına çömeliyor."),
 ("henk", "Can, wil jij haar vasthouden? Jij bent nu een grote jongen.", "Can, onu tutmak ister misin? Artık büyük bir çocuksun."),
 ("can", "Ik? Echt?", "Ben mi? Gerçekten mi?"),
 ("anlatici", "", "Can kanepeye oturuyor. Henk bebeği dikkatle kucağına koyuyor. Bebek Can'ın parmağını tutuyor."),
 ("can", "Ze houdt mijn vinger vast.", "Parmağımı tutuyor."),
 ("mama", "Ze vindt je lief.", "Seni seviyor."),
 ("anlatici", "", "Bebek birden ağlamaya başlıyor. Can irkiliyor."),
 ("can", "Ik schrok!", "Korktum!"),
 ("mevrouw", "Zij ook. Maar je deed het heel goed.", "O da. Ama çok iyi yaptın."),
 ("can", "Ik ben een grote jongen. Ik ben trots.", "Ben büyük bir çocuğum. Gurur duyuyorum.")]},
241: {"giris": "Yağmurlu bir öğleden sonra. Elif, Deniz ve Can kurabiye yapıyor. Murat sadece tadına bakmak istiyor.",
      "satirlar": [
 ("mama", "Eerst het meel in de kom.", "Önce un kâseye."),
 ("can", "Ik! Ik doe het!", "Ben! Ben yaparım!"),
 ("anlatici", "", "Can unu döküyor. Kâseye biraz. Masaya çok. Kendi saçına da."),
 ("deniz", "Je bent wit. Net een spook.", "Bembeyaz oldun. Tıpkı bir hayalet."),
 ("mama", "Nu de eieren. En de suiker.", "Şimdi yumurtalar. Ve şeker."),
 ("deniz", "Ik doe de suiker.", "Şekeri ben koyarım."),
 ("anlatici", "", "Deniz beyaz bir kavanozdan iki kaşık koyuyor. Can karıştırıyor. Uzun uzun."),
 ("can", "Ik roer! Kijk hoe goed ik roer!", "Karıştırıyorum! Bak ne güzel karıştırıyorum!"),
 ("anlatici", "", "Hamur. Küçük toplar. Fırın. On beş dakika. Bütün ev kokuyor."),
 ("papa", "Wat ruikt het hier lekker. Mag ik er één?", "Burası ne güzel kokuyor. Bir tane alabilir miyim?"),
 ("mama", "Pas op, heet.", "Dikkat, sıcak."),
 ("anlatici", "", "Murat bir ısırık alıyor. Yüzü donuyor. Gülümsemeye çalışıyor."),
 ("papa", "Heel... bijzonder.", "Çok... ilginç."),
 ("anlatici", "", "Elif de tadıyor. Sonra beyaz kavanoza bakıyor."),
 ("mama", "Deniz. Dit is geen suiker. Dit is zout.", "Deniz. Bu şeker değil. Bu tuz."),
 ("deniz", "Oeps.", "Eyvah."),
 ("can", "Max vindt ze wel lekker.", "Max ama seviyor.")]},
242: {"giris": "Can'ın okulunda veli günü. Spor salonunda gösteri var. Murat ve Elif izliyor. Can ipe tırmanmak istiyor.",
      "satirlar": [
 ("juf", "Eerst rennen. Een rondje door de gymzaal.", "Önce koşu. Spor salonunda bir tur."),
 ("anlatici", "", "Çocuklar koşuyor. Can en önde. Sonra ayakkabısı çıkıyor. En arkada."),
 ("juf", "Nu springen. Over de bank.", "Şimdi zıplama. Bankın üstünden."),
 ("can", "Kijk, papa! Ik spring!", "Bak, baba! Zıplıyorum!"),
 ("anlatici", "", "Can zıplıyor. Bankın üstüne düşüyor. Kalkıyor. Gülümsüyor."),
 ("papa", "Goed zo! Opstaan!", "Aferin! Kalk!"),
 ("juf", "En nu het touw. Wie durft er te klimmen?", "Ve şimdi ip. Kim tırmanmaya cesaret ediyor?"),
 ("anlatici", "", "Kimse kıpırdamıyor. Sonra Can elini kaldırıyor."),
 ("can", "Ik!", "Ben!"),
 ("anlatici", "", "Can ipi tutuyor. Bir adım. İki adım. Yarıya kadar çıkıyor. Duruyor. Aşağı bakıyor."),
 ("can", "Het is hoog.", "Çok yüksek."),
 ("mama", "Je kunt het, Can!", "Yapabilirsin, Can!"),
 ("anlatici", "", "Can bir adım daha atıyor. Bir tane daha. Eli zile değiyor. Ding!"),
 ("can", "Ik ben boven! Helemaal boven!", "Yukarıdayım! Ta en yukarıda!"),
 ("anlatici", "", "Herkes alkışlıyor. Sonra Can kayarak iniyor, minderin üstüne düşüyor, gülüyor."),
 ("papa", "Hij klimt beter dan ik.", "Benden iyi tırmanıyor."),
 ("mama", "Jij bent bang op een reuzenrad.", "Sen dönme dolapta korkuyorsun.")]},
243: {"giris": "Can artık yan tekerleksiz bisiklete binmek istiyor. Deniz de bir zamanlar burada, bu sokakta öğrenmişti.",
      "satirlar": [
 ("can", "Zonder zijwieltjes. Ik wil het proberen.", "Yan tekerleksiz. Denemek istiyorum."),
 ("papa", "Goed. Ik houd je vast.", "Tamam. Seni tutuyorum."),
 ("anlatici", "", "Murat seleyi tutuyor. Can pedal çeviriyor. Bisiklet sallanıyor. Ayağı yere değiyor."),
 ("can", "Het lukt niet!", "Olmuyor!"),
 ("papa", "Nog een keer.", "Bir kez daha."),
 ("anlatici", "", "Yine sallanıyor. Yine ayak yere. Sonra bir düşüş. Diz çizik."),
 ("can", "Het is moeilijk. Ik wil niet meer.", "Zor. Artık istemiyorum."),
 ("deniz", "Bij mij lukte het ook niet. Tien keer niet.", "Bende de olmamıştı. On kere olmadı."),
 ("can", "En toen?", "Sonra?"),
 ("deniz", "De elfde keer wel.", "On birincide oldu."),
 ("anlatici", "", "Can yara bandına bakıyor. Bisiklete bakıyor. Yine biniyor."),
 ("can", "Papa. Niet loslaten.", "Baba. Bırakma."),
 ("papa", "Ik laat niet los.", "Bırakmıyorum."),
 ("anlatici", "", "Can pedal çeviriyor. Hızlanıyor. Murat koşuyor. Sonra yavaşça elini çekiyor. Can gidiyor. Tek başına. Sokağın sonuna kadar."),
 ("can", "Papa! Je houdt me toch vast?", "Baba! Beni tutuyorsun değil mi?"),
 ("papa", "Nee! Je doet het zelf!", "Hayır! Kendin yapıyorsun!"),
 ("can", "Het is gelukt! Het is gelukt!", "Başardım! Başardım!")]},
244: {"giris": "Şeker Bayramı sabahı. Herkes yeni kıyafetler giymiş. Önce anneanne ve dedeye, sonra Henk'e gidecekler.",
      "satirlar": [
 ("mama", "Fijn feest, allemaal! Nieuwe kleren aan!", "Herkese iyi bayramlar! Yeni kıyafetler giyilsin!"),
 ("can", "Mijn nieuwe schoenen! Ze glimmen!", "Yeni ayakkabılarım! Parlıyorlar!"),
 ("papa", "Dertig dagen vasten. En nu eten!", "Otuz gün oruç. Ve şimdi yemek!"),
 ("anlatici", "", "Anneannenin evi. Dede koltukta oturuyor. Can elini öpüyor, alnına koyuyor."),
 ("opa", "Goed zo. Hier, voor jou.", "Aferin. Al, senin için."),
 ("anlatici", "", "Dede Can'ın avucuna bir zarf sıkıştırıyor. Can zarfı açıyor. Gözleri büyüyor."),
 ("can", "Tien euro!", "On avro!"),
 ("deniz", "Ik kus ook je hand, opa.", "Ben de elini öpüyorum, dede."),
 ("anlatici", "", "Öğleden sonra eve dönüyorlar. Elif bir tabak baklava hazırlıyor. Henk'in kapısını çalıyorlar."),
 ("henk", "Wat is dit?", "Bu ne?"),
 ("mama", "Baklava. Het is Suikerfeest.", "Baklava. Şeker Bayramı."),
 ("anlatici", "", "Henk bir dilim alıyor. Isırıyor. Şerbet çenesinden akıyor. Gözlerini kapatıyor."),
 ("henk", "Dit is... het lekkerste wat ik ooit heb gegeten.", "Bu... şimdiye kadar yediğim en lezzetli şey."),
 ("can", "Je moet mijn hand kussen. Dan krijg je nog een.", "Elimi öpmen lazım. O zaman bir tane daha alırsın."),
 ("papa", "Can! Zo werkt het niet.", "Can! Öyle olmuyor."),
 ("henk", "Ik doe het. Voor baklava doe ik alles.", "Öperim. Baklava için her şeyi yaparım."),
 ("mama", "Fijn feest, Henk.", "İyi bayramlar, Henk.")]},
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
