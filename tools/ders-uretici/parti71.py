import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Ruh sağlığı: {somber}, {overspannen}, {de psycholoog}", W("""
de mentale gezondheid = ruh sağlığı
somber = karamsar, kederli
overspannen = aşırı yorgun, gergin (stresten)
piekeren = kafaya takmak, durmadan düşünmek
slecht slapen = kötü uyumak
de psycholoog = psikolog
hulp zoeken = yardım aramak
ergens over praten = bir şey hakkında konuşmak
het taboe = tabu
"""), [
S(("Veel mensen voelen zich somber in de winter.", "Birçok insan kışın kendini karamsar hissediyor.", "Wanneer voelen mensen zich somber?", "İnsanlar ne zaman karamsar hissediyor?"),
  ("Vorige winter had mama ook zo'n periode.", "Geçen kış annemin de böyle bir dönemi oldu.", "Wat had mama vorige winter?", "Geçen kış annemin neyi oldu?"),
  ("Deze winter gaat ze elke dag buiten wandelen.", "Bu kış her gün dışarıda yürüyüş yapacak.", "Wat gaat ze deze winter doen?", "Bu kış ne yapacak?")),
S(("Papa ligt 's nachts wakker en piekert.", "Babam geceleri uyanık yatıp kafa yoruyor.", "Wat doet papa 's nachts?", "Babam geceleri ne yapıyor?"),
  ("Hij sliep vorige week maar vier uur per nacht.", "Geçen hafta gecede sadece dört saat uyudu.", "Hoeveel sliep hij vorige week?", "Geçen hafta ne kadar uyudu?"),
  ("Morgen praat hij erover met de huisarts.", "Yarın aile hekimiyle bunun hakkında konuşacak.", "Met wie praat hij morgen?", "Yarın kiminle konuşacak?")),
S(("Sophie is overspannen door het werk.", "Sophie iş yüzünden aşırı yıpranmış.", "Waardoor is Sophie overspannen?", "Sophie neden yıpranmış?"),
  ("Vorig jaar werkte ze elke avond door.", "Geçen yıl her akşam çalışmaya devam etti.", "Wat deed ze vorig jaar?", "Geçen yıl ne yaptı?"),
  ("Ze zal voortaan om vijf uur haar laptop dichtdoen.", "Bundan sonra saat beşte dizüstünü kapatacak.", "Wat zal ze voortaan doen?", "Bundan sonra ne yapacak?")),
S(("In Nederland is een psycholoog heel normaal.", "Hollanda'da psikolog çok normal.", "Wat is normaal in Nederland?", "Hollanda'da ne normal?"),
  ("In het dorp van papa was het vroeger een taboe.", "Babamın köyünde eskiden bu bir tabuydu.", "Wat was het vroeger in het dorp?", "Eskiden köyde neydi?"),
  ("Misschien verandert dat over een paar jaar ook daar.", "Belki birkaç yıl sonra orada da değişecek.", "Wat verandert misschien?", "Ne belki değişecek?")),
S(("Het helpt om met iemand te praten.", "Biriyle konuşmak iyi geliyor.", "Wat helpt?", "Ne iyi geliyor?"),
  ("Henk praatte na de dood van Gerrit lang met zijn vrouw.", "Henk Gerrit'in ölümünden sonra karısıyla uzun uzun konuştu.", "Met wie praatte Henk?", "Henk kiminle konuştu?"),
  ("Volgende week gaat hij naar een praatgroep voor ouderen.", "Gelecek hafta yaşlılar için bir sohbet grubuna gidecek.", "Waar gaat hij volgende week heen?", "Gelecek hafta nereye gidecek?")),
S(("Hulp zoeken is geen zwakte.", "Yardım istemek zayıflık değildir.", "Is hulp zoeken een zwakte?", "Yardım istemek zayıflık mı?"),
  ("Dat zei de huisarts gisteren tegen papa.", "Aile hekimi bunu dün babama söyledi.", "Wie zei dat gisteren?", "Bunu dün kim söyledi?"),
  ("Papa zal het onthouden.", "Babam bunu hatırlayacak.", "Wat zal papa doen?", "Babam ne yapacak?")),
]))
B.append(("Hollanda mizahı: {droog}, {ironisch}, {een grapje}", W("""
de humor = mizah
droog = kuru, yüzünü bozmadan
ironisch = ironik, tersini söyleyerek
een grapje maken = şaka yapmak
plagen = takılmak
serieus = ciddi
de knipoog = göz kırpma
Nou, lekker dan! = Eh, bu da iyi oldu! (alay)
dat meen je niet = ciddi olamazsın
"""), [
S(("Nederlanders hebben vaak een droge humor.", "Hollandalıların mizahı çoğu zaman kurudur.", "Wat voor humor hebben Nederlanders?", "Hollandalıların mizahı nasıldır?"),
  ("In het begin snapte papa de grapjes van Bram niet.", "Başta babam Bram'ın şakalarını anlamadı.", "Wat snapte papa in het begin niet?", "Başta babam neyi anlamadı?"),
  ("Over een tijdje lacht hij er vast om.", "Bir süre sonra kesin bunlara gülecek.", "Wat doet hij over een tijdje?", "Bir süre sonra ne yapacak?")),
S(("Het regent al drie dagen. 'Lekker weertje,' zegt Henk.", "Üç gündür yağmur yağıyor. 'Ne güzel hava,' diyor Henk.", "Wat zegt Henk?", "Henk ne diyor?"),
  ("Papa keek eerst verbaasd naar de lucht.", "Babam önce şaşkınlıkla gökyüzüne baktı.", "Hoe keek papa eerst?", "Babam önce nasıl baktı?"),
  ("Volgende keer zegt papa het zelf.", "Gelecek sefer babam kendisi söyleyecek.", "Wat doet papa volgende keer?", "Babam gelecek sefer ne yapacak?")),
S(("Ironisch bedoel je eigenlijk het omgekeerde.", "İronik konuşurken aslında tersini kastedersin.", "Wat bedoel je ironisch?", "İronik konuşurken ne kastedersin?"),
  ("De trein was weer te laat. 'Nou, lekker dan!' riep iemand.", "Tren yine gecikti. 'Eh, bu da iyi oldu!' diye bağırdı biri.", "Wat riep iemand?", "Biri ne diye bağırdı?"),
  ("Papa zal die zin vast nog vaak horen.", "Babam o cümleyi kesin daha çok duyacak.", "Wat zal papa vaak horen?", "Babam neyi çok duyacak?")),
S(("Bram plaagt papa met zijn fiets.", "Bram babama bisikletiyle takılıyor.", "Waarmee plaagt Bram papa?", "Bram babama neyle takılıyor?"),
  ("Papa viel vorige maand van zijn fiets voor het kantoor.", "Babam geçen ay ofisin önünde bisikletten düştü.", "Wat gebeurde er vorige maand?", "Geçen ay ne oldu?"),
  ("Bram zal het nooit meer vergeten.", "Bram bunu asla unutmayacak.", "Wie zal het nooit vergeten?", "Bunu kim asla unutmayacak?")),
S(("Plagen betekent hier: ik vind je aardig.", "Takılmak burada 'seni seviyorum' demek.", "Wat betekent plagen hier?", "Burada takılmak ne demek?"),
  ("Papa werd eerst boos op Bram.", "Babam önce Bram'a kızdı.", "Wat deed papa eerst?", "Babam önce ne yaptı?"),
  ("Nu plaagt hij gewoon terug.", "Şimdi o da takılarak karşılık veriyor.", "Wat doet hij nu?", "Şimdi ne yapıyor?")),
S(("Is het een grapje of meen je het?", "Şaka mı yapıyorsun, yoksa ciddi misin?", "Wat vraagt hij?", "Ne soruyor?"),
  ("Willem zei serieus: 'Morgen werken we op zaterdag.'", "Willem ciddi ciddi 'Yarın cumartesi çalışıyoruz' dedi.", "Wat zei Willem?", "Willem ne dedi?"),
  ("Pas morgen zal Murat zien dat het een grap was.", "Murat ancak yarın bunun bir şaka olduğunu görecek.", "Wanneer ziet Murat het?", "Murat bunu ne zaman görecek?")),
]))
B.append(("Hayır demek: {grenzen aangeven}, {nee zeggen}", W("""
nee zeggen = hayır demek
de grens = sınır
grenzen aangeven = sınır koymak
eerlijk = dürüst
de werkdruk = iş yükü
te veel hooi op je vork nemen = boyundan büyük işe kalkışmak
dat lukt me niet = bunu yapamam
later terugkomen op = sonra dönmek
het compromis = uzlaşma
"""), [
S(("In Nederland mag je gewoon nee zeggen tegen je baas.", "Hollanda'da patronuna düpedüz hayır diyebilirsin.", "Wat mag je tegen je baas zeggen?", "Patronuna ne diyebilirsin?"),
  ("In Turkije zei papa vroeger nooit nee.", "Türkiye'de babam eskiden asla hayır demezdi.", "Wat zei papa vroeger nooit?", "Babam eskiden neyi asla demezdi?"),
  ("Hij gaat het deze week voor het eerst proberen.", "Bu hafta ilk kez deneyecek.", "Wat gaat hij deze week doen?", "Bu hafta ne yapacak?")),
S(("Dat lukt me deze week niet, ik heb al drie projecten.", "Bu hafta bunu yapamam, zaten üç projem var.", "Waarom lukt het niet?", "Neden yapamıyor?"),
  ("Vorige maand nam papa te veel hooi op zijn vork.", "Geçen ay babam boyundan büyük işe kalkıştı.", "Wat deed papa vorige maand?", "Babam geçen ay ne yaptı?"),
  ("Volgende week heeft hij wel tijd.", "Gelecek hafta vakti olacak.", "Wanneer heeft hij tijd?", "Ne zaman vakti olacak?")),
S(("Als je eerlijk bent, weet iedereen waar hij aan toe is.", "Dürüst olursan herkes neyle karşı karşıya olduğunu bilir.", "Wat gebeurt er als je eerlijk bent?", "Dürüst olursan ne olur?"),
  ("Willem bedankte papa gisteren voor zijn eerlijkheid.", "Willem dün babama dürüstlüğü için teşekkür etti.", "Waarvoor bedankte Willem papa?", "Willem babama ne için teşekkür etti?"),
  ("Ze zoeken samen naar een compromis.", "Birlikte bir uzlaşma arayacaklar.", "Wat zoeken ze samen?", "Birlikte ne arayacaklar?")),
S(("Mama geeft haar grenzen aan bij de voedselbank.", "Annem gıda bankasında sınırlarını belirtiyor.", "Waar geeft mama haar grenzen aan?", "Annem nerede sınır koyuyor?"),
  ("Ze werkte er vorige maand vier avonden per week.", "Geçen ay orada haftada dört akşam çalıştı.", "Hoeveel avonden werkte ze?", "Kaç akşam çalıştı?"),
  ("Vanaf nu gaat ze maar één avond.", "Bundan sonra sadece bir akşam gidecek.", "Hoe vaak gaat ze vanaf nu?", "Bundan sonra ne sıklıkla gidecek?")),
S(("Ik kom er morgen op terug.", "Yarın buna döneceğim.", "Wanneer komt hij erop terug?", "Buna ne zaman dönecek?"),
  ("Papa zei dat vroeger nooit; hij zei altijd meteen ja.", "Babam eskiden bunu hiç demezdi; hep hemen evet derdi.", "Wat zei papa vroeger altijd?", "Babam eskiden hep ne derdi?"),
  ("Voortaan denkt hij eerst even na.", "Bundan sonra önce biraz düşünecek.", "Wat doet hij voortaan?", "Bundan sonra ne yapacak?")),
S(("Nee zeggen tegen familie is het moeilijkst.", "Aileye hayır demek en zoru.", "Wat is het moeilijkst?", "En zoru ne?"),
  ("Papa's broer vroeg vorige week weer om geld.", "Babamın kardeşi geçen hafta yine para istedi.", "Wat vroeg papa's broer?", "Babamın kardeşi ne istedi?"),
  ("Papa zal hem rustig uitleggen waarom het nu niet kan.", "Babam ona şimdi neden olmadığını sakince açıklayacak.", "Wat zal papa uitleggen?", "Babam ne açıklayacak?")),
]))
B.append(("Diziler ve medya: {de serie}, {streamen}, {de recensie}", W("""
de serie = dizi
de aflevering = bölüm (dizide)
het seizoen = sezon
streamen = (internetten) izlemek
de ondertiteling = altyazı
de recensie = eleştiri yazısı
aanraden = tavsiye etmek
spannend = heyecanlı, gerilimli
verklappen = (sırrı) ağzından kaçırmak
"""), [
S(("Papa kijkt een Nederlandse serie met ondertiteling.", "Babam altyazılı bir Hollanda dizisi izliyor.", "Wat kijkt papa?", "Babam ne izliyor?"),
  ("Eerst zette hij Turkse ondertiteling aan.", "Önce Türkçe altyazıyı açtı.", "Welke ondertiteling zette hij eerst aan?", "Önce hangi altyazıyı açtı?"),
  ("Vanaf het tweede seizoen kijkt hij met Nederlandse ondertiteling.", "İkinci sezondan itibaren Hollandaca altyazıyla izleyecek.", "Hoe kijkt hij vanaf seizoen twee?", "İkinci sezondan itibaren nasıl izleyecek?")),
S(("Elke aflevering duurt veertig minuten.", "Her bölüm kırk dakika sürüyor.", "Hoe lang duurt een aflevering?", "Bir bölüm ne kadar sürüyor?"),
  ("Gisteren keken papa en mama drie afleveringen achter elkaar.", "Dün annem ve babam art arda üç bölüm izledi.", "Hoeveel afleveringen keken ze?", "Kaç bölüm izlediler?"),
  ("Vanavond kijken ze de laatste aflevering.", "Bu akşam son bölümü izleyecekler.", "Welke aflevering kijken ze vanavond?", "Bu akşam hangi bölümü izleyecekler?")),
S(("De serie is zo spannend dat mama niet kan slapen.", "Dizi o kadar gerilimli ki annem uyuyamıyor.", "Waarom kan mama niet slapen?", "Annem neden uyuyamıyor?"),
  ("De recensie in de krant gaf vier sterren.", "Gazetedeki eleştiri yazısı dört yıldız verdi.", "Hoeveel sterren gaf de recensie?", "Eleştiri kaç yıldız verdi?"),
  ("Het nieuwe seizoen komt volgend najaar uit.", "Yeni sezon gelecek sonbahar çıkacak.", "Wanneer komt het nieuwe seizoen uit?", "Yeni sezon ne zaman çıkacak?")),
S(("Bram raadt een documentaire over de Deltawerken aan.", "Bram Delta Projeleri hakkında bir belgesel tavsiye ediyor.", "Wat raadt Bram aan?", "Bram ne tavsiye ediyor?"),
  ("Papa streamde hem gisteren in de trein.", "Babam dün onu trende izledi.", "Waar streamde papa hem?", "Babam onu nerede izledi?"),
  ("Hij zal hem ook aan Deniz laten zien.", "Onu Deniz'e de gösterecek.", "Aan wie zal hij hem laten zien?", "Onu kime gösterecek?")),
S(("Niet het einde verklappen, alsjeblieft!", "Lütfen sonunu ağzından kaçırma!", "Wat wil hij niet?", "Ne istemiyor?"),
  ("Sophie verklapte gisteren per ongeluk het einde.", "Sophie dün yanlışlıkla sonunu ağzından kaçırdı.", "Wat verklapte Sophie per ongeluk?", "Sophie yanlışlıkla neyi anlattı?"),
  ("Papa zal haar nooit meer iets over series vragen.", "Babam ona bir daha diziler hakkında hiçbir şey sormayacak.", "Wat zal papa nooit meer doen?", "Babam bir daha ne yapmayacak?")),
S(("Series kijken is een goede manier om te leren luisteren.", "Dizi izlemek dinlemeyi öğrenmenin iyi bir yolu.", "Waarvoor is series kijken goed?", "Dizi izlemek ne için iyi?"),
  ("In het begin verstond papa bijna niets van de dialogen.", "Başta babam diyaloglardan neredeyse hiçbir şey anlamadı.", "Wat verstond papa in het begin?", "Başta babam ne anladı?"),
  ("Over een jaar kijkt hij zonder ondertiteling.", "Bir yıl sonra altyazısız izleyecek.", "Hoe kijkt hij over een jaar?", "Bir yıl sonra nasıl izleyecek?")),
]))
B.append(("Mahalle grubu: {de buurtapp}, {de buurtpreventie}", W("""
de buurtapp = mahalle mesaj grubu
de buurtpreventie = mahalle güvenlik gönüllüleri
verdacht = şüpheli
melden = bildirmek
de oplichter = dolandırıcı
de babbeltruc = kapıda laf ile dolandırma
de buurtbewoner = mahalle sakini
het bericht = mesaj
alert = dikkatli, uyanık
"""), [
S(("In de buurtapp zitten honderd buurtbewoners.", "Mahalle grubunda yüz sakin var.", "Hoeveel mensen zitten erin?", "Grupta kaç kişi var?"),
  ("Henk richtte de app drie jaar geleden op.", "Henk grubu üç yıl önce kurdu.", "Wanneer richtte Henk de app op?", "Henk grubu ne zaman kurdu?"),
  ("Volgend jaar komen er nog meer straten bij.", "Gelecek yıl daha fazla sokak katılacak.", "Wat komt er volgend jaar bij?", "Gelecek yıl ne katılacak?")),
S(("Er loopt een verdachte man langs de auto's.", "Arabaların yanından şüpheli bir adam geçiyor.", "Wie loopt er langs de auto's?", "Arabaların yanından kim geçiyor?"),
  ("Fatima zette gisteren meteen een bericht in de app.", "Fatima dün hemen gruba bir mesaj yazdı.", "Wat deed Fatima?", "Fatima ne yaptı?"),
  ("Bij gevaar zal ze eerst 112 bellen.", "Tehlike olursa önce 112'yi arayacak.", "Wat zal ze bij gevaar doen?", "Tehlike olursa ne yapacak?")),
S(("Een oplichter belt aan bij oudere mensen.", "Bir dolandırıcı yaşlıların kapısını çalıyor.", "Bij wie belt hij aan?", "Kimin kapısını çalıyor?"),
  ("Hij deed vorige week alsof hij van de energiemaatschappij was.", "Geçen hafta enerji şirketindenmiş gibi davrandı.", "Wat deed hij vorige week?", "Geçen hafta ne yaptı?"),
  ("De buurtpreventie gaat iedereen waarschuwen.", "Mahalle gönüllüleri herkesi uyaracak.", "Wie gaat iedereen waarschuwen?", "Herkesi kim uyaracak?")),
S(("Dat heet een babbeltruc.", "Buna kapıda laf ile dolandırma deniyor.", "Hoe heet dat?", "Buna ne deniyor?"),
  ("Mevrouw Visser liet de man bijna binnen.", "Bayan Visser adamı neredeyse içeri aldı.", "Wat deed mevrouw Visser bijna?", "Bayan Visser neredeyse ne yaptı?"),
  ("Oma zal haar voortaan altijd even bellen.", "Anneannem bundan sonra onu hep bir arayacak.", "Wat zal oma voortaan doen?", "Anneannem bundan sonra ne yapacak?")),
S(("Je kunt verdachte situaties melden bij de politie.", "Şüpheli durumları polise bildirebilirsin.", "Waar meld je verdachte situaties?", "Şüpheli durumları nereye bildirirsin?"),
  ("Karim meldde vorige maand een kapotte lantaarnpaal bij de gemeente.", "Karim geçen ay belediyeye bozuk bir sokak lambasını bildirdi.", "Wat meldde Karim?", "Karim neyi bildirdi?"),
  ("De gemeente repareert hem deze week.", "Belediye onu bu hafta onaracak.", "Wanneer repareert de gemeente hem?", "Belediye onu ne zaman onaracak?")),
S(("De app is niet alleen voor problemen.", "Grup sadece sorunlar için değil.", "Is de app alleen voor problemen?", "Grup sadece sorunlar için mi?"),
  ("Gisteren zocht iemand een ladder en kreeg er drie.", "Dün biri merdiven aradı ve üç tane buldu.", "Hoeveel ladders kreeg hij?", "Kaç merdiven buldu?"),
  ("Zaterdag organiseert de app een buurtbarbecue.", "Cumartesi grup bir mahalle mangalı düzenleyecek.", "Wat organiseert de app zaterdag?", "Grup cumartesi ne düzenleyecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 364
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=365):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[364:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
