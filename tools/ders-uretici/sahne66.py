# Sahne, hayal ve kalıplar: 355-359 (aşama 4).
import json, sys
H = {
355: {"het paspoort": "Elinde iki pasaport. Biri kırmızı, eski, kenarları yıpranmış. Öbürü henüz yok, sadece bir hayal.", "afstand doen van": "Bir kâğıt, bir kalem. İmzalamak için elini kaldırıyorsun ve duruyorsun.", "de naturalisatieceremonie": "Belediyede bir salon. Farklı yüzler, aynı oda. Biri gözlerini siliyor."},
356: {"de schimmel": "Banyo tavanının köşesinde siyah noktalar. Her hafta biraz daha büyüyor.", "vochtig": "Sabah duvara elini koyuyorsun. Soğuk ve hafif ıslak.", "ventileren": "Kışın ortasında bir pencere aralık. Soğuk hava içeri, nemli hava dışarı."},
357: {"het bezwaarschrift": "Bir mektup, üç paragraf. Her cümlenin altında bir belge. Zarf kapanıyor.", "de termijn": "Takvimde kırmızı bir halka. Altı hafta. Gün gün yaklaşıyor.", "onterecht": "Bir mektuptaki rakama bakıyorsun. Bu sen değilsin. Bu bir hata."},
358: {"de Tweede Kamer": "Mavi koltuklarla dolu yarım daire bir salon. Biri kürsüde konuşuyor, biri telefonuna bakıyor.", "de coalitie": "Bir masada dört kişi, dört renk. Kimse tam istediğini alamıyor. Herkes biraz alıyor.", "de peiling": "Ekranda renkli çubuklar. Biri yükseliyor, biri düşüyor. Daha seçim bile yok."},
359: {"eenzaam": "Pazar öğleden sonra. Bir masada tek bir fincan. Saat tıkırdıyor. Telefon çalmıyor.", "een praatje maken": "Markette kasada yaşlı bir adam hava hakkında bir şey söylüyor. Sen cevap veriyorsun. Gülümsüyor.", "op bezoek gaan": "Bir kapı çalınıyor. Açılınca yaşlı bir yüz aydınlanıyor."},
}
K = {
355: [("Wil jij Nederlander worden?", "Hollandalı olmak istiyor musun?"), ("Denk er rustig over na!", "Sakince düşün!"), ("Zullen we eerst de regels lezen?", "Önce kuralları okuyalım mı?"), ("Volgend voorjaar doe ik nog een examen.", "Gelecek bahar bir sınava daha giriyorum."), ("Niet beslissen omdat anderen het willen!", "Başkaları istiyor diye karar verme!"), ("Nee, een paspoort verandert niet wie je bent.", "Hayır, bir pasaport kim olduğunu değiştirmez."), ("Ik had gedacht dat ik dubbel mocht houden.", "İkisini de tutabileceğimi sanmıştım."), ("Ik weet het nog niet. En dat is oké.", "Henüz bilmiyorum. Ve bu sorun değil.")],
356: [("Zit er schimmel in de badkamer?", "Banyoda küf var mı?"), ("Zet het raam elke dag even open!", "Pencereyi her gün biraz aç!"), ("Zal ik de verhuurder bellen?", "Ev sahibini arayayım mı?"), ("Ik denk dat de ventilator kapot is.", "Bence aspiratör bozuk."), ("Niet de schimmel wegverven!", "Küfü boyayla kapatma!"), ("Nee, dit is geen klein gebrek. Dit moet de verhuurder doen.", "Hayır, bu küçük bir kusur değil. Bunu ev sahibi yapmalı."), ("We hadden nooit gemerkt dat de ventilator stil was.", "Aspiratörün sessiz olduğunu hiç fark etmemiştik."), ("Hij komt dinsdag! Eindelijk!", "Salı geliyor! Sonunda!")],
357: [("Wanneer moet het bezwaar binnen zijn?", "İtiraz ne zamana kadar ulaşmalı?"), ("Stuur bewijs mee!", "Kanıt da gönder!"), ("Zullen we samen het bezwaarschrift schrijven?", "İtiraz dilekçesini birlikte yazalım mı?"), ("Over twaalf weken weten we het.", "On iki hafta sonra öğreneceğiz."), ("Niet boos schrijven, gewoon de feiten!", "Kızgın yazma, sadece gerçekleri!"), ("Nee, dat bedrag klopt niet. Dat is twee keer geteld.", "Hayır, o tutar doğru değil. İki kere sayılmış."), ("Ze hadden mijn bonus van vorig jaar ook dit jaar geteld.", "Geçen yılki primimi bu yıl da saymışlardı."), ("Bezwaar toegewezen! We krijgen het terug!", "İtiraz kabul edildi! Geri alıyoruz!")],
358: [("Hoeveel zetels heeft die partij?", "O partinin kaç sandalyesi var?"), ("Kijk eens naar het debat!", "Tartışmaya bir bak!"), ("Zullen we een coalitie maken?", "Bir koalisyon kuralım mı?"), ("De formatie duurt waarschijnlijk maanden.", "Hükümet kurma muhtemelen aylar sürecek."), ("Niet alleen naar de peilingen kijken!", "Sadece anketlere bakma!"), ("Nee, de premier wordt niet direct gekozen.", "Hayır, başbakan doğrudan seçilmiyor."), ("Ik had gedacht dat de grootste partij altijd wint.", "En büyük partinin hep kazandığını sanmıştım."), ("Er is een kabinet! Na zeven maanden!", "Bir kabine var! Yedi ay sonra!")],
359: [("Voel je je weleens eenzaam?", "Hiç yalnız hissediyor musun?"), ("Ga eens op bezoek bij hem!", "Bir ziyaretine git!"), ("Zullen we Henk meenemen naar Rotterdam?", "Henk'i Rotterdam'a götürelim mi?"), ("Ik denk dat hij zijn oude vrienden mist.", "Bence eski arkadaşlarını özlüyor."), ("Niet denken dat alleen wonen hetzelfde is als eenzaam zijn!", "Yalnız yaşamakla yalnız hissetmenin aynı olduğunu sanma!"), ("Nee, hij is niet alleen. Maar hij is soms wel eenzaam.", "Hayır, yalnız değil. Ama bazen yalnız hissediyor."), ("Ik had niet gezien dat hij zo stil was geworden.", "Bu kadar sessizleştiğini görmemiştim."), ("Ze hebben elkaar na veertig jaar weer gezien!", "Kırk yıl sonra yeniden görüştüler!")],
}
S = {
355: {"giris": "Gece. Çocuklar uyuyor. Mutfakta iki fincan çay. Elif bir formun çıktısını tutuyor: vatandaşlık başvurusu. Bir haftadır elinde.",
      "satirlar": [
 ("mama", "Ik heb het formulier al een week. Ik vul het niet in.", "Form bir haftadır bende. Doldurmuyorum."),
 ("papa", "Wil je het niet?", "İstemiyor musun?"),
 ("mama", "Ik wil het wel. En ik wil het niet. Allebei.", "İstiyorum. Ve istemiyorum. İkisi birden."),
 ("anlatici", "", "Elif kırmızı pasaportunu masaya koyuyor. Eski. Kenarları yıpranmış."),
 ("mama", "Als ik Nederlander word, moet ik waarschijnlijk afstand doen van mijn Turkse nationaliteit. Dit hier. Mijn hele leven.", "Hollandalı olursam muhtemelen Türk vatandaşlığımdan vazgeçmem gerekecek. Bu. Bütün hayatım."),
 ("papa", "Er zijn uitzonderingen. Ik heb het gelezen.", "İstisnalar var. Okudum."),
 ("mama", "Voor sommige mensen. Niet zeker voor mij.", "Bazı insanlar için. Benim için kesin değil."),
 ("anlatici", "", "Murat çayını içiyor. Bir süre konuşmuyor."),
 ("papa", "Ik ga het doen. Volgend voorjaar doe ik nog één examen, dan vraag ik het aan. Voor mijn werk is het makkelijker. Voor de kinderen ook.", "Ben yapacağım. Gelecek bahar bir sınava daha giriyorum, sonra başvuruyorum. İşim için daha kolay. Çocuklar için de."),
 ("mama", "En voel je je dan Nederlander?", "Peki o zaman kendini Hollandalı hissedecek misin?"),
 ("papa", "Ik voel me Murat. Uit het dorp, uit Utrecht. Met een Turks paspoort of een Nederlands. Een paspoort verandert niet wie je bent.", "Ben kendimi Murat hissediyorum. Köyden, Utrecht'ten. Türk pasaportuyla ya da Hollanda pasaportuyla. Bir pasaport kim olduğunu değiştirmez."),
 ("mama", "Voor jou misschien niet. Voor mij voelt het als een deur dichtdoen.", "Senin için belki değiştirmez. Benim için bir kapıyı kapatmak gibi geliyor."),
 ("anlatici", "", "Elif telefonunu alıyor. Saat gece yarısı. Annesine bir mesaj yazıyor. Siliyor. Tekrar yazıyor."),
 ("anlatici", "", "Ertesi sabah. Deniz mutfakta formu görüyor."),
 ("deniz", "Mama, word je Nederlander? Dan ben jij net als Emma's moeder.", "Anne, Hollandalı mı oluyorsun? O zaman Emma'nın annesi gibi olursun."),
 ("mama", "Ik weet het nog niet, schat. En dat is oké. Sommige beslissingen hebben tijd nodig.", "Henüz bilmiyorum, canım. Ve bu sorun değil. Bazı kararların zamana ihtiyacı var."),
 ("anlatici", "", "Elif formu çekmeceye koyuyor. Atmıyor. Sadece çekmeceye.")]},
356: {"giris": "Kasım. Banyo tavanında siyah noktalar. Önce birkaç tane. Şimdi bir avuç büyüklüğünde. Can bu hafta iki kez öksürerek uyandı.",
      "satirlar": [
 ("mama", "Murat, kijk. De schimmel is weer groter.", "Murat, bak. Küf yine büyümüş."),
 ("papa", "Ik heb hem vorige maand nog schoongemaakt. Met bleek.", "Geçen ay temizlemiştim. Çamaşır suyuyla."),
 ("mama", "Hij komt terug. Elke keer. En Can hoest 's nachts.", "Geri geliyor. Her seferinde. Ve Can geceleri öksürüyor."),
 ("anlatici", "", "Murat bir sandalyeye çıkıyor. Tavandaki aspiratöre elini tutuyor. Hiçbir şey hissetmiyor."),
 ("papa", "De ventilator. Hij draait niet. Hoe lang al?", "Aspiratör. Dönmüyor. Ne zamandır?"),
 ("mama", "Geen idee. We hebben het nooit gemerkt. Hij maakte altijd al geen geluid.", "Hiçbir fikrim yok. Hiç fark etmedik. Zaten hiç ses çıkarmazdı."),
 ("anlatici", "", "Henk bahçe çitinin üstünden dinliyor. Kafasını uzatıyor."),
 ("henk", "Schimmel? Niet zelf schilderen. Dat doet iedereen, en dan komt het onder de verf terug.", "Küf mü? Kendiniz boyamayın. Herkes bunu yapar, sonra boyanın altından geri gelir."),
 ("papa", "Wat moet ik dan doen?", "O zaman ne yapmalıyım?"),
 ("henk", "Een kapotte ventilator is een gebrek. Dat is voor de verhuurder. Niet voor jou. Bel haar. Schrijf het ook op. Met foto's.", "Bozuk bir aspiratör bir kusurdur. Bu ev sahibinin işi. Senin değil. Onu ara. Bir de yaz. Fotoğraflarla."),
 ("mama", "En als ze niks doet?", "Peki bir şey yapmazsa?"),
 ("henk", "Dan is er de huurcommissie. Gratis. Vraag het Karim maar. Die heeft vorig jaar huurverlaging gekregen.", "O zaman kira komisyonu var. Ücretsiz. Karim'e sor. Geçen yıl kira indirimi aldı."),
 ("anlatici", "", "Murat banyonun fotoğraflarını çekiyor. Tavan. Köşe. Aspiratör. Can'ın öksürük ilacı lavabonun kenarında."),
 ("papa", "Ik schrijf haar vanavond. En tot ze komt: elke ochtend het raam open. Een kwartier.", "Bu akşam ona yazıyorum. Ve o gelene kadar: her sabah pencere açık. Bir çeyrek saat."),
 ("can", "Maar het is koud!", "Ama soğuk!"),
 ("papa", "Liever koud dan schimmel. Dat zegt Henk.", "Küften iyidir soğuk. Henk öyle diyor."),
 ("henk", "Dat zei mijn moeder. Op het schip. Daar was alles vochtig.", "Bunu annem derdi. Gemide. Orada her şey nemliydi.")]},
357: {"giris": "Vergi dairesinden bir karar mektubu. Ek ödeme: bin iki yüz avro. Murat'ın geliri çok yüksek hesaplanmış. Altı hafta içinde itiraz edebilirler.",
      "satirlar": [
 ("papa", "Duizend tweehonderd euro bijbetalen? Dat kan niet. Zoveel verdien ik niet.", "Bin iki yüz avro ek ödeme mi? Olamaz. O kadar kazanmıyorum."),
 ("mama", "Laat zien. Hier. Ze hebben een bonus van zesduizend euro geteld.", "Göster. Burada. Altı bin avroluk bir prim saymışlar."),
 ("papa", "Die bonus was vorig jaar. Niet dit jaar.", "O prim geçen yıldı. Bu yıl değil."),
 ("mama", "Dan maken we bezwaar. Binnen zes weken.", "O zaman itiraz ediyoruz. Altı hafta içinde."),
 ("anlatici", "", "Ertesi gün. Ofis. Bram Murat'ın masasına eğiliyor."),
 ("meneer", "Bezwaar maken? Ik heb er vorige maand een gedaan. Tegen een parkeerboete. Gewonnen.", "İtiraz mı? Geçen ay bir tane yaptım. Bir park cezasına. Kazandım."),
 ("papa", "Hoe?", "Nasıl?"),
 ("meneer", "Drie regels. Eén: kort en vriendelijk. Twee: alleen feiten, geen emotie. Drie: bewijs. Altijd bewijs.", "Üç kural. Bir: kısa ve kibar. İki: sadece gerçekler, duygu yok. Üç: kanıt. Her zaman kanıt."),
 ("anlatici", "", "Akşam. Mutfak masası. Murat yazıyor. Elif okuyor."),
 ("papa", "'Geachte heer, mevrouw. Ik ben het niet eens met uw besluit. Dit is een schandalige fout en...'", "'Sayın bay, bayan. Kararınıza katılmıyorum. Bu skandal bir hata ve...'"),
 ("mama", "Geen emotie. Regel twee.", "Duygu yok. İkinci kural."),
 ("papa", "'... Ik ben het niet eens met uw besluit. De bonus van zesduizend euro is vorig jaar uitbetaald. Zie de bijgevoegde loonstroken.'", "'... Kararınıza katılmıyorum. Altı bin avroluk prim geçen yıl ödenmiştir. Ekteki maaş bordrolarına bakınız.'"),
 ("mama", "Beter. Kort. Feiten. Bewijs.", "Daha iyi. Kısa. Gerçekler. Kanıt."),
 ("anlatici", "", "Mektup, iki maaş bordrosu, bir e-posta çıktısı. Bir zarf. Takvimde kırmızı halka: dördüncü hafta. Zamanında."),
 ("anlatici", "", "On bir hafta sonra. Yeni bir mavi zarf. Murat açıyor. Okuyor. Tekrar okuyor."),
 ("papa", "'Uw bezwaar is gegrond. Het besluit wordt herzien.' Wat betekent gegrond?", "'İtirazınız yerinde. Karar yeniden düzenlenmiştir.' 'Gegrond' ne demek?"),
 ("mama", "Dat je gelijk had.", "Haklı olduğun."),
 ("papa", "We hoeven niks bij te betalen. We krijgen zelfs veertig euro terug.", "Hiçbir şey ek ödememiz gerekmiyor. Hatta kırk avro geri alıyoruz."),
 ("anlatici", "", "Ertesi gün Murat Bram'ın masasına bir kutu stroopwafel bırakıyor. Üstünde bir not: 'Gegrond.'")]},
358: {"giris": "Seçim gecesi. Hiçbir parti çoğunluğu alamadı. Haberlerde 'formatie' kelimesi tekrar tekrar geçiyor. Murat Türkiye'deki seçimlere alışkın. Bu ona garip geliyor.",
      "satirlar": [
 ("papa", "De grootste partij heeft dertig zetels. Van honderdvijftig. Dan hebben ze toch gewonnen?", "En büyük partinin otuz sandalyesi var. Yüz elliden. O zaman kazanmışlar, değil mi?"),
 ("henk", "Gewonnen? Ze hebben er nog zesenveertig nodig. Ze moeten een coalitie maken. Met drie, vier partijen.", "Kazanmak mı? Daha kırk altıya ihtiyaçları var. Koalisyon kurmaları lazım. Üç, dört partiyle."),
 ("papa", "En hoe lang duurt dat?", "Peki bu ne kadar sürüyor?"),
 ("henk", "De vorige keer: tweehonderdnegenennegentig dagen.", "Geçen sefer: iki yüz doksan dokuz gün."),
 ("papa", "Bijna een jaar zonder regering?", "Neredeyse bir yıl hükümetsiz mi?"),
 ("henk", "Met een regering. De oude blijft tot de nieuwe er is. Niemand merkt het.", "Hükümetle. Yenisi gelene kadar eskisi kalır. Kimse fark etmez."),
 ("anlatici", "", "Cumartesi akşamı. Pizza siparişi. Dört kişi, dört fikir. Deniz bir kâğıt çıkarıyor."),
 ("deniz", "Wij doen het zoals de Tweede Kamer. Ik heb de peiling gedaan. Can wil ananas. Papa wil sucuk. Mama wil groente. Ik wil kaas.", "Biz de Meclis gibi yapalım. Anketi yaptım. Can ananas istiyor. Babam sucuk istiyor. Annem sebze istiyor. Ben peynir istiyorum."),
 ("papa", "Sucuk heeft de meerderheid. Ik ben de grootste partij.", "Sucuk çoğunlukta. Ben en büyük partiyim."),
 ("deniz", "Jij hebt één stem, papa. Iedereen heeft één stem. Niemand heeft een meerderheid. Dus: formatie.", "Senin bir oyun var, baba. Herkesin bir oyu var. Kimsenin çoğunluğu yok. Yani: hükümet kurma."),
 ("anlatici", "", "Yarım saat müzakere. Can ananastan vazgeçmiyor. Elif sebzede ısrarcı. Murat Deniz'e yaklaşıyor."),
 ("papa", "Deniz. Jij en ik. Coalitie. Sucuk met kaas. Dan hebben we twee van de vier.", "Deniz. Sen ve ben. Koalisyon. Peynirli sucuk. O zaman dörtte ikiye sahibiz."),
 ("deniz", "Twee van de vier is geen meerderheid. We hebben nog iemand nodig.", "Dörtte iki çoğunluk değil. Bir kişi daha lazım."),
 ("anlatici", "", "Sonunda bir anlaşma. Yarısı sucuk ve peynir. Yarısı sebze. Ve tek bir dilimde ananas."),
 ("henk", "Dat is polderen. Niemand krijgt alles. Iedereen krijgt iets. En niemand is helemaal tevreden.", "Bu polder usulü. Kimse her şeyi almaz. Herkes bir şey alır. Ve kimse tam memnun olmaz."),
 ("can", "Ik ben wel tevreden. Ik heb mijn eigen stuk.", "Ben memnunum. Kendi dilimim var."),
 ("anlatici", "", "Yedi ay sonra. Haberlerde yeni kabine. Henk bir bardak kaldırıyor. Murat'ın aklında sadece bir şey var: o pizza.")]},
359: {"giris": "Henk son zamanlarda sessiz. Karısı Elif'e bir şey söyledi: eski gemi arkadaşlarından biri öldü, cenazeye gidememişler. Henk onları çok özlüyor.",
      "satirlar": [
 ("papa", "Henk, je bent stil de laatste tijd.", "Henk, son zamanlarda sessizsin."),
 ("henk", "Ik word oud, jongen. Dan word je stil.", "Yaşlanıyorum, evlat. O zaman sessizleşirsin."),
 ("papa", "Je vrouw zegt dat je je oude collega's mist. Van het schip.", "Karın eski arkadaşlarını özlediğini söylüyor. Gemiden."),
 ("anlatici", "", "Henk bir süre çite bakıyor."),
 ("henk", "We waren met zes. Vijftien jaar op hetzelfde schip. Van Rotterdam naar Duisburg, Bazel, terug. Nu zijn we nog met vier. Dirk ging vorige maand. Ik was er niet eens bij.", "Altı kişiydik. On beş yıl aynı gemide. Rotterdam'dan Duisburg'a, Basel'e, geri. Şimdi dört kişi kaldık. Dirk geçen ay gitti. Yanında bile değildim."),
 ("papa", "Waar wonen de andere twee?", "Diğer ikisi nerede oturuyor?"),
 ("henk", "Jan in Rotterdam. Piet in Dordrecht. Gerrit in een verzorgingshuis, hij is erg ziek. Ik heb ze in tien jaar niet gezien. Ik rij niet meer. En de trein is zo ingewikkeld geworden.", "Jan Rotterdam'da. Piet Dordrecht'te. Gerrit bir bakımevinde, çok hasta. On yıldır görmedim onları. Artık araba kullanmıyorum. Ve tren o kadar karmaşık oldu ki."),
 ("anlatici", "", "Murat o akşam Elif'e anlatıyor. Elif'in aklına bir şey geliyor."),
 ("mama", "Ik ga elke donderdag naar Rotterdam. Voor mijn ouders. Neem Henk mee. En zoek die Jan.", "Her perşembe Rotterdam'a gidiyorum. Annemle babam için. Henk'i de götür. Ve o Jan'ı bul."),
 ("anlatici", "", "İki hafta sonra. Bir perşembe. Rotterdam limanının yanında bir kafe. Henk camın yanında oturuyor. Kapı açılıyor."),
 ("anlatici", "", "Yaşlı bir adam, bastonlu. Arkasında daha da yaşlı bir başka adam, kızının kolunda."),
 ("henk", "Jan. Piet.", "Jan. Piet."),
 ("anlatici", "", "Kimse bir şey demiyor. Üç yaşlı adam birbirine sarılıyor. Uzun süre. Garson kahveleri masaya bırakıyor ve hiçbir şey söylemeden gidiyor."),
 ("anlatici", "", "Üç saat sonra. Murat onları almaya geliyor. Masada boş fincanlar, bir tabak dolusu kurabiye kırıntısı, eski fotoğraflar."),
 ("henk", "Murat. Dit is Jan. Hij heeft me in negentienachtenzestig uit het water getrokken.", "Murat. Bu Jan. Bin dokuz yüz altmış sekizde beni sudan çıkardı."),
 ("meneer", "En jij hebt mij in zeventig mijn vrouw laten ontmoeten. We staan quitte.", "Sen de yetmişte beni karımla tanıştırdın. Ödeştik."),
 ("anlatici", "", "Arabada Henk camdan dışarı bakıyor. Ama artık sessiz değil."),
 ("henk", "Elke maand. Afgesproken. Eerste donderdag. Ik neem de trein. Ik leer het wel weer.", "Her ay. Anlaştık. İlk perşembe. Trene bineceğim. Yine öğrenirim.")]},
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
