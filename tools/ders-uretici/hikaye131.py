import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==130
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(131,"Zullen we bouwen?","İnşa edelim mi?",1,[215],[
("Can verveelt zich.","Can sıkılıyor."),
("\"Zullen we samen spelen?\" vraagt Deniz.","\"Birlikte oynayalım mı?\" diye soruyor Deniz."),
("\"Ja! Wat gaan we doen?\"","\"Evet! Ne yapacağız?\""),
("\"Laten we een hut bouwen.\"","\"Hadi bir çadır kuralım.\""),
("\"Goed idee!\" zegt Can.","\"İyi fikir!\" diyor Can."),
("Ze pakken dekens en kussens.","Battaniye ve yastık alıyorlar."),
("Ze leggen een deken over twee stoelen.","İki sandalyenin üstüne bir battaniye seriyorlar."),
("De hut is klaar.","Çadır hazır."),
("Ze kruipen erin met een lampje.","Bir lambayla içine giriyorlar."),
("\"Zullen we hier eten?\" vraagt Can.","\"Burada yemek yiyelim mi?\" diye soruyor Can."),
("Mama brengt twee boterhammen.","Annesi iki dilim ekmek getiriyor."),
("\"Dit is ons huis,\" zegt Deniz.","\"Burası bizim evimiz,\" diyor Deniz."),
]))
H.append(h(132,"Can is ziek","Can hasta",1,[216],[
("Can wordt wakker.","Can uyanıyor."),
("\"Mama, mijn hoofd doet pijn.\"","\"Anne, başım ağrıyor.\""),
("Mama voelt aan zijn hoofd.","Annesi alnına dokunuyor."),
("\"Je bent warm. Je hebt koorts.\"","\"Sıcaksın. Ateşin var.\""),
("Can blijft thuis.","Can evde kalıyor."),
("Hij ligt op de bank met zijn beer.","Ayısıyla kanepede yatıyor."),
("Hij drinkt thee met honing.","Ballı çay içiyor."),
("Hij slaapt de hele middag.","Bütün öğleden sonra uyuyor."),
("'s Avonds belt oma.","Akşam anneannesi arıyor."),
("\"Hoe gaat het met je, Can?\"","\"Nasılsın Can?\""),
("\"Een beetje beter,\" zegt Can.","\"Biraz daha iyiyim,\" diyor Can."),
("De volgende dag is hij weer beter.","Ertesi gün yine iyileşmiş."),
("\"Ik wil naar school!\" roept hij.","\"Okula gitmek istiyorum!\" diye bağırıyor."),
]))
H.append(h(133,"Plassen","Su birikintileri",1,[217],[
("Het regent.","Yağmur yağıyor."),
("Sara kijkt uit het raam.","Sara pencereden bakıyor."),
("\"Mag ik naar buiten?\"","\"Dışarı çıkabilir miyim?\""),
("\"Ja, doe je laarzen aan,\" zegt papa.","\"Evet, çizmelerini giy,\" diyor babası."),
("Sara doet haar laarzen en haar regenjas aan.","Sara çizmelerini ve yağmurluğunu giyiyor."),
("Buiten is een grote plas.","Dışarıda büyük bir su birikintisi var."),
("Sara springt erin. Plons!","Sara içine atlıyor. Şap!"),
("Het water spat overal.","Su her yere sıçrıyor."),
("Papa wordt ook nat.","Babası da ıslanıyor."),
("Papa lacht en springt ook.","Babası gülüyor ve o da atlıyor."),
("Dan komt de zon.","Sonra güneş çıkıyor."),
("\"Kijk, een regenboog!\"","\"Bak, gökkuşağı!\""),
]))
H.append(h(134,"Wat ga je doen?","Ne yapacaksın?",2,[218],[
("Het is zaterdag.","Cumartesi."),
("Papa vraagt: \"Wat ga je vandaag doen, Deniz?\"","Babası soruyor: \"Bugün ne yapacaksın Deniz?\""),
("\"Eerst ga ik ontbijten.\"","\"Önce kahvaltı yapacağım.\""),
("\"Dan ga ik met Sanne spelen.\"","\"Sonra Sanne ile oynayacağım.\""),
("\"En dan ga ik zwemmen!\"","\"Sonra da yüzmeye gideceğim!\""),
("\"En jij, Can?\"","\"Ya sen, Can?\""),
("\"Ik ga niks doen,\" zegt Can.","\"Hiçbir şey yapmayacağım,\" diyor Can."),
("\"Niks?\"","\"Hiçbir şey mi?\""),
("\"Ik ga op de bank liggen.\"","\"Kanepede yatacağım.\""),
("Papa lacht.","Babası gülüyor."),
("\"Ik ga de auto wassen. Help je mee?\"","\"Ben arabayı yıkayacağım. Yardım eder misin?\""),
("\"Met water? Ja!\" roept Can.","\"Suyla mı? Evet!\" diye bağırıyor Can."),
]))
H.append(h(135,"Wat heb je gedaan?","Ne yaptın?",2,[219],[
("Deniz komt thuis van school.","Deniz okuldan eve geliyor."),
("\"Wat heb je vandaag gedaan?\" vraagt mama.","\"Bugün ne yaptın?\" diye soruyor annesi."),
("\"Ik heb gelezen en gerekend.\"","\"Okudum ve matematik yaptım.\""),
("\"Ik heb met Sanne gespeeld.\"","\"Sanne ile oynadım.\""),
("\"We hebben een liedje gezongen.\"","\"Bir şarkı söyledik.\""),
("\"En ik ben gevallen.\"","\"Bir de düştüm.\""),
("\"Gevallen? Waar?\"","\"Düştün mü? Nerede?\""),
("\"Op het plein. Maar het doet geen pijn meer.\"","\"Bahçede. Ama artık acımıyor.\""),
("\"Heb je ook gegeten?\"","\"Yemek de yedin mi?\""),
("\"Ja, ik heb mijn brood helemaal opgegeten.\"","\"Evet, ekmeğimi tamamen bitirdim.\""),
("\"Knap, hoor!\" zegt mama.","\"Aferin!\" diyor annesi."),
("\"En wat heb jij gedaan, mama?\"","\"Peki sen ne yaptın anne?\""),
("\"Ik heb heel hard gewerkt.\"","\"Çok sıkı çalıştım.\""),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
