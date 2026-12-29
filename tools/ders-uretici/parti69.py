import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Vatandaşlık: {de naturalisatie}, {het paspoort}", W("""
de naturalisatie = vatandaşlığa geçiş
Nederlander worden = Hollandalı olmak, vatandaş olmak
het paspoort = pasaport
de nationaliteit = vatandaşlık, uyruk
dubbel = çift
afstand doen van = -den vazgeçmek
het inburgeringsexamen = uyum sınavı
de naturalisatieceremonie = vatandaşlık töreni
de aanvraag = başvuru
"""), [
S(("Na vijf jaar mag je naturalisatie aanvragen.", "Beş yıl sonra vatandaşlığa başvurabilirsin.", "Wanneer mag je het aanvragen?", "Ne zaman başvurabilirsin?"),
  ("Omar wachtte vroeger zeven jaar op zijn papieren.", "Omar eskiden evrakları için yedi yıl bekledi.", "Hoe lang wachtte Omar?", "Omar ne kadar bekledi?"),
  ("Volgend jaar kan Elif de aanvraag doen.", "Elif gelecek yıl başvuruyu yapabilecek.", "Wanneer kan Elif de aanvraag doen?", "Elif ne zaman başvurabilecek?")),
S(("Mama twijfelt of ze Nederlander wil worden.", "Annem Hollandalı olmak isteyip istemediğinden emin değil.", "Waarover twijfelt mama?", "Annem neden emin değil?"),
  ("Bij de Europese verkiezingen mocht ze niet stemmen.", "Avrupa seçimlerinde oy veremedi.", "Wat mocht ze niet?", "Neyi yapamadı?"),
  ("Met een Nederlands paspoort zal ze overal mogen stemmen.", "Hollanda pasaportuyla her seçimde oy verebilecek.", "Wat zal ze met een paspoort mogen?", "Pasaportla neye izin olacak?")),
S(("Meestal moet je afstand doen van je oude nationaliteit.", "Genellikle eski vatandaşlığından vazgeçmen gerekir.", "Waarvan moet je afstand doen?", "Neden vazgeçmen gerekir?"),
  ("Een vriendin van mama moest vorig jaar haar Turkse paspoort inleveren.", "Annemin bir arkadaşı geçen yıl Türk pasaportunu teslim etmek zorunda kaldı.", "Wat moest de vriendin inleveren?", "Arkadaşı neyi teslim etmek zorunda kaldı?"),
  ("Mama zal eerst goed uitzoeken wat voor haar geldt.", "Annem önce kendisi için neyin geçerli olduğunu iyice araştıracak.", "Wat zal mama eerst doen?", "Annem önce ne yapacak?")),
S(("Voor naturalisatie heb je je inburgeringsdiploma nodig.", "Vatandaşlık için uyum diploman gerekiyor.", "Wat heb je nodig?", "Neye ihtiyacın var?"),
  ("Mama haalde dat diploma drie jaar geleden.", "Annem o diplomayı üç yıl önce aldı.", "Wanneer haalde mama het diploma?", "Annem diplomayı ne zaman aldı?"),
  ("Papa doet volgend voorjaar nog één examen.", "Babam gelecek bahar bir sınava daha girecek.", "Wat doet papa volgend voorjaar?", "Babam gelecek bahar ne yapacak?")),
S(("Op de ceremonie krijg je een oorkonde van de burgemeester.", "Törende belediye başkanından bir belge alırsın.", "Wat krijg je op de ceremonie?", "Törende ne alırsın?"),
  ("Omar huilde vorig jaar op zijn ceremonie.", "Omar geçen yıl töreninde ağladı.", "Wat deed Omar op zijn ceremonie?", "Omar töreninde ne yaptı?"),
  ("Henk zegt dat hij komt als het ooit zover is.", "Henk günü gelince geleceğini söylüyor.", "Wat zegt Henk?", "Henk ne diyor?")),
S(("Een paspoort verandert niet wie je bent.", "Pasaport kim olduğunu değiştirmez.", "Wat verandert een paspoort niet?", "Pasaport neyi değiştirmez?"),
  ("Papa voelde zich lang een gast in Nederland.", "Babam uzun süre Hollanda'da kendini misafir gibi hissetti.", "Hoe voelde papa zich lang?", "Babam uzun süre nasıl hissetti?"),
  ("Misschien voelt hij zich over tien jaar allebei.", "Belki on yıl sonra kendini ikisi birden hissedecek.", "Hoe voelt hij zich misschien over tien jaar?", "On yıl sonra belki nasıl hissedecek?")),
]))
B.append(("Kiracı hakları: {de schimmel}, {de verhuurder}, {de huurcommissie}", W("""
de schimmel = küf
vochtig = nemli
de verhuurder = ev sahibi (kiraya veren)
de huurder = kiracı
het gebrek = kusur, eksiklik
repareren = onarmak
de huurcommissie = kira komisyonu
de huurverlaging = kira indirimi
ventileren = havalandırmak
"""), [
S(("In de badkamer zit schimmel op het plafond.", "Banyoda tavanda küf var.", "Waar zit schimmel?", "Küf nerede?"),
  ("Vorige winter was de muur ook al vochtig.", "Geçen kış da duvar nemliydi.", "Hoe was de muur vorige winter?", "Geçen kış duvar nasıldı?"),
  ("Morgen mailen we de verhuurder met foto's.", "Yarın ev sahibine fotoğraflarla e-posta atacağız.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
S(("De verhuurder moet grote gebreken repareren.", "Ev sahibi büyük kusurları onarmak zorunda.", "Wat moet de verhuurder doen?", "Ev sahibi ne yapmak zorunda?"),
  ("Hij reageerde de eerste keer niet op onze mail.", "İlk seferinde e-postamıza yanıt vermedi.", "Wat deed hij de eerste keer?", "İlk seferinde ne yaptı?"),
  ("Als hij weer niets doet, gaan we naar de huurcommissie.", "Yine bir şey yapmazsa kira komisyonuna gideceğiz.", "Wat doen ze als hij niets doet?", "Bir şey yapmazsa ne yapacaklar?")),
S(("Kleine dingen, zoals een lamp, doet de huurder zelf.", "Ampul gibi küçük şeyleri kiracı kendisi yapar.", "Wat doet de huurder zelf?", "Kiracı neyi kendisi yapar?"),
  ("Papa verving gisteren zelf de kraan.", "Babam dün musluğu kendisi değiştirdi.", "Wat verving papa gisteren?", "Babam dün neyi değiştirdi?"),
  ("De cv-ketel zal de verhuurder laten maken.", "Kombiyi ev sahibi yaptıracak.", "Wie laat de cv-ketel maken?", "Kombiyi kim yaptıracak?")),
S(("Je moet elke dag even ventileren.", "Her gün biraz havalandırman gerekiyor.", "Wat moet je elke dag doen?", "Her gün ne yapmalısın?"),
  ("De verhuurder zei: 'U ventileert te weinig.'", "Ev sahibi 'Çok az havalandırıyorsunuz' dedi.", "Wat zei de verhuurder?", "Ev sahibi ne dedi?"),
  ("Toch komt er volgende maand een nieuwe afzuiging.", "Yine de gelecek ay yeni bir aspiratör takılacak.", "Wat komt er volgende maand?", "Gelecek ay ne gelecek?")),
S(("De huurcommissie is gratis en onafhankelijk.", "Kira komisyonu ücretsiz ve bağımsız.", "Hoe is de huurcommissie?", "Kira komisyonu nasıl?"),
  ("Karim kreeg vorig jaar huurverlaging door de commissie.", "Karim geçen yıl komisyon sayesinde kira indirimi aldı.", "Wat kreeg Karim?", "Karim ne aldı?"),
  ("Hij zal ons helpen met de brief.", "Mektupta bize yardım edecek.", "Waarmee zal Karim helpen?", "Karim neyde yardım edecek?")),
S(("Als huurder heb je meer rechten dan je denkt.", "Kiracı olarak düşündüğünden fazla hakkın var.", "Wat heb je als huurder?", "Kiracı olarak neyin var?"),
  ("Mama wist dat in het begin niet.", "Annem başta bunu bilmiyordu.", "Wat wist mama niet?", "Annem neyi bilmiyordu?"),
  ("Voortaan zal ze sneller aan de bel trekken.", "Bundan sonra daha çabuk sesini çıkaracak.", "Wat zal ze voortaan doen?", "Bundan sonra ne yapacak?")),
]))
B.append(("Resmi itiraz: {bezwaar maken}, {het besluit}", W("""
bezwaar maken = itiraz etmek
het bezwaarschrift = itiraz dilekçesi
het besluit = karar
de termijn = süre
binnen zes weken = altı hafta içinde
onterecht = haksız, yersiz
de beslissing = karar
in beroep gaan = üst mahkemeye başvurmak
de onderbouwing = gerekçe
"""), [
S(("Wij krijgen een besluit van de Belastingdienst.", "Vergi idaresinden bir karar alıyoruz.", "Wat krijgen ze?", "Ne alıyorlar?"),
  ("Ze rekenden ons inkomen veel te hoog.", "Gelirimizi çok yüksek hesapladılar.", "Wat rekenden ze te hoog?", "Neyi çok yüksek hesapladılar?"),
  ("We gaan bezwaar maken.", "İtiraz edeceğiz.", "Wat gaan ze doen?", "Ne yapacaklar?")),
S(("Je moet binnen zes weken bezwaar maken.", "Altı hafta içinde itiraz etmelisin.", "Binnen welke termijn?", "Hangi süre içinde?"),
  ("Henk was vorig jaar één dag te laat.", "Henk geçen yıl bir gün geç kaldı.", "Hoe laat was Henk?", "Henk ne kadar geç kaldı?"),
  ("Daarom zet papa de datum meteen in zijn agenda.", "Bu yüzden babam tarihi hemen ajandasına yazacak.", "Wat doet papa?", "Babam ne yapacak?")),
S(("In het bezwaarschrift leg je uit waarom het besluit onterecht is.", "İtiraz dilekçesinde kararın neden haksız olduğunu açıklarsın.", "Wat leg je uit?", "Ne açıklarsın?"),
  ("Mama schreef gisteren een duidelijke onderbouwing.", "Annem dün açık bir gerekçe yazdı.", "Wat schreef mama?", "Annem ne yazdı?"),
  ("Papa stuurt de loonstroken als bewijs mee.", "Babam kanıt olarak maaş bordrolarını da gönderecek.", "Wat stuurt papa mee?", "Babam ne gönderecek?")),
S(("Je kunt ook bezwaar maken tegen een parkeerboete.", "Park cezasına da itiraz edebilirsin.", "Waartegen kun je bezwaar maken?", "Neye itiraz edebilirsin?"),
  ("Bram kreeg een boete terwijl hij een vergunning had.", "Bram'ın izni olduğu hâlde ceza aldı.", "Wat kreeg Bram?", "Bram ne aldı?"),
  ("Na zijn bezwaar zal de gemeente de boete intrekken.", "İtirazından sonra belediye cezayı geri alacak.", "Wat zal de gemeente doen?", "Belediye ne yapacak?")),
S(("Als het bezwaar afgewezen wordt, kun je in beroep gaan.", "İtiraz reddedilirse üst mahkemeye başvurabilirsin.", "Wat kun je dan doen?", "O zaman ne yapabilirsin?"),
  ("Omar ging vroeger in beroep tegen een besluit over zijn verblijf.", "Omar eskiden oturumuyla ilgili bir karara karşı mahkemeye başvurdu.", "Wat deed Omar vroeger?", "Omar eskiden ne yaptı?"),
  ("Hopelijk hoeven wij niet zo ver te gaan.", "Umarım biz o kadar ileri gitmek zorunda kalmayız.", "Wat hopen ze?", "Ne umuyorlar?")),
S(("De beslissing komt binnen twaalf weken.", "Karar on iki hafta içinde gelir.", "Wanneer komt de beslissing?", "Karar ne zaman gelir?"),
  ("Na acht weken kwam er een brief: we krijgen gelijk.", "Sekiz hafta sonra bir mektup geldi: haklı bulunduk.", "Wat stond er in de brief?", "Mektupta ne yazıyordu?"),
  ("We krijgen het geld volgende maand terug.", "Parayı gelecek ay geri alacağız.", "Wanneer krijgen ze het geld?", "Parayı ne zaman alacaklar?")),
]))
B.append(("Siyaset haberleri: {de peiling}, {de coalitie}, {de formatie}", W("""
de Tweede Kamer = Temsilciler Meclisi
de zetel = sandalye (mecliste)
de peiling = anket
de coalitie = koalisyon
de formatie = hükümet kurma süreci
de oppositie = muhalefet
het kabinet = hükümet, kabine
de premier = başbakan
het debat = tartışma, münazara
"""), [
S(("De Tweede Kamer heeft honderdvijftig zetels.", "Temsilciler Meclisinde yüz elli sandalye var.", "Hoeveel zetels heeft de Kamer?", "Mecliste kaç sandalye var?"),
  ("Bij de vorige verkiezingen won een nieuwe partij veel zetels.", "Geçen seçimlerde yeni bir parti çok sandalye kazandı.", "Wie won veel zetels?", "Kim çok sandalye kazandı?"),
  ("Over twee jaar zijn er weer verkiezingen.", "İki yıl sonra yine seçim olacak.", "Wanneer zijn er weer verkiezingen?", "Ne zaman yine seçim olacak?")),
S(("Volgens de peiling staat die partij op dertig zetels.", "Ankete göre o parti otuz sandalyede.", "Waarop staat de partij?", "Parti kaç sandalyede?"),
  ("Vorige maand stond ze nog op twintig.", "Geçen ay daha yirmideydi.", "Waarop stond ze vorige maand?", "Geçen ay kaçtaydı?"),
  ("Of dat zo blijft, zal de verkiezingsdag laten zien.", "Bunun böyle kalıp kalmayacağını seçim günü gösterecek.", "Wat zal de verkiezingsdag laten zien?", "Seçim günü neyi gösterecek?")),
S(("Geen enkele partij heeft een meerderheid.", "Hiçbir partinin çoğunluğu yok.", "Heeft een partij een meerderheid?", "Bir partinin çoğunluğu var mı?"),
  ("Daarom duurde de formatie de vorige keer maanden.", "Bu yüzden geçen sefer hükümet kurma aylarca sürdü.", "Hoe lang duurde de formatie?", "Hükümet kurma ne kadar sürdü?"),
  ("Waarschijnlijk vormen drie of vier partijen samen een coalitie.", "Muhtemelen üç ya da dört parti birlikte koalisyon kuracak.", "Wat vormen de partijen waarschijnlijk?", "Partiler muhtemelen ne kuracak?")),
S(("Papa kijkt naar het debat op televisie.", "Babam televizyonda tartışmayı izliyor.", "Waarnaar kijkt papa?", "Babam neyi izliyor?"),
  ("Gisteren begreep hij nog maar de helft.", "Dün ancak yarısını anladı.", "Hoeveel begreep hij gisteren?", "Dün ne kadarını anladı?"),
  ("Met ondertiteling zal hij meer begrijpen.", "Altyazıyla daha fazlasını anlayacak.", "Hoe zal hij meer begrijpen?", "Nasıl daha fazla anlayacak?")),
S(("De oppositie is kritisch op het kabinet.", "Muhalefet hükümeti eleştiriyor.", "Wie is kritisch?", "Kim eleştiriyor?"),
  ("Het vorige kabinet viel na anderhalf jaar.", "Önceki hükümet bir buçuk yıl sonra düştü.", "Wanneer viel het vorige kabinet?", "Önceki hükümet ne zaman düştü?"),
  ("De premier zal morgen vragen beantwoorden in de Kamer.", "Başbakan yarın mecliste soruları yanıtlayacak.", "Wat zal de premier morgen doen?", "Başbakan yarın ne yapacak?")),
S(("In Nederland moet je bijna altijd samenwerken.", "Hollanda'da neredeyse her zaman iş birliği yapmak zorundasın.", "Wat moet je bijna altijd?", "Neredeyse her zaman ne yapmak zorundasın?"),
  ("Henk zei vroeger: 'Polderen is ons nationale sport.'", "Henk eskiden 'Uzlaşmak bizim milli sporumuz' derdi.", "Wat zei Henk?", "Henk ne derdi?"),
  ("Dat zal volgens hem nooit veranderen.", "Ona göre bu asla değişmeyecek.", "Wat zal nooit veranderen?", "Ne asla değişmeyecek?")),
]))
B.append(("Yalnızlık: {eenzaam}, {de eenzaamheid}, {op bezoek gaan}", W("""
eenzaam = yalnız (yalnızlık çeken)
de eenzaamheid = yalnızlık
alleen wonen = tek başına yaşamak
de mantelzorger = bakım veren yakın
op bezoek gaan = ziyarete gitmek
een praatje maken = sohbet etmek, laflamak
het contact = iletişim, temas
missen = özlemek
de buurvrouw = kadın komşu
"""), [
S(("Veel ouderen in Nederland zijn eenzaam.", "Hollanda'da birçok yaşlı yalnız.", "Wie zijn vaak eenzaam?", "Kimler sık sık yalnız?"),
  ("In de coronatijd werd de eenzaamheid nog groter.", "Korona döneminde yalnızlık daha da büyüdü.", "Wanneer werd de eenzaamheid groter?", "Yalnızlık ne zaman büyüdü?"),
  ("De gemeente start volgend jaar een nieuw project.", "Belediye gelecek yıl yeni bir proje başlatacak.", "Wat start de gemeente?", "Belediye ne başlatacak?")),
S(("De buurvrouw van oma woont alleen.", "Anneannemin kadın komşusu tek başına yaşıyor.", "Hoe woont de buurvrouw?", "Komşu nasıl yaşıyor?"),
  ("Haar kinderen kwamen vorig jaar maar twee keer.", "Çocukları geçen yıl sadece iki kez geldi.", "Hoe vaak kwamen haar kinderen?", "Çocukları kaç kez geldi?"),
  ("Oma gaat haar elke dinsdag ophalen voor de koffie.", "Anneannem onu her salı kahveye götürecek.", "Wat gaat oma doen?", "Anneannem ne yapacak?")),
S(("In Turkije is de familie altijd in de buurt.", "Türkiye'de aile hep yakındadır.", "Waar is de familie in Turkije?", "Türkiye'de aile nerede?"),
  ("Hier voelde mama zich het eerste jaar eenzaam.", "Burada annem ilk yıl kendini yalnız hissetti.", "Hoe voelde mama zich het eerste jaar?", "Annem ilk yıl nasıl hissetti?"),
  ("Nu helpt ze zelf anderen die eenzaam zijn.", "Şimdi kendisi yalnız olan başkalarına yardım ediyor.", "Wie helpt ze nu?", "Şimdi kime yardım ediyor?")),
S(("Een praatje in de supermarkt doet al veel goed.", "Süpermarkette kısa bir sohbet bile çok iyi gelir.", "Wat doet veel goed?", "Ne çok iyi gelir?"),
  ("Gisteren maakte Can een praatje met een oude meneer bij de kassa.", "Dün Can kasada yaşlı bir beyle sohbet etti.", "Met wie maakte Can een praatje?", "Can kiminle sohbet etti?"),
  ("De meneer zal hem vast nog lang onthouden.", "Bey onu kesin uzun süre hatırlayacak.", "Wat zal de meneer doen?", "Bey ne yapacak?")),
S(("Henk zegt dat hij zijn oude collega's mist.", "Henk eski iş arkadaşlarını özlediğini söylüyor.", "Wie mist Henk?", "Henk kimi özlüyor?"),
  ("Vroeger zat hij met dertig man op een schip.", "Eskiden bir gemide otuz kişiyle birlikteydi.", "Met hoeveel man zat hij op een schip?", "Bir gemide kaç kişiyle birlikteydi?"),
  ("Volgende maand is er een reünie in Rotterdam.", "Gelecek ay Rotterdam'da bir buluşma var.", "Wat is er volgende maand?", "Gelecek ay ne var?")),
S(("Iedereen heeft contact nodig, jong en oud.", "Herkesin iletişime ihtiyacı var, genç ve yaşlı.", "Wie heeft contact nodig?", "Kimin iletişime ihtiyacı var?"),
  ("Opa belde vroeger nooit, nu belt hij elke dag.", "Dedem eskiden hiç aramazdı, şimdi her gün arıyor.", "Hoe vaak belt opa nu?", "Dedem şimdi ne sıklıkla arıyor?"),
  ("Zondag gaan we bij hem op bezoek.", "Pazar onu ziyarete gideceğiz.", "Wanneer gaan ze op bezoek?", "Ne zaman ziyarete gidecekler?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 354
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=355):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[354:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
