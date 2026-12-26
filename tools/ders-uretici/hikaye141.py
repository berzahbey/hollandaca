import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==140
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(141,"Wat vind jij leuk?","Sen neyi seversin?",1,[225],[
("Juf vraagt: \"Wat vinden jullie leuk?\"","Öğretmen soruyor: \"Siz neyi seversiniz?\""),
("Sanne zegt: \"Ik vind dansen leuk.\"","Sanne diyor ki: \"Dans etmeyi severim.\""),
("Can zegt: \"Ik speel graag met auto's.\"","Can diyor ki: \"Arabalarla oynamayı severim.\""),
("Een jongen zegt: \"Ik hou van mijn hond.\"","Bir çocuk diyor ki: \"Köpeğimi seviyorum.\""),
("\"En wat vind je niet leuk, Can?\"","\"Peki neyi sevmezsin Can?\""),
("\"Slapen vind ik saai.\"","\"Uyumayı sıkıcı buluyorum.\""),
("Alle kinderen lachen.","Bütün çocuklar gülüyor."),
("\"En u, juf?\" vraagt Sanne.","\"Ya siz, öğretmenim?\" diye soruyor Sanne."),
("\"Ik lees het liefst een boek,\" zegt juf.","\"En çok kitap okumayı severim,\" diyor öğretmen."),
("\"Zullen we er nu een lezen?\"","\"Şimdi bir tane okuyalım mı?\""),
("\"Ja!\" roepen de kinderen.","\"Evet!\" diye bağırıyor çocuklar."),
]))
H.append(h(142,"Licht aan, licht uit","Işık açık, ışık kapalı",1,[226],[
("Het is avond.","Akşam."),
("Can ligt in bed.","Can yatakta yatıyor."),
("Papa doet het licht uit.","Babası ışığı kapatıyor."),
("\"Nee! Doe het licht aan!\"","\"Hayır! Işığı aç!\""),
("Papa doet het licht weer aan.","Babası ışığı yine açıyor."),
("\"De deur moet open,\" zegt Can.","\"Kapı açık kalmalı,\" diyor Can."),
("Papa doet de deur open.","Babası kapıyı açıyor."),
("\"En het raam moet dicht.\"","\"Pencere de kapalı olmalı.\""),
("Papa doet het raam dicht.","Babası pencereyi kapatıyor."),
("\"Nog iets?\" vraagt papa.","\"Başka bir şey?\" diye soruyor babası."),
("\"Ja. Een kusje.\"","\"Evet. Bir öpücük.\""),
("Papa geeft hem een kusje.","Babası onu öpüyor."),
("Dan mag het licht uit.","Sonra ışık kapanabilir."),
("Het kleine lampje blijft aan.","Küçük lamba açık kalıyor."),
]))
H.append(h(143,"Dat mag niet!","Buna izin yok!",1,[227],[
("Can is in de supermarkt met mama.","Can annesiyle süpermarkette."),
("Hij ziet een zak chips.","Bir paket cips görüyor."),
("\"Mag ik chips?\"","\"Cips alabilir miyim?\""),
("\"Nee, vandaag niet.\"","\"Hayır, bugün olmaz.\""),
("Can pakt de zak toch.","Can yine de paketi alıyor."),
("\"Dat mag niet, Can,\" zegt mama.","\"Buna izin yok Can,\" diyor annesi."),
("\"Je moet hem terugleggen.\"","\"Onu geri koymalısın.\""),
("Can legt de zak terug.","Can paketi geri koyuyor."),
("Hij is een beetje boos.","Biraz kızgın."),
("Bij de kassa vraagt mama:","Kasada annesi soruyor:"),
("\"Wil je de boodschappen in de tas doen?\"","\"Alışverişi çantaya koymak ister misin?\""),
("\"Ja!\" zegt Can.","\"Evet!\" diyor Can."),
("Hij doet alles in de tas.","Her şeyi çantaya koyuyor."),
("\"Wat een goede hulp,\" zegt de mevrouw.","\"Ne iyi bir yardımcı,\" diyor kasiyer kadın."),
("Nu is Can weer blij.","Can artık yine mutlu."),
]))
H.append(h(144,"Knutselen voor oma","Anneanne için el işi",2,[228],[
("In de kleuterklas gaan de kinderen knutselen.","Anaokulunda çocuklar el işi yapacak."),
("\"We maken een kaart voor iemand,\" zegt juf.","\"Birisi için bir kart yapıyoruz,\" diyor öğretmen."),
("Can maakt een kaart voor oma.","Can anneannesi için bir kart yapıyor."),
("Oma is ziek.","Anneannesi hasta."),
("Can knipt een groot hart uit rood papier.","Can kırmızı kâğıttan büyük bir kalp kesiyor."),
("Hij plakt het op de kaart.","Onu karta yapıştırıyor."),
("Er zit lijm op zijn neus.","Burnunda yapıştırıcı var."),
("Juf lacht en geeft hem een doekje.","Öğretmen gülüyor ve ona bir bez veriyor."),
("Dan tekent Can een zon.","Sonra Can bir güneş çiziyor."),
("Juf schrijft erop: Word snel beter!","Öğretmen üstüne yazıyor: Çabuk iyileş!"),
("'s Middags gaan ze naar oma.","Öğleden sonra anneanneye gidiyorlar."),
("Oma kijkt naar de kaart.","Anneanne karta bakıyor."),
("\"Heb jij dit gemaakt?\"","\"Bunu sen mi yaptın?\""),
("\"Ja, helemaal zelf!\"","\"Evet, tamamen kendim!\""),
("Oma geeft hem een dikke knuffel.","Anneanne ona kocaman sarılıyor."),
]))
H.append(h(145,"Als ik groot ben","Büyüyünce",2,[229],[
("Deniz en Can liggen in het gras.","Deniz ve Can çimenlerde yatıyorlar."),
("Ze kijken naar de wolken.","Bulutlara bakıyorlar."),
("\"Wat word jij als je groot bent?\" vraagt Deniz.","\"Büyüyünce ne olacaksın?\" diye soruyor Deniz."),
("\"Brandweerman,\" zegt Can.","\"İtfaiyeci,\" diyor Can."),
("\"Dan rijd ik in een grote rode auto.\"","\"O zaman büyük kırmızı bir arabayla gideceğim.\""),
("\"En jij?\"","\"Ya sen?\""),
("\"Ik word dokter. Dan help ik zieke mensen.\"","\"Ben doktor olacağım. Hasta insanlara yardım edeceğim.\""),
("\"Toen ik klein was, wilde ik prinses worden,\" lacht Deniz.","\"Küçükken prenses olmak istiyordum,\" diye gülüyor Deniz."),
("\"Jij bent nog steeds klein,\" zegt Can.","\"Sen hâlâ küçüksün,\" diyor Can."),
("\"Nee! Ik ben negen. Ik ben groot!\"","\"Hayır! Dokuz yaşındayım. Ben büyüğüm!\""),
("Papa komt naar buiten.","Babaları dışarı çıkıyor."),
("\"Papa, wat wilde jij worden?\"","\"Baba, sen ne olmak istiyordun?\""),
("\"Piloot,\" zegt papa.","\"Pilot,\" diyor babaları."),
("\"En nu zit ik de hele dag achter een computer.\"","\"Şimdi bütün gün bilgisayar başında oturuyorum.\""),
("Ze lachen alle drie.","Üçü birden gülüyor."),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
