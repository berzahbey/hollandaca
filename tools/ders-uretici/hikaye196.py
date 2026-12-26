import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==195
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(196,"Uit de groep","Gruptan çıkarıldı",3,[280],[
("Ece kijkt op haar telefoon.","Ece telefonuna bakıyor."),
("Er staat: je bent verwijderd uit de groep.","Orada yazıyor: gruptan çıkarıldın."),
("Het is de groepsapp van haar klas.","Sınıfının mesaj grubu."),
("Ze weet niet waarom.","Nedenini bilmiyor."),
("Ze stuurt een berichtje naar haar vriendin.","Arkadaşına bir mesaj atıyor."),
("Niemand reageert.","Kimse cevap vermiyor."),
("'s Avonds is ze stil aan tafel.","Akşam yemekte sessiz."),
("\"Wat is er?\" vraagt haar moeder.","\"Ne oldu?\" diye soruyor annesi."),
("Ece laat het bericht zien.","Ece mesajı gösteriyor."),
("Haar moeder belt de mentor.","Annesi rehber öğretmeni arıyor."),
("De volgende dag praat de mentor met de klas.","Ertesi gün rehber öğretmen sınıfla konuşuyor."),
("Het blijkt een grap van twee jongens te zijn.","İki çocuğun şakası olduğu ortaya çıkıyor."),
("Ze zeggen sorry.","Özür diliyorlar."),
("Ece wordt weer toegevoegd.","Ece yeniden ekleniyor."),
("\"Een grap is pas leuk als iedereen lacht,\" zegt de mentor.","\"Şaka ancak herkes gülerse eğlencelidir,\" diyor rehber öğretmen."),
]))
H.append(h(197,"In het dorp van opa","Dedenin köyünde",3,[281],[
("In de zomer gaat de familie naar Turkije.","Yazın aile Türkiye'ye gidiyor."),
("Ze rijden van het vliegveld naar het dorp van Murats ouders.","Havalimanından Murat'ın annesiyle babasının köyüne gidiyorlar."),
("Het is heet en het ruikt naar tijm.","Hava sıcak ve kekik kokuyor."),
("De hele familie staat voor het huis.","Bütün akrabalar evin önünde duruyor."),
("Dede en babaanne huilen van blijdschap.","Dede ve babaanne sevinçten ağlıyor."),
("Can kent bijna niemand meer.","Can neredeyse kimseyi hatırlamıyor."),
("Maar na een uur speelt hij al met zijn neven.","Ama bir saat sonra kuzenleriyle oynuyor bile."),
("Ze plukken vijgen en zwemmen in de rivier.","İncir topluyorlar ve derede yüzüyorlar."),
("Deniz helpt haar babaanne met het brood.","Deniz babaannesine ekmekte yardım ediyor."),
("Haar nichten lachen om haar Turks.","Kuzenleri onun Türkçesine gülüyor."),
("\"Je praat als een Nederlander!\"","\"Hollandalı gibi konuşuyorsun!\""),
("Deniz leert hun een paar woorden Nederlands.","Deniz onlara birkaç Hollandaca kelime öğretiyor."),
("\"Hagelslag\" vinden ze het grappigst.","En komik \"hagelslag\" kelimesini buluyorlar."),
("Na drie weken is het tijd om afscheid te nemen.","Üç hafta sonra vedalaşma zamanı geliyor."),
("Iedereen huilt weer, ook papa.","Herkes yine ağlıyor, babası da."),
]))
H.append(h(198,"De stem van Emre","Emre'nin sesi",3,[282],[
("Emre is de neef van Ece.","Emre, Ece'nin kuzeni."),
("Hij is dertien.","On üç yaşında."),
("Vroeger zong hij in het koor.","Eskiden koroda şarkı söylerdi."),
("Maar nu verandert zijn stem.","Ama şimdi sesi değişiyor."),
("Soms is hij hoog, soms is hij laag.","Bazen ince, bazen kalın."),
("Bij een optreden slaat zijn stem over.","Bir gösteride sesi çatlıyor."),
("Een paar kinderen lachen.","Birkaç çocuk gülüyor."),
("Emre schaamt zich en wil stoppen.","Emre utanıyor ve bırakmak istiyor."),
("Zijn vader vertelt dat hij het ook had.","Babası kendisinin de aynısını yaşadığını anlatıyor."),
("\"Iedereen gaat erdoor. Het is normaal.\"","\"Herkes bundan geçer. Bu normal.\""),
("\"Over een jaar heb je een mooie lage stem.\"","\"Bir yıl sonra güzel kalın bir sesin olacak.\""),
("Emre blijft in het koor, maar hij zingt een tijdje zachter.","Emre koroda kalıyor ama bir süre daha yavaş söylüyor."),
("Een jaar later zingt hij een solo.","Bir yıl sonra solo söylüyor."),
("Zijn stem is laag en warm.","Sesi kalın ve sıcak."),
("Niemand lacht meer.","Artık kimse gülmüyor."),
]))
H.append(h(199,"De kermis","Lunapark",3,[283],[
("De kermis staat op het plein.","Lunapark meydanda kurulmuş."),
("Can wil in de grote achtbaan.","Can büyük hız trenine binmek istiyor."),
("\"Je bent te klein,\" zegt de man bij de ingang.","\"Çok küçüksün,\" diyor girişteki adam."),
("Can moet tegen een meetlat staan.","Can bir boy ölçme çubuğunun önünde durmak zorunda."),
("Hij mist twee centimeter.","İki santimi eksik."),
("Hij is heel teleurgesteld.","Çok hayal kırıklığına uğruyor."),
("Deniz gaat met hem in de botsauto's.","Deniz onunla çarpışan arabalara biniyor."),
("Ze botsen steeds tegen papa.","Sürekli babalarına çarpıyorlar."),
("Daarna eten ze een suikerspin.","Sonra pamuk şeker yiyorlar."),
("Mama wint een knuffel bij het eendjes vissen.","Annesi ördek yakalama oyununda bir oyuncak kazanıyor."),
("Aan het eind gaan ze in het reuzenrad.","Sonunda dönme dolaba biniyorlar."),
("Boven kunnen ze de hele stad zien.","Tepeden bütün şehri görebiliyorlar."),
("\"Volgend jaar ben ik groot genoeg,\" zegt Can.","\"Seneye yeterince büyük olacağım,\" diyor Can."),
("\"Dan ga ik drie keer in de achtbaan.\"","\"O zaman hız trenine üç kere bineceğim.\""),
]))
H.append(h(200,"Wat zei hij?","Ne dedi?",3,[284],[
("Papa komt thuis van zijn werk.","Babası işten eve geliyor."),
("\"Hoe was je dag?\" vraagt mama.","\"Günün nasıldı?\" diye soruyor annesi."),
("Papa vertelt dat zijn baas hem riep.","Babası patronunun onu çağırdığını anlatıyor."),
("\"Hij vroeg of ik even tijd had.\"","\"Biraz vaktim olup olmadığını sordu.\""),
("\"Ik dacht dat ik iets fout had gedaan.\"","\"Bir hata yaptığımı sandım.\""),
("\"Wat zei hij dan?\" vraagt Deniz.","\"Peki ne dedi?\" diye soruyor Deniz."),
("\"Hij zei dat ik heel goed werk.\"","\"Çok iyi çalıştığımı söyledi.\""),
("\"En hij vroeg of ik teamleider wilde worden.\"","\"Bir de ekip lideri olmak isteyip istemediğimi sordu.\""),
("Iedereen is stil.","Herkes sessiz."),
("\"En wat heb je geantwoord?\"","\"Peki ne cevap verdin?\""),
("\"Ik zei dat ik er eerst met jullie over wilde praten.\"","\"Önce sizinle konuşmak istediğimi söyledim.\""),
("Mama geeft hem een knuffel.","Annesi ona sarılıyor."),
("Can vraagt wat een teamleider is.","Can ekip liderinin ne olduğunu soruyor."),
("\"Een soort juf, maar dan voor grote mensen,\" zegt Deniz.","\"Bir çeşit öğretmen, ama büyükler için,\" diyor Deniz."),
("Papa lacht. \"Zoiets, ja.\"","Babası gülüyor. \"Öyle bir şey, evet.\""),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
