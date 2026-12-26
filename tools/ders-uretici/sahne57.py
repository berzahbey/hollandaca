# Sahne, hayal ve kalıplar: 310-314 (aşama 4).
import json, sys
H = {
310: {"de burn-out": "Bir masa, açık bir dizüstü, kimse yok. Ekranda okunmamış iki yüz e-posta. Sahibi haftalardır gelmiyor.", "thuiswerken": "Mutfak masasında bilgisayar. Üstünde gömlek, altında pijama. Kamera açık.", "zich ziek melden": "Sabah yedide yataktan bir mesaj yazıyorsun: bugün gelemiyorum. Sesin kısık."},
311: {"vasten": "Öğle arası. Herkes sandviç yiyor. Senin önünde sadece bir bardak su, o da dokunulmamış.", "de iftar": "Uzun bir sofra. Herkes saate bakıyor. Bir hurma, bir bardak su. Sonra herkes aynı anda.", "rekening houden met": "Patron toplantıyı öğleden sabaha alıyor. Sana bakıp hafifçe başını sallıyor."},
312: {"als ik rijk was": "Denizin kıyısında beyaz bir ev. Pencereden dalga sesi. Sonra uyanıyorsun.", "stel dat": "Gözlerini kapatıyorsun. Bir an için her şey mümkün.", "de wens": "Doğum günü pastasının üstünde mumlar. Üflemeden önce bir an sessizlik."},
313: {"hoewel": "Dışarıda yağmur yağıyor. Sen yine de yağmurluğunu giyip bisiklete biniyorsun.", "ondanks": "Rüzgâra karşı pedal çeviriyorsun. Islaksın ama gülümsüyorsun.", "tenzij": "Pencereden gökyüzüne bakıyorsun. Bulut yoksa gidiyoruz."},
314: {"het stembureau": "Bir okul spor salonu. Karton kabinler. Kırmızı bir kalem bir ipe bağlı.", "de stempas": "Elinde adının yazılı olduğu bir kart. İlk kez. Biraz titriyor.", "de uitslag": "Gece televizyonda rakamlar akıyor. Senin oyun da onların içinde bir yerde."},
}
K = {
310: [("Meld je je vandaag ziek?", "Bugün hastalık bildirecek misin?"), ("Zet je camera aan!", "Kameranı aç!"), ("Zal ik morgen thuiswerken?", "Yarın evden mi çalışayım?"), ("Ik denk dat ze een paar maanden wegblijft.", "Birkaç ay gelmeyeceğini düşünüyorum."), ("Niet om tien uur 's avonds nog mailen!", "Akşam onda hâlâ e-posta atma!"), ("Nee, een burn-out is geen luiheid.", "Hayır, tükenmişlik tembellik değil."), ("Ik had niet gezien dat ze zo moe was.", "O kadar yorgun olduğunu görmemiştim."), ("Ze is weer terug. Halve dagen, maar ze is terug!", "Geri döndü. Yarım gün, ama döndü!")],
311: [("Waarom eet je niet?", "Neden yemiyorsun?"), ("Leg het eens uit!", "Bir anlat bakalım!"), ("Zullen we het team uitnodigen voor een iftar?", "Ekibi iftara davet edelim mi?"), ("Om negen uur mogen we eten.", "Saat dokuzda yiyebiliriz."), ("Niet voor me koken, ik eet pas vanavond!", "Benim için yemek yapma, ancak akşam yiyorum!"), ("Nee, ook water mag niet.", "Hayır, su da olmaz."), ("Ik had gedacht dat het niet zo moeilijk was.", "Bu kadar zor olmadığını sanmıştım."), ("Ik heb het een hele dag volgehouden!", "Bütün gün dayandım!")],
312: [("Wat zou jij doen als je de loterij won?", "Piyangoyu kazansan ne yapardın?"), ("Stel dat je nog eens twintig was. Vertel!", "Diyelim ki yine yirmi yaşındasın. Anlat!"), ("Zou je met me naar zee willen gaan?", "Benimle denize gitmek ister miydin?"), ("Als ik tijd had, zou ik weer saz spelen.", "Vaktim olsa yine saz çalardım."), ("Als ik jou was, zou ik niet wachten!", "Senin yerinde olsam beklemezdim!"), ("Nee, ik zou niet terug willen. Ik ben hier gelukkig.", "Hayır, geri dönmek istemezdim. Burada mutluyum."), ("Als ik het geweten had, was ik eerder gekomen.", "Bilseydim daha erken gelirdim."), ("Misschien hoeven we niet rijk te zijn.", "Belki zengin olmamız gerekmiyor.")],
313: [("Ga je fietsen, hoewel het regent?", "Yağmur yağmasına rağmen bisiklete mi bineceksin?"), ("Neem de fiets in plaats van de auto!", "Araba yerine bisikleti al!"), ("Zullen we gaan, tenzij het onweert?", "Fırtına olmazsa gidelim mi?"), ("Ondanks de wind kom ik op tijd.", "Rüzgâra rağmen zamanında gelirim."), ("Niet klagen, terwijl je zelf de auto wilde laten staan!", "Arabayı bırakmak isteyen sen olduğun halde şikâyet etme!"), ("Nee, behalve maandag fiets ik elke dag.", "Hayır, pazartesi hariç her gün bisiklete biniyorum."), ("Hoewel ik het had beloofd, nam ik toch de auto.", "Söz vermiş olmama rağmen yine de arabayı aldım."), ("Zelfs met regen: twee weken elke dag gefietst!", "Yağmura rağmen: iki hafta her gün bisiklet!")],
314: [("Op welke partij stem jij?", "Hangi partiye oy veriyorsun?"), ("Neem je stempas en je paspoort mee!", "Oy kartını ve pasaportunu yanına al!"), ("Zullen we samen gaan stemmen?", "Birlikte oy vermeye gidelim mi?"), ("Vanavond weten we de uitslag.", "Bu akşam sonucu öğreneceğiz."), ("Niet aan iemand vertellen wat je hebt gestemd, als je dat niet wilt!", "İstemiyorsan kime oy verdiğini kimseye söyleme!"), ("Nee, voor de Tweede Kamer mag ik nog niet stemmen.", "Hayır, meclis seçiminde henüz oy veremiyorum."), ("Ik had bijna mijn paspoort vergeten.", "Az kalsın pasaportumu unutuyordum."), ("Ik heb gestemd! Voor het eerst!", "Oy verdim! İlk kez!")],
}
S = {
310: {"giris": "Sophie üç haftadır gelmiyor. Murat onun ekip lideri. İşyeri hekimi aradı. Murat suçluluk duyuyor.",
      "satirlar": [
 ("anlatici", "", "Murat'ın ofisi. Telefon hoparlörde. Karşısında Willem."),
 ("mevrouw", "Ik ben de bedrijfsarts. Sophie is overwerkt. Het is een burn-out. Ze blijft minstens drie maanden thuis.", "Ben işyeri hekimiyim. Sophie aşırı yorgun. Tükenmişlik. En az üç ay evde kalacak."),
 ("anlatici", "", "Telefon kapanıyor. Murat bir süre konuşmuyor."),
 ("papa", "Ze stuurde mails om elf uur 's nachts. Ik dacht: wat een harde werker.", "Gece on birde e-posta atıyordu. Ne çalışkan diye düşündüm."),
 ("baas", "Dat dachten we allemaal.", "Hepimiz öyle düşündük."),
 ("papa", "Ik had het moeten zien. Ik ben haar teamleider.", "Görmeliydim. Ben onun ekip lideriyim."),
 ("baas", "Dan zie je het de volgende keer. Bel haar. Niet over werk.", "O zaman bir dahaki sefere görürsün. Onu ara. İş hakkında değil."),
 ("anlatici", "", "Akşam. Murat mutfakta. Sophie'yi arıyor. Uzun bir sessizlik, sonra yorgun bir ses."),
 ("papa", "Sophie? Met Murat. Ik bel niet over werk. Ik wil weten hoe het met je gaat.", "Sophie? Ben Murat. İş için aramıyorum. Nasıl olduğunu öğrenmek istiyorum."),
 ("mevrouw", "Slecht. Ik slaap niet. Ik voel me schuldig dat ik er niet ben.", "Kötü. Uyuyamıyorum. Orada olmadığım için kendimi suçlu hissediyorum."),
 ("papa", "Niemand is boos. Jouw werk wacht. Eerst word jij beter.", "Kimse kızgın değil. İşin bekler. Önce sen iyileş."),
 ("anlatici", "", "Ertesi gün Murat ekibine yeni bir kural yazıyor: akşam sekizden sonra e-posta yok. Kendisi dahil."),
 ("anlatici", "", "Üç ay sonra. Bir pazartesi sabahı. Sophie kapıda, elinde bir kutu kurabiye."),
 ("mevrouw", "Ik meld me beter. Halve dagen. Voor nu.", "İyileştiğimi bildiriyorum. Yarım gün. Şimdilik."),
 ("papa", "Welkom terug. En om vijf uur ga je naar huis. Dat is een opdracht van je teamleider.", "Tekrar hoş geldin. Ve saat beşte eve gidiyorsun. Bu ekip liderinin emri.")]},
311: {"giris": "Ramazan, yaz ortasında. Murat on yedi saat oruç tutuyor. İşte kimse tam olarak anlamıyor. Bram soru soruyor.",
      "satirlar": [
 ("meneer", "Je eet niet? Ben je op dieet?", "Yemiyor musun? Diyette misin?"),
 ("papa", "Het is ramadan. Ik vast. Van zonsopgang tot zonsondergang.", "Ramazan. Oruç tutuyorum. Gün doğumundan gün batımına kadar."),
 ("meneer", "Ook geen water?", "Su da mı yok?"),
 ("papa", "Ook geen water.", "Su da yok."),
 ("meneer", "In juni? Dat is... zeventien uur.", "Haziranda mı? Bu... on yedi saat."),
 ("anlatici", "", "Ertesi gün. Willem öğleden sonraki toplantıyı sabaha alıyor. Murat'a bakıp hafifçe başını sallıyor."),
 ("papa", "Dank je, Willem.", "Teşekkürler, Willem."),
 ("baas", "Je bent 's ochtends het scherpst. Dat is gewoon slim plannen.", "Sabahları en keskin halindesin. Bu sadece akıllıca planlama."),
 ("anlatici", "", "Sophie bir şey öneriyor."),
 ("mevrouw", "Mag ik een dag meedoen? Ik wil weten hoe het voelt.", "Bir gün katılabilir miyim? Nasıl bir his olduğunu bilmek istiyorum."),
 ("anlatici", "", "Perşembe. Saat üç. Sophie başını masaya koymuş."),
 ("mevrouw", "Hoe doe je dit dertig dagen?", "Bunu otuz gün nasıl yapıyorsun?"),
 ("papa", "Dag één is het moeilijkst. Daarna went het. Een beetje.", "İlk gün en zoru. Sonra alışıyorsun. Biraz."),
 ("anlatici", "", "Akşam. Murat'ın evi. Uzun bir sofra. Bütün ekip burada. Herkes saate bakıyor."),
 ("mama", "Nog twee minuten.", "İki dakika kaldı."),
 ("anlatici", "", "Sophie elinde bir hurmayla bekliyor. Bram telefonuyla geri sayıyor. Sonra herkes aynı anda."),
 ("mevrouw", "Dit is de lekkerste dadel van mijn hele leven.", "Bu hayatımın en lezzetli hurması."),
 ("meneer", "Volgend jaar doe ik ook een dag mee. Maar alleen als Elif weer kookt.", "Seneye ben de bir gün katılıyorum. Ama sadece Elif yine yemek yaparsa.")]},
312: {"giris": "Yaz akşamı. Henk ve Murat bahçede. Çocuklar uyumuyor, onlar da gelip oturuyor. Can bir oyun başlatıyor: ya olsaydı?",
      "satirlar": [
 ("can", "Henk, als je een superkracht had, welke zou het zijn?", "Henk, bir süper gücün olsa hangisi olurdu?"),
 ("henk", "Dan zou ik weer jong zijn. Zestien. Op het schip.", "O zaman yine genç olurdum. On altı. Gemide."),
 ("can", "Dat is geen superkracht.", "Bu süper güç değil."),
 ("henk", "Als je zo oud bent als ik, wel.", "Benim kadar yaşlı olunca, öyle."),
 ("deniz", "Papa, stel dat je nog in Turkije woonde. Wat zou je nu doen?", "Baba, diyelim ki hâlâ Türkiye'de yaşıyorsun. Şimdi ne yapıyor olurdun?"),
 ("anlatici", "", "Murat uzun süre düşünüyor. Bahçede bir kedi geçiyor."),
 ("papa", "Dan zou ik nu op het dak zitten bij opa in het dorp. Thee drinken. En naar de sterren kijken.", "O zaman şimdi köyde dedenin damında oturuyor olurdum. Çay içiyor. Ve yıldızlara bakıyor."),
 ("deniz", "Zou je dat liever willen?", "Bunu mu tercih ederdin?"),
 ("papa", "Soms. Maar dan zou ik Henk niet kennen. En dan zou jij geen Nederlands spreken.", "Bazen. Ama o zaman Henk'i tanımazdım. Ve sen de Hollandaca konuşmazdın."),
 ("can", "Als ik rijk was, zou ik een snoepwinkel kopen.", "Zengin olsam bir şekerci dükkânı alırdım."),
 ("deniz", "Dan zou je al je tanden kwijt zijn.", "O zaman bütün dişlerini kaybederdin."),
 ("henk", "Murat, als ik jou was, zou ik weer saz spelen. Je hebt hem al twee jaar niet aangeraakt.", "Murat, senin yerinde olsam yine saz çalardım. İki yıldır ona dokunmadın."),
 ("papa", "Als ik tijd had...", "Vaktim olsaydı..."),
 ("henk", "Tijd heb je nu. Het is negen uur. Het is zomer.", "Vaktin şimdi var. Saat dokuz. Yaz."),
 ("anlatici", "", "Murat içeri giriyor. Bir dakika sonra elinde saz. Biraz akort. Sonra yavaş bir ezgi."),
 ("anlatici", "", "Karim'lerin penceresi açılıyor. Fatima dinliyor. Bir sonraki şarkıda Karim bir darbukayla geliyor."),
 ("can", "Als het altijd zo was, zou ik nooit naar bed willen.", "Hep böyle olsa hiç yatmak istemezdim.")]},
313: {"giris": "Fizyoterapist Murat'a her gün hareket etmesini söyledi. Murat işe bisikletle gideceğine söz verdi. Pazartesi sabahı yağmur yağıyor.",
      "satirlar": [
 ("mama", "Het regent. Neem je toch de fiets?", "Yağmur yağıyor. Yine de bisikleti mi alıyorsun?"),
 ("papa", "Ik had het beloofd. Hoewel het regent, ga ik fietsen.", "Söz vermiştim. Yağmur yağsa da bisiklete bineceğim."),
 ("anlatici", "", "Murat yağmurluğu giyiyor. Kapıyı açıyor. Rüzgâr. Yağmur yatay geliyor. Kapıyı kapatıyor."),
 ("papa", "Misschien vandaag de auto. Behalve vandaag fiets ik elke dag.", "Belki bugün araba. Bugün hariç her gün bisiklete binerim."),
 ("deniz", "Dat zei je vorige week ook. Elke dag behalve maandag. En dinsdag. En woensdag.", "Geçen hafta da öyle demiştin. Pazartesi hariç her gün. Ve salı. Ve çarşamba."),
 ("anlatici", "", "Murat kızına bakıyor. Sonra tekrar kapıyı açıyor."),
 ("anlatici", "", "Yirmi dakika sonra. Ofisin önü. Murat sırılsıklam. Ayakkabılarından su akıyor."),
 ("meneer", "Je bent op de fiets gekomen? In dit weer?", "Bisikletle mi geldin? Bu havada?"),
 ("papa", "Ondanks het weer. Dat is iets anders.", "Bu havaya rağmen. O başka bir şey."),
 ("meneer", "Welkom in Nederland. Hier fietst iedereen, tenzij het hagelt. En dan ook.", "Hollanda'ya hoş geldin. Burada herkes bisiklete biner, dolu yağmadıkça. Ve dolu yağınca da."),
 ("anlatici", "", "İki hafta sonra. Murat'ın sırt ağrısı neredeyse geçti. Ama bir şey daha oldu."),
 ("papa", "Ik heb in plaats van zestig nu achtenvijftig kilo... nee, wacht. In plaats van negentig nu zevenentachtig.", "Altmış yerine artık elli sekiz kilo... yok, dur. Doksan yerine artık seksen yedi."),
 ("mama", "Zonder dieet!", "Diyetsiz!"),
 ("papa", "Wel met regen.", "Ama yağmurla."),
 ("anlatici", "", "Ertesi pazartesi güneş açıyor. Murat bisikletin başında duruyor. Sonra Henk'in kapısı açılıyor."),
 ("henk", "Wacht even. Ik fiets mee tot de brug. Mijn dokter zegt het ook.", "Bir dakika. Köprüye kadar ben de geliyorum. Benim doktor da öyle diyor."),
 ("anlatici", "", "İki adam, biri yetmişlerinde, biri kırklarında. Yan yana pedal çeviriyorlar, ikisi de hafif nefes nefese.")]},
314: {"giris": "Belediye seçimi. Elif beş yıldır burada. İlk kez oy verebiliyor. Bütün gece hangi partiyi seçeceğini okudu.",
      "satirlar": [
 ("mama", "Stempas. Paspoort. Pen? Nee, die hebben ze daar.", "Oy kartı. Pasaport. Kalem? Yok, orada var."),
 ("papa", "Je bent zenuwachtiger dan bij je sollicitatie.", "İş görüşmesinden daha gerginsin."),
 ("mama", "In Turkije stemde ik ook. Maar hier is het nieuw. Hier ben ik nieuw.", "Türkiye'de de oy verirdim. Ama burada yeni. Burada ben yeniyim."),
 ("can", "Mag ik mee? Ik wil zien hoe het gaat.", "Ben de gelebilir miyim? Nasıl olduğunu görmek istiyorum."),
 ("anlatici", "", "Okulun spor salonu. Karton kabinler. Masada iki gönüllü. Biri Henk."),
 ("henk", "Goedemorgen, mevrouw. Uw stempas en legitimatie, alstublieft.", "Günaydın hanımefendi. Oy kartınız ve kimliğiniz lütfen."),
 ("mama", "Henk! Jij zit hier?", "Henk! Sen burada mı oturuyorsun?"),
 ("henk", "Elke verkiezing. Al dertig jaar. Mevrouw, ik ken u niet. Regels zijn regels.", "Her seçimde. Otuz yıldır. Hanımefendi, sizi tanımıyorum. Kural kuraldır."),
 ("anlatici", "", "Henk göz kırpıyor. Elif bir oy pusulası alıyor. Uzun bir kâğıt. Yüzlerce isim."),
 ("can", "Mama, welke kies je?", "Anne, hangisini seçiyorsun?"),
 ("mama", "Dat is geheim. Dat is het mooie van stemmen.", "O bir sır. Oy vermenin güzel yanı bu."),
 ("anlatici", "", "Kabinde Elif kırmızı kalemle bir kutuyu dolduruyor. Elini biraz titretiyor. Sonra kâğıdı katlayıp sandığa atıyor."),
 ("can", "Mag ik hem erin doen?", "Ben atabilir miyim?"),
 ("henk", "Jij mag over dertien jaar. Ik bewaar een plekje.", "Sen on üç yıl sonra atabilirsin. Sana bir yer ayırırım."),
 ("anlatici", "", "Akşam. Televizyonda sonuçlar. Elif'in seçtiği aday mahalleden bir kadın. Bir sandalye kazanıyor."),
 ("mama", "Ze is gekozen! Mijn stem zat erbij!", "Seçildi! Benim oyum da içindeydi!"),
 ("papa", "Eén stem van de achttienduizend.", "On sekiz binde bir oy."),
 ("mama", "Eén stem is een stem. Volgend jaar wil ik ook iets doen in de wijk.", "Bir oy da oydur. Seneye ben de mahallede bir şey yapmak istiyorum.")]},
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
