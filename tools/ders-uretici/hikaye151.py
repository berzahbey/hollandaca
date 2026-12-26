import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==150
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(151,"Koud en warm","Soğuk ve sıcak",1,[235],[
("Het is winter.","Kış."),
("Can speelt buiten in de sneeuw.","Can dışarıda karda oynuyor."),
("Hij heeft geen handschoenen aan.","Eldiven takmamış."),
("\"Mama, ik heb het koud!\"","\"Anne, üşüyorum!\""),
("Mama roept: \"Kom maar binnen.\"","Annesi sesleniyor: \"İçeri gel.\""),
("Can doet zijn natte jas uit.","Can ıslak montunu çıkarıyor."),
("Hij gaat bij de kachel zitten.","Sobanın yanına oturuyor."),
("\"Ik heb ook honger,\" zegt hij.","\"Bir de acıktım,\" diyor."),
("Mama maakt soep.","Annesi çorba yapıyor."),
("Can eet twee kommen.","Can iki kase yiyor."),
("Na een tijdje zegt hij:","Bir süre sonra diyor ki:"),
("\"Nu heb ik het warm.\"","\"Şimdi sıcakladım.\""),
("\"En ik heb slaap.\"","\"Bir de uykum var.\""),
("Hij valt in slaap op de bank.","Kanepede uyuyakalıyor."),
]))
H.append(h(152,"Met de trein naar oma","Trenle anneanneye",2,[236],[
("Mama gaat met Deniz en Can naar Rotterdam.","Anneleri Deniz ve Can ile Rotterdam'a gidiyor."),
("Ze gaan met de trein.","Trenle gidiyorlar."),
("Op het perron wachten ze op de trein.","Peronda treni bekliyorlar."),
("De trein is vijf minuten te laat.","Tren beş dakika gecikiyor."),
("\"Daar is hij!\" roept Can.","\"İşte geldi!\" diye bağırıyor Can."),
("\"Snel instappen,\" zegt mama.","\"Çabuk binin,\" diyor annesi."),
("Can wil bij het raam zitten.","Can pencere kenarında oturmak istiyor."),
("Deniz ook.","Deniz de."),
("\"Eerst Can, daarna Deniz,\" zegt mama.","\"Önce Can, sonra Deniz,\" diyor annesi."),
("Can ziet koeien, schapen en een molen.","Can inekler, koyunlar ve bir yel değirmeni görüyor."),
("Bij Delft is het de beurt van Deniz.","Delft'te sıra Deniz'de."),
("Dan zegt een stem: \"Volgende station: Rotterdam Centraal.\"","Sonra bir ses diyor: \"Sonraki istasyon: Rotterdam Centraal.\""),
("\"Hier moeten we eruit!\"","\"Burada inmemiz lazım!\""),
("Ze stappen uit.","İniyorlar."),
("Opa en oma staan op het perron te zwaaien.","Dede ve anneanne peronda el sallıyor."),
]))
H.append(h(153,"Helemaal zelf","Tamamen kendim",1,[237],[
("Het is zondagochtend.","Pazar sabahı."),
("Papa en mama slapen nog.","Babası ve annesi hâlâ uyuyor."),
("Deniz en Can zijn al wakker.","Deniz ve Can çoktan uyanmış."),
("\"Zullen we samen ontbijt maken?\" fluistert Deniz.","\"Birlikte kahvaltı hazırlayalım mı?\" diye fısıldıyor Deniz."),
("\"Ja, helemaal zelf!\"","\"Evet, tamamen kendimiz!\""),
("Deniz smeert de boterhammen.","Deniz ekmeklere sürüyor."),
("Can doet hagelslag erop.","Can üstüne çikolata serpiyor."),
("Veel hagelslag.","Çok fazla."),
("Er ligt hagelslag op de hele tafel.","Bütün masada çikolata taneleri var."),
("Deniz schenkt melk in.","Deniz süt dolduruyor."),
("Dan brengen ze alles naar boven.","Sonra her şeyi yukarı götürüyorlar."),
("Papa en mama doen hun ogen open.","Babası ve annesi gözlerini açıyor."),
("\"Wat is dit?\"","\"Bu ne?\""),
("\"Ontbijt op bed! We hebben het zelf gemaakt.\"","\"Yatakta kahvaltı! Kendimiz yaptık.\""),
("Mama ziet de keuken nog niet.","Annesi mutfağı henüz görmüyor."),
]))
H.append(h(154,"Oma kan ons niet zien","Anneanne bizi göremiyor",1,[238],[
("Het is zondag.","Pazar."),
("De familie gaat videobellen met oma en opa.","Aile anneanne ve dedeyle görüntülü konuşacak."),
("Papa pakt de telefoon.","Babası telefonu alıyor."),
("\"Hallo oma! Hoor je ons?\"","\"Merhaba anneanne! Bizi duyuyor musun?\""),
("Ze horen alleen opa.","Sadece dedeyi duyuyorlar."),
("\"Wat zeg je? Ik zie jullie niet!\"","\"Ne diyorsun? Sizi göremiyorum!\""),
("Oma ziet alleen haar eigen oor.","Anneanne sadece kendi kulağını görüyor."),
("Iedereen lacht.","Herkes gülüyor."),
("Opa helpt oma.","Dede anneanneye yardım ediyor."),
("\"Nu zie ik jullie!\" roept oma.","\"Şimdi sizi görüyorum!\" diye bağırıyor anneanne."),
("Can laat zijn nieuwe tand zien.","Can yeni dişini gösteriyor."),
("Deniz laat haar tekening zien.","Deniz resmini gösteriyor."),
("\"Wat knap!\" zegt opa.","\"Ne güzel!\" diyor dede."),
("Op het eind zwaaien ze allemaal.","Sonunda hepsi el sallıyor."),
("\"Doei! Tot volgende week!\"","\"Hoşça kalın! Gelecek haftaya!\""),
]))
H.append(h(155,"De kleine draak","Küçük ejderha",2,[239],[
("Er was eens een kleine draak.","Bir varmış bir yokmuş, küçük bir ejderha varmış."),
("Hij woonde in een grot in het bos.","Ormandaki bir mağarada yaşarmış."),
("Alle dieren waren bang voor hem.","Bütün hayvanlar ondan korkarmış."),
("Maar de draak was helemaal niet gevaarlijk.","Ama ejderha hiç tehlikeli değilmiş."),
("Hij kon geen vuur spuwen.","Ateş püskürtemezmiş."),
("Hij kon alleen bellen blazen.","Sadece baloncuk üfleyebilirmiş."),
("Hij was vaak alleen en verdrietig.","Sık sık yalnız ve üzgünmüş."),
("Op een dag zag hij een konijntje huilen.","Bir gün bir tavşancığın ağladığını görmüş."),
("\"Wat is er?\" vroeg de draak.","\"Ne oldu?\" diye sormuş ejderha."),
("\"Ik ben mijn mama kwijt,\" zei het konijntje.","\"Annemi kaybettim,\" demiş tavşancık."),
("De draak blies een grote bel.","Ejderha büyük bir baloncuk üflemiş."),
("Het konijntje ging erin zitten.","Tavşancık içine oturmuş."),
("De bel vloog hoog boven het bos.","Baloncuk ormanın çok yukarısına uçmuş."),
("\"Daar is mama!\" riep het konijntje.","\"İşte annem!\" diye bağırmış tavşancık."),
("Vanaf die dag was niemand meer bang voor de draak.","O günden sonra kimse ejderhadan korkmamış."),
("En ze leefden nog lang en gelukkig.","Ve sonsuza dek mutlu yaşamışlar."),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
