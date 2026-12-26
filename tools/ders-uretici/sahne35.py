# Sahne, hayal ve kalıplar: 117, 118, 123, 132, 35, 36 (aşama 4, grup 9).
import json, sys
H = {
117: {"wissen": "Bir tuşa basıyorsun. Ekrandaki bütün dosyalar bir anda yok oluyor. Midene bir taş oturuyor.", "het verlof": "Masanın üstünde bir valiz fotoğrafı. Takvimde iki hafta boyunca tek kelime: tatil.", "de prioriteit": "Bir liste. En üstte kırmızı kalemle tek bir iş, altı çizili."},
118: {"de muis": "Mutfakta, buzdolabının altından küçük gri bir burun çıkıyor. Bıyıklar titriyor.", "de naald": "İnce bir iğnenin deliğinden ipliği geçirmeye çalışıyorsun. Gözlerin kısılıyor.", "de zonsondergang": "Gökyüzü turuncu, sonra pembe, sonra mor. Güneş çatıların arkasında kayboluyor."},
123: {"de scène": "Bir sahne, perde açılıyor, ışıklar bir kızın yüzüne düşüyor. Salon nefesini tutuyor.", "het script": "Kenarları kıvrılmış kâğıtlar, sarı kalemle çizilmiş satırlar.", "de menigte": "Yüzlerce kişi aynı anda ayağa kalkıyor. Alkış dalga gibi geliyor."},
132: {"met de deur in huis vallen": "Biri odaya giriyor, oturmadan söylüyor: bir şey istiyorum.", "door de mand vallen": "Bir yalan söylüyorsun. Sonra herkesin gözü önünde ortaya çıkıyor.", "op rolletjes lopen": "Her şey yağ gibi akıyor. Bir çark dönüyor, öbürü de dönüyor."},
35: {"het onweer": "Gökyüzü yarılıyor. Bir şimşek, saydığın üç saniye, sonra gök gürültüsü.", "de storm": "Ağaçlar yere kadar eğiliyor. Bir çöp kutusu sokakta yuvarlanıyor.", "opklaren": "Bulutlar aralanıyor. Islak sokağa birden güneş vuruyor."},
36: {"de file": "Önünde kilometrelerce kırmızı fren lambası. Kimse kıpırdamıyor.", "de omleiding": "Sarı bir tabela, bir ok. Hiç bilmediğin bir köy yoluna sapıyorsun.", "de wegwerkzaamheden": "Turuncu yelekli adamlar, dubalar, asfalt kokusu."},
}
K = {
117: [("Waar staat dat bestand?", "O dosya nerede?"), ("Wis niets zonder te vragen!", "Sormadan hiçbir şey silme!"), ("Zal ik het nog een keer nakijken?", "Bir kez daha kontrol edeyim mi?"), ("Ik verwacht dat het nieuwe systeem beter werkt.", "Yeni sistemin daha iyi çalışmasını bekliyorum."), ("Niet op die knop drukken!", "O tuşa basma!"), ("Nee, dat is niet het juiste ontwerp.", "Hayır, bu doğru tasarım değil."), ("Ik had alles per ongeluk gewist.", "Her şeyi yanlışlıkla silmiştim."), ("Getest en succesvol!", "Test edildi ve başarılı!")],
118: [("Waar is de hamer?", "Çekiç nerede?"), ("Geef me de naald!", "İğneyi ver!"), ("Zal ik de knoop aannaaien?", "Düğmeyi dikeyim mi?"), ("Ik denk dat er een muis in huis is.", "Bence evde bir fare var."), ("Niet de stapel omgooien!", "Yığını devirme!"), ("Nee, dat is geen muis. Dat is je sok.", "Hayır, o fare değil. O senin çorabın."), ("Ik had de cake te lang gebakken.", "Keki çok uzun pişirmiştim."), ("Wat een mooie zonsondergang!", "Ne güzel bir gün batımı!")],
123: [("Wat is de titel van het stuk?", "Oyunun adı ne?"), ("Leer je tekst!", "Repliklerini ezberle!"), ("Zal ik de link naar opa sturen?", "Bağlantıyı dedeme göndereyim mi?"), ("Ik hoop dat ik mijn tekst niet vergeet.", "Umarım repliklerimi unutmam."), ("Niet filmen tijdens de voorstelling!", "Gösteri sırasında çekim yapma!"), ("Nee, dat is geen kritiek. Dat is een tip.", "Hayır, bu eleştiri değil. Bu bir tavsiye."), ("Ik was mijn tekst vergeten.", "Repliğimi unutmuştum."), ("Wat een applaus! Je was geweldig!", "Ne alkış! Harikaydın!")],
132: [("Mag ik met de deur in huis vallen?", "Lafı dolandırmadan söyleyebilir miyim?"), ("Schuif het niet op de lange baan!", "Bunu sürüncemede bırakma!"), ("Zullen we het gewoon proberen? Er zit niets anders op.", "Sadece deneyelim mi? Başka çare yok."), ("Ik denk dat het uit de hand loopt.", "Bence işler çığırından çıkıyor."), ("Niet doen alsof je het snapt!", "Anlıyormuş gibi yapma!"), ("Nee, daar heb ik geen kaas van gegeten.", "Hayır, ben o işten hiç anlamam."), ("Ik ben flink tegen de lamp gelopen.", "Fena yakalandım."), ("Het loopt op rolletjes!", "Her şey tıkırında!")],
35: [("Wat zegt het weerbericht?", "Hava durumu ne diyor?"), ("Neem een paraplu mee!", "Yanına şemsiye al!"), ("Zullen we wachten tot het opklaart?", "Hava açılana kadar bekleyelim mi?"), ("Ze voorspellen onweer voor vanmiddag.", "Öğleden sonra için gök gürültülü fırtına bekleniyor."), ("Niet fietsen bij code oranje!", "Turuncu alarmda bisiklete binme!"), ("Nee, het is niet zonnig. Het is bewolkt.", "Hayır, hava güneşli değil. Bulutlu."), ("Ik had de waarschuwing niet gehoord.", "Uyarıyı duymamıştım."), ("Kijk, het klaart op!", "Bak, hava açılıyor!")],
36: [("Staat er file op de snelweg?", "Otoyolda trafik sıkışıklığı var mı?"), ("Neem de volgende afrit!", "Bir sonraki çıkışı al!"), ("Zullen we met de trein gaan?", "Trenle gidelim mi?"), ("Ik verwacht een uur vertraging.", "Bir saat gecikme bekliyorum."), ("Niet over de vluchtstrook rijden!", "Emniyet şeridinden gitme!"), ("Nee, dit is niet de omleiding. We zijn verdwaald.", "Hayır, bu sapak yolu değil. Kaybolduk."), ("Ik had de afsluiting niet gezien.", "Yol kapanışını görmemiştim."), ("We zijn er! Eindelijk!", "Geldik! Sonunda!")],
}
S = {
117: {"giris": "Şirket yeni bir sisteme geçiyor. Murat tatilden önce son iş olarak eski dosyaları taşıyacak. Bram yardım etmek istiyor. Yeni iş arkadaşı Sophie her şeyi not ediyor.",
      "satirlar": [
 ("papa", "Prioriteit nummer één: alle bestanden naar de nieuwe database. Daarna ga ik met verlof.", "Bir numaralı öncelik: bütün dosyalar yeni veritabanına. Sonra izne çıkıyorum."),
 ("meneer", "Ik help je. Ik ben heel ervaren met systemen.", "Sana yardım ederim. Sistemler konusunda çok deneyimliyim."),
 ("anlatici", "", "Bram klavyeye eğiliyor. Bir tuşa basıyor. Ekranda bir soru: her şeyi silmek istiyor musunuz? Bram onay tuşuna basıyor."),
 ("meneer", "Oké. Klaar. Alles is... weg.", "Tamam. Bitti. Her şey... gitti."),
 ("papa", "Weg? Wat bedoel je, weg?", "Gitti mi? Ne demek gitti?"),
 ("meneer", "Ik dacht dat het de oude kopie was. Ik heb alles gewist.", "Eski kopya sandım. Her şeyi sildim."),
 ("anlatici", "", "Murat sandalyesine çöküyor. Bavulu kapının yanında duruyor. Uçak yarın sabah."),
 ("papa", "Vijf jaar werk. En mijn verlof.", "Beş yıllık iş. Ve iznim."),
 ("anlatici", "", "Sophie sakin sakin bir USB bellek çıkarıyor."),
 ("mevrouw", "Ik heb gisteren een back-up gemaakt. Van alles. Dat leek me noodzakelijk.", "Dün bir yedek aldım. Her şeyin. Gerekli gibi geldi."),
 ("papa", "Sophie. Wie heeft jou aangenomen?", "Sophie. Seni kim işe aldı?"),
 ("mevrouw", "Jij.", "Sen."),
 ("papa", "Dat was de beste beslissing van mijn carrière.", "Kariyerimin en iyi kararıydı."),
 ("anlatici", "", "Bir saat sonra her şey yeni sistemde. Test ediliyor. Çalışıyor."),
 ("meneer", "Zie je wel. Samen succesvol.", "Gördün mü. Birlikte başarılıyız."),
 ("papa", "Bram. Tijdens mijn verlof raak je niets aan.", "Bram. Ben izindeyken hiçbir şeye dokunmuyorsun.")]},
118: {"giris": "Akşam. Elif Murat'ın yeleğine düğme dikiyor. Murat raf için çivi çakıyor. Birden Can mutfaktan bağırıyor.",
      "satirlar": [
 ("can", "Een muis! In de keuken! Achter de koelkast!", "Fare! Mutfakta! Buzdolabının arkasında!"),
 ("mama", "Au! Mijn vinger. Die naald.", "Ay! Parmağım. Şu iğne."),
 ("papa", "Waar? Ik heb een hamer.", "Nerede? Bende çekiç var."),
 ("can", "Nee! Niet slaan! Hij is lief. Hij heet Piet.", "Hayır! Vurma! O tatlı. Adı Piet."),
 ("anlatici", "", "Küçük gri bir fare buzdolabının altından bakıyor. Sonra yere düşen kek kırıntısını alıp kaçıyor."),
 ("deniz", "Hij eet onze cake.", "Kekimizi yiyor."),
 ("mama", "Die cake was toch te lang gebakken.", "O kek zaten fazla pişmişti."),
 ("anlatici", "", "Henk'i çağırıyorlar. Henk bir kutuyla geliyor. İçinde peynir."),
 ("henk", "Een val. Maar een lieve val. Hij gaat niet dood.", "Bir kapan. Ama tatlı bir kapan. Ölmüyor."),
 ("anlatici", "", "Ertesi sabah. Kutu kapalı. İçinde Piet, peyniri yiyor."),
 ("can", "Mag hij blijven? Ik zorg voor hem.", "Kalabilir mi? Ona ben bakarım."),
 ("mama", "Nee. Muizen horen buiten.", "Hayır. Fareler dışarıda yaşar."),
 ("anlatici", "", "Akşamüstü bütün aile parka yürüyor. Can kutuyu açıyor. Piet bir an duruyor, sonra çimlere koşuyor. Gökyüzü turuncu."),
 ("can", "Dag Piet. Kom je een keer op bezoek?", "Hoşça kal Piet. Bir gün ziyarete gelir misin?"),
 ("papa", "Liever niet, Piet.", "Gelmesen daha iyi, Piet.")]},
123: {"giris": "Deniz okul tiyatrosunda baş rolde. Aylardır prova ediyor. Bu akşam büyük gece. Murat telefonla çekip anneanneye canlı gönderecek.",
      "satirlar": [
 ("deniz", "Papa, je mag niet filmen tijdens de voorstelling. Dat staat op de uitnodiging.", "Baba, gösteri sırasında çekim yapamazsın. Davetiyede yazıyor."),
 ("papa", "Maar oma wil het zien.", "Ama anneannen görmek istiyor."),
 ("deniz", "Dan film je alleen het applaus. Aan het eind.", "O zaman sadece alkışı çekersin. Sonunda."),
 ("anlatici", "", "Işıklar sönüyor. Perde açılıyor. Deniz sahnede. Bir kraliçe. Sesi salonu dolduruyor."),
 ("anlatici", "", "İkinci perde. Deniz susuyor. Bir saniye. İki saniye. Repliğini unuttu."),
 ("can", "Je zou de koning roepen!", "Kralı çağıracaktın!"),
 ("anlatici", "", "Bütün salon Can'a dönüyor. Deniz gülümsüyor ve devam ediyor."),
 ("deniz", "Wachters! Roep de koning!", "Muhafızlar! Kralı çağırın!"),
 ("anlatici", "", "Son sahne. Perde kapanıyor. Salon ayağa kalkıyor. Murat telefonunu kaldırıyor."),
 ("papa", "Oma, kijk! Iedereen klapt voor Deniz!", "Anneanne, bak! Herkes Deniz'i alkışlıyor!"),
 ("anlatici", "", "Eve dönüşte. Deniz telefonda yorumları okuyor."),
 ("deniz", "Oma schrijft: prachtige actrice. Tante schrijft: een ster. Henk schrijft... hoe zet ik het geluid aan?", "Anneannem yazmış: harika bir oyuncu. Teyzem yazmış: bir yıldız. Henk yazmış... sesi nasıl açarım?"),
 ("papa", "En jij, Can? Wat is jouw kritiek?", "Ya sen, Can? Senin eleştirin ne?"),
 ("can", "Zonder mij was het mislukt.", "Ben olmasam her şey batardı."),
 ("deniz", "... Dat is eigenlijk waar. Dank je, Can.", "... Aslında doğru. Teşekkürler, Can.")]},
132: {"giris": "Murat zam istemek istiyor. Ama Patronu Willem'in de bir sorusu var: yeni hesap tablosu programını bilen var mı? Murat geçen hafta bildiğini söylemişti.",
      "satirlar": [
 ("papa", "Willem, ik val maar met de deur in huis. Ik wil meer salaris.", "Willem, lafı dolandırmayacağım. Daha fazla maaş istiyorum."),
 ("baas", "Goed. We praten erover. Maar eerst: jij zei dat je dat nieuwe programma onder de knie hebt.", "Tamam. Konuşuruz. Ama önce: o yeni programa hâkim olduğunu söylemiştin."),
 ("papa", "Eh... ja. Natuurlijk.", "Eh... evet. Tabii ki."),
 ("baas", "Mooi. Laat me even de cijfers van dit jaar zien. Nu.", "Güzel. Bana bu yılın rakamlarını bir göster. Şimdi."),
 ("anlatici", "", "Murat programı açıyor. Bir düğmeye basıyor. Ekran yeşile boyanıyor. Bir daha basıyor. Bütün rakamlar kayboluyor."),
 ("baas", "Murat. Je valt door de mand.", "Murat. Foyan meydana çıktı."),
 ("papa", "Ik heb er eerlijk gezegd geen kaas van gegeten.", "Açıkçası bu işten hiç anlamıyorum."),
 ("anlatici", "", "Sophie kapıdan bakıyor. İçeri giriyor. Üç tıklama. Rakamlar geri geliyor."),
 ("mevrouw", "Het was kantje boord. Bijna was alles weg.", "Kıl payı kurtuldu. Neredeyse her şey gidiyordu."),
 ("baas", "Dus... jij wilt meer salaris. En Sophie doet het werk.", "Yani... sen daha fazla maaş istiyorsun. Ve işi Sophie yapıyor."),
 ("papa", "Er zit niets anders op. Sophie krijgt opslag. En ik ga op cursus.", "Başka çare yok. Sophie zam alsın. Ben de kursa gideyim."),
 ("baas", "Eerlijk. Dat waardeer ik. We schuiven jouw opslag niet op de lange baan. Na de cursus.", "Dürüst. Bunu takdir ediyorum. Senin zammını sürüncemede bırakmayacağız. Kurstan sonra."),
 ("anlatici", "", "Üç ay sonra. Murat kursu bitirdi. Tablo saniyeler içinde hazır."),
 ("papa", "Kijk, Willem. Alles loopt op rolletjes.", "Bak, Willem. Her şey tıkırında."),
 ("baas", "Dan praten we nu over je salaris.", "O zaman şimdi maaşını konuşuruz.")]},
35: {"giris": "Akşam haberleri. Hava durumu. Murat yarın bisikletle işe gitmeyi planlıyor.",
      "satirlar": [
 ("mevrouw", "Het weerbericht. Morgen een zware storm. Windkracht negen aan de kust.", "Hava durumu. Yarın şiddetli fırtına. Kıyıda rüzgâr gücü dokuz."),
 ("mevrouw", "Het KNMI geeft code oranje. Fiets niet als het niet nodig is.", "Meteoroloji turuncu alarm veriyor. Gerekmedikçe bisiklete binmeyin."),
 ("mama", "Je hoort het. Morgen niet fietsen.", "Duyuyorsun. Yarın bisiklete binmek yok."),
 ("papa", "Het is maar wind. Ik ben Hollander geworden.", "Sadece rüzgâr. Ben artık Hollandalı oldum."),
 ("anlatici", "", "Sabah. Murat bisiklete biniyor. Rüzgâr arkadan. Hiç pedal çevirmiyor. Uçar gibi gidiyor."),
 ("papa", "Elif! Ik ben er in tien minuten! Een record!", "Elif! On dakikada vardım! Rekor!"),
 ("anlatici", "", "Akşam. Dönüş. Rüzgâr şimdi önden. Murat pedal çeviriyor ama bisiklet geri gidiyor. Yağmur yatay yağıyor."),
 ("papa", "Elif. Kun je me komen halen? Met de auto?", "Elif. Beni gelip alabilir misin? Arabayla?"),
 ("mama", "Je bent toch Hollander?", "Sen Hollandalı değil miydin?"),
 ("papa", "Halve Hollander. Alleen met wind mee.", "Yarım Hollandalı. Sadece rüzgâr arkadan eserken."),
 ("anlatici", "", "Eve varıyorlar. Bahçede yabancı bir şey var. Büyük, yuvarlak, siyah."),
 ("can", "Papa! Er staat een trampoline in onze tuin!", "Baba! Bahçemizde bir trambolin var!"),
 ("henk", "Die is van mij. Hij is over de schutting gevlogen.", "O benim. Çitin üstünden uçtu."),
 ("can", "Mag hij blijven tot morgen?", "Yarına kadar kalabilir mi?"),
 ("henk", "Tot het opklaart. Dan haal ik hem terug.", "Hava açılana kadar. Sonra geri alırım.")]},
36: {"giris": "Cumartesi. Anneannenin doğum günü. Aile arabayla yola çıkıyor. Radyoda trafik haberleri.",
      "satirlar": [
 ("meneer", "Het verkeer. Op de A12 staat een file van twaalf kilometer door een ongeluk.", "Trafik. {A12} yolunda bir kaza yüzünden on iki kilometrelik kuyruk var."),
 ("meneer", "Er is een omleiding via de N11. Houd rekening met een uur vertraging.", "{N11} üzerinden alternatif yol var. Bir saatlik gecikmeyi hesaba katın."),
 ("papa", "Een uur. Dan nemen we de omleiding.", "Bir saat. O zaman sapak yolu alırız."),
 ("anlatici", "", "Murat çıkışa sapıyor. Sarı tabelalar. Bir köy. Sonra bir başka köy. Sonra bir inek."),
 ("can", "Zijn we er bijna?", "Geldik mi?"),
 ("papa", "Nog niet.", "Daha değil."),
 ("anlatici", "", "On dakika sonra."),
 ("can", "Zijn we er bijna?", "Geldik mi?"),
 ("mama", "Murat, waar zijn we?", "Murat, neredeyiz?"),
 ("papa", "Ergens. Bij een koe.", "Bir yerdeyiz. Bir ineğin yanında."),
 ("anlatici", "", "Yol kapanmış. Turuncu dubalar. Yol çalışması. Bir işçi el sallıyor."),
 ("meneer", "Afgesloten, meneer. Terug naar de snelweg.", "Kapalı, beyefendi. Otoyola geri dönün."),
 ("anlatici", "", "Otoyola dönüyorlar. Kuyruk bitmiş. Yol bomboş."),
 ("deniz", "Als we gewoon in de file waren gebleven, waren we er al.", "Kuyrukta kalsaydık, şimdiye varmıştık."),
 ("papa", "Dat weet ik, Deniz.", "Biliyorum, Deniz."),
 ("anlatici", "", "Anneannenin evi. İki saat geç. Anneanne kapıda."),
 ("oma", "Eindelijk! Waar waren jullie?", "Sonunda! Neredeydiniz?"),
 ("can", "Bij een koe.", "Bir ineğin yanında.")]},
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
