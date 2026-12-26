import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==190
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(191,"Het advies van Ece","Ece'nin okul tavsiyesi",3,[275],[
("Ece zit in groep acht.","Ece sekizinci sınıfta."),
("Vandaag krijgt ze haar schooladvies.","Bugün okul tavsiyesini alıyor."),
("Haar ouders gaan mee naar het gesprek.","Annesi babası da görüşmeye gidiyor."),
("\"Wij adviseren havo,\" zegt de juf.","\"Havo öneriyoruz,\" diyor öğretmen."),
("Ece is een beetje teleurgesteld.","Ece biraz hayal kırıklığına uğruyor."),
("Ze wilde naar het vwo, net als haar nicht.","Kuzeni gibi vwo'ya gitmek istiyordu."),
("\"Je kunt later altijd nog overstappen,\" zegt de juf.","\"Sonra her zaman geçiş yapabilirsin,\" diyor öğretmen."),
("\"Als je goed je best doet.\"","\"İyi çalışırsan.\""),
("In februari maakt Ece de doorstroomtoets.","Şubatta Ece seviye sınavına giriyor."),
("Ze heeft een heel hoge score.","Çok yüksek bir puan alıyor."),
("Het advies wordt aangepast: havo/vwo.","Tavsiye değiştiriliyor: havo/vwo."),
("Ece belt meteen naar Deniz.","Ece hemen Deniz'i arıyor."),
("\"Ik mag naar de havo/vwo-klas!\"","\"Havo/vwo sınıfına gidebilirim!\""),
("\"Wat is dat?\" vraagt Deniz.","\"O ne?\" diye soruyor Deniz."),
("\"Dat leg ik je over drie jaar uit,\" lacht Ece.","\"Onu sana üç yıl sonra açıklarım,\" diye gülüyor Ece."),
]))
H.append(h(192,"Folders","Broşürler",3,[276],[
("Ece wil geld verdienen.","Ece para kazanmak istiyor."),
("Ze wil een nieuwe telefoon.","Yeni bir telefon istiyor."),
("Ze vindt een bijbaantje: folders rondbrengen.","Bir iş buluyor: broşür dağıtmak."),
("Elke woensdag komt er een grote stapel.","Her çarşamba büyük bir yığın geliyor."),
("Ze vouwt ze en stopt ze in een tas.","Onları katlayıp bir çantaya koyuyor."),
("Dan fietst ze door de wijk.","Sonra mahallede bisiklet sürüyor."),
("Bij sommige deuren staat: geen reclame.","Bazı kapılarda yazıyor: reklam istemiyoruz."),
("Daar mag ze niets in de bus doen.","Oraya hiçbir şey atmaması lazım."),
("Op een dag regent het heel hard.","Bir gün çok şiddetli yağmur yağıyor."),
("Alle folders worden nat.","Bütün broşürler ıslanıyor."),
("Ece is moe en koud.","Ece yorgun ve üşümüş."),
("Ze denkt: is het dit wel waard?","Düşünüyor: buna değer mi?"),
("Maar aan het eind van de maand krijgt ze haar loon.","Ama ayın sonunda ücretini alıyor."),
("Vijfenveertig euro, helemaal van haarzelf.","Kırk beş euro, tamamen kendisinin."),
("\"Nog drie maanden,\" zegt ze, \"dan heb ik mijn telefoon.\"","\"Üç ay daha,\" diyor, \"sonra telefonum olacak.\""),
]))
H.append(h(193,"Hoofdpijn","Baş ağrısı",2,[277],[
("Deniz heeft haast.","Deniz'in acelesi var."),
("Ze slaat haar ontbijt over.","Kahvaltıyı atlıyor."),
("Op school wordt ze moe.","Okulda yoruluyor."),
("Om tien uur heeft ze hoofdpijn.","Saat onda başı ağrıyor."),
("Ze kan zich niet goed concentreren.","İyi konsantre olamıyor."),
("De juf ziet het.","Öğretmen fark ediyor."),
("\"Heb je wel ontbeten?\" vraagt ze.","\"Kahvaltı ettin mi?\" diye soruyor."),
("Deniz schudt haar hoofd.","Deniz başını sallıyor."),
("De juf geeft haar een appel en een glas water.","Öğretmen ona bir elma ve bir bardak su veriyor."),
("Na een kwartier voelt ze zich beter.","On beş dakika sonra kendini daha iyi hissediyor."),
("Thuis vertelt ze het aan mama.","Evde annesine anlatıyor."),
("\"Je lichaam heeft brandstof nodig,\" zegt mama.","\"Vücudunun yakıta ihtiyacı var,\" diyor annesi."),
("\"Net als een auto.\"","\"Tıpkı bir araba gibi.\""),
("De volgende ochtend staat Deniz tien minuten eerder op.","Ertesi sabah Deniz on dakika erken kalkıyor."),
("Ze eet een boterham met kaas en een banaan.","Peynirli bir dilim ekmek ve bir muz yiyor."),
]))
H.append(h(194,"Ik heb er zin in!","Sabırsızlanıyorum!",3,[278],[
("Over een week gaat de familie naar Turkije.","Bir hafta sonra aile Türkiye'ye gidiyor."),
("Can denkt nergens anders meer aan.","Can başka hiçbir şey düşünmüyor."),
("\"Ik heb zo'n zin in de zee!\"","\"Denizi o kadar çok istiyorum ki!\""),
("Deniz is een beetje bang voor het vliegen.","Deniz uçmaktan biraz korkuyor."),
("\"Waar ben je bang voor?\" vraagt papa.","\"Neyden korkuyorsun?\" diye soruyor babası."),
("\"Voor de wolken. Het schudt zo.\"","\"Bulutlardan. Çok sallanıyor.\""),
("\"Daar hoef je niet bang voor te zijn,\" zegt papa.","\"Ondan korkmana gerek yok,\" diyor babası."),
("Mama denkt aan alles: paspoorten, kleren, cadeaus.","Annesi her şeyi düşünüyor: pasaportlar, kıyafetler, hediyeler."),
("Papa zorgt voor de koffers.","Babası bavullarla ilgileniyor."),
("Henk zal voor de planten zorgen.","Henk bitkilere bakacak."),
("Op het vliegveld wachten ze op hun vlucht.","Havalimanında uçuşlarını bekliyorlar."),
("Can kan bijna niet wachten.","Can neredeyse bekleyemiyor."),
("In het vliegtuig houdt Deniz de hand van mama vast.","Uçakta Deniz annesinin elini tutuyor."),
("Maar boven de wolken is het rustig en zonnig.","Ama bulutların üstünde hava sakin ve güneşli."),
("\"Ik ben trots op je,\" zegt mama.","\"Seninle gurur duyuyorum,\" diyor annesi."),
]))
H.append(h(195,"De brugklas","Ortaokulun ilk yılı",3,[279],[
("Noor, de zus van Lotte, zit nu in de brugklas.","Lotte'nin ablası Noor şimdi ortaokulun ilk yılında."),
("Deniz vraagt haar alles.","Deniz ona her şeyi soruyor."),
("\"Is het moeilijk?\"","\"Zor mu?\""),
("\"Anders,\" zegt Noor.","\"Farklı,\" diyor Noor."),
("\"Je hebt elk uur een andere leraar.\"","\"Her saat başka bir öğretmenin oluyor.\""),
("\"En een ander lokaal. Je moet steeds lopen.\"","\"Başka bir sınıf da. Sürekli yürümen lazım.\""),
("\"De eerste week raakte ik verdwaald.\"","\"İlk hafta kayboldum.\""),
("\"Ik kwam te laat bij Frans.\"","\"Fransızcaya geç kaldım.\""),
("\"Heb je veel huiswerk?\"","\"Çok ödevin var mı?\""),
("\"Elke dag. Ik schrijf alles in mijn agenda.\"","\"Her gün. Her şeyi ajandama yazıyorum.\""),
("\"En ik heb een kluisje met een sleutel.\"","\"Bir de anahtarlı bir dolabım var.\""),
("\"Die ben ik al twee keer kwijtgeraakt,\" lacht ze.","\"Onu iki kere kaybettim bile,\" diye gülüyor."),
("\"Wat vind je het leukst?\"","\"En çok neyi seviyorsun?\""),
("\"De tussenuren. Dan zit je met vrienden in de kantine.\"","\"Boş dersleri. O zaman arkadaşlarınla kantinde oturuyorsun.\""),
("Deniz kan bijna niet wachten tot ze zelf naar de middelbare school mag.","Deniz ortaokula kendisi gidene kadar neredeyse bekleyemiyor."),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
