import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==170
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(171,"Het kopje van oma","Anneannenin fincanı",2,[255],[
("Oma komt op bezoek.","Anneanne ziyarete geliyor."),
("Ze heeft een cadeautje bij zich.","Yanında küçük bir hediye var."),
("Het is een doosje met een strikje.","Kurdeleli küçük bir kutu."),
("In het doosje zit een klein kopje.","Kutuda küçük bir fincan var."),
("\"Dit kopje was van mijn moeder,\" zegt oma.","\"Bu fincan annemindi,\" diyor anneanne."),
("\"Nu is het van jou, Deniz.\"","\"Artık senin, Deniz.\""),
("Deniz kijkt er voorzichtig naar.","Deniz ona dikkatle bakıyor."),
("Er staan bloemetjes op.","Üstünde küçük çiçekler var."),
("\"Mag ik er thee uit drinken?\"","\"Ondan çay içebilir miyim?\""),
("\"Natuurlijk. Een klein beetje.\"","\"Tabii. Biraz.\""),
("Mama schenkt een kopje thee in.","Annesi bir fincan çay dolduruyor."),
("Can wil ook een kopje.","Can da bir fincan istiyor."),
("\"Jij krijgt een bekertje,\" lacht mama.","\"Sen bir bardakçık alacaksın,\" diye gülüyor annesi."),
("Deniz zet het kopje daarna hoog in de kast.","Deniz sonra fincanı dolabın yukarısına koyuyor."),
("\"Daar is het veilig,\" zegt ze.","\"Orada güvende,\" diyor."),
]))
H.append(h(172,"Laat maar zien","Göster bakalım",2,[256],[
("Can komt thuis met een grote glimlach.","Can kocaman bir gülümsemeyle eve geliyor."),
("\"Ik moet jullie iets laten zien!\"","\"Size bir şey göstermem lazım!\""),
("\"Laat maar zien,\" zegt papa.","\"Göster bakalım,\" diyor babası."),
("Can doet zijn mond open.","Can ağzını açıyor."),
("Er is een gat waar zijn tand zat.","Dişinin olduğu yerde bir boşluk var."),
("\"Mijn tand is eruit!\"","\"Dişim düştü!\""),
("\"Waar is de tand nu?\" vraagt mama.","\"Diş şimdi nerede?\" diye soruyor annesi."),
("Can kijkt in zijn zak.","Can cebine bakıyor."),
("Niks.","Hiçbir şey yok."),
("\"Ik heb hem op school laten liggen!\"","\"Okulda unutmuşum!\""),
("\"Laat maar,\" zegt papa.","\"Boş ver,\" diyor babası."),
("\"Je kunt een briefje schrijven voor de tandenfee.\"","\"Diş perisine bir not yazabilirsin.\""),
("Can schrijft: Mijn tand ligt op school.","Can yazıyor: Dişim okulda."),
("'s Ochtends ligt er een munt onder zijn kussen.","Sabah yastığının altında bir madeni para var."),
("\"De tandenfee weet alles!\"","\"Diş perisi her şeyi biliyor!\""),
]))
H.append(h(173,"Iets bijzonders","Özel bir şey",2,[257],[
("Het is zaterdag en het regent.","Cumartesi ve yağmur yağıyor."),
("\"Ik verveel me,\" zegt Can. \"Er is niks te doen.\"","\"Sıkılıyorum,\" diyor Can. \"Yapacak hiçbir şey yok.\""),
("\"Zullen we iets leuks doen?\" vraagt papa.","\"Eğlenceli bir şey yapalım mı?\" diye soruyor babası."),
("\"Wat dan?\"","\"Ne gibi?\""),
("\"Iets wat we nog nooit gedaan hebben.\"","\"Daha önce hiç yapmadığımız bir şey.\""),
("Papa pakt een grote doos.","Babası büyük bir kutu alıyor."),
("Ze maken er een raket van.","Ondan bir roket yapıyorlar."),
("Deniz schildert sterren op de raket.","Deniz rokete yıldızlar boyuyor."),
("Can maakt een raampje.","Can küçük bir pencere yapıyor."),
("Mama brengt iets lekkers: popcorn.","Annesi lezzetli bir şey getiriyor: patlamış mısır."),
("Ze zitten met z'n allen in de raket.","Hep birlikte roketin içinde oturuyorlar."),
("\"Drie, twee, een... start!\"","\"Üç, iki, bir... kalkış!\""),
("\"Dit is iets heel bijzonders,\" zegt Can.","\"Bu çok özel bir şey,\" diyor Can."),
("\"Het regent nog steeds,\" zegt Deniz.","\"Hâlâ yağmur yağıyor,\" diyor Deniz."),
("\"Niet in de ruimte!\" roept Can.","\"Uzayda yağmıyor!\" diye bağırıyor Can."),
]))
H.append(h(174,"Onze nieuwe buren","Yeni komşularımız",2,[258],[
("Naast ons woont een nieuwe familie.","Yanımıza yeni bir aile taşındı."),
("Hun namen zijn Karim en Fatima.","Adları Karim ve Fatima."),
("Hun zoon heet Yusuf.","Oğullarının adı Yusuf."),
("Zijn fiets is rood, net als die van Can.","Bisikleti kırmızı, tıpkı Can'ınki gibi."),
("Mama brengt hun een taart.","Annem onlara bir pasta götürüyor."),
("\"Welkom in onze straat!\" zegt ze.","\"Sokağımıza hoş geldiniz!\" diyor."),
("Fatima is blij. Haar ogen stralen.","Fatima mutlu. Gözleri parlıyor."),
("\"Komen jullie binnen?\"","\"İçeri gelmez misiniz?\""),
("Hun huis is nog vol dozen.","Evleri hâlâ kutularla dolu."),
("Yusuf laat Can zijn kamer zien.","Yusuf Can'a odasını gösteriyor."),
("Zijn bed staat nog in stukken.","Yatağı hâlâ parça parça."),
("\"Papa helpt jullie wel,\" zegt Can.","\"Babam size yardım eder,\" diyor Can."),
("'s Avonds bouwen de twee papa's het bed in elkaar.","Akşam iki baba yatağı kuruyor."),
("\"Nu zijn het ook onze buren,\" zegt Can tevreden.","\"Artık onlar da bizim komşularımız,\" diyor Can memnun."),
]))
H.append(h(175,"Wat voor dier?","Ne tür bir hayvan?",2,[259],[
("Deniz en Can doen een raadspel.","Deniz ve Can bir tahmin oyunu oynuyor."),
("Deniz denkt aan een dier.","Deniz bir hayvan düşünüyor."),
("\"Wat voor dier is het?\" vraagt Can.","\"Ne tür bir hayvan?\" diye soruyor Can."),
("\"Een groot dier.\"","\"Büyük bir hayvan.\""),
("\"Welke kleur heeft het?\"","\"Ne renk?\""),
("\"Grijs.\"","\"Gri.\""),
("\"Hoeveel poten heeft het?\"","\"Kaç bacağı var?\""),
("\"Vier.\"","\"Dört.\""),
("\"Waar woont het?\"","\"Nerede yaşıyor?\""),
("\"In Afrika, of in de dierentuin.\"","\"Afrika'da ya da hayvanat bahçesinde.\""),
("\"Waarmee drinkt het?\"","\"Neyle su içiyor?\""),
("\"Met zijn lange neus.\"","\"Uzun burnuyla.\""),
("\"Een olifant!\" roept Can.","\"Fil!\" diye bağırıyor Can."),
("\"Goed zo! Nu jij.\"","\"Aferin! Şimdi sen.\""),
("Can denkt aan een dier. \"Het is klein en het blaft.\"","Can bir hayvan düşünüyor. \"Küçük ve havlıyor.\""),
("\"Max!\" lacht Deniz.","\"Max!\" diye gülüyor Deniz."),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
