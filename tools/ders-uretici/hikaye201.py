import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==200
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(201,"Een week in het ziekenhuis","Hastanede bir hafta",3,[285],[
("Emre loopt een week stage in het ziekenhuis.","Emre bir hafta hastanede staj yapıyor."),
("De eerste dag is hij heel zenuwachtig.","İlk gün çok heyecanlı."),
("Hij krijgt een wit shirt met zijn naam erop.","Üstünde adı yazan beyaz bir tişört alıyor."),
("Hij helpt met eten rondbrengen.","Yemek dağıtmaya yardım ediyor."),
("Een oude mevrouw vraagt of hij haar kleinzoon is.","Yaşlı bir hanım onun torunu olup olmadığını soruyor."),
("\"Nee, ik ben Emre. Ik loop hier stage.\"","\"Hayır, ben Emre. Burada staj yapıyorum.\""),
("Elke dag praat hij even met haar.","Her gün onunla biraz konuşuyor."),
("Ze vertelt over vroeger.","Eskiden olanları anlatıyor."),
("Op vrijdag geeft ze hem een kaartje.","Cuma günü ona bir kart veriyor."),
("Er staat: jij wordt een goede verpleegkundige.","Üstünde şöyle yazıyor: sen iyi bir hemşire olacaksın."),
("Emre bewaart het kaartje in zijn kamer.","Emre kartı odasında saklıyor."),
("Nu weet hij zeker wat hij later wil worden.","Artık ileride ne olmak istediğini kesin biliyor."),
]))
H.append(h(202,"De voedselbank","Gıda bankası",3,[286],[
("Elke donderdag helpt mama bij de voedselbank.","Annem her perşembe gıda bankasında yardım ediyor."),
("Vandaag mag Deniz mee.","Bugün Deniz de gidebiliyor."),
("Er staan lange tafels vol met eten.","Yemekle dolu uzun masalar var."),
("Deniz doet pasta en rijst in de dozen.","Deniz kutulara makarna ve pirinç koyuyor."),
("Dan komen de mensen hun pakket halen.","Sonra insanlar paketlerini almaya geliyor."),
("Deniz ziet een meisje uit haar school.","Deniz okulundan bir kız görüyor."),
("Het meisje kijkt snel naar de grond.","Kız hemen yere bakıyor."),
("Deniz zegt alleen: \"Hoi!\" en lacht.","Deniz sadece \"Selam!\" diyor ve gülümsüyor."),
("Thuis vraagt ze waarom het meisje zich schaamde.","Evde kızın neden utandığını soruyor."),
("\"Soms hebben mensen het moeilijk,\" zegt mama.","\"Bazen insanların durumu zor olur,\" diyor annesi."),
("\"Daar hoef je je niet voor te schamen.\"","\"Bundan utanmana gerek yok.\""),
("\"Toen wij net in Nederland waren, hielp iedereen ons ook.\"","\"Biz Hollanda'ya yeni geldiğimizde herkes bize de yardım etti.\""),
("De volgende dag speelt Deniz met het meisje op het plein.","Ertesi gün Deniz o kızla bahçede oynuyor."),
("Over de voedselbank zeggen ze niets.","Gıda bankasından hiç söz etmiyorlar."),
]))
H.append(h(203,"De verkeerde bak","Yanlış kutu",3,[287],[
("Het is Cans taak om het afval weg te brengen.","Çöpü götürmek Can'ın görevi."),
("Hij heeft geen zin en gooit alles in één bak.","Canı istemiyor ve her şeyi tek kutuya atıyor."),
("Een week later komt er een brief.","Bir hafta sonra bir mektup geliyor."),
("De gemeente schrijft dat de bak verkeerd gevuld was.","Belediye kutunun yanlış doldurulduğunu yazıyor."),
("Papa leest de brief voor.","Babası mektubu yüksek sesle okuyor."),
("Can wordt rood.","Can kızarıyor."),
("\"Was jij dat?\"","\"Bu sen miydin?\""),
("\"Ja... ik had geen zin.\"","\"Evet... canım istemedi.\""),
("Papa wordt niet boos.","Babası kızmıyor."),
("Hij neemt Can mee naar de milieustraat.","Can'ı geri dönüşüm merkezine götürüyor."),
("Daar zien ze bergen plastic, glas en papier.","Orada plastik, cam ve kâğıt dağları görüyorlar."),
("Een man vertelt wat er van oud plastic gemaakt wordt.","Bir adam eski plastikten neler yapıldığını anlatıyor."),
("\"Ook bankjes en jassen?\" vraagt Can.","\"Banklar ve montlar da mı?\" diye soruyor Can."),
("Sinds die dag scheidt Can het afval heel precies.","O günden beri Can çöpleri çok dikkatlice ayırıyor."),
("Hij controleert zelfs de bak van Deniz.","Deniz'in kutusunu bile kontrol ediyor."),
]))
H.append(h(204,"Twee shirts","İki forma",3,[288],[
("Turkije speelt tegen Nederland.","Türkiye Hollanda'ya karşı oynuyor."),
("Papa weet niet welk shirt hij aan moet doen.","Babası hangi formayı giyeceğini bilmiyor."),
("Hij trekt het rode shirt aan.","Kırmızı formayı giyiyor."),
("Daarover trekt hij een oranje jas.","Üstüne turuncu bir mont giyiyor."),
("Bij Henk zitten alle buren voor het grote scherm.","Henk'in evinde bütün komşular büyük ekranın önünde oturuyor."),
("Nederland scoort eerst.","Önce Hollanda gol atıyor."),
("Henk springt op en juicht.","Henk ayağa fırlıyor ve sevinçle bağırıyor."),
("Papa klapt een beetje.","Babası biraz alkışlıyor."),
("Dan scoort Turkije.","Sonra Türkiye gol atıyor."),
("Papa springt op en doet zijn jas uit.","Babası ayağa fırlıyor ve montunu çıkarıyor."),
("Iedereen lacht om het rode shirt.","Herkes kırmızı formaya gülüyor."),
("Het wordt één-één.","Maç bir bir bitiyor."),
("\"Perfect,\" zegt papa. \"Vandaag heb ik twee keer gewonnen.\"","\"Mükemmel,\" diyor babası. \"Bugün iki kere kazandım.\""),
("Henk geeft hem een hand. \"Volgende keer win ik.\"","Henk onun elini sıkıyor. \"Gelecek sefer ben kazanacağım.\""),
]))
H.append(h(205,"Recht voor zijn raap","Dobra dobra",3,[289],[
("Papa heeft een nieuw plan gemaakt op zijn werk.","Babası işte yeni bir plan hazırlamış."),
("Hij laat het zien in een vergadering.","Bir toplantıda gösteriyor."),
("Zijn collega Bram zegt meteen: \"Dat werkt niet.\"","İş arkadaşı Bram hemen \"Bu işe yaramaz,\" diyor."),
("Papa schrikt.","Babası irkiliyor."),
("In Turkije zou niemand dat zo zeggen.","Türkiye'de kimse bunu böyle söylemezdi."),
("'s Avonds vertelt hij het aan mama.","Akşam annesine anlatıyor."),
("\"Ik voelde me gekwetst.\"","\"Kırıldım.\""),
("\"Nederlanders zijn direct,\" zegt mama. \"Het is niet persoonlijk.\"","\"Hollandalılar dolaysızdır,\" diyor annesi. \"Kişisel değil.\""),
("De volgende dag komt Bram naar zijn bureau.","Ertesi gün Bram onun masasına geliyor."),
("\"Mag ik je een tip geven?\"","\"Sana bir öneride bulunabilir miyim?\""),
("Hij legt uit hoe het plan beter kan.","Planın nasıl daha iyi olabileceğini anlatıyor."),
("Het is een goede tip.","İyi bir öneri."),
("Papa verbetert het plan.","Babası planı düzeltiyor."),
("Bij de volgende vergadering zegt Bram: \"Goed plan, Murat.\"","Bir sonraki toplantıda Bram \"İyi plan, Murat,\" diyor."),
("Dat is het mooiste compliment dat hij ooit van Bram kreeg.","Bu, Bram'dan aldığı en güzel iltifat."),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
