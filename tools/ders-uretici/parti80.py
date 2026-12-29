import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Savunma haberleri: {de NAVO}, {defensie}, {de dienstplicht}", W("""
de NAVO = NATO
defensie = savunma, savunma bakanlığı
het leger = ordu
de militair = asker
de dienstplicht = zorunlu askerlik
de oefening = tatbikat
de spanning = gerilim
de veiligheid = güvenlik
de begroting = bütçe
"""), [
S(("Nederland is lid van de NAVO.", "Hollanda NATO üyesi.", "Waarvan is Nederland lid?", "Hollanda neyin üyesi?"),
  ("Na de oorlog in Oekraïne gaf Nederland meer geld uit aan defensie.", "Ukrayna'daki savaştan sonra Hollanda savunmaya daha fazla para harcadı.", "Waaraan gaf Nederland meer geld uit?", "Hollanda neye daha fazla para harcadı?"),
  ("Volgend jaar stijgt de begroting van defensie opnieuw.", "Gelecek yıl savunma bütçesi yine artacak.", "Wat stijgt volgend jaar?", "Gelecek yıl ne artacak?")),
S(("In Nederland is er geen dienstplicht meer.", "Hollanda'da artık zorunlu askerlik yok.", "Is er dienstplicht in Nederland?", "Hollanda'da zorunlu askerlik var mı?"),
  ("Henk moest vroeger nog in dienst, anderhalf jaar.", "Henk eskiden hâlâ askere gitmek zorundaydı, bir buçuk yıl.", "Hoe lang moest Henk in dienst?", "Henk ne kadar askerlik yaptı?"),
  ("Jongeren krijgen straks een brief met informatie over het leger.", "Gençler yakında ordu hakkında bilgi içeren bir mektup alacak.", "Wat krijgen jongeren straks?", "Gençler yakında ne alacak?")),
S(("Murat deed zijn dienstplicht in Turkije.", "Murat askerliğini Türkiye'de yaptı.", "Waar deed Murat zijn dienstplicht?", "Murat askerliğini nerede yaptı?"),
  ("Hij was toen twintig en miste zijn moeder heel erg.", "O zaman yirmi yaşındaydı ve annesini çok özledi.", "Wie miste hij?", "Kimi özledi?"),
  ("Hij zal Deniz er ooit over vertellen.", "Bir gün Deniz'e bunu anlatacak.", "Aan wie zal hij erover vertellen?", "Bunu kime anlatacak?")),
S(("Er is veel spanning in de wereld.", "Dünyada çok gerilim var.", "Wat is er veel in de wereld?", "Dünyada ne çok var?"),
  ("Vorige week was er een grote NAVO-oefening in Duitsland.", "Geçen hafta Almanya'da büyük bir NATO tatbikatı vardı.", "Waar was de oefening?", "Tatbikat neredeydi?"),
  ("Op de snelweg rijden deze week militaire voertuigen.", "Bu hafta otoyolda askeri araçlar gidecek.", "Wat rijdt er deze week op de snelweg?", "Bu hafta otoyolda ne gidecek?")),
S(("Deniz vraagt of er oorlog komt.", "Deniz savaş çıkıp çıkmayacağını soruyor.", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Ze had op school een filmpje over Oekraïne gezien.", "Okulda Ukrayna hakkında bir video izlemişti.", "Wat had ze gezien?", "Ne izlemişti?"),
  ("Papa zal rustig uitleggen wat de NAVO doet.", "Babam NATO'nun ne yaptığını sakin sakin açıklayacak.", "Wat zal papa uitleggen?", "Babam ne açıklayacak?")),
S(("Op de eerste maandag van de maand gaat om twaalf uur het luchtalarm.", "Ayın ilk pazartesi günü saat on ikide hava alarmı çalar.", "Wanneer gaat het luchtalarm?", "Hava alarmı ne zaman çalar?"),
  ("De eerste keer schrok Elif zich een hoedje.", "İlk seferinde Elif ödü koptu.", "Wat gebeurde de eerste keer?", "İlk seferinde ne oldu?"),
  ("Nu weet ze dat het alleen een test is.", "Şimdi bunun sadece bir test olduğunu biliyor.", "Wat weet ze nu?", "Şimdi ne biliyor?")),
]))
B.append(("Bebek bekleniyor: {zwanger}, {de kraamzorg}, {de verloskundige}", W("""
zwanger = hamile
uitgerekend zijn = doğum tarihi ... olmak
de verloskundige = ebe
de echo = ultrason
de kraamzorg = lohusa bakımı (evde)
de kraamvisite = lohusa ziyareti
het geboortekaartje = doğum kartı
beschuit met muisjes = anason şekerli peksimet
het zwangerschapsverlof = doğum izni
"""), [
S(("Elifs zus is zwanger.", "Elif'in kız kardeşi hamile.", "Wie is zwanger?", "Kim hamile?"),
  ("Ze vertelde het eerst aan Elif, daarna aan oma.", "Önce Elif'e, sonra anneanneye söyledi.", "Aan wie vertelde ze het eerst?", "Önce kime söyledi?"),
  ("Ze is uitgerekend in april.", "Doğum tarihi nisan.", "Wanneer is ze uitgerekend?", "Doğum tarihi ne zaman?")),
S(("In Nederland ga je bij een zwangerschap eerst naar de verloskundige.", "Hollanda'da hamilelikte önce ebeye gidersin.", "Naar wie ga je eerst?", "Önce kime gidersin?"),
  ("In Turkije ging Elif meteen naar een gynaecoloog.", "Türkiye'de Elif hemen bir kadın doğum uzmanına gitti.", "Naar wie ging Elif in Turkije?", "Elif Türkiye'de kime gitti?"),
  ("Haar zus gaat volgende week voor de echo.", "Kız kardeşi gelecek hafta ultrasona gidecek.", "Waarvoor gaat ze volgende week?", "Gelecek hafta ne için gidecek?")),
S(("Na de geboorte komt de kraamzorg een week bij je thuis.", "Doğumdan sonra lohusa bakımı bir hafta evine gelir.", "Wie komt een week thuis?", "Bir hafta evine kim gelir?"),
  ("Oma vond dat vreemd: in Turkije helpt de familie.", "Anneanne bunu tuhaf buldu: Türkiye'de aile yardım eder.", "Wat vond oma vreemd?", "Anneanne neyi tuhaf buldu?"),
  ("Oma zal toch ook komen, met soep.", "Anneanne yine de çorbayla gelecek.", "Waarmee zal oma komen?", "Anneanne neyle gelecek?")),
S(("Op kraamvisite eet je beschuit met muisjes.", "Lohusa ziyaretinde anason şekerli peksimet yersin.", "Wat eet je op kraamvisite?", "Lohusa ziyaretinde ne yersin?"),
  ("Bij de baby van Henks kleindochter at Can er vier.", "Henk'in torununun bebeğinde Can dört tane yedi.", "Hoeveel at Can?", "Can kaç tane yedi?"),
  ("Blauw voor een jongen, roze voor een meisje, zegt Henk.", "Erkekse mavi, kızsa pembe, diyor Henk.", "Wat betekent blauw?", "Mavi ne demek?")),
S(("Je stuurt pas een geboortekaartje na de geboorte.", "Doğum kartını ancak doğumdan sonra gönderirsin.", "Wanneer stuur je een geboortekaartje?", "Doğum kartı ne zaman gönderilir?"),
  ("Kees heeft het kaartje al ontworpen, zonder naam.", "Kees kartı isimsiz olarak çoktan tasarladı.", "Wat heeft Kees al gedaan?", "Kees ne yaptı bile?"),
  ("De naam zullen ze pas na de geboorte vertellen.", "İsmi ancak doğumdan sonra söyleyecekler.", "Wanneer vertellen ze de naam?", "İsmi ne zaman söyleyecekler?")),
S(("Een moeder krijgt zestien weken zwangerschapsverlof.", "Bir anne on altı hafta doğum izni alır.", "Hoeveel weken verlof krijgt een moeder?", "Bir anne kaç hafta izin alır?"),
  ("Kees vroeg zijn baas om extra verlof.", "Kees patronundan ek izin istedi.", "Wat vroeg Kees?", "Kees ne istedi?"),
  ("Hij zal de eerste weken thuis werken.", "İlk haftalar evden çalışacak.", "Hoe zal hij de eerste weken werken?", "İlk haftalar nasıl çalışacak?")),
]))
B.append(("Ne kadar: {best}, {behoorlijk}, {nogal}, {ontzettend}", W("""
best = epey, oldukça (olumlu)
behoorlijk = hayli, epey
nogal = biraz fazla, oldukça
vrij = oldukça
ontzettend = son derece, müthiş
een beetje = biraz
helemaal niet = hiç de değil
redelijk = idare eder, makul
enorm = muazzam, çok
"""), [
S(("Het examen was best moeilijk.", "Sınav epey zordu.", "Hoe was het examen?", "Sınav nasıldı?"),
  ("Toch haalde Elif een zeven.", "Yine de Elif yedi aldı.", "Welk cijfer haalde Elif?", "Elif kaç aldı?"),
  ("Het volgende examen zal ontzettend moeilijk zijn.", "Bir sonraki sınav son derece zor olacak.", "Hoe zal het volgende examen zijn?", "Bir sonraki sınav nasıl olacak?")),
S(("Deze jas is nogal duur.", "Bu mont biraz fazla pahalı.", "Hoe is de jas?", "Mont nasıl?"),
  ("Vorig jaar kocht Murat er een die redelijk goedkoop was.", "Geçen yıl Murat makul ucuzlukta bir tane aldı.", "Wat kocht Murat vorig jaar?", "Murat geçen yıl ne aldı?"),
  ("Hij wacht op de uitverkoop in januari.", "Ocaktaki indirimleri bekleyecek.", "Waarop wacht hij?", "Neyi bekleyecek?")),
S(("Henk is behoorlijk sterk voor zijn leeftijd.", "Henk yaşına göre hayli güçlü.", "Hoe is Henk voor zijn leeftijd?", "Henk yaşına göre nasıl?"),
  ("Gisteren droeg hij een kast de trap op.", "Dün merdivenlerden bir dolap taşıdı.", "Wat droeg hij?", "Ne taşıdı?"),
  ("Morgen zal hij behoorlijk spierpijn hebben.", "Yarın hayli kas ağrısı olacak.", "Wat zal hij morgen hebben?", "Yarın ne olacak?")),
S(("Nederlanders zeggen 'best lekker' als iets heel lekker is.", "Hollandalılar bir şey çok lezzetliyse 'epey lezzetli' der.", "Wat zeggen Nederlanders?", "Hollandalılar ne der?"),
  ("Elif dacht in het begin dat Bram haar eten niet lekker vond.", "Elif başta Bram'ın yemeğini beğenmediğini sandı.", "Wat dacht Elif in het begin?", "Elif başta ne sandı?"),
  ("Nu weet ze: 'best lekker' is een groot compliment.", "Şimdi biliyor: 'epey lezzetli' büyük bir iltifat.", "Wat weet ze nu?", "Şimdi ne biliyor?")),
S(("Het is vandaag vrij koud, maar helemaal niet nat.", "Bugün oldukça soğuk ama hiç de ıslak değil.", "Hoe is het weer vandaag?", "Bugün hava nasıl?"),
  ("Gisteren regende het enorm.", "Dün muazzam yağmur yağdı.", "Hoe regende het gisteren?", "Dün nasıl yağmur yağdı?"),
  ("Morgen wordt het een beetje warmer.", "Yarın biraz daha ısınacak.", "Hoe wordt het morgen?", "Yarın nasıl olacak?")),
S(("Ik ben ontzettend trots op je.", "Seninle son derece gurur duyuyorum.", "Hoe trots is ze?", "Ne kadar gururlu?"),
  ("Deniz speelde gisteren haar solo in het koor.", "Deniz dün koroda solosunu söyledi.", "Wat deed Deniz gisteren?", "Deniz dün ne yaptı?"),
  ("Volgend jaar zingt ze misschien een nog langere solo.", "Gelecek yıl belki daha da uzun bir solo söyleyecek.", "Wat zingt ze volgend jaar misschien?", "Gelecek yıl belki ne söyleyecek?")),
]))
B.append(("Yemek seçimleri: {biologisch}, {vegetarisch}, {het keurmerk}", W("""
biologisch = organik
vegetarisch = vejetaryen
veganistisch = vegan
de vleesvervanger = et yerine geçen ürün
het keurmerk = kalite/denetim etiketi
halal = helal
de voedselverspilling = gıda israfı
de houdbaarheidsdatum = son kullanma tarihi
het seizoen = mevsim
"""), [
S(("Biologische groente is duurder, maar zonder gif.", "Organik sebze daha pahalı ama zehirsiz.", "Hoe is biologische groente?", "Organik sebze nasıl?"),
  ("Elif kocht vorig jaar alles biologisch, maar dat werd te duur.", "Elif geçen yıl her şeyi organik aldı ama çok pahalı oldu.", "Waarom stopte ze?", "Neden bıraktı?"),
  ("Nu koopt ze groente van het seizoen op de markt.", "Şimdi pazardan mevsim sebzesi alıyor.", "Wat koopt ze nu?", "Şimdi ne alıyor?")),
S(("Op het vlees staat een halal keurmerk.", "Etin üstünde helal etiketi var.", "Wat staat er op het vlees?", "Etin üstünde ne var?"),
  ("In het begin kochten ze vlees alleen bij de Turkse slager.", "Başta eti sadece Türk kasaptan aldılar.", "Waar kochten ze vlees?", "Eti nereden aldılar?"),
  ("Nu heeft de supermarkt ook halal, maar papa blijft bij de slager.", "Şimdi süpermarkette de helal var ama babam kasaptan şaşmayacak.", "Waar blijft papa kopen?", "Babam nereden almaya devam edecek?")),
S(("Lotte is vegetarisch; ze eet geen vlees.", "Lotte vejetaryen; et yemiyor.", "Wat eet Lotte niet?", "Lotte ne yemiyor?"),
  ("Toen ze kwam eten, maakte mama linzensoep en börek met kaas.", "Yemeğe geldiğinde annem mercimek çorbası ve peynirli börek yaptı.", "Wat maakte mama?", "Annem ne yaptı?"),
  ("Volgende keer probeert mama een vleesvervanger.", "Annem gelecek sefer et yerine geçen bir ürün deneyecek.", "Wat probeert mama volgende keer?", "Annem gelecek sefer ne deneyecek?")),
S(("Ten minste houdbaar tot betekent niet dat het daarna slecht is.", "'Ten minste houdbaar tot' sonrasında bozuk olduğu anlamına gelmez.", "Is het daarna slecht?", "Sonrasında bozuk mu?"),
  ("Murat gooide vroeger veel weg na de datum.", "Murat eskiden tarihten sonra çok şey atardı.", "Wat deed Murat vroeger?", "Murat eskiden ne yapardı?"),
  ("Nu ruikt en proeft hij eerst.", "Şimdi önce koklayıp tadına bakıyor.", "Wat doet hij nu eerst?", "Şimdi önce ne yapıyor?")),
S(("In Nederland wordt veel eten weggegooid.", "Hollanda'da çok yiyecek atılıyor.", "Wat gebeurt er met veel eten?", "Çok yiyeceğe ne oluyor?"),
  ("Op de voedselbank zag Elif hoeveel eten winkels weggaven.", "Gıda bankasında Elif mağazaların ne kadar yiyecek bağışladığını gördü.", "Wat zag Elif?", "Elif ne gördü?"),
  ("Deze week maakt ze soep van alle restjes.", "Bu hafta bütün artıklardan çorba yapacak.", "Wat maakt ze van de restjes?", "Artıklardan ne yapacak?")),
S(("Bram eet sinds kort veganistisch.", "Bram kısa süredir vegan besleniyor.", "Hoe eet Bram sinds kort?", "Bram kısa süredir nasıl besleniyor?"),
  ("Hij stopte met vlees na een documentaire.", "Bir belgeselden sonra eti bıraktı.", "Waarna stopte hij?", "Neden sonra bıraktı?"),
  ("Op de kerstlunch zal Fatima voor hem iets aparts koken.", "Noel yemeğinde Fatima ona ayrı bir şey pişirecek.", "Wat zal Fatima doen?", "Fatima ne yapacak?")),
]))
B.append(("Resmi ve samimi dil: {Geachte}, {Beste}, {Hoi}, {Groetjes}", W("""
Geachte heer/mevrouw = Sayın Bay/Bayan
Beste = Sevgili, Değerli (yarı resmi)
Hoi = Selam
Met vriendelijke groet = Saygılarımla
Groetjes = Sevgiler
Doei = Hoşça kal (samimi)
formeel = resmi
informeel = samimi, gayriresmi
de toon = ton, üslup
"""), [
S(("Aan de gemeente schrijf je 'Geachte heer of mevrouw'.", "Belediyeye 'Sayın Bay veya Bayan' diye yazarsın.", "Hoe begin je een brief aan de gemeente?", "Belediyeye mektuba nasıl başlarsın?"),
  ("In zijn eerste mail aan de gemeente schreef Murat 'Hoi'.", "Belediyeye ilk e-postasında Murat 'Selam' yazdı.", "Wat schreef Murat?", "Murat ne yazdı?"),
  ("Dat zal hem niet nog eens gebeuren.", "Bu onun başına bir daha gelmeyecek.", "Gebeurt het nog eens?", "Bir daha olacak mı?")),
S(("Aan een collega schrijf je meestal 'Beste Bram'.", "Bir iş arkadaşına genellikle 'Sevgili Bram' diye yazarsın.", "Hoe schrijf je aan een collega?", "Bir iş arkadaşına nasıl yazarsın?"),
  ("Bram antwoordde met alleen 'Hoi Murat'.", "Bram sadece 'Selam Murat' diye yanıtladı.", "Hoe antwoordde Bram?", "Bram nasıl yanıtladı?"),
  ("Voortaan schrijft Murat ook 'Hoi Bram'.", "Bundan sonra Murat da 'Selam Bram' yazacak.", "Wat schrijft Murat voortaan?", "Murat bundan sonra ne yazacak?")),
S(("Een formele brief eindig je met 'Met vriendelijke groet'.", "Resmi bir mektubu 'Saygılarımla' ile bitirirsin.", "Hoe eindig je een formele brief?", "Resmi mektubu nasıl bitirirsin?"),
  ("Deniz schreef 'Groetjes' onder haar brief aan de directeur.", "Deniz müdüre yazdığı mektubun altına 'Sevgiler' yazdı.", "Wat schreef Deniz?", "Deniz ne yazdı?"),
  ("Papa zal haar het verschil uitleggen.", "Babam ona farkı açıklayacak.", "Wat zal papa uitleggen?", "Babam ne açıklayacak?")),
S(("Op het werk zegt iedereen 'je', ook tegen de baas.", "İş yerinde herkes patrona bile 'sen' diyor.", "Wat zegt iedereen op het werk?", "İş yerinde herkes ne diyor?"),
  ("Murat zei twee jaar 'u' tegen Willem.", "Murat Willem'e iki yıl 'siz' dedi.", "Hoe lang zei Murat 'u'?", "Murat ne kadar 'siz' dedi?"),
  ("Tegen de nieuwe directeur zal hij eerst 'u' zeggen, voor de zekerheid.", "Yeni müdüre önce garanti olsun diye 'siz' diyecek.", "Wat zal hij eerst zeggen?", "Önce ne diyecek?")),
S(("In de groepsapp is de toon heel informeel.", "Grup sohbetinde üslup çok samimi.", "Hoe is de toon in de groepsapp?", "Grup sohbetinde üslup nasıl?"),
  ("Opa schreef daar een bericht als een officiële brief.", "Dede oraya resmi mektup gibi bir mesaj yazdı.", "Hoe schreef opa?", "Dede nasıl yazdı?"),
  ("Deniz zal hem leren hoe je een emoji stuurt.", "Deniz ona emoji göndermeyi öğretecek.", "Wat zal Deniz hem leren?", "Deniz ona ne öğretecek?")),
S(("'Doei' zeg je tegen vrienden, niet bij een sollicitatie.", "'Hoşça kal'ı arkadaşlarına dersin, iş görüşmesinde değil.", "Tegen wie zeg je 'doei'?", "'Doei'yi kime dersin?"),
  ("Na zijn eerste sollicitatie zei Murat 'doei' tegen de manager.", "İlk iş görüşmesinden sonra Murat müdüre 'hoşça kal' dedi.", "Wat zei Murat?", "Murat ne dedi?"),
  ("Hij kreeg de baan toch.", "Yine de işi aldı.", "Kreeg hij de baan?", "İşi aldı mı?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 409
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=410):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[409:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
