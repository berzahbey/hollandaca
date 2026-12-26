import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==165
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(166,"Al vijf jaar","Beş yıldır",2,[250],[
("Murat woont al vijf jaar in Nederland.","Murat beş yıldır Hollanda'da yaşıyor."),
("Vijf jaar geleden kwam hij hier met Elif en de kinderen.","Beş yıl önce buraya Elif ve çocuklarla geldi."),
("Hij kende toen bijna niemand.","O zaman neredeyse kimseyi tanımıyordu."),
("Alleen de familie van Elif.","Sadece Elif'in ailesini."),
("Sinds die tijd is er veel veranderd.","O zamandan beri çok şey değişti."),
("Hij heeft al drie jaar een baan.","Üç yıldır bir işi var."),
("Hij kent Henk al vier jaar.","Henk'i dört yıldır tanıyor."),
("En hij leert al een jaar Nederlands.","Bir yıldır da Hollandaca öğreniyor."),
("\"Hoe lang woon jij hier al, Henk?\" vraagt Murat.","\"Sen ne zamandır burada oturuyorsun Henk?\" diye soruyor Murat."),
("\"Al zestig jaar,\" lacht Henk.","\"Altmış yıldır,\" diye gülüyor Henk."),
("\"Ik ben hier geboren.\"","\"Ben burada doğdum.\""),
("\"Dan ken je hier iedereen.\"","\"O zaman burada herkesi tanıyorsun.\""),
("\"Bijna iedereen. Jou pas sinds vier jaar!\"","\"Neredeyse herkesi. Seni ancak dört yıldır!\""),
]))
H.append(h(167,"De of het?","De mi het mi?",2,[251],[
("Murat leert Nederlands met Deniz.","Murat Deniz'le Hollandaca çalışıyor."),
("\"Is het de huis of het huis?\" vraagt hij.","\"De huis mı yoksa het huis mi?\" diye soruyor."),
("\"Het huis,\" zegt Deniz.","\"Het huis,\" diyor Deniz."),
("\"En de tafel of het tafel?\"","\"Peki de tafel mı het tafel mı?\""),
("\"De tafel, papa.\"","\"De tafel, baba.\""),
("\"Waarom?\"","\"Neden?\""),
("Deniz haalt haar schouders op.","Deniz omuz silkiyor."),
("\"Dat weet niemand. Je moet het gewoon leren.\"","\"Onu kimse bilmiyor. Sadece öğrenmen lazım.\""),
("Murat zucht.","Murat iç çekiyor."),
("\"Maar er is een trucje,\" zegt Deniz.","\"Ama bir hile var,\" diyor Deniz."),
("\"Alles met -je is het. Het huisje, het tafeltje.\"","\"-je ile biten her şey het. Het huisje, het tafeltje.\""),
("\"En meer dan één is altijd de. De huizen, de tafels.\"","\"Birden fazlası da hep de. De huizen, de tafels.\""),
("\"Dat is makkelijk!\" zegt Murat.","\"Bu kolay!\" diyor Murat."),
("\"Dan zeg ik voortaan alles met -je.\"","\"O zaman bundan sonra her şeyi -je ile söylerim.\""),
("\"Het koffietje, het werkje, het autootje.\"","\"Het koffietje, het werkje, het autootje.\""),
("Deniz lacht. \"Papa, je bent gek!\"","Deniz gülüyor. \"Baba, sen delisin!\""),
]))
H.append(h(168,"Bij de dokter","Doktorda",2,[252],[
("Can is ziek. Hij gaat met mama naar de dokter.","Can hasta. Annesiyle doktora gidiyor."),
("\"Goedemorgen, dokter,\" zegt mama.","\"Günaydın doktor,\" diyor annesi."),
("\"Goedemorgen. Wat kan ik voor u doen?\"","\"Günaydın. Sizin için ne yapabilirim?\""),
("\"Mijn zoon heeft al drie dagen koorts.\"","\"Oğlumun üç gündür ateşi var.\""),
("De dokter kijkt naar Can.","Doktor Can'a bakıyor."),
("\"Zou je je mond open willen doen?\"","\"Ağzını açar mısın?\""),
("Can doet zijn mond heel wijd open.","Can ağzını kocaman açıyor."),
("\"Aaaaa.\"","\"Aaaaa.\""),
("\"Een beetje rood,\" zegt de dokter.","\"Biraz kırmızı,\" diyor doktor."),
("\"Zou u hem veel laten drinken?\"","\"Ona bol sıvı içirir misiniz?\""),
("\"Dan is hij over een paar dagen weer beter.\"","\"Birkaç gün içinde iyileşir.\""),
("\"Dank u wel, dokter.\"","\"Çok teşekkür ederim doktor.\""),
("Buiten vraagt Can:","Dışarıda Can soruyor:"),
("\"Mama, waarom zeg je u tegen de dokter?\"","\"Anne, doktora neden siz diyorsun?\""),
("\"Omdat ik hem niet zo goed ken. Dat is beleefd.\"","\"Çünkü onu pek tanımıyorum. Bu kibarlık.\""),
]))
H.append(h(169,"Logeren bij Emma","Emma'da kalmak",2,[253],[
("Deniz mag bij Emma logeren.","Deniz Emma'da kalabilecek."),
("Ze pakt haar tas in.","Çantasını hazırlıyor."),
("Pyjama, tandenborstel en haar knuffel.","Pijama, diş fırçası ve oyuncak ayısı."),
("Bij Emma eten ze pannenkoeken.","Emma'da krep yiyorlar."),
("Daarna kijken ze een film.","Sonra bir film izliyorlar."),
("Om negen uur moeten ze naar bed.","Saat dokuzda yatmaları lazım."),
("Maar ze praten en lachen nog lang.","Ama uzun süre konuşup gülüyorlar."),
("De moeder van Emma klopt op de deur.","Emma'nın annesi kapıyı çalıyor."),
("\"Meiden, nu echt slapen!\"","\"Kızlar, artık gerçekten uyuyun!\""),
("Midden in de nacht wordt Deniz wakker.","Gecenin ortasında Deniz uyanıyor."),
("Ze mist haar eigen bed.","Kendi yatağını özlüyor."),
("Ze mist mama ook een beetje.","Annesini de biraz özlüyor."),
("Dan pakt ze haar knuffel en slaapt weer in.","Sonra oyuncak ayısını alıp yine uyuyor."),
("'s Ochtends haalt papa haar op.","Sabah babası onu alıyor."),
("\"Was het leuk?\"","\"Eğlenceli miydi?\""),
("\"Heel leuk! Volgende keer logeert Emma bij ons.\"","\"Çok! Gelecek sefer Emma bizde kalacak.\""),
]))
H.append(h(170,"Wie heeft gelijk?","Kim haklı?",2,[254],[
("Deniz en Can maken ruzie.","Deniz ve Can tartışıyor."),
("\"Een walvis is een vis,\" zegt Can.","\"Balina bir balıktır,\" diyor Can."),
("\"Nee, ik ben het niet met je eens,\" zegt Deniz.","\"Hayır, sana katılmıyorum,\" diyor Deniz."),
("\"Volgens mij is een walvis geen vis.\"","\"Bence balina balık değil.\""),
("\"Hij zwemt in de zee, dus het is een vis!\"","\"Denizde yüzüyor, demek ki balık!\""),
("\"Wie heeft er gelijk, papa?\"","\"Kim haklı baba?\""),
("Papa weet het ook niet zeker.","Babaları da emin değil."),
("\"Laten we het opzoeken,\" zegt hij.","\"Hadi araştıralım,\" diyor."),
("Ze kijken samen in een boek over dieren.","Birlikte hayvanlarla ilgili bir kitaba bakıyorlar."),
("\"Een walvis is een zoogdier,\" leest papa.","\"Balina bir memelidir,\" diye okuyor babaları."),
("\"Net als een koe en een hond.\"","\"İnek ve köpek gibi.\""),
("\"Zie je wel! Ik had gelijk!\" roept Deniz.","\"Gördün mü! Ben haklıydım!\" diye bağırıyor Deniz."),
("Can kijkt een beetje boos.","Can biraz kızgın bakıyor."),
("\"Maar hij woont wel in de zee,\" zegt hij zacht.","\"Ama yine de denizde yaşıyor,\" diyor yavaşça."),
("\"Daar heb je gelijk in,\" lacht papa.","\"Orada haklısın,\" diye gülüyor babaları."),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
