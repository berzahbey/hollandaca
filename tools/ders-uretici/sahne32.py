# Sahne, hayal ve kalıplar: 67, 68, 69, 70, 71, 72 (aşama 4, grup 6).
import json, sys
H = {
67: {"de bijeenkomst": "Okul salonunda plastik sandalyeler. Ön sırada belediyeden takım elbiseli biri.", "het applaus": "Salon birden alkışlarla doluyor. Biri ıslık çalıyor.", "de piep": "Telesekreterde kısa bir sinyal sesi. Sonra anneannenin sesi."},
68: {"het reuzenrad": "Dev bir dönme dolap. Kabin tepede sallanıyor. Aşağıda insanlar karınca gibi.", "de suikerspin": "Pembe pamuk şeker yüzüne yapışıyor. Parmakların cıvık cıvık.", "het spookhuis / het spook": "Karanlık bir tünel. Birden önüne beyaz bir hayalet atlıyor."},
69: {"het klimaat": "Dünya haritası. Her yıl biraz daha kırmızı.", "de uitlaat": "Arabanın arkasından gri bir duman çıkıyor. Kokusu boğazını yakıyor.", "het kraanwater": "Musluğu açıyorsun. Soğuk, temiz su bardağa doluyor."},
70: {"stressbestendig": "Telefon çalıyor, e-postalar yağıyor, patron bağırıyor. Sen sakin sakin çayını içiyorsun.", "het uurtarief": "Bir saat çalışıyorsun. Hesabına küçük bir rakam yazılıyor.", "de bijbaan": "Okuldan sonra bir süpermarkette raf diziyorsun. İlk maaşın cebinde."},
71: {"de wetenschapper": "Beyaz önlük, mikroskop, renkli sıvılar. Biri sevinçle bağırıyor: buldum!", "de kraanmachinist": "Göğe uzanan bir vincin tepesinde küçük bir kabin. Aşağıda bütün şehir.", "de schipper": "Bir mavna kanalda yavaşça ilerliyor. Dümende piposuyla yaşlı bir adam."},
72: {"de voorrijkosten": "Teknisyen beş dakika çalışıyor. Faturada yazıyor: sadece gelmenin ücreti altmış avro.", "het lidmaatschap / het lid": "Cüzdanında bir spor kulübü kartı. Üstünde adın ve fotoğrafın.", "het gebod / het verbod": "Bir tabela: kırmızı daire, içinde çizilmiş bir köpek."},
}
K = {
67: [("Waar is de bijeenkomst?", "Toplantı nerede?"), ("Spreek na de piep!", "Sinyal sesinden sonra konuşun!"), ("Zullen we naar de toespraak gaan?", "Konuşmaya gidelim mi?"), ("Ik verwacht dat de straat lang dicht is.", "Sokağın uzun süre kapalı kalacağını bekliyorum."), ("Niet op de stoep parkeren!", "Kaldırıma park etme!"), ("Nee, het consulaat is niet hier. Het is in Rotterdam.", "Hayır, konsolosluk burada değil. Rotterdam'da."), ("Ik had de brief zonder postzegel gepost.", "Mektubu pulsuz postaya atmıştım."), ("Iedereen klapt! Groot applaus!", "Herkes alkışlıyor! Büyük alkış!")],
68: [("Wat wil je eerst: de draaimolen of het reuzenrad?", "Önce ne istersin: atlıkarınca mı, dönme dolap mı?"), ("Hou je goed vast!", "Sıkı tutun!"), ("Zullen we naar het concert gaan?", "Konsere gidelim mi?"), ("Ik denk dat de tentoonstelling fascinerend is.", "Bence sergi büyüleyici."), ("Niet bang zijn, het is maar een spook!", "Korkma, sadece bir hayalet!"), ("Nee, dat schilderij is niet van Van Gogh.", "Hayır, o tabloyu {Van Gogh} yapmadı."), ("Ik had te veel suikerspin gegeten.", "Çok fazla pamuk şeker yemiştim."), ("Wat een fantastische belevenis!", "Ne harika bir deneyim!")],
69: [("Is het kraanwater hier goed?", "Buradaki musluk suyu iyi mi?"), ("Doe de airconditioning uit!", "Klimayı kapat!"), ("Zullen we vaker fietsen?", "Daha sık bisiklete binelim mi?"), ("Ik denk dat het klimaat verandert.", "Bence iklim değişiyor."), ("Niet zomaar alles weggooien!", "Her şeyi öylece atma!"), ("Nee, dat is geen vliegende schotel. Het is een vliegtuig.", "Hayır, o uçan daire değil. Uçak."), ("We hadden de verwarming de hele nacht aan laten staan.", "Kaloriferi bütün gece açık bırakmıştık."), ("Het werkt! We gebruiken minder energie!", "İşe yarıyor! Daha az enerji kullanıyoruz!")],
70: [("Wat zijn de werktijden?", "Çalışma saatleri ne?"), ("Wees eerlijk in je brief!", "Mektubunda dürüst ol!"), ("Zal ik op die vacature reageren?", "O iş ilanına başvurayım mı?"), ("Ik verwacht dat het werk afwisselend is.", "İşin değişken olmasını bekliyorum."), ("Niet te veel eisen in de advertentie!", "İlanda çok fazla şey isteme!"), ("Nee, ik ben niet competitief. Ik ben geduldig.", "Hayır, rekabetçi değilim. Sabırlıyım."), ("Ik had de verkeerde brief gestuurd.", "Yanlış mektubu göndermiştim."), ("Je bent aangenomen!", "İşe alındın!")],
71: [("Wat wil jij later worden?", "Büyüyünce ne olmak istiyorsun?"), ("Vraag het de makelaar!", "Emlakçıya sor!"), ("Zullen we naar de opticien gaan?", "Gözlükçüye gidelim mi?"), ("Ik denk dat ze een goede chirurg wordt.", "Bence iyi bir cerrah olacak."), ("Niet de agent boos maken!", "Polisi kızdırma!"), ("Nee, een notaris is geen advocaat.", "Hayır, noter avukat değil."), ("Ik had gedacht dat hij de eigenaar was.", "Onun sahibi olduğunu sanmıştım."), ("Ze is wetenschapper geworden!", "Bilim insanı oldu!")],
72: [("Krijg ik een vergoeding voor de reiskosten?", "Yol masrafı için ödenek alıyor muyum?"), ("Lees eerst de regeling!", "Önce düzenlemeyi oku!"), ("Zullen we lid worden?", "Üye olalım mı?"), ("Ik verwacht dat het onderhoud duur is.", "Bakımın pahalı olmasını bekliyorum."), ("Hier geldt een verbod op honden!", "Burada köpek yasağı var!"), ("Nee, dat is geen winst. Dat is verlies.", "Hayır, bu kâr değil. Bu zarar."), ("Ik had de voorrijkosten niet gezien.", "Gelme ücretini görmemiştim."), ("Goed advies! Het heeft geholpen!", "İyi tavsiye! İşe yaradı!")],
}
S = {
67: {"giris": "Sokaklarında kanalizasyon yenilenecek. Belediye okul salonunda bir bilgilendirme toplantısı yapıyor. Henk ön sırada, elinde bir kâğıt dolusu soru.",
      "satirlar": [
 ("meneer", "Goedenavond. Ik ben de wethouder. Het riool in uw straat is honderd jaar oud.", "İyi akşamlar. Ben belediye meclis üyesiyim. Sokağınızdaki kanalizasyon yüz yaşında."),
 ("meneer", "Dus we gaan het vervangen. Het duurt ongeveer drie maanden.", "Yani onu değiştireceğiz. Yaklaşık üç ay sürüyor."),
 ("henk", "Drie maanden? En mijn auto dan?", "Üç ay mı? Peki benim arabam?"),
 ("meneer", "Er is een parkeerplaats vlakbij. Op vijf minuten afstand.", "Yakında bir otopark var. Beş dakika uzaklıkta."),
 ("henk", "En de vuilniswagen? Komt de gemeentereiniging nog?", "Peki çöp kamyonu? Temizlik işleri hâlâ gelecek mi?"),
 ("meneer", "Ja. U zet de container aan het eind van de straat.", "Evet. Konteyneri sokağın sonuna koyuyorsunuz."),
 ("anlatici", "", "Henk on beş soru daha soruyor. Salondakiler saatlerine bakıyor. Sonra Murat elini kaldırıyor."),
 ("papa", "Ik heb één vraag. Mijn buurvrouw zit in een rolstoel. Is de stoep dan nog toegankelijk?", "Bir sorum var. Komşum tekerlekli sandalyede. Kaldırım o zaman da ulaşılabilir olacak mı?"),
 ("meneer", "Goede vraag. Daar hadden we nog niet aan gedacht. We maken een pad van platen.", "Güzel soru. Bunu henüz düşünmemiştik. Plakalardan bir yol yapacağız."),
 ("anlatici", "", "Salon alkışlıyor. Henk biraz bozuluyor."),
 ("henk", "Die vraag stond ook op mijn lijst. Op nummer zestien.", "O soru benim listemde de vardı. On altıncı sırada."),
 ("anlatici", "", "Eve dönüyorlar. Telesekreterde bir mesaj var. Sinyal sesi."),
 ("oma", "Murat, met oma. Je telefoon staat weer uit. Of je bent hem weer kwijt.", "Murat, ben anneanne. Telefonun yine kapalı. Ya da yine kaybettin."),
 ("papa", "Allebei.", "İkisi de.")]},
68: {"giris": "Kasabaya lunapark geldi. Can dönme dolaba binmek istiyor. Murat dağları sever ama yükseklikten korkar.",
      "satirlar": [
 ("can", "Het reuzenrad! Papa, mee!", "Dönme dolap! Baba, gel!"),
 ("papa", "Eerst de draaimolen. Die is lekker laag.", "Önce atlıkarınca. O güzel alçak."),
 ("deniz", "Papa is bang.", "Babam korkuyor."),
 ("papa", "Ik ben niet bang. Bergen staan stil. Dat ding beweegt.", "Korkmuyorum. Dağlar yerinde durur. O şey hareket ediyor."),
 ("anlatici", "", "Sonunda biniyorlar. Kabin yukarı çıkıyor. En tepede duruyor. Rüzgâr esiyor, kabin sallanıyor."),
 ("can", "Kijk! Ons huis! En Henk!", "Bak! Evimiz! Ve Henk!"),
 ("papa", "Ik kijk niet. Ik kijk naar de lucht.", "Bakmıyorum. Gökyüzüne bakıyorum."),
 ("anlatici", "", "Aşağı iniyorlar. Murat'ın bacakları titriyor. Deniz hayalet evini gösteriyor."),
 ("deniz", "Nu het spookhuis!", "Şimdi hayalet evi!"),
 ("papa", "Dat is voor kinderen. Ik wacht hier.", "O çocuklar için. Ben burada beklerim."),
 ("anlatici", "", "Elif ile çocuklar giriyor. Beş dakika sonra çıkıyorlar. Gülüyorlar."),
 ("mama", "Het spook was Bram.", "Hayalet Bram'dı."),
 ("papa", "Bram? Mijn collega?", "Bram mı? İş arkadaşım mı?"),
 ("meneer", "Bijbaan in het weekend, Murat. Zeg het niet tegen Willem.", "Hafta sonu ek iş, Murat. Willem'e söyleme."),
 ("can", "Hij was helemaal niet eng.", "Hiç de korkunç değildi."),
 ("meneer", "Dat zegt iedereen. Daarom krijg ik ook weinig geld.", "Herkes öyle diyor. Zaten o yüzden az para alıyorum.")]},
69: {"giris": "Deniz okulda iklim projesi yapıyor. Bir hafta boyunca evdeki herkesi denetliyor. Elinde bir defter.",
      "satirlar": [
 ("deniz", "Papa, je hebt de auto genomen. Naar de bakker. Tweehonderd meter.", "Baba, arabayı aldın. Fırına. İki yüz metre."),
 ("papa", "Het regende.", "Yağmur yağıyordu."),
 ("deniz", "Een beetje. Ik schrijf het op.", "Birazcık. Yazıyorum."),
 ("anlatici", "", "Deniz defterine yazıyor. Sonra mutfağa giriyor."),
 ("deniz", "Mama, waarom koop je water in flessen? Het kraanwater is hier heel goed.", "Anne, neden şişe su alıyorsun? Burada musluk suyu çok iyi."),
 ("mama", "Gewoonte. In Turkije dronken we nooit kraanwater.", "Alışkanlık. Türkiye'de hiç musluk suyu içmezdik."),
 ("deniz", "Maar we zijn niet in Turkije. Ik schrijf het op.", "Ama Türkiye'de değiliz. Yazıyorum."),
 ("anlatici", "", "Can'ın odası. Işık açık, Can yok."),
 ("deniz", "Can! Het licht! De aarde!", "Can! Işık! Dünya!"),
 ("can", "Ik was maar even weg!", "Sadece bir dakikalığına çıkmıştım!"),
 ("anlatici", "", "Hafta sonu. Deniz sonuçları okuyor."),
 ("deniz", "Deze week: papa vier keer met de auto. Mama twaalf flessen water. Can zeven keer het licht aan.", "Bu hafta: babam dört kez arabayla. Annem on iki şişe su. Can yedi kez ışık açık."),
 ("papa", "En jij?", "Ya sen?"),
 ("deniz", "Ik? Ik ben perfect.", "Ben mi? Ben mükemmelim."),
 ("mama", "Je hebt elke avond een uur gedoucht.", "Her akşam bir saat duş aldın."),
 ("deniz", "... Dat schrijf ik niet op.", "... Onu yazmıyorum.")]},
70: {"giris": "Murat ekibine yeni biri arıyor. Patronu Willem ile birlikte iş ilanını yazıyorlar.",
      "satirlar": [
 ("baas", "Zelfstandig. Stressbestendig. Flexibel. Creatief. Communicatief.", "Bağımsız. Strese dayanıklı. Esnek. Yaratıcı. İletişimi güçlü."),
 ("baas", "Prestatiegericht. Hardwerkend. En vijf talen.", "Sonuç odaklı. Çalışkan. Ve beş dil."),
 ("papa", "Willem, dat is geen collega. Dat is een superheld.", "Willem, bu bir iş arkadaşı değil. Bu bir süper kahraman."),
 ("baas", "Wat wil jij dan?", "Peki sen ne istiyorsun?"),
 ("papa", "Iemand die geduldig is. En die op tijd komt.", "Sabırlı biri. Ve zamanında gelen."),
 ("baas", "Dat is alles?", "Hepsi bu mu?"),
 ("papa", "En die de notulen maakt.", "Ve tutanağı tutan."),
 ("anlatici", "", "İlan çıkıyor. Bir hafta sonra Murat'ın masasında kırk mektup. Birini okuyor ve gülümsüyor."),
 ("papa", "Luister. 'Ik ben niet stressbestendig. Maar ik ben eerlijk. En ik kom altijd op tijd.'", "Dinle. 'Strese dayanıklı değilim. Ama dürüstüm. Ve her zaman zamanında gelirim.'"),
 ("baas", "Die is eerlijk, ja.", "Bu dürüst, evet."),
 ("anlatici", "", "Görüşme günü. Genç bir kadın içeri giriyor. Tam dokuzda."),
 ("mevrouw", "Goedemorgen. Ik ben precies op tijd. Dat had ik beloofd.", "Günaydın. Tam zamanında geldim. Söz vermiştim."),
 ("papa", "Dat zie ik. Kun je ook notulen maken?", "Görüyorum. Tutanak da tutabilir misin?"),
 ("mevrouw", "Natuurlijk. Wil je het verslag van dit gesprek? Ik heb al meegeschreven.", "Tabii ki. Bu görüşmenin raporunu ister misin? Zaten not alıyordum."),
 ("papa", "Willem. Ze is aangenomen.", "Willem. İşe alındı.")]},
71: {"giris": "Can'ın okulunda meslek günü var. Ödev: evde herkese ne iş yaptıklarını sor. Can bütün aileyi sorguya çekiyor.",
      "satirlar": [
 ("can", "Papa, wat doe jij?", "Baba, sen ne yapıyorsun?"),
 ("papa", "Ik ben ingenieur. Ik bedenk hoe bruggen sterk blijven.", "Mühendisim. Köprülerin nasıl sağlam kalacağını düşünüyorum."),
 ("can", "Saai. Henk, wat deed jij vroeger?", "Sıkıcı. Henk, sen eskiden ne yapardın?"),
 ("henk", "Ik was schipper. Veertig jaar op het water. Van Rotterdam tot Bazel.", "Kaptandım. Kırk yıl suyun üstünde. {Rotterdam} ile {Bazel} arasında."),
 ("can", "Met een eigen boot?", "Kendi teknenle mi?"),
 ("henk", "Ik was de eigenaar. En de kapitein. En de kok.", "Sahibiydim. Kaptanıydım. Ve aşçısıydım."),
 ("anlatici", "", "Can not alıyor. Sonra Deniz'e dönüyor."),
 ("deniz", "Ik word wetenschapper. Ik ga het klimaat redden.", "Ben bilim insanı olacağım. İklimi kurtaracağım."),
 ("can", "En jij, mama?", "Ya sen, anne?"),
 ("mama", "Ik werk op een school. Ik help kinderen die nog geen Nederlands spreken.", "Bir okulda çalışıyorum. Henüz Hollandaca konuşmayan çocuklara yardım ediyorum."),
 ("can", "Zoals papa vroeger.", "Babamın eskiden olduğu gibi."),
 ("papa", "Hé!", "Hey!"),
 ("anlatici", "", "Ertesi gün okulda. Öğretmen Can'a soruyor."),
 ("juf", "Can, wat wil jij later worden?", "Can, sen büyüyünce ne olmak istiyorsun?"),
 ("can", "Dierenverzorger. Of kraanmachinist. Of schipper met een eigen boot. En dan is Henk de kok.", "Hayvan bakıcısı. Ya da vinç operatörü. Ya da kendi teknesi olan bir kaptan. O zaman Henk aşçı olur.")]},
72: {"giris": "Musluk bozuldu. Teknisyen geldi, beş dakika çalıştı, gitti. Bugün fatura geldi.",
      "satirlar": [
 ("papa", "Honderdtwintig euro! Voor vijf minuten!", "Yüz yirmi avro! Beş dakika için!"),
 ("mama", "Wat staat er?", "Ne yazıyor?"),
 ("papa", "Voorrijkosten: zestig euro. Arbeid: twintig euro. Onderdeel: veertig euro.", "Gelme ücreti: altmış avro. İşçilik: yirmi avro. Parça: kırk avro."),
 ("mama", "Voorrijkosten? Hij woont om de hoek.", "Gelme ücreti mi? Adam köşede oturuyor."),
 ("anlatici", "", "Henk faturayı görmeye geliyor. Gözlüğünü takıyor."),
 ("henk", "Heb je een opstalverzekering? Of een onderhoudscontract?", "Bina sigortan var mı? Ya da bakım sözleşmen?"),
 ("papa", "Ik weet het niet. Ik heb veel papieren.", "Bilmiyorum. Bir sürü kâğıdım var."),
 ("anlatici", "", "Murat bütün klasörleri masaya döküyor. Henk tek tek bakıyor."),
 ("henk", "Hier. Lidmaatschap van de huurdersvereniging. Je bent lid.", "İşte. Kiracılar derneği üyeliği. Üyesin."),
 ("papa", "Ben ik lid? Sinds wanneer?", "Üye miyim? Ne zamandan beri?"),
 ("henk", "Al drie jaar. Je betaalt elke maand twee euro. En het onderhoud van de kraan is voor de verhuurder.", "Üç yıldır. Her ay iki avro ödüyorsun. Ve muslukların bakımı ev sahibinin işi."),
 ("papa", "Dus ik hoef niet te betalen?", "Yani ödemem gerekmiyor mu?"),
 ("henk", "Nee. Dat is je recht. Stuur de rekening naar de verhuurder.", "Hayır. Bu senin hakkın. Faturayı ev sahibine gönder."),
 ("anlatici", "", "İki hafta sonra. Para geri geliyor."),
 ("papa", "Henk, wat wil je hebben? Een cadeau?", "Henk, ne istersin? Bir hediye?"),
 ("henk", "Nee. Maar je mag de papieren wel eens opruimen.", "Hayır. Ama şu kâğıtları bir gün toplayabilirsin.")]},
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
