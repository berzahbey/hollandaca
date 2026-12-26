import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==180
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(181,"Als ik een wens mocht doen","Bir dilek tutabilseydim",3,[265],[
("Het is de verjaardag van Deniz.","Deniz'in doğum günü."),
("Ze blaast de kaarsjes uit.","Mumları üflüyor."),
("\"Je mag een wens doen,\" zegt mama.","\"Bir dilek tutabilirsin,\" diyor annesi."),
("Deniz doet haar ogen dicht.","Deniz gözlerini kapatıyor."),
("\"Wat heb je gewenst?\" vraagt Can.","\"Ne diledin?\" diye soruyor Can."),
("\"Dat mag ik niet zeggen.\"","\"Söylememe izin yok.\""),
("\"Ik zou een hond wensen,\" zegt Can.","\"Ben olsam bir köpek dilerdim,\" diyor Can."),
("\"Als ik een hond had, liet ik hem elke dag uit.\"","\"Bir köpeğim olsaydı onu her gün gezdirirdim.\""),
("Papa lacht. \"Dat zeg je nu.\"","Babası gülüyor. \"Şimdi öyle diyorsun.\""),
("\"Zou je ook in de regen gaan?\"","\"Yağmurda da gider miydin?\""),
("Can denkt even na.","Can biraz düşünüyor."),
("\"Met een paraplu wel.\"","\"Şemsiyeyle evet.\""),
("Die avond vertelt Deniz het aan mama.","O akşam Deniz annesine anlatıyor."),
("\"Ik heb gewenst dat opa weer beter wordt.\"","\"Dedemin yine iyileşmesini diledim.\""),
("Mama geeft haar een dikke knuffel.","Annesi ona kocaman sarılıyor."),
]))
H.append(h(182,"Totdat de bel gaat","Zil çalana kadar",3,[266],[
("Het is maandagochtend.","Pazartesi sabahı."),
("Voordat Can naar school gaat, moet hij veel doen.","Can okula gitmeden önce çok şey yapmalı."),
("Eerst kleedt hij zich aan.","Önce giyiniyor."),
("Daarna eet hij een boterham.","Sonra bir dilim ekmek yiyor."),
("Nadat hij gegeten heeft, poetst hij zijn tanden.","Yemek yedikten sonra dişlerini fırçalıyor."),
("Zodra hij klaar is, pakt hij zijn tas.","Hazır olur olmaz çantasını alıyor."),
("Maar waar is zijn gymtas?","Ama beden eğitimi çantası nerede?"),
("Hij zoekt en zoekt, totdat mama roept:","Annesi seslenene kadar arıyor da arıyor:"),
("\"Can, we moeten gaan!\"","\"Can, gitmemiz lazım!\""),
("De gymtas hangt aan de deur.","Spor çantası kapıda asılı."),
("Ze rennen naar school.","Okula koşuyorlar."),
("Net voordat de bel gaat, zijn ze er.","Zil çalmadan hemen önce varıyorlar."),
("\"Morgen leg ik alles klaar voordat ik ga slapen,\" zegt Can.","\"Yarın uyumadan önce her şeyi hazırlayacağım,\" diyor Can."),
("Mama lacht. \"Dat zei je vorige week ook.\"","Annesi gülüyor. \"Geçen hafta da öyle demiştin.\""),
]))
H.append(h(183,"De eerste wedstrijd","İlk maç",3,[267],[
("Can is lid geworden van de voetbalclub.","Can futbol kulübüne üye oldu."),
("Op zaterdag speelt hij zijn eerste wedstrijd.","Cumartesi ilk maçını oynuyor."),
("Hij draagt een groen shirt met nummer zeven.","Yedi numaralı yeşil bir forma giyiyor."),
("Papa en Deniz staan langs het veld.","Babası ve Deniz saha kenarında duruyor."),
("Het andere team is groot en snel.","Öbür takım büyük ve hızlı."),
("Na tien minuten staat het al nul tegen twee.","On dakika sonra skor zaten sıfıra iki."),
("Can kijkt naar de trainer.","Can antrenöre bakıyor."),
("\"Niet opgeven!\" roept de trainer.","\"Pes etmek yok!\" diye bağırıyor antrenör."),
("Dan krijgt Can de bal.","Sonra top Can'a geliyor."),
("Hij rent, hij schiet... goal!","Koşuyor, şut çekiyor... gol!"),
("Papa springt in de lucht.","Babası havaya zıplıyor."),
("Ze verliezen met een tegen drie.","Bire üç kaybediyorlar."),
("Maar Can is heel blij.","Ama Can çok mutlu."),
("\"Ik heb gescoord!\" vertelt hij aan iedereen.","\"Gol attım!\" diye herkese anlatıyor."),
("\"Volgende week winnen we,\" zegt hij.","\"Gelecek hafta kazanacağız,\" diyor."),
]))
H.append(h(184,"Op de dijk","Setin üstünde",3,[268],[
("Op zondag fietst de familie naar de zee.","Pazar günü aile bisikletle denize gidiyor."),
("Ze fietsen over een hoge dijk.","Yüksek bir setin üstünden gidiyorlar."),
("Aan de ene kant is de zee.","Bir tarafta deniz var."),
("Aan de andere kant zijn weilanden met koeien.","Öbür tarafta inekli otlaklar var."),
("\"Papa, waarom ligt het land lager dan de zee?\" vraagt Deniz.","\"Baba, kara neden denizden daha alçakta?\" diye soruyor Deniz."),
("Papa weet het niet precies.","Babası tam olarak bilmiyor."),
("Deniz legt het uit, want ze heeft het op school geleerd.","Deniz açıklıyor, çünkü okulda öğrendi."),
("\"Vroeger was hier water.\"","\"Eskiden burada su vardı.\""),
("\"De mensen bouwden dijken en pompten het water weg.\"","\"İnsanlar setler yaptı ve suyu pompaladı.\""),
("\"Eerst met molens, nu met gemalen.\"","\"Önce değirmenlerle, şimdi pompa istasyonlarıyla.\""),
("\"Zonder dijken zou ons huis onder water staan.\"","\"Setler olmasa evimiz sular altında kalırdı.\""),
("Can kijkt bang naar de zee.","Can korkuyla denize bakıyor."),
("\"Maak je geen zorgen,\" zegt papa.","\"Endişelenme,\" diyor babası."),
("\"De Nederlanders zijn heel goed in dijken.\"","\"Hollandalılar setlerde çok iyidir.\""),
("\"En in fietsen,\" zegt Can, buiten adem.","\"Bir de bisiklette,\" diyor Can, nefes nefese."),
]))
H.append(h(185,"De saz van papa","Babanın sazı",3,[269],[
("Op zolder vindt Deniz een oude doos.","Deniz tavan arasında eski bir kutu buluyor."),
("Er zit een vreemd instrument in.","İçinde garip bir enstrüman var."),
("Het lijkt op een gitaar, maar met een lange hals.","Gitara benziyor ama sapı uzun."),
("\"Papa, wat is dit?\"","\"Baba, bu ne?\""),
("Papa's ogen beginnen te stralen.","Babasının gözleri parlamaya başlıyor."),
("\"Dat is mijn saz! Die heb ik lang niet gezien.\"","\"Bu benim sazım! Onu uzun zamandır görmemiştim.\""),
("\"Toen ik jong was, speelde ik elke avond.\"","\"Gençken her akşam çalardım.\""),
("\"Zou je iets kunnen spelen?\" vraagt Deniz.","\"Bir şey çalabilir misin?\" diye soruyor Deniz."),
("Papa stemt de saz.","Babası sazı akort ediyor."),
("Dan speelt hij een oud Turks liedje.","Sonra eski bir Türk şarkısı çalıyor."),
("Mama komt binnen en zingt zachtjes mee.","Annesi içeri giriyor ve yavaşça eşlik ediyor."),
("Can danst door de kamer.","Can odada dans ediyor."),
("\"Wil je het mij leren?\" vraagt Deniz.","\"Bana öğretir misin?\" diye soruyor Deniz."),
("\"Graag. Dan spelen we samen op het optreden van school.\"","\"Seve seve. O zaman okul gösterisinde birlikte çalarız.\""),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
