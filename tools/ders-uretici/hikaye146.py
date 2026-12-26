import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==145
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(146,"Waar zijn de sleutels?","Anahtarlar nerede?",1,[230],[
("Papa moet naar zijn werk.","Babanın işe gitmesi lazım."),
("Maar hij is zijn sleutels kwijt.","Ama anahtarlarını kaybetmiş."),
("Weer!","Yine!"),
("\"Wie helpt mij zoeken?\"","\"Aramama kim yardım eder?\""),
("Deniz zoekt in de keuken.","Deniz mutfakta arıyor."),
("Can zoekt onder de bank.","Can kanepenin altında arıyor."),
("Mama zoekt in papa's jas.","Annesi babanın montunda arıyor."),
("Ze zijn nergens.","Hiçbir yerde değiller."),
("Dan blaft Max buiten.","Sonra Max dışarıda havlıyor."),
("Henk staat voor de deur.","Henk kapının önünde duruyor."),
("Hij heeft iets in zijn hand.","Elinde bir şey var."),
("\"Zijn deze van jou, Murat?\"","\"Bunlar senin mi Murat?\""),
("\"Ze zaten nog in de voordeur.\"","\"Hâlâ ön kapının kilidindeydiler.\""),
("Iedereen lacht.","Herkes gülüyor."),
("\"Gevonden!\" roept Can.","\"Bulundu!\" diye bağırıyor Can."),
]))
H.append(h(147,"De schoen van Can","Can'ın ayakkabısı",2,[231],[
("Het is vier december.","Dört Aralık."),
("Can zet zijn schoen bij de kachel.","Can ayakkabısını sobanın yanına koyuyor."),
("Hij doet er een wortel in voor het paard.","İçine at için bir havuç koyuyor."),
("Deniz maakt een tekening voor Sinterklaas.","Deniz Sinterklaas için bir resim yapıyor."),
("Ze zingen samen een liedje.","Birlikte bir şarkı söylüyorlar."),
("Papa zingt mee, maar hij kent de woorden niet.","Babaları da söylüyor ama sözleri bilmiyor."),
("\"Papa, je moet nog veel leren!\" zegt Deniz.","\"Baba, daha çok şey öğrenmen lazım!\" diyor Deniz."),
("Dan gaan ze naar bed.","Sonra yatıyorlar."),
("De volgende ochtend rent Can naar beneden.","Ertesi sabah Can aşağı koşuyor."),
("De wortel is weg!","Havuç gitmiş!"),
("In zijn schoen zitten pepernoten.","Ayakkabısında kurabiyeler var."),
("En een klein pakje.","Bir de küçük bir paket."),
("Can pakt het uit.","Can onu açıyor."),
("Het is een kleine brandweerauto.","Küçük bir itfaiye arabası."),
("\"Sinterklaas weet alles!\" roept hij.","\"Sinterklaas her şeyi biliyor!\" diye bağırıyor."),
]))
H.append(h(148,"En toen...","Ve sonra...",2,[232],[
("Can komt thuis van school.","Can okuldan eve geliyor."),
("\"Mama, ik moet iets vertellen!\"","\"Anne, sana bir şey anlatmam lazım!\""),
("\"Eerst speelden we buiten.\"","\"Önce dışarıda oynadık.\""),
("\"En toen kwam er een vogel.\"","\"Sonra bir kuş geldi.\""),
("\"En toen vloog hij de klas in!\"","\"Sonra sınıfa uçtu!\""),
("\"Plotseling zat hij op het hoofd van juf.\"","\"Birden öğretmenin başına kondu.\""),
("Mama lacht. \"En toen?\"","Annesi gülüyor. \"Sonra?\""),
("\"Juf schreeuwde heel hard.\"","\"Öğretmen çok yüksek sesle bağırdı.\""),
("\"Daarna vloog de vogel rondjes.\"","\"Ondan sonra kuş daireler çizdi.\""),
("\"Op het eind deed juf het raam open.\"","\"Sonunda öğretmen pencereyi açtı.\""),
("\"En de vogel vloog weg.\"","\"Kuş da uçup gitti.\""),
("\"Gelukkig was niemand gewond,\" zegt mama.","\"Neyse ki kimse yaralanmamış,\" diyor annesi."),
("\"Nee, maar juf had wel een veer in haar haar!\"","\"Hayır, ama öğretmenin saçında bir tüy vardı!\""),
]))
H.append(h(149,"Tellen tot twintig","Yirmiye kadar saymak",1,[233],[
("Can en Sanne spelen verstoppertje.","Can ve Sanne saklambaç oynuyor."),
("Can moet tellen.","Can sayacak."),
("Hij doet zijn handen voor zijn ogen.","Ellerini gözlerine kapatıyor."),
("\"Een, twee, drie... tien.\"","\"Bir, iki, üç... on.\""),
("\"Elf, twaalf, dertien...\"","\"On bir, on iki, on üç...\""),
("Hij weet het niet meer.","Gerisini hatırlamıyor."),
("\"Wat komt na dertien?\"","\"On üçten sonra ne geliyor?\""),
("\"Veertien!\" roept Sanne achter de bank.","\"On dört!\" diye bağırıyor Sanne kanepenin arkasından."),
("\"Gevonden!\" roept Can.","\"Buldum!\" diye bağırıyor Can."),
("\"Dat is niet eerlijk!\" zegt Sanne.","\"Bu haksızlık!\" diyor Sanne."),
("Ze lachen allebei.","İkisi de gülüyor."),
("Nu telt Sanne. Tot twintig.","Şimdi Sanne sayıyor. Yirmiye kadar."),
("Can verstopt zich in de kast.","Can dolaba saklanıyor."),
("Daar zegt hij niks.","Orada hiç ses çıkarmıyor."),
]))
H.append(h(150,"Max logeert","Max misafir",2,[234],[
("Henk gaat een weekend weg.","Henk bir hafta sonu için gidiyor."),
("\"Kunnen jullie op Max passen?\" vraagt hij.","\"Max'e bakabilir misiniz?\" diye soruyor."),
("\"Ja!\" roepen Deniz en Can.","\"Evet!\" diye bağırıyor Deniz ve Can."),
("Mama kijkt naar papa.","Annesi babasına bakıyor."),
("\"Goed, maar jullie moeten helpen.\"","\"Tamam, ama yardım etmelisiniz.\""),
("Deniz voert Max elke ochtend.","Deniz her sabah Max'i besliyor."),
("Can geeft hem water.","Can ona su veriyor."),
("Papa laat hem uit in het park.","Babaları onu parkta gezdiriyor."),
("Max trekt heel hard.","Max çok sert çekiyor."),
("Papa rent achter hem aan.","Babaları onun arkasından koşuyor."),
("'s Avonds ligt Max op de bank.","Akşam Max kanepede yatıyor."),
("Dat mag eigenlijk niet.","Aslında buna izin yok."),
("Can aait hem over zijn zachte kop.","Can onun yumuşak başını okşuyor."),
("Op zondag komt Henk terug.","Pazar günü Henk geri geliyor."),
("\"Was hij lief?\"","\"Uslu durdu mu?\""),
("\"Heel lief,\" zegt Can. \"Mag hij nog een keer komen?\"","\"Çok uslu,\" diyor Can. \"Bir daha gelebilir mi?\""),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
