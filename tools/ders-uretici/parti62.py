import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("İklim haberleri: {de hittegolf}, {de overstroming}", W("""
de hittegolf = sıcak hava dalgası
de droogte = kuraklık
de overstroming = sel, taşkın
het waterpeil = su seviyesi
de dijk = set
evacueren = tahliye etmek
het weeralarm = hava durumu uyarısı
code oranje = turuncu alarm
de klimaatverandering = iklim değişikliği
extreem = aşırı
"""), [
S(("Het KNMI geeft code oranje af.", "Meteoroloji turuncu alarm veriyor.", "Welke code geeft het KNMI af?", "Meteoroloji hangi alarmı veriyor?"),
  ("Vorig jaar was er drie keer een weeralarm.", "Geçen yıl üç kez hava uyarısı vardı.", "Hoe vaak was er een weeralarm?", "Kaç kez hava uyarısı vardı?"),
  ("Morgen wordt het nog harder waaien.", "Yarın rüzgâr daha da sert esecek.", "Hoe wordt het morgen?", "Yarın nasıl olacak?")),
S(("Het is een hittegolf: vijf dagen boven de dertig graden.", "Sıcak hava dalgası: beş gün otuz derecenin üstünde.", "Wat is een hittegolf?", "Sıcak hava dalgası nedir?"),
  ("Opa sliep slecht door de warmte.", "Dede sıcaktan kötü uyudu.", "Waarom sliep opa slecht?", "Dede neden kötü uyudu?"),
  ("Elif gaat hem een ventilator brengen.", "Elif ona bir vantilatör götürecek.", "Wat gaat Elif brengen?", "Elif ne götürecek?")),
S(("Door de droogte is het gras geel.", "Kuraklık yüzünden çimler sarı.", "Waarom is het gras geel?", "Çimler neden sarı?"),
  ("Boeren mochten hun land niet meer sproeien.", "Çiftçilerin tarlalarını sulamasına artık izin verilmedi.", "Wat mochten boeren niet meer?", "Çiftçilere neye izin verilmedi?"),
  ("Als het blijft, zal de oogst kleiner zijn.", "Böyle devam ederse hasat daha küçük olacak.", "Wat gebeurt er als het blijft?", "Böyle devam ederse ne olacak?")),
S(("Het waterpeil in de rivier stijgt snel.", "Nehirde su seviyesi hızla yükseliyor.", "Wat stijgt snel?", "Ne hızla yükseliyor?"),
  ("In 1995 moesten duizenden mensen evacueren.", "1995'te binlerce insan tahliye edilmek zorunda kaldı.", "Wat gebeurde er in 1995?", "1995'te ne oldu?"),
  ("De dijken zullen het deze keer houden.", "Setler bu sefer dayanacak.", "Wat zullen de dijken doen?", "Setler ne yapacak?")),
S(("In Zuid-Europa zijn er grote bosbranden.", "Güney Avrupa'da büyük orman yangınları var.", "Wat is er in Zuid-Europa?", "Güney Avrupa'da ne var?"),
  ("Ook in Turkije brandden vorige zomer veel bossen.", "Geçen yaz Türkiye'de de birçok orman yandı.", "Wat gebeurde er in Turkije?", "Türkiye'de ne oldu?"),
  ("Volgens experts komt dit steeds vaker voor.", "Uzmanlara göre bu giderek daha sık olacak.", "Wat zeggen experts?", "Uzmanlar ne diyor?")),
S(("Klimaatverandering maakt het weer extremer.", "İklim değişikliği havayı daha aşırı yapıyor.", "Wat maakt het weer extremer?", "Havayı ne daha aşırı yapıyor?"),
  ("Vroeger waren de winters hier veel kouder.", "Eskiden burada kışlar çok daha soğuktu.", "Hoe waren de winters vroeger?", "Kışlar eskiden nasıldı?"),
  ("Henk denkt dat er nooit meer een Elfstedentocht komt.", "Henk bir daha asla Elfstedentocht olmayacağını düşünüyor.", "Wat denkt Henk?", "Henk ne düşünüyor?")),
]))
B.append(("Mahkeme haberleri: {de uitspraak}, {de celstraf}", W("""
de rechtszaak = dava
de verdachte = şüpheli, sanık
de uitspraak = karar, hüküm
de celstraf = hapis cezası
de taakstraf = kamu hizmeti cezası
de boete = para cezası
vrijspreken = beraat ettirmek
in hoger beroep gaan = istinafa gitmek
eisen = (savcı) talep etmek
het Openbaar Ministerie = savcılık
"""), [
S(("Vandaag doet de rechter uitspraak.", "Bugün hâkim kararını açıklıyor.", "Wat doet de rechter vandaag?", "Hâkim bugün ne yapıyor?"),
  ("De rechtszaak duurde drie weken.", "Dava üç hafta sürdü.", "Hoe lang duurde de rechtszaak?", "Dava ne kadar sürdü?"),
  ("Het nieuws zal er vanavond over berichten.", "Haberler bu akşam bunu verecek.", "Wanneer bericht het nieuws erover?", "Haberler bunu ne zaman verecek?")),
S(("Het Openbaar Ministerie eist vier jaar celstraf.", "Savcılık dört yıl hapis talep ediyor.", "Wat eist het OM?", "Savcılık ne talep ediyor?"),
  ("De verdachte kreeg twee jaar celstraf.", "Sanık iki yıl hapis cezası aldı.", "Wat kreeg de verdachte?", "Sanık ne aldı?"),
  ("Hij gaat in hoger beroep.", "İstinafa gidecek.", "Wat gaat hij doen?", "Ne yapacak?")),
S(("Een jongen krijgt een taakstraf van veertig uur.", "Bir genç kırk saat kamu hizmeti cezası alıyor.", "Welke straf krijgt de jongen?", "Genç hangi cezayı alıyor?"),
  ("Hij had graffiti op de school gespoten.", "Okulun duvarına grafiti yapmıştı.", "Wat had hij gedaan?", "Ne yapmıştı?"),
  ("Hij moet de muren zelf schoonmaken.", "Duvarları kendisi temizlemek zorunda.", "Wat moet hij doen?", "Ne yapmak zorunda?")),
S(("De vrouw wordt vrijgesproken.", "Kadın beraat ediyor.", "Wat gebeurt er met de vrouw?", "Kadına ne oluyor?"),
  ("Er was niet genoeg bewijs.", "Yeterli kanıt yoktu.", "Waarom werd ze vrijgesproken?", "Neden beraat etti?"),
  ("Ze krijgt een schadevergoeding.", "Tazminat alacak.", "Wat krijgt ze?", "Ne alacak?")),
S(("Het bedrijf krijgt een boete van een miljoen euro.", "Şirket bir milyon avro para cezası alıyor.", "Hoeveel boete krijgt het bedrijf?", "Şirket ne kadar ceza alıyor?"),
  ("Het had gif in de rivier geloosd.", "Nehre zehir boşaltmıştı.", "Wat had het bedrijf gedaan?", "Şirket ne yapmıştı?"),
  ("Het zal de rivier moeten schoonmaken.", "Nehri temizlemek zorunda kalacak.", "Wat zal het moeten doen?", "Ne yapmak zorunda kalacak?")),
S(("In Nederland zijn rechtszaken meestal openbaar.", "Hollanda'da davalar genellikle herkese açık.", "Hoe zijn rechtszaken?", "Davalar nasıl?"),
  ("Ece's klas bezocht vorig jaar een rechtbank.", "Ece'nin sınıfı geçen yıl bir mahkemeyi ziyaret etti.", "Wat bezocht haar klas?", "Sınıfı neyi ziyaret etti?"),
  ("Noor gaat met school naar een rechtszaak kijken.", "Noor okulla bir davayı izlemeye gidecek.", "Wat gaat Noor doen?", "Noor ne yapacak?")),
]))
B.append(("Konut sıkıntısı: {de woningnood}, {de huurprijs}", W("""
de woningnood = konut sıkıntısı
het woningtekort = konut açığı
de starter = ilk evini arayan
de sociale huurwoning = sosyal kiralık konut
de vrije sector = serbest piyasa (kira)
de huurprijs = kira bedeli
de wachttijd = bekleme süresi
bouwen = inşa etmek
de nieuwbouw = yeni yapı
betaalbaar = karşılanabilir
"""), [
S(("Er is een groot woningtekort.", "Büyük bir konut açığı var.", "Wat is er?", "Ne var?"),
  ("In de jaren negentig was een huis nog betaalbaar.", "Doksanlarda bir ev hâlâ karşılanabilirdi.", "Hoe was het in de jaren negentig?", "Doksanlarda nasıldı?"),
  ("De regering wil honderdduizend woningen per jaar bouwen.", "Hükümet yılda yüz bin konut yapmak istiyor.", "Wat wil de regering?", "Hükümet ne istiyor?")),
S(("Voor een sociale huurwoning wacht je soms tien jaar.", "Sosyal konut için bazen on yıl beklersin.", "Hoe lang wacht je?", "Ne kadar beklersin?"),
  ("Karim stond zeven jaar op de wachtlijst.", "Karim yedi yıl bekleme listesindeydi.", "Hoe lang stond Karim op de lijst?", "Karim ne kadar listedeydi?"),
  ("De wachttijd zal nog langer worden.", "Bekleme süresi daha da uzayacak.", "Wat zal langer worden?", "Ne daha da uzayacak?")),
S(("In de vrije sector zijn de huurprijzen hoog.", "Serbest piyasada kiralar yüksek.", "Hoe zijn de huurprijzen?", "Kiralar nasıl?"),
  ("Onze huur ging dit jaar vijf procent omhoog.", "Kiramız bu yıl yüzde beş arttı.", "Hoeveel ging de huur omhoog?", "Kira ne kadar arttı?"),
  ("Volgend jaar komt er een maximum.", "Seneye bir üst sınır gelecek.", "Wat komt er volgend jaar?", "Seneye ne gelecek?")),
S(("Starters kunnen bijna geen huis kopen.", "İlk evini arayanlar neredeyse ev alamıyor.", "Wie kunnen bijna geen huis kopen?", "Kim neredeyse ev alamıyor?"),
  ("Henks kleinzoon woonde tot zijn dertigste bij zijn ouders.", "Henk'in torunu otuz yaşına kadar ailesiyle yaşadı.", "Tot wanneer woonde hij bij zijn ouders?", "Ne zamana kadar ailesiyle yaşadı?"),
  ("Hij gaat nu een kamer delen met twee vrienden.", "Şimdi iki arkadaşıyla bir oda paylaşacak.", "Wat gaat hij doen?", "Ne yapacak?")),
S(("Aan de rand van de stad komt nieuwbouw.", "Şehrin kenarında yeni yapılar geliyor.", "Waar komt nieuwbouw?", "Yeni yapılar nereye geliyor?"),
  ("Daar stonden vroeger alleen koeien.", "Orada eskiden sadece inekler vardı.", "Wat stond daar vroeger?", "Orada eskiden ne vardı?"),
  ("Over twee jaar wonen daar vijfduizend mensen.", "İki yıl sonra orada beş bin kişi oturacak.", "Hoeveel mensen wonen daar straks?", "Yakında orada kaç kişi oturacak?")),
S(("Wonen wordt steeds minder betaalbaar.", "Konut giderek daha az karşılanabilir oluyor.", "Wat wordt minder betaalbaar?", "Ne daha az karşılanabilir oluyor?"),
  ("Daarom bleven we huren.", "Bu yüzden kirada kaldık.", "Waarom bleven ze huren?", "Neden kirada kaldılar?"),
  ("Misschien proberen we het over een paar jaar opnieuw.", "Belki birkaç yıl sonra yeniden deneriz.", "Wanneer proberen ze het opnieuw?", "Ne zaman yeniden deneyecekler?")),
]))
B.append(("Edatlı fiiller: {kijken naar}, {praten over}, {deelnemen aan}", W("""
kijken naar = -e bakmak
luisteren naar = -i dinlemek
praten over = hakkında konuşmak
deelnemen aan = -e katılmak
bestaan uit = -den oluşmak
zich voorbereiden op = -e hazırlanmak
afhangen van = -e bağlı olmak
vragen om = -i istemek
lijken op = -e benzemek
"""), [
S(("Deniz lijkt op haar moeder.", "Deniz annesine benziyor.", "Op wie lijkt Deniz?", "Deniz kime benziyor?"),
  ("Als baby leek Can op opa.", "Can bebekken dedeye benziyordu.", "Op wie leek Can als baby?", "Can bebekken kime benziyordu?"),
  ("Later gaat hij misschien op papa lijken.", "İleride belki babasına benzeyecek.", "Op wie gaat hij later lijken?", "İleride kime benzeyecek?")),
S(("Het team bestaat uit zes mensen.", "Ekip altı kişiden oluşuyor.", "Waaruit bestaat het team?", "Ekip neden oluşuyor?"),
  ("Vorig jaar bestond het team nog uit vier mensen.", "Geçen yıl ekip hâlâ dört kişiden oluşuyordu.", "Waaruit bestond het vorig jaar?", "Geçen yıl neden oluşuyordu?"),
  ("Straks zal het uit acht mensen bestaan.", "Yakında sekiz kişiden oluşacak.", "Waaruit zal het straks bestaan?", "Yakında neden oluşacak?")),
S(("Mama bereidt zich voor op haar examen.", "Annem sınavına hazırlanıyor.", "Waarop bereidt mama zich voor?", "Annesi neye hazırlanıyor?"),
  ("Ze bereidde zich weken voor.", "Haftalarca hazırlandı.", "Hoe lang bereidde ze zich voor?", "Ne kadar hazırlandı?"),
  ("Zaterdag neemt ze deel aan het examen.", "Cumartesi sınava girecek.", "Wanneer neemt ze deel?", "Ne zaman katılacak?")),
S(("Het hangt af van het weer.", "Havaya bağlı.", "Waarvan hangt het af?", "Neye bağlı?"),
  ("We praatten de hele avond over de vakantie.", "Bütün akşam tatil hakkında konuştuk.", "Waarover praatten ze?", "Ne hakkında konuştular?"),
  ("Morgen beslissen we waar we naartoe gaan.", "Yarın nereye gideceğimize karar vereceğiz.", "Wat beslissen ze morgen?", "Yarın neye karar verecekler?")),
S(("Ik vraag om hulp.", "Yardım istiyorum.", "Waarom vraagt hij?", "Ne istiyor?"),
  ("Papa vroeg om een kopje thee.", "Babam bir fincan çay istedi.", "Waarom vroeg papa?", "Babası ne istedi?"),
  ("Ik zal om meer tijd vragen.", "Daha çok zaman isteyeceğim.", "Waarom zal ze vragen?", "Ne isteyecek?")),
S(("Waar kijk je naar?", "Neye bakıyorsun?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Opa luisterde vroeger elke dag naar de radio.", "Dede eskiden her gün radyo dinlerdi.", "Waarnaar luisterde opa?", "Dede neyi dinlerdi?"),
  ("Vanavond kijken we samen naar een film.", "Bu akşam birlikte film izleyeceğiz.", "Waarnaar kijken ze vanavond?", "Bu akşam ne izleyecekler?")),
]))
B.append(("Tepki vermek: {wat jammer}, {wat leuk}, {balen}", W("""
wat jammer = ne yazık
wat leuk = ne güzel
wat erg = ne kötü
balen = canı sıkılmak, bozulmak
jeetje = vay canına, eyvah
echt waar? = gerçekten mi?
nou en? = ne olmuş yani?
dat meen je niet = şaka yapıyorsun
gefeliciteerd = tebrikler
gelukkig = neyse ki
"""), [
S(("Ik kan niet komen. Wat jammer!", "Gelemiyorum. Ne yazık!", "Wat zegt Lotte?", "Lotte ne diyor?"),
  ("Het feest ging niet door. Wat jammer was dat.", "Parti iptal oldu. Ne yazıktı.", "Ging het feest door?", "Parti yapıldı mı?"),
  ("Volgende keer kom ik zeker.", "Gelecek sefer kesin geleceğim.", "Wat belooft ze?", "Ne söz veriyor?")),
S(("Mama heeft een nieuwe baan. Wat leuk!", "Annemin yeni bir işi var. Ne güzel!", "Wat zegt de vriendin?", "Arkadaş ne diyor?"),
  ("Je bent geslaagd? Gefeliciteerd!", "Geçtin mi? Tebrikler!", "Wat zei Murat?", "Murat ne dedi?"),
  ("Dat gaan we vieren!", "Bunu kutlayacağız!", "Wat gaan ze doen?", "Ne yapacaklar?")),
S(("Mijn fiets is weg. Wat erg!", "Bisikletim yok olmuş. Ne kötü!", "Wat is er met de fiets?", "Bisiklete ne olmuş?"),
  ("Ik baalde ervan dat ik de trein miste.", "Treni kaçırdığıma çok bozuldum.", "Waarvan baalde hij?", "Neye bozuldu?"),
  ("Gelukkig komt de volgende over tien minuten.", "Neyse ki bir sonraki on dakika sonra geliyor.", "Wanneer komt de volgende?", "Bir sonraki ne zaman geliyor?")),
S(("Jeetje, wat is het hier druk!", "Vay canına, burası ne kalabalık!", "Hoe is het hier?", "Burası nasıl?"),
  ("Jeetje, ik was mijn sleutels weer vergeten!", "Eyvah, anahtarlarımı yine unutmuşum!", "Wat was papa vergeten?", "Babası neyi unutmuştu?"),
  ("Ik zal ze voortaan aan mijn tas hangen.", "Bundan sonra çantama asacağım.", "Wat zal hij doen?", "Ne yapacak?")),
S(("Kijk, hier ligt tien euro! Echt waar?", "Bak, burada on avro var! Gerçekten mi?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Hij zei dat hij met de koning had gepraat. Dat meen je niet!", "Kralla konuştuğunu söyledi. Şaka yapıyorsun!", "Wat zei hij?", "Ne dedi?"),
  ("Dat ga ik aan iedereen vertellen.", "Bunu herkese anlatacağım.", "Wat gaat ze doen?", "Ne yapacak?")),
S(("Ik heb een vlek op mijn shirt. Nou en?", "Tişörtümde leke var. Ne olmuş yani?", "Wat zegt Can?", "Can ne diyor?"),
  ("Niemand zag het, gelukkig.", "Neyse ki kimse görmedi.", "Zag iemand het?", "Biri gördü mü?"),
  ("Morgen trek ik een ander shirt aan.", "Yarın başka bir tişört giyeceğim.", "Wat doet hij morgen?", "Yarın ne yapacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 319
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=320):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[319:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
