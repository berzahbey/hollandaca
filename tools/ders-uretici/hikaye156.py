import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==155
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(156,"Boe!","Böö!",1,[240],[
("Can verstopt zich achter de deur.","Can kapının arkasına saklanıyor."),
("Papa komt binnen.","Babası içeri giriyor."),
("\"Boe!\" roept Can.","\"Böö!\" diye bağırıyor Can."),
("Papa schrikt heel erg.","Babası çok fena irkiliyor."),
("Hij laat zijn tas vallen.","Çantasını düşürüyor."),
("\"Can! Je laat me schrikken!\"","\"Can! Beni korkuttun!\""),
("Can lacht heel hard.","Can kahkahayla gülüyor."),
("Papa lacht ook.","Babası da gülüyor."),
("'s Avonds verstopt papa zich.","Akşam babası saklanıyor."),
("Hij zit achter het gordijn.","Perdenin arkasında oturuyor."),
("Can komt binnen.","Can içeri giriyor."),
("\"Boe!\"","\"Böö!\""),
("Nu schrikt Can.","Şimdi Can irkiliyor."),
("\"Papa! Dat is niet eerlijk!\"","\"Baba! Bu haksızlık!\""),
]))
H.append(h(157,"Koekjes voor de buren","Komşular için kurabiye",2,[241],[
("Deniz wil koekjes bakken.","Deniz kurabiye yapmak istiyor."),
("Mama helpt haar.","Annesi ona yardım ediyor."),
("Ze doen meel, boter en suiker in een kom.","Bir kaseye un, tereyağı ve şeker koyuyorlar."),
("Deniz breekt een ei.","Deniz bir yumurta kırıyor."),
("Er valt een stukje schaal in de kom.","Kaseye küçük bir kabuk parçası düşüyor."),
("Mama vist het eruit.","Annesi onu çıkarıyor."),
("Deniz roert en roert.","Deniz karıştırıyor da karıştırıyor."),
("Dan maken ze kleine bolletjes.","Sonra küçük toplar yapıyorlar."),
("De koekjes gaan in de oven.","Kurabiyeler fırına giriyor."),
("Het ruikt heerlijk in de keuken.","Mutfakta nefis bir koku var."),
("Na een kwartier zijn ze klaar.","On beş dakika sonra hazırlar."),
("Deniz brengt er een paar naar Henk.","Deniz birkaçını Henk'e götürüyor."),
("\"Heb jij die zelf gebakken?\" vraagt Henk.","\"Bunları kendin mi yaptın?\" diye soruyor Henk."),
("\"Ja, met mama.\"","\"Evet, annemle.\""),
("Henk proeft. \"Mmm, heerlijk!\"","Henk tadına bakıyor. \"Mmm, nefis!\""),
("Max wil ook een koekje.","Max da bir kurabiye istiyor."),
]))
H.append(h(158,"Het touw","İp",2,[242],[
("Op dinsdag heeft Can gym.","Salı günleri Can'ın beden eğitimi dersi var."),
("In de gymzaal hangen lange touwen.","Spor salonunda uzun ipler asılı."),
("\"Wie kan tot boven klimmen?\" vraagt de meester.","\"Kim en tepeye tırmanabilir?\" diye soruyor öğretmen."),
("Sanne klimt heel snel naar boven.","Sanne çok hızlı yukarı tırmanıyor."),
("Dan is Can aan de beurt.","Sonra sıra Can'da."),
("Hij klimt een klein stukje.","Biraz tırmanıyor."),
("Dan glijdt hij weer naar beneden.","Sonra yine aşağı kayıyor."),
("\"Het lukt niet,\" zegt hij.","\"Olmuyor,\" diyor."),
("\"Probeer het nog een keer,\" zegt de meester.","\"Bir kez daha dene,\" diyor öğretmen."),
("\"Gebruik ook je voeten.\"","\"Ayaklarını da kullan.\""),
("Can probeert het opnieuw.","Can yeniden deniyor."),
("Hij klimt en klimt.","Tırmanıyor da tırmanıyor."),
("Hij komt bijna boven.","Neredeyse tepeye varıyor."),
("Alle kinderen klappen.","Bütün çocuklar alkışlıyor."),
("Can is heel trots.","Can çok gururlu."),
]))
H.append(h(159,"De veters","Bağcıklar",1,[243],[
("Can heeft nieuwe schoenen.","Can'ın yeni ayakkabıları var."),
("Ze hebben veters.","Bağcıkları var."),
("\"Kun je me helpen?\" vraagt Can.","\"Bana yardım edebilir misin?\" diye soruyor Can."),
("Deniz laat het zien.","Deniz gösteriyor."),
("\"Eerst een lus. Dan eromheen.\"","\"Önce bir halka. Sonra etrafından.\""),
("Can probeert het.","Can deniyor."),
("Het lukt niet.","Olmuyor."),
("Hij probeert het nog een keer.","Bir kez daha deniyor."),
("Weer lukt het niet.","Yine olmuyor."),
("Can wordt boos.","Can kızıyor."),
("\"Rustig maar,\" zegt Deniz.","\"Sakin ol,\" diyor Deniz."),
("Can haalt diep adem.","Can derin bir nefes alıyor."),
("Hij probeert het heel langzaam.","Çok yavaş deniyor."),
("\"Het is gelukt!\" roept hij.","\"Başardım!\" diye bağırıyor."),
("Nu wil hij alleen nog schoenen met veters.","Artık sadece bağcıklı ayakkabı istiyor."),
]))
H.append(h(160,"Suikerfeest","Şeker Bayramı",2,[244],[
("Vandaag is het Suikerfeest.","Bugün Şeker Bayramı."),
("Iedereen draagt nieuwe kleren.","Herkes yeni kıyafetler giyiyor."),
("Papa gaat 's ochtends naar de moskee.","Babası sabah camiye gidiyor."),
("Daarna rijden ze naar opa en oma in Rotterdam.","Sonra Rotterdam'daki dede ve anneanneye gidiyorlar."),
("Can kust de hand van opa.","Can dedesinin elini öpüyor."),
("Opa geeft hem een klein zakje met geld.","Dedesi ona içinde para olan küçük bir kese veriyor."),
("Deniz krijgt er ook een.","Deniz de bir tane alıyor."),
("Oma heeft baklava gemaakt.","Anneanne baklava yapmış."),
("Er komen tantes, ooms en neven.","Teyzeler, amcalar ve kuzenler geliyor."),
("Het huis is vol.","Ev dolu."),
("'s Avonds gaan ze terug naar huis.","Akşam eve dönüyorlar."),
("Mama brengt baklava naar Henk.","Annesi Henk'e baklava götürüyor."),
("\"Fijn feest!\" zegt Henk.","\"İyi bayramlar!\" diyor Henk."),
("\"Wat lief van jullie.\"","\"Ne kadar naziksiniz.\""),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
