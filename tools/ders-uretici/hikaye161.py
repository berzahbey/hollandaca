import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==160
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(161,"Ik zal het nooit meer doen","Bir daha asla yapmayacağım",2,[245],[
("Can speelt met een bal in de kamer.","Can odada topla oynuyor."),
("Dat mag eigenlijk niet.","Aslında buna izin yok."),
("Pats! De bal raakt een vaas.","Pat! Top bir vazoya çarpıyor."),
("De vaas valt en breekt.","Vazo düşüp kırılıyor."),
("Mama komt de kamer in.","Annesi odaya giriyor."),
("\"Can! Wat is er gebeurd?\"","\"Can! Ne oldu?\""),
("Can kijkt naar de grond.","Can yere bakıyor."),
("\"Sorry, mama. Ik zal het nooit meer doen.\"","\"Özür dilerim anne. Bir daha asla yapmayacağım.\""),
("\"Dat zeg je altijd,\" zegt mama.","\"Hep böyle diyorsun,\" diyor annesi."),
("\"Nu echt. Ik beloof het.\"","\"Bu sefer gerçekten. Söz veriyorum.\""),
("\"En ik zal je helpen opruimen.\"","\"Toplamana da yardım edeceğim.\""),
("Samen ruimen ze de scherven op.","Kırıkları birlikte topluyorlar."),
("\"Het was oma's vaas,\" zucht mama.","\"Anneannenin vazosuydu,\" diye iç çekiyor annesi."),
("\"Dan zal ik een nieuwe vaas voor oma maken!\"","\"O zaman anneanne için yeni bir vazo yapacağım!\""),
("Op school maakt Can een vaas van klei.","Can okulda kilden bir vazo yapıyor."),
("Hij is scheef, maar oma vindt hem prachtig.","Eğri ama anneanne onu harika buluyor."),
]))
H.append(h(162,"Want of omdat?","Want mı omdat mı?",2,[246],[
("Deniz komt te laat op school.","Deniz okula geç kalıyor."),
("\"Waarom ben je te laat?\" vraagt de juf.","\"Neden geç kaldın?\" diye soruyor öğretmen."),
("\"Omdat mijn fiets kapot was.\"","\"Çünkü bisikletim bozuktu.\""),
("\"En waarom was je fiets kapot?\"","\"Peki bisikletin neden bozuktu?\""),
("\"Want er zat een spijker in de band.\"","\"Çünkü lastiğe bir çivi batmıştı.\""),
("\"Dus ik moest lopen.\"","\"Yani yürümek zorunda kaldım.\""),
("\"Maar het was ver, en het regende.\"","\"Ama yol uzundu ve yağmur yağıyordu.\""),
("De juf knikt.","Öğretmen başını sallıyor."),
("\"Je bent nat, maar je bent er toch.\"","\"Islaksın ama yine de geldin.\""),
("\"Dat vind ik knap.\"","\"Bunu takdir ediyorum.\""),
("'s Middags plakt papa de band.","Öğleden sonra babası lastiği yamıyor."),
("\"Morgen ben ik op tijd,\" zegt Deniz.","\"Yarın zamanında olacağım,\" diyor Deniz."),
("\"Omdat mijn fiets weer heel is.\"","\"Çünkü bisikletim yine sağlam.\""),
]))
H.append(h(163,"Toen opa klein was","Dede küçükken",2,[247],[
("Opa vertelt over vroeger.","Dede eskiyi anlatıyor."),
("\"Toen ik klein was, woonde ik in een dorp.\"","\"Ben küçükken bir köyde yaşardım.\""),
("\"Als het winter was, lag er veel sneeuw.\"","\"Kış olunca çok kar olurdu.\""),
("\"Elke keer als het sneeuwde, gingen we sleeën.\"","\"Her kar yağdığında kızakla kayardık.\""),
("\"Toen ik acht was, kreeg ik een eigen slee.\"","\"Sekiz yaşındayken kendi kızağım oldu.\""),
("\"Die had mijn vader zelf gemaakt.\"","\"Onu babam kendisi yapmıştı.\""),
("Can luistert met grote ogen.","Can kocaman gözlerle dinliyor."),
("\"Wanneer ben je naar Nederland gekomen?\"","\"Hollanda'ya ne zaman geldin?\""),
("\"Toen ik twintig was,\" zegt opa.","\"Yirmi yaşındayken,\" diyor dede."),
("\"Toen kende ik nog geen woord Nederlands.\"","\"O zaman tek kelime Hollandaca bilmiyordum.\""),
("\"Net als papa!\" zegt Can.","\"Babam gibi!\" diyor Can."),
("Iedereen lacht, ook papa.","Herkes gülüyor, babası da."),
("\"Als het weer sneeuwt, gaan we samen sleeën,\" zegt opa.","\"Yine kar yağarsa birlikte kızağa gideriz,\" diyor dede."),
]))
H.append(h(164,"Ik denk dat het een kat is","Bence bir kedi",2,[248],[
("'s Nachts hoort Can een geluid.","Gece Can bir ses duyuyor."),
("Hij maakt Deniz wakker.","Deniz'i uyandırıyor."),
("\"Ik denk dat er een monster is.\"","\"Bence bir canavar var.\""),
("\"Ik denk dat het een kat is,\" zegt Deniz.","\"Bence bir kedi,\" diyor Deniz."),
("\"Hoe weet je dat?\"","\"Nereden biliyorsun?\""),
("\"Ik weet dat de kat van Henk vaak buiten is.\"","\"Henk'in kedisinin sık sık dışarıda olduğunu biliyorum.\""),
("\"Henk heeft geen kat. Henk heeft een hond!\"","\"Henk'in kedisi yok. Henk'in köpeği var!\""),
("Deniz denkt even na.","Deniz biraz düşünüyor."),
("\"Ik weet niet of het een kat is,\" geeft ze toe.","\"Kedi mi bilmiyorum,\" diye kabul ediyor."),
("Ze kijken samen uit het raam.","Birlikte pencereden bakıyorlar."),
("In de tuin staat een egel.","Bahçede bir kirpi duruyor."),
("\"Ik zei toch dat het een dier was,\" zegt Deniz.","\"Ben sana bir hayvan olduğunu söylemiştim,\" diyor Deniz."),
("\"Je zei dat het een kat was!\"","\"Kedi olduğunu söylemiştin!\""),
("Ze lachen zachtjes en gaan weer slapen.","Sessizce gülüp yine uyuyorlar."),
]))
H.append(h(165,"Het eerste rapport","İlk karne",2,[249],[
("Can zit in groep drie.","Can birinci sınıfta."),
("Vandaag krijgt hij zijn eerste rapport.","Bugün ilk karnesini alıyor."),
("Hij is een beetje zenuwachtig.","Biraz heyecanlı."),
("De meester geeft hem een map.","Öğretmen ona bir dosya veriyor."),
("Thuis maakt papa de map open.","Evde babası dosyayı açıyor."),
("\"Lezen: goed,\" leest papa.","\"Okuma: iyi,\" diye okuyor babası."),
("\"Schrijven: goed.\"","\"Yazma: iyi.\""),
("\"Rekenen: moet nog oefenen.\"","\"Matematik: daha çalışmalı.\""),
("Can kijkt verdrietig.","Can üzgün bakıyor."),
("\"Rekenen vind ik moeilijk,\" zegt hij.","\"Matematiği zor buluyorum,\" diyor."),
("\"Ik vond rekenen vroeger ook moeilijk,\" zegt papa.","\"Ben de eskiden matematiği zor bulurdum,\" diyor babası."),
("\"Echt waar?\"","\"Gerçekten mi?\""),
("\"Ja. Zullen we elke avond samen tien sommen maken?\"","\"Evet. Her akşam birlikte on işlem yapalım mı?\""),
("\"Goed! Dan word ik de beste in rekenen.\"","\"Tamam! O zaman matematikte en iyisi olacağım.\""),
("Mama hangt het rapport op de koelkast.","Annesi karneyi buzdolabına asıyor."),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
