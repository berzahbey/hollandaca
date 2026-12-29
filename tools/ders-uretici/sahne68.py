# Sahne, hayal ve kalıplar: 365-369 (aşama 4).
import json, sys
H = {
365: {"piekeren": "Gece üç. Tavana bakıyorsun. Aynı düşünce, tekrar tekrar, bir çamaşır makinesi gibi dönüyor.", "de psycholoog": "Küçük bir oda, iki koltuk, bir kutu peçete. Karşındaki biri sadece dinliyor.", "ergens over praten": "Mutfakta iki fincan çay. Uzun bir sessizlik. Sonra ilk cümle çıkıyor."},
366: {"droog": "Biri yüzünde hiçbir ifade olmadan bir şey söylüyor. İki saniye sonra herkes gülüyor.", "plagen": "Bir iş arkadaşı omzuna hafifçe vuruyor, göz kırpıyor. Seninle dalga geçiyor ama sevgiyle.", "de knipoog": "Bir göz bir anlığına kapanıyor. Bütün cümlenin anlamı değişiyor."},
367: {"nee zeggen": "Telefon çalıyor. Ekranda bir isim. Derin bir nefes alıyorsun. Bu sefer farklı olacak.", "te veel hooi op je vork nemen": "Bir yabanın üstünde dağ gibi saman. Kolların titriyor. Bir tutam düşüyor, sonra bir tane daha.", "grenzen aangeven": "Yere tebeşirle bir çizgi çekiyorsun. Buraya kadar. Kibarca."},
368: {"de aflevering": "Ekranda karanlık bir sahne. Müzik yükseliyor. Sonra siyah ekran: devamı haftaya.", "de ondertiteling": "Ekranın altında beyaz harfler. Gözün bir aşağıda bir yukarıda.", "verklappen": "Biri ağzını açıyor ve senin henüz görmediğin sonu söylüyor. Çok geç."},
369: {"de babbeltruc": "Kapıda güler yüzlü bir adam. Elinde bir kimlik kartı. Bir an fazla hızlı konuşuyor.", "de buurtapp": "Telefonunda bir mahalle grubu. Yüz kişi. Biri bir fotoğraf paylaşıyor: kayıp kedi.", "alert": "Perdenin aralığından bakan bir çift göz. Sokakta tanımadığı bir araba."},
}
K = {
365: [("Lig je 's nachts wakker?", "Geceleri uyanık mı yatıyorsun?"), ("Praat erover met iemand!", "Biriyle bunun hakkında konuş!"), ("Zal ik een afspraak maken bij de huisarts?", "Aile hekiminden randevu alayım mı?"), ("Ik denk dat het helpt om erover te praten.", "Bence bunun hakkında konuşmak yardımcı olur."), ("Niet alles voor jezelf houden!", "Her şeyi kendine saklama!"), ("Nee, hulp zoeken is geen zwakte.", "Hayır, yardım istemek zayıflık değil."), ("Ik had gedacht dat het vanzelf over zou gaan.", "Kendiliğinden geçeceğini sanmıştım."), ("Ik slaap weer. Voor het eerst in weken.", "Yine uyuyorum. Haftalardır ilk kez.")],
366: [("Was dat een grapje?", "Bu bir şaka mıydı?"), ("Lach maar, het mag!", "Gül hadi, serbest!"), ("Zal ik hem terugplagen?", "Ben de ona takılayım mı?"), ("Hij bedoelt het waarschijnlijk ironisch.", "Muhtemelen ironik demek istiyor."), ("Niet alles serieus nemen!", "Her şeyi ciddiye alma!"), ("Nee, hij meende het niet. Het was een knipoog.", "Hayır, ciddi değildi. Göz kırpmaydı."), ("Ik had zijn grap helemaal niet begrepen.", "Şakasını hiç anlamamıştım."), ("Iedereen lachte. Ook ik!", "Herkes güldü. Ben de!")],
367: [("Kun je dit er nog bij doen?", "Bunu da ekleyebilir misin?"), ("Zeg gewoon eerlijk nee!", "Dürüstçe hayır de!"), ("Zullen we een compromis zoeken?", "Bir uzlaşma arayalım mı?"), ("Ik kom er morgen op terug.", "Yarın sana dönerim."), ("Niet te veel hooi op je vork nemen!", "Gücünün yetmeyeceği işe girişme!"), ("Nee, dat lukt me deze maand niet.", "Hayır, bu ay olmuyor."), ("Ik had overal ja op gezegd en was doodmoe.", "Her şeye evet demiştim ve bitmiş haldeydim."), ("Eén dag per week. En ik geniet er weer van!", "Haftada bir gün. Ve yine keyif alıyorum!")],
368: [("Welke aflevering ben je?", "Kaçıncı bölümdesin?"), ("Zet de ondertiteling aan!", "Altyazıyı aç!"), ("Zullen we nog één aflevering kijken?", "Bir bölüm daha izleyelim mi?"), ("Volgend jaar komt het tweede seizoen.", "Seneye ikinci sezon geliyor."), ("Niet het einde verklappen!", "Sonu söyleme!"), ("Nee, het is geen film. Het is een documentaire.", "Hayır, bu bir film değil. Bir belgesel."), ("Ik had het met Turkse ondertiteling gekeken. Dat helpt niet.", "Türkçe altyazıyla izlemiştim. Bu işe yaramıyor."), ("Ik heb een hele aflevering zonder ondertiteling begrepen!", "Bütün bir bölümü altyazısız anladım!")],
369: [("Heb je het bericht in de buurtapp gezien?", "Mahalle grubundaki mesajı gördün mü?"), ("Doe niet open als je het niet vertrouwt!", "Güvenmiyorsan açma!"), ("Zal ik de politie bellen?", "Polisi arayayım mı?"), ("Ik denk dat het een babbeltruc is.", "Bence bu bir dolandırıcılık numarası."), ("Niet zomaar iemand binnenlaten!", "Öylece kimseyi içeri alma!"), ("Nee, het waterbedrijf komt nooit onaangekondigd.", "Hayır, su şirketi asla habersiz gelmez."), ("Ik had bijna de deur opengedaan.", "Az kalsın kapıyı açıyordum."), ("Opgepakt! Dankzij de buurtapp!", "Yakalandı! Mahalle grubu sayesinde!")],
}
S = {
365: {"giris": "Gece üç. Murat haftalardır böyle uyanıyor. Danimarka projesi, babasının sağlığı, kardeşinin borcu. Elif bu gece uyanıp onu mutfakta buluyor.",
      "satirlar": [
 ("mama", "Murat? Het is drie uur.", "Murat? Saat üç."),
 ("papa", "Ik kan niet slapen. Ik lig te piekeren.", "Uyuyamıyorum. Kafamda bir şeyler dönüp duruyor."),
 ("mama", "Al weken. Ik hoor je.", "Haftalardır. Duyuyorum."),
 ("anlatici", "", "Elif çay koyuyor. Karşısına oturuyor. Bir şey sormuyor. Bekliyor."),
 ("papa", "Het project in Denemarken. Mijn vader die hoest. Mijn broer met de trekker. Als één ding misgaat, gaat alles mis.", "Danimarka projesi. Öksüren babam. Traktörüyle kardeşim. Bir şey ters giderse her şey ters gider."),
 ("mama", "Heb je dit tegen iemand gezegd?", "Bunu birine söyledin mi?"),
 ("papa", "Tegen jou. Nu.", "Sana. Şimdi."),
 ("mama", "Ga naar de huisarts.", "Aile hekimine git."),
 ("papa", "Voor slapen? Ik ben niet ziek.", "Uyku için mi? Hasta değilim."),
 ("mama", "In Turkije praat niemand hierover. Hier wel. Ik heb het vorige winter ook gedaan. Weet je nog? Toen ik zo somber was.", "Türkiye'de kimse bundan konuşmaz. Burada konuşulur. Geçen kış ben de yaptım. Hatırlıyor musun? O kadar karamsarken."),
 ("anlatici", "", "Murat hatırlıyor. O kış Elif'in sessizliğini. Ve sonra yavaş yavaş geri gelen gülüşünü."),
 ("anlatici", "", "İki hafta sonra. Aile hekimi. Murat koltuğun kenarında oturuyor."),
 ("mevrouw", "Ik hoor dit vaak. Vooral bij mannen. Ze wachten heel lang. Hulp zoeken is geen zwakte, meneer. Het is verstandig.", "Bunu sık duyuyorum. Özellikle erkeklerden. Çok uzun bekliyorlar. Yardım istemek zayıflık değil, beyefendi. Akıllıca."),
 ("mevrouw", "Ik verwijs u naar onze praktijkondersteuner. U kunt een paar keer met haar praten. Over het piekeren.", "Sizi muayenehanemizin danışmanına yönlendiriyorum. Onunla birkaç kez konuşabilirsiniz. Kafanızın durmaması hakkında."),
 ("anlatici", "", "Beş görüşme. Bir defter. Her akşam: yarına ne kaldı? Üç şey yaz, sonra kapat."),
 ("anlatici", "", "Bir ay sonra. Gece üç. Elif uyanıyor. Yanında bir ses. Hafif bir horlama. Küçük bir traktör."),
 ("mama", "Hij slaapt. Eindelijk.", "Uyuyor. Sonunda.")]},
366: {"giris": "Cuma öğleden sonra. Willem ekibe bir şey söylüyor. Yüzü tamamen ciddi. Murat her kelimeye inanıyor.",
      "satirlar": [
 ("baas", "Mensen, slecht nieuws. De klant in Denemarken wil alles een week eerder. Dus morgen werken we allemaal. Zaterdag. Tot tien uur 's avonds.", "Arkadaşlar, kötü haber. Danimarka'daki müşteri her şeyi bir hafta önce istiyor. Yani yarın hepimiz çalışıyoruz. Cumartesi. Akşam ona kadar."),
 ("anlatici", "", "Sessizlik. Bram iç çekiyor. Sophie başını sallıyor. Murat telefonunu çıkarıyor."),
 ("papa", "Elif, ik moet morgen werken. Het verjaardagsfeestje van Can... ik kan niet.", "Elif, yarın çalışmam lazım. Can'ın doğum günü partisi... gelemiyorum."),
 ("anlatici", "", "Murat telefonu kapatıyor. Bütün ekip ona bakıyor. Bram'ın omuzları titriyor. Gülmemeye çalışıyor."),
 ("meneer", "Murat. Kijk naar Willem.", "Murat. Willem'e bak."),
 ("anlatici", "", "Willem'in yüzü hâlâ ciddi. Sonra çok küçük bir şey. Bir göz kırpma."),
 ("baas", "Het is vrijdag, Murat. Niemand werkt hier op zaterdag. Dat was een grapje.", "Bugün cuma, Murat. Burada kimse cumartesi çalışmaz. Şakaydı."),
 ("papa", "Een grapje? Maar je keek zo serieus!", "Şaka mı? Ama o kadar ciddi bakıyordun ki!"),
 ("meneer", "Dat is Nederlandse humor. Droog. Hoe serieuzer het gezicht, hoe groter de grap.", "Bu Hollanda mizahı. Kuru. Yüz ne kadar ciddiyse şaka o kadar büyük."),
 ("anlatici", "", "Murat Elif'i geri arıyor. Herkes dinliyor."),
 ("papa", "Elif, ik kan wel komen. Het was een grapje. Van mijn baas.", "Elif, gelebiliyorum. Şakaymış. Patronumun."),
 ("anlatici", "", "Pazartesi. Bram'ın masasında bir kâğıt. Murat'ın el yazısıyla: 'Bisiklet tamircisi aradı. Bisikletin yine çalınmış.'"),
 ("anlatici", "", "Bram telefonuna sarılıyor. Panik. Sonra Murat'ın yüzüne bakıyor. Ciddi. Tamamen ciddi."),
 ("meneer", "... Dit is een grapje, hè?", "... Bu bir şaka, değil mi?"),
 ("papa", "Lekker weertje vandaag, hè Bram?", "Bugün hava pek güzel, değil mi Bram?"),
 ("anlatici", "", "Dışarıda yağmur. Bram bir an susuyor. Sonra kahkaha atıyor. Bütün ofis gülüyor."),
 ("meneer", "Nou, lekker dan. Hij heeft het geleerd.", "Al işte. Öğrenmiş.")]},
367: {"giris": "Elif gıda bankasında haftada üç gün gönüllü. Artı okul, artı eğitim, artı Rotterdam. Bir akşam koordinatör arıyor: bir gün daha gelebilir mi?",
      "satirlar": [
 ("mevrouw", "Elif, we zitten krap. Kun je er donderdag nog bij doen?", "Elif, darda kaldık. Perşembeyi de ekleyebilir misin?"),
 ("anlatici", "", "Elif takvimine bakıyor. Pazartesi okul. Salı gıda bankası. Çarşamba okul ve eğitim. Perşembe Rotterdam. Cuma gıda bankası. Cumartesi gıda bankası."),
 ("mama", "Ja, natuurlijk...", "Evet, tabii..."),
 ("anlatici", "", "Murat salondan bakıyor. Başını yavaşça iki yana sallıyor."),
 ("mama", "Wacht. Ik kom er morgen op terug.", "Bekle. Yarın sana döneceğim."),
 ("anlatici", "", "Telefon kapanıyor. Elif kanepeye düşüyor."),
 ("papa", "Je neemt te veel hooi op je vork.", "Gücünün yetmeyeceği işe giriyorsun."),
 ("mama", "Ze hebben me nodig.", "Bana ihtiyaçları var."),
 ("papa", "Wij ook. En jij hebt jezelf ook nodig. Je slaapt vijf uur per nacht.", "Bizim de. Ve senin de kendine ihtiyacın var. Gecede beş saat uyuyorsun."),
 ("anlatici", "", "Ertesi gün. Gıda bankası. Elif koordinatörün masasında. Elleri kucağında."),
 ("mama", "Ik moet eerlijk zijn. Donderdag lukt me niet. En eigenlijk lukt drie dagen me ook niet meer. Eén dag per week. Dat kan ik goed doen.", "Dürüst olmam lazım. Perşembe olmuyor. Ve aslında üç gün de artık olmuyor. Haftada bir gün. Onu iyi yapabilirim."),
 ("anlatici", "", "Elif bir patlama bekliyor. Bir hayal kırıklığı. Hiçbir şey olmuyor."),
 ("mevrouw", "Goed dat je het zegt. Ik dacht al dat het te veel werd. Eén goede dag is meer waard dan drie moeie.", "İyi ki söylüyorsun. Zaten çok olduğunu düşünüyordum. İyi bir gün, yorgun üç günden daha değerlidir."),
 ("anlatici", "", "Aynı akşam. Murat'ın telefonu. Türkiye. Kardeşi. Yine para."),
 ("papa", "Nee. Dit keer niet. Eerst de betalingsregeling. Daarna praten we verder.", "Hayır. Bu sefer olmaz. Önce ödeme planı. Sonra devam konuşuruz."),
 ("anlatici", "", "Murat telefonu kapatıyor. Elleri hafif titriyor. Elif elini tutuyor."),
 ("mama", "Nee zeggen tegen familie is het moeilijkst.", "Aileye hayır demek en zorudur."),
 ("papa", "Jij deed het vandaag tegen de voedselbank. Ik tegen mijn broer. We leren het samen.", "Sen bugün gıda bankasına dedin. Ben kardeşime. Birlikte öğreniyoruz.")]},
368: {"giris": "Bram, Murat'a Delta İşleri hakkında bir belgesel önerdi. Murat Henk'i de çağırıyor. Altyazı açık, Hollandaca. Henk 1953'te yedi yaşındaydı.",
      "satirlar": [
 ("papa", "Bram raadt hem aan. Vier afleveringen. Over de Deltawerken.", "Bram öneriyor. Dört bölüm. Delta İşleri hakkında."),
 ("henk", "Met ondertiteling? Ik ben toch geen buitenlander.", "Altyazıyla mı? Ben yabancı değilim ki."),
 ("papa", "Voor mij. Nederlandse ondertiteling. Dan hoor en lees ik tegelijk.", "Benim için. Hollandaca altyazı. O zaman hem duyuyorum hem okuyorum."),
 ("anlatici", "", "Birinci bölüm. 1953. Siyah beyaz görüntüler. Su basmış köyler. Çatılarda insanlar."),
 ("anlatici", "", "Henk hiçbir şey söylemiyor. Ekrana bakıyor. Bir sahnede bir kadın bir çatıda, bir battaniye sallıyor."),
 ("henk", "Zo zat mijn tante. Precies zo.", "Teyzem de böyle oturuyordu. Tam böyle."),
 ("anlatici", "", "Murat sesi kısıyor. Henk'e bakıyor. Henk'in gözleri ıslak."),
 ("henk", "Nee, laat aan. Ik wil het zien.", "Hayır, açık bırak. Görmek istiyorum."),
 ("anlatici", "", "İkinci bölüm. Mühendisler. Planlar. Murat ekrana yaklaşıyor. Parmağıyla gösteriyor."),
 ("papa", "Kijk! De Oosterscheldekering. Die beweegbare deuren. Daar heb ik op de universiteit over geleerd. In Istanbul!", "Bak! Oosterschelde bariyeri. O hareketli kapılar. Bunu üniversitede öğrendim. İstanbul'da!"),
 ("henk", "In Istanbul leren ze over onze dijken?", "İstanbul'da bizim setlerimizi mi öğretiyorlar?"),
 ("papa", "Overal ter wereld. Elke ingenieur kent dit.", "Dünyanın her yerinde. Her mühendis bunu bilir."),
 ("anlatici", "", "Dördüncü bölümün sonu. Henk kanepeden kalkıyor. Yavaşça."),
 ("henk", "Ik wist niet dat een buitenlander zo trots kon zijn op onze dijken.", "Bir yabancının bizim setlerimizle bu kadar gurur duyabileceğini bilmiyordum."),
 ("papa", "Het zijn ook een beetje mijn dijken nu.", "Artık biraz da benim setlerim."),
 ("anlatici", "", "Ertesi gün. Bram'ın masasında Murat. Heyecanlı."),
 ("papa", "Bram! Aflevering drie, met die storm in negenenzeventig...", "Bram! Üçüncü bölüm, şu yetmiş dokuzdaki fırtına..."),
 ("meneer", "Niet verklappen! Ik ben pas bij aflevering twee!", "Söyleme! Ben daha ikinci bölümdeyim!"),
 ("papa", "Jij hebt hem aangeraden!", "Sen önerdin!"),
 ("meneer", "Ik heb de recensie gelezen. Niet de serie gekeken.", "Eleştiriyi okudum. Diziyi izlemedim.")]},
369: {"giris": "Henk üç yıl önce mahalle grubunu kurdu. Bugün öğleden sonra kapısı çalınıyor. Kapıda güler yüzlü bir adam, elinde bir kimlik kartı.",
      "satirlar": [
 ("meneer", "Goedemiddag, meneer. Ik kom van het waterbedrijf. Er is een lek in de straat. Ik moet even uw kraan controleren.", "İyi günler, beyefendi. Su şirketinden geliyorum. Sokakta bir sızıntı var. Musluğunuzu bir kontrol etmem lazım."),
 ("anlatici", "", "Henk adama bakıyor. Kartına bakıyor. Sonra hafifçe gülümsüyor."),
 ("henk", "Een lek? Alweer? Dat is de vierde keer. Kom even binnen... nee, wacht. Ik moet eerst de hond opsluiten. Hij bijt.", "Bir sızıntı mı? Yine mi? Bu dördüncü sefer. Gelin içeri... yok, bekleyin. Önce köpeği kapatmam lazım. Isırıyor."),
 ("anlatici", "", "Henk kapıyı kapatıyor. Max mutfakta uyuyor, hiç kimseyi ısırmamış bir köpek. Henk telefonu alıyor. Mahalle grubu."),
 ("henk", "'Man aan mijn deur. Zegt van waterbedrijf. Het waterbedrijf komt nooit onaangekondigd. Babbeltruc. Wie is er thuis?'", "'Kapımda bir adam. Su şirketinden olduğunu söylüyor. Su şirketi asla habersiz gelmez. Dolandırıcılık numarası. Evde kim var?'"),
 ("anlatici", "", "Otuz saniye. Üç cevap. Murat: geliyorum. Karim: geliyorum. Bakker: polisi arıyorum."),
 ("anlatici", "", "Henk kapıyı yeniden açıyor. Yavaşça. Gülümseyerek."),
 ("henk", "Sorry, de hond was lastig. Wat zei u, welke afdeling?", "Pardon, köpek zor çıkardı. Hangi bölümden demiştiniz?"),
 ("meneer", "Eh... onderhoud. Mag ik nu binnenkomen?", "Iı... bakım. Şimdi içeri girebilir miyim?"),
 ("henk", "Natuurlijk. Maar eerst: wat is het telefoonnummer van uw kantoor? Dan bel ik even.", "Tabii. Ama önce: ofisinizin telefon numarası ne? Bir arayayım."),
 ("anlatici", "", "Adamın gülümsemesi donuyor. Arkasında, sokakta: Murat bir yandan, Karim öbür yandan. Ve uzakta, mavi ışıklar."),
 ("meneer", "Ik... ik kom later wel terug.", "Ben... sonra tekrar gelirim."),
 ("henk", "Dat denk ik niet.", "Sanmıyorum."),
 ("anlatici", "", "Akşam. Mahalle grubunda bir mesaj. Polisten: 'Verdachte aangehouden. Hij had vandaag al bij drie ouderen in de stad aangebeld. Dank aan de buurtapp.'"),
 ("papa", "Henk, je deed of je hem wilde binnenlaten!", "Henk, onu içeri almak istiyormuş gibi yaptın!"),
 ("henk", "Tachtig jaar, jongen. Dan denken ze dat je makkelijk bent. Dat is mijn voordeel.", "Seksen yaşında, evlat. O zaman kolay lokma olduğunu sanıyorlar. Bu benim avantajım."),
 ("anlatici", "", "Max mutfaktan geliyor, esniyor, Henk'in ayağının dibine yatıyor."),
]},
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
