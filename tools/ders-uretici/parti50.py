import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Sunum: {de spreekbeurt}, {uitleggen}", W("""
de spreekbeurt = sınıfta sunum
het onderwerp = konu
uitleggen = açıklamak
voorbereiden = hazırlamak
de vraag stellen = soru sormak
het antwoord = cevap
spannend = heyecanlı, gerilimli
oefenen = alıştırma yapmak, prova etmek
de klas = sınıf
"""), [
S(("Deniz bereidt haar spreekbeurt voor.", "Deniz sunumunu hazırlıyor.", "Wat doet Deniz?", "Deniz ne yapıyor?"),
  ("Ze koos de walvis als onderwerp.", "Konu olarak balinayı seçti.", "Welk onderwerp koos ze?", "Hangi konuyu seçti?"),
  ("Volgende week houdt ze haar spreekbeurt.", "Gelecek hafta sunumunu yapacak.", "Wanneer houdt ze haar spreekbeurt?", "Sunumunu ne zaman yapacak?")),
S(("Ze oefent voor de spiegel.", "Aynanın karşısında prova yapıyor.", "Waar oefent ze?", "Nerede prova yapıyor?"),
  ("Ze oefende ook voor papa en mama.", "Annesiyle babasının önünde de prova yaptı.", "Voor wie oefende ze?", "Kimin önünde prova yaptı?"),
  ("Morgen oefent ze nog één keer.", "Yarın bir kez daha prova yapacak.", "Hoe vaak oefent ze nog?", "Kaç kez daha prova yapacak?")),
S(("Ik vind het spannend.", "Heyecanlı buluyorum.", "Hoe vindt Deniz het?", "Deniz bunu nasıl buluyor?"),
  ("Mijn handen trilden een beetje.", "Ellerim biraz titredi.", "Wat trilde?", "Ne titredi?"),
  ("Het gaat vast goed.", "Kesin iyi geçecek.", "Hoe gaat het?", "Nasıl geçecek?")),
S(("Ze legt uit hoe een walvis ademt.", "Balinanın nasıl nefes aldığını açıklıyor.", "Wat legt ze uit?", "Ne açıklıyor?"),
  ("De juf legde het nog een keer uit.", "Öğretmen bir kez daha açıkladı.", "Wie legde het uit?", "Kim açıkladı?"),
  ("Ik zal het je straks uitleggen.", "Birazdan sana açıklayacağım.", "Wat zal ze straks doen?", "Birazdan ne yapacak?")),
S(("Heeft iemand een vraag?", "Sorusu olan var mı?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Emma stelde een moeilijke vraag.", "Emma zor bir soru sordu.", "Wie stelde een vraag?", "Kim soru sordu?"),
  ("Ik zoek het antwoord thuis op.", "Cevabı evde araştıracağım.", "Wat doet Deniz thuis?", "Deniz evde ne yapacak?")),
S(("De hele klas klapt.", "Bütün sınıf alkışlıyor.", "Wat doet de klas?", "Sınıf ne yapıyor?"),
  ("Ik kreeg een acht voor mijn spreekbeurt.", "Sunumumdan sekiz aldım.", "Welk cijfer kreeg ze?", "Kaç aldı?"),
  ("Volgend jaar doe ik er weer een.", "Seneye yine bir tane yapacağım.", "Wanneer doet ze er weer een?", "Ne zaman yine yapacak?")),
]))
B.append(("Ekran: {de tablet}, {een filmpje}, {gamen}", W("""
de tablet = tablet
het scherm = ekran
een filmpje kijken = video izlemek
gamen = bilgisayar oyunu oynamak
appen = mesajlaşmak
de schermtijd = ekran süresi
opladen = şarj etmek
de batterij = pil, batarya
uitzetten = kapatmak
"""), [
S(("Mag ik een filmpje kijken?", "Bir video izleyebilir miyim?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Je hebt al een uur gekeken.", "Zaten bir saattir izledin.", "Hoe lang keek Can al?", "Can ne kadar izlemişti?"),
  ("Na het eten mag je nog een kwartier.", "Yemekten sonra on beş dakika daha izleyebilirsin.", "Wanneer mag hij weer?", "Ne zaman yine izleyebilir?")),
S(("Zet de tablet nu uit, alsjeblieft.", "Tableti şimdi kapat, lütfen.", "Wat moet Can doen?", "Can ne yapmalı?"),
  ("Can zette hem boos uit.", "Can onu kızgınlıkla kapattı.", "Hoe zette Can hem uit?", "Can onu nasıl kapattı?"),
  ("Morgen mag hij weer een half uur.", "Yarın yine yarım saat izleyebilir.", "Hoe lang mag hij morgen?", "Yarın ne kadar izleyebilir?")),
S(("Deniz gamet met Emma.", "Deniz Emma ile oyun oynuyor.", "Met wie gamet Deniz?", "Deniz kiminle oynuyor?"),
  ("Ze bouwden samen een kasteel in het spel.", "Oyunda birlikte bir şato yaptılar.", "Wat bouwden ze?", "Ne yaptılar?"),
  ("Zaterdag spelen ze verder.", "Cumartesi devam edecekler.", "Wanneer spelen ze verder?", "Ne zaman devam edecekler?")),
S(("De batterij is bijna leeg.", "Pil neredeyse bitti.", "Hoe is de batterij?", "Pil nasıl?"),
  ("Ik vergat hem op te laden.", "Şarj etmeyi unuttum.", "Wat vergat hij?", "Neyi unuttu?"),
  ("Ik leg hem vannacht aan de lader.", "Bu gece onu şarja koyacağım.", "Wat doet hij vannacht?", "Bu gece ne yapacak?")),
S(("Papa appt met oma.", "Babam anneanneyle mesajlaşıyor.", "Met wie appt papa?", "Babası kiminle mesajlaşıyor?"),
  ("Oma stuurde een foto van haar taart.", "Anneanne pastasının fotoğrafını gönderdi.", "Wat stuurde oma?", "Anneanne ne gönderdi?"),
  ("Ik stuur haar straks een filmpje terug.", "Ona birazdan bir video göndereceğim.", "Wat stuurt hij straks?", "Birazdan ne gönderecek?")),
S(("Te veel schermtijd is niet goed voor je ogen.", "Çok fazla ekran süresi gözlerin için iyi değil.", "Wat is niet goed?", "Ne iyi değil?"),
  ("Vroeger hadden kinderen geen tablet.", "Eskiden çocukların tableti yoktu.", "Wat hadden kinderen vroeger niet?", "Eskiden çocukların neyi yoktu?"),
  ("We gaan straks buiten spelen.", "Birazdan dışarıda oynayacağız.", "Wat gaan ze straks doen?", "Birazdan ne yapacaklar?")),
]))
B.append(("Bisikletle okula: {voorrang}, {de helm}", W("""
het verkeersexamen = trafik sınavı (7. sınıf)
voorrang hebben = yol hakkı olmak
voorrang geven = yol vermek
de helm = kask
het fietslicht = bisiklet lambası
je hand uitsteken = el ile işaret vermek
rechtsaf = sağa
linksaf = sola
het fietspad = bisiklet yolu
"""), [
S(("Fietsers van rechts hebben voorrang.", "Sağdan gelen bisikletlilerin yol hakkı var.", "Wie heeft voorrang?", "Kimin yol hakkı var?"),
  ("Die auto gaf geen voorrang.", "O araba yol vermedi.", "Wat deed de auto niet?", "Araba neyi yapmadı?"),
  ("Ik let morgen extra goed op.", "Yarın daha da dikkat edeceğim.", "Wat doet hij morgen?", "Yarın ne yapacak?")),
S(("Steek je hand uit als je afslaat.", "Dönerken elinle işaret ver.", "Wat moet je doen?", "Ne yapmalısın?"),
  ("Ik stak mijn hand uit en ging linksaf.", "Elimle işaret verip sola döndüm.", "Waar ging hij heen?", "Nereye döndü?"),
  ("Bij het stoplicht ga ik rechtsaf.", "Trafik lambasında sağa döneceğim.", "Waar gaat hij rechtsaf?", "Nerede sağa dönecek?")),
S(("In groep zeven doe je verkeersexamen.", "Yedinci sınıfta trafik sınavına girersin.", "Wanneer doe je verkeersexamen?", "Trafik sınavına ne zaman girersin?"),
  ("Deniz haalde haar verkeersexamen.", "Deniz trafik sınavını geçti.", "Wat haalde Deniz?", "Deniz neyi geçti?"),
  ("Can doet het over drie jaar.", "Can üç yıl sonra girecek.", "Wanneer doet Can het?", "Can ne zaman girecek?")),
S(("Doe je fietslicht aan, het is donker.", "Bisiklet lambanı yak, hava karanlık.", "Wat moet aan?", "Ne yakılmalı?"),
  ("Mijn licht deed het niet.", "Lambam çalışmadı.", "Wat deed het niet?", "Ne çalışmadı?"),
  ("Papa repareert het straks.", "Babam birazdan tamir edecek.", "Wie repareert het?", "Kim tamir edecek?")),
S(("Ik draag altijd een helm.", "Her zaman kask takarım.", "Wat draagt Can altijd?", "Can her zaman ne takar?"),
  ("Mijn helm was te klein geworden.", "Kaskım küçük gelmeye başlamıştı.", "Wat was er met de helm?", "Kaskına ne olmuştu?"),
  ("We kopen zaterdag een nieuwe.", "Cumartesi yenisini alacağız.", "Wanneer kopen ze een nieuwe?", "Yenisini ne zaman alacaklar?")),
S(("Blijf op het fietspad.", "Bisiklet yolunda kal.", "Waar moet je blijven?", "Nerede kalmalısın?"),
  ("We fietsten samen naar school.", "Okula birlikte bisikletle gittik.", "Hoe gingen ze naar school?", "Okula nasıl gittiler?"),
  ("Volgend jaar fiets ik alleen.", "Seneye yalnız gideceğim.", "Hoe fietst hij volgend jaar?", "Seneye nasıl gidecek?")),
]))
B.append(("Zorbalık: {pesten}, {buitensluiten}", W("""
pesten = zorbalık etmek, sataşmak
gepest worden = zorbalığa uğramak
buitensluiten = dışlamak
uitlachen = biriyle alay etmek, gülmek
opkomen voor = birine sahip çıkmak
durven = cesaret etmek
vertellen aan = birine anlatmak
de pestkop = zorba
gemeen = kötü niyetli, acımasız
"""), [
S(("Pesten is gemeen.", "Zorbalık kötü bir şey.", "Wat is gemeen?", "Ne kötü?"),
  ("Een jongen werd gisteren gepest.", "Dün bir çocuk zorbalığa uğradı.", "Wat gebeurde er gisteren?", "Dün ne oldu?"),
  ("We gaan het aan de juf vertellen.", "Öğretmene anlatacağız.", "Aan wie gaan ze het vertellen?", "Kime anlatacaklar?")),
S(("Ze sluiten Emma buiten.", "Emma'yı dışlıyorlar.", "Wie wordt buitengesloten?", "Kim dışlanıyor?"),
  ("Niemand wilde met haar spelen.", "Kimse onunla oynamak istemedi.", "Wat wilde niemand?", "Kimse ne istemedi?"),
  ("Morgen vraag ik haar om mee te spelen.", "Yarın ondan bizimle oynamasını isteyeceğim.", "Wat doet Deniz morgen?", "Deniz yarın ne yapacak?")),
S(("Lach hem niet uit!", "Onunla alay etme!", "Wat zegt Deniz?", "Deniz ne diyor?"),
  ("Ze lachten hem uit om zijn bril.", "Gözlüğü yüzünden onunla alay ettiler.", "Waarom lachten ze?", "Neden güldüler?"),
  ("Ik ga naast hem zitten.", "Onun yanına oturacağım.", "Wat gaat Deniz doen?", "Deniz ne yapacak?")),
S(("Deniz komt op voor Yusuf.", "Deniz Yusuf'a sahip çıkıyor.", "Voor wie komt ze op?", "Kime sahip çıkıyor?"),
  ("Ze zei: stop, dat is niet leuk!", "Dedi ki: dur, bu hoş değil!", "Wat zei ze?", "Ne dedi?"),
  ("Ze zal altijd voor hem opkomen.", "Ona her zaman sahip çıkacak.", "Wat zal ze altijd doen?", "Her zaman ne yapacak?")),
S(("Durf jij het te zeggen?", "Söylemeye cesaretin var mı?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Eerst durfde ik het niet.", "Önce cesaret edemedim.", "Durfde ze het eerst?", "Önce cesaret edebildi mi?"),
  ("Morgen durf ik het wel.", "Yarın cesaret edeceğim.", "Wanneer durft ze het?", "Ne zaman cesaret edecek?")),
S(("Als je gepest wordt, vertel het dan thuis.", "Zorbalığa uğrarsan evde anlat.", "Wat moet je doen als je gepest wordt?", "Zorbalığa uğrarsan ne yapmalısın?"),
  ("Yusuf vertelde het aan zijn moeder.", "Yusuf annesine anlattı.", "Aan wie vertelde Yusuf het?", "Yusuf kime anlattı?"),
  ("De meester gaat met de pestkop praten.", "Öğretmen zorbayla konuşacak.", "Met wie gaat de meester praten?", "Öğretmen kiminle konuşacak?")),
]))
B.append(("Deney: {de proef}, {groeien}, {drijven}", W("""
het proefje = küçük deney
groeien = büyümek, yetişmek
het zaadje = tohumcuk
de kiem = filiz
drijven = yüzmek (su üstünde)
zinken = batmak
smelten = erimek
bevriezen = donmak
meten = ölçmek
"""), [
S(("We doen een proefje in de klas.", "Sınıfta küçük bir deney yapıyoruz.", "Wat doen ze in de klas?", "Sınıfta ne yapıyorlar?"),
  ("We stopten een zaadje in natte watten.", "Bir tohumu ıslak pamuğa koyduk.", "Waarin stopten ze het zaadje?", "Tohumu neye koydular?"),
  ("Over een week zien we een kiem.", "Bir hafta sonra bir filiz göreceğiz.", "Wat zien ze over een week?", "Bir hafta sonra ne görecekler?")),
S(("Hout drijft, maar een steen zinkt.", "Tahta yüzer ama taş batar.", "Wat zinkt?", "Ne batar?"),
  ("Mijn appel bleef drijven.", "Elmam su üstünde kaldı.", "Wat bleef drijven?", "Ne su üstünde kaldı?"),
  ("Morgen proberen we een ei.", "Yarın bir yumurta deneyeceğiz.", "Wat proberen ze morgen?", "Yarın ne deneyecekler?")),
S(("IJs smelt in de zon.", "Buz güneşte erir.", "Wat gebeurt er met ijs in de zon?", "Buz güneşte ne olur?"),
  ("Het ijsblokje was na tien minuten gesmolten.", "Buz küpü on dakika sonra erimişti.", "Wanneer was het gesmolten?", "Ne zaman erimişti?"),
  ("We zetten het water vannacht in de vriezer.", "Suyu bu gece dondurucuya koyacağız.", "Waar zetten ze het water?", "Suyu nereye koyacaklar?")),
S(("Water bevriest bij nul graden.", "Su sıfır derecede donar.", "Wanneer bevriest water?", "Su ne zaman donar?"),
  ("De sloot was helemaal bevroren.", "Hendek tamamen donmuştu.", "Hoe was de sloot?", "Hendek nasıldı?"),
  ("Als het zo koud blijft, kunnen we schaatsen.", "Hava böyle soğuk kalırsa paten kayabiliriz.", "Wat kunnen ze doen?", "Ne yapabilirler?")),
S(("Ik meet hoe groot de plant is.", "Bitkinin ne kadar büyük olduğunu ölçüyorum.", "Wat meet Can?", "Can ne ölçüyor?"),
  ("Hij was gisteren vijf centimeter.", "Dün beş santimetreydi.", "Hoe groot was hij gisteren?", "Dün ne kadardı?"),
  ("Morgen is hij vast groter.", "Yarın kesin daha büyük olacak.", "Hoe is hij morgen?", "Yarın nasıl olacak?")),
S(("Planten hebben licht en water nodig.", "Bitkilerin ışığa ve suya ihtiyacı var.", "Wat hebben planten nodig?", "Bitkilerin neye ihtiyacı var?"),
  ("Mijn plantje in de kast groeide niet.", "Dolaptaki bitkim büyümedi.", "Welk plantje groeide niet?", "Hangi bitki büyümedi?"),
  ("Ik zet het voortaan in de vensterbank.", "Artık onu pencere kenarına koyacağım.", "Waar zet hij het voortaan?", "Artık onu nereye koyacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 259
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=260):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[259:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
