import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Hollanda tatil günleri: {Pasen}, {Hemelvaart}, {Pinksteren}", W("""
de feestdag = bayram, resmî tatil günü
de vrije dag = izin günü
Pasen = Paskalya
Hemelvaartsdag = Göğe Yükseliş günü
Pinksteren = Pentekost
Tweede Kerstdag = Noel'in ikinci günü
het lange weekend = uzun hafta sonu
de brugdag = köprü günü (iki tatil arası)
het paaseitje = Paskalya yumurtası
"""), [
S(("Met Pasen zijn er in Nederland twee vrije dagen.", "Paskalya'da Hollanda'da iki tatil günü var.", "Hoeveel vrije dagen zijn er met Pasen?", "Paskalya'da kaç tatil günü var?"),
  ("Vorig jaar zochten de kinderen paaseitjes in de tuin van Henk.", "Geçen yıl çocuklar Henk'in bahçesinde Paskalya yumurtası aradı.", "Wat zochten de kinderen?", "Çocuklar ne aradı?"),
  ("Dit jaar verstopt Henk ze weer.", "Bu yıl Henk onları yine saklayacak.", "Wie verstopt ze dit jaar?", "Bu yıl onları kim saklayacak?")),
S(("Hemelvaartsdag valt altijd op een donderdag.", "Göğe Yükseliş günü hep perşembeye denk gelir.", "Op welke dag valt Hemelvaart?", "Göğe Yükseliş hangi güne denk gelir?"),
  ("Vorig jaar nam papa de vrijdag erna vrij.", "Geçen yıl babam ertesi cumayı izin aldı.", "Wat deed papa vorig jaar?", "Babam geçen yıl ne yaptı?"),
  ("Dit jaar wordt het weer een lang weekend.", "Bu yıl yine uzun bir hafta sonu olacak.", "Wat wordt het dit jaar?", "Bu yıl ne olacak?")),
S(("Die vrijdag heet een brugdag.", "O cumaya köprü günü denir.", "Hoe heet die vrijdag?", "O cumaya ne denir?"),
  ("De school van Deniz was die dag ook dicht.", "Deniz'in okulu o gün de kapalıydı.", "Wat was er met de school?", "Okul nasıldı?"),
  ("Volgend jaar plannen we een uitje naar de Veluwe.", "Gelecek yıl Veluwe'ye bir gezi planlayacağız.", "Wat plannen ze volgend jaar?", "Gelecek yıl ne planlayacaklar?")),
S(("Veel Nederlanders gaan niet meer naar de kerk, maar vieren de feestdagen wel.", "Birçok Hollandalı artık kiliseye gitmiyor ama bayramları kutluyor.", "Wat doen veel Nederlanders wel?", "Birçok Hollandalı ne yapıyor?"),
  ("Henk ging als kind elke zondag naar de kerk.", "Henk çocukken her pazar kiliseye giderdi.", "Wat deed Henk als kind?", "Henk çocukken ne yapardı?"),
  ("Met Pasen gaat hij nog wel met zijn vrouw.", "Paskalya'da yine de karısıyla gidecek.", "Wanneer gaat hij nog wel?", "Ne zaman yine de gidecek?")),
S(("Ons Suikerfeest is geen vrije dag in Nederland.", "Bizim Şeker Bayramımız Hollanda'da tatil günü değil.", "Is het Suikerfeest een vrije dag?", "Şeker Bayramı tatil günü mü?"),
  ("Vorig jaar vroeg papa er een vakantiedag voor aan.", "Geçen yıl babam onun için bir izin günü istedi.", "Wat vroeg papa aan?", "Babam ne istedi?"),
  ("Dit jaar mogen de kinderen die dag ook thuisblijven van school.", "Bu yıl çocuklar o gün okuldan da izin alabilecek.", "Wat mogen de kinderen?", "Çocuklar neye izin alacak?")),
S(("Op Tweede Kerstdag gaan veel mensen naar de meubelboulevard.", "Noel'in ikinci günü birçok kişi mobilya mağazalarına gidiyor.", "Waar gaan veel mensen heen?", "Birçok kişi nereye gidiyor?"),
  ("Papa snapte vroeger niet waarom dat zo druk was.", "Babam eskiden orada neden bu kadar kalabalık olduğunu anlamazdı.", "Wat snapte papa vroeger niet?", "Babam eskiden neyi anlamazdı?"),
  ("Dit jaar gaat hij er zelf heen voor een nieuwe bank.", "Bu yıl kendisi yeni bir kanepe için oraya gidecek.", "Waarvoor gaat hij erheen?", "Oraya ne için gidecek?")),
]))
B.append(("Kariyer: {de promotie}, {de salarisverhoging}", W("""
de promotie = terfi
promotie maken = terfi etmek
de salarisverhoging = maaş artışı
onderhandelen = pazarlık etmek
het functioneringsgesprek = performans görüşmesi
de verantwoordelijkheid = sorumluluk
het bruto salaris = brüt maaş
het netto salaris = net maaş
de bonus = prim
"""), [
S(("Murat wil om een salarisverhoging vragen.", "Murat maaş artışı istemek istiyor.", "Waarom wil Murat vragen?", "Murat ne istemek istiyor?"),
  ("Vorig jaar kreeg hij er geen, door de krappe begroting.", "Geçen yıl sıkı bütçe yüzünden zam almadı.", "Waarom kreeg hij er vorig jaar geen?", "Geçen yıl neden almadı?"),
  ("Volgende week heeft hij zijn functioneringsgesprek.", "Gelecek hafta performans görüşmesi var.", "Wat heeft hij volgende week?", "Gelecek hafta ne var?")),
S(("In Nederland mag je gewoon onderhandelen over je salaris.", "Hollanda'da maaşın için düpedüz pazarlık yapabilirsin.", "Waarover mag je onderhandelen?", "Ne hakkında pazarlık yapabilirsin?"),
  ("Bij zijn eerste baan durfde papa dat niet.", "İlk işinde babam buna cesaret edemedi.", "Wat durfde papa bij zijn eerste baan niet?", "İlk işinde babam neye cesaret edemedi?"),
  ("Nu zal hij goed voorbereid naar binnen gaan.", "Şimdi iyi hazırlanmış olarak girecek.", "Hoe zal hij naar binnen gaan?", "Nasıl girecek?")),
S(("Hij heeft sinds vorig jaar meer verantwoordelijkheid.", "Geçen yıldan beri daha fazla sorumluluğu var.", "Wat heeft hij sinds vorig jaar?", "Geçen yıldan beri neyi var?"),
  ("Hij werd teamleider en kreeg vier mensen onder zich.", "Ekip lideri oldu ve altında dört kişi oldu.", "Wat werd hij?", "Ne oldu?"),
  ("Dat zal hij als argument gebruiken.", "Bunu bir gerekçe olarak kullanacak.", "Wat zal hij gebruiken?", "Neyi kullanacak?")),
S(("Op het loonstrookje zie je bruto en netto.", "Maaş bordrosunda brüt ve net görürsün.", "Wat zie je op het loonstrookje?", "Bordroda ne görürsün?"),
  ("Papa schrok de eerste keer van het verschil.", "Babam ilk seferinde farka şaşırdı.", "Waarvan schrok papa?", "Babam neye şaşırdı?"),
  ("Met een verhoging gaat er ook meer belasting af.", "Zamla birlikte daha fazla vergi de kesilecek.", "Wat gaat er meer af?", "Daha fazla ne kesilecek?")),
S(("Willem biedt drie procent.", "Willem yüzde üç öneriyor.", "Hoeveel biedt Willem?", "Willem ne kadar öneriyor?"),
  ("Murat vroeg vijf procent.", "Murat yüzde beş istedi.", "Hoeveel vroeg Murat?", "Murat ne kadar istedi?"),
  ("Ze komen waarschijnlijk uit op vier procent en een bonus.", "Muhtemelen yüzde dört ve bir primde buluşacaklar.", "Waarop komen ze uit?", "Nerede buluşacaklar?")),
S(("Een promotie is niet alleen geld, maar ook erkenning.", "Terfi sadece para değil, aynı zamanda takdirdir.", "Wat is een promotie ook?", "Terfi başka nedir?"),
  ("Sophie maakte vorige maand promotie naar senior.", "Sophie geçen ay kıdemliye terfi etti.", "Wat maakte Sophie vorige maand?", "Sophie geçen ay ne yaptı?"),
  ("Het team gaat dat vrijdag vieren met taart.", "Ekip bunu cuma pastayla kutlayacak.", "Hoe gaat het team het vieren?", "Ekip bunu nasıl kutlayacak?")),
]))
B.append(("Evde tartışma: {ruzie bijleggen}, {het goedmaken}", W("""
ruzie hebben = kavga etmek, tartışmak
de ruzie bijleggen = kavgayı tatlıya bağlamak
het goedmaken = barışmak, telafi etmek
boos zijn op = -e kızgın olmak
gelijk hebben = haklı olmak
toegeven = kabul etmek, boyun eğmek
luisteren naar elkaar = birbirini dinlemek
afkoelen = soğumak, sakinleşmek
de schuld geven = suçlamak
"""), [
S(("Papa en mama hebben ruzie over de vakantie.", "Annem ve babam tatil yüzünden tartışıyor.", "Waarover hebben ze ruzie?", "Ne yüzünden tartışıyorlar?"),
  ("Gisteren praatten ze er de hele avond over.", "Dün bütün akşam bunu konuştular.", "Hoe lang praatten ze erover?", "Ne kadar konuştular?"),
  ("Morgen beslissen ze samen.", "Yarın birlikte karar verecekler.", "Wanneer beslissen ze?", "Ne zaman karar verecekler?")),
S(("Mama is boos op papa omdat hij niets zegt.", "Annem babama hiçbir şey söylemediği için kızgın.", "Waarom is mama boos?", "Annem neden kızgın?"),
  ("Papa ging eerst een rondje fietsen om af te koelen.", "Babam önce sakinleşmek için bisikletle bir tur attı.", "Wat deed papa eerst?", "Babam önce ne yaptı?"),
  ("Daarna gaan ze rustig praten.", "Sonra sakince konuşacaklar.", "Wat gaan ze daarna doen?", "Sonra ne yapacaklar?")),
S(("Wie heeft er gelijk? Allebei een beetje.", "Kim haklı? İkisi de biraz.", "Wie heeft er gelijk?", "Kim haklı?"),
  ("Papa gaf eerst mama de schuld.", "Babam önce anneyi suçladı.", "Wie gaf papa eerst de schuld?", "Babam önce kimi suçladı?"),
  ("Hij zal toegeven dat hij ook fout zat.", "Kendisinin de hatalı olduğunu kabul edecek.", "Wat zal hij toegeven?", "Neyi kabul edecek?")),
S(("Luisteren naar elkaar is het belangrijkst.", "Birbirini dinlemek en önemlisi.", "Wat is het belangrijkst?", "En önemlisi ne?"),
  ("Opa zei vroeger: 'Ga nooit boos slapen.'", "Dedem eskiden 'Asla kızgın uyuma' derdi.", "Wat zei opa vroeger?", "Dedem eskiden ne derdi?"),
  ("Vanavond legt papa de ruzie bij voordat ze gaan slapen.", "Bu akşam babam uyumadan önce kavgayı tatlıya bağlayacak.", "Wat doet papa vanavond?", "Babam bu akşam ne yapacak?")),
S(("Papa wil het goedmaken met bloemen.", "Babam çiçekle gönlünü almak istiyor.", "Hoe wil papa het goedmaken?", "Babam nasıl gönlünü almak istiyor?"),
  ("Vorige keer maakte hij het goed met baklava.", "Geçen sefer baklavayla gönlünü aldı.", "Hoe maakte hij het vorige keer goed?", "Geçen sefer nasıl gönlünü aldı?"),
  ("Mama zal zeggen dat praten beter werkt dan baklava.", "Annem konuşmanın baklavadan daha iyi işe yaradığını söyleyecek.", "Wat zal mama zeggen?", "Annem ne diyecek?")),
S(("Kinderen merken het als ouders ruzie hebben.", "Çocuklar ebeveynler tartışınca bunu fark eder.", "Wat merken kinderen?", "Çocuklar neyi fark eder?"),
  ("Deniz vroeg gisteren of alles goed was.", "Deniz dün her şeyin yolunda olup olmadığını sordu.", "Wat vroeg Deniz gisteren?", "Deniz dün ne sordu?"),
  ("Morgen leggen papa en mama het samen aan haar uit.", "Yarın annem ve babam bunu birlikte ona açıklayacak.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
]))
B.append(("Hava raporu ileri: {de buien}, {de opklaringen}, {windkracht}", W("""
de bui = sağanak
de opklaring = açıklık (bulutlar arasında)
bewolkt = bulutlu
windkracht = rüzgâr kuvveti
de windstoot = sert rüzgâr, bora
graden boven nul = sıfırın üstünde derece
het vriest = don var
de gladheid = buzlanma
het weerbericht = hava raporu
"""), [
S(("Vandaag is het bewolkt met af en toe een bui.", "Bugün hava bulutlu, ara sıra sağanak var.", "Hoe is het weer vandaag?", "Bugün hava nasıl?"),
  ("Gisteren was het de hele dag droog.", "Dün bütün gün kuruydu.", "Hoe was het gisteren?", "Dün hava nasıldı?"),
  ("Morgen komen er meer opklaringen.", "Yarın daha fazla açıklık olacak.", "Wat komt er morgen?", "Yarın ne olacak?")),
S(("Er staat windkracht zes aan de kust.", "Kıyıda altı kuvvetinde rüzgâr var.", "Hoe hard waait het aan de kust?", "Kıyıda rüzgâr ne kadar sert?"),
  ("Vorige week werden er windstoten van honderd kilometer per uur gemeten.", "Geçen hafta saatte yüz kilometrelik sert rüzgârlar ölçüldü.", "Wat werd er gemeten?", "Ne ölçüldü?"),
  ("Vanavond neemt de wind af.", "Bu akşam rüzgâr azalacak.", "Wat gebeurt er vanavond met de wind?", "Bu akşam rüzgâra ne olacak?")),
S(("Het is twee graden boven nul.", "Sıfırın üstünde iki derece.", "Hoe warm is het?", "Hava kaç derece?"),
  ("Vannacht vroor het licht.", "Dün gece hafif don vardı.", "Wat gebeurde er vannacht?", "Dün gece ne oldu?"),
  ("Morgenochtend kan het glad zijn op de fietspaden.", "Yarın sabah bisiklet yollarında buzlanma olabilir.", "Wat kan er morgenochtend zijn?", "Yarın sabah ne olabilir?")),
S(("Volgens het weerbericht wordt het een natte week.", "Hava raporuna göre yağışlı bir hafta olacak.", "Wat zegt het weerbericht?", "Hava raporu ne diyor?"),
  ("Vorige week viel er in twee dagen een maand regen.", "Geçen hafta iki günde bir aylık yağmur yağdı.", "Hoeveel regen viel er?", "Ne kadar yağmur yağdı?"),
  ("Pas in het weekend wordt het droger.", "Ancak hafta sonu hava kuruyacak.", "Wanneer wordt het droger?", "Hava ne zaman kuruyacak?")),
S(("Papa kijkt elke ochtend naar de buienradar.", "Babam her sabah yağmur radarına bakıyor.", "Waarnaar kijkt papa?", "Babam neye bakıyor?"),
  ("Gisteren fietste hij precies tussen twee buien door.", "Dün tam iki sağanağın arasından bisikletle geçti.", "Hoe fietste hij gisteren?", "Dün nasıl bisiklet sürdü?"),
  ("Morgen neemt hij toch zijn regenpak mee.", "Yarın yine de yağmurluğunu yanına alacak.", "Wat neemt hij morgen mee?", "Yarın yanına ne alacak?")),
S(("Nederlanders praten graag over het weer.", "Hollandalılar hava hakkında konuşmayı sever.", "Waarover praten Nederlanders graag?", "Hollandalılar ne hakkında konuşmayı sever?"),
  ("Henk begon gisteren weer over de winter van 1963.", "Henk dün yine 1963 kışından bahsetmeye başladı.", "Waarover begon Henk?", "Henk neyden bahsetti?"),
  ("Hij zal dat verhaal nog vaak vertellen.", "O hikâyeyi daha çok anlatacak.", "Wat zal Henk nog vaak doen?", "Henk daha çok ne yapacak?")),
]))
B.append(("Trafik haberleri: {de flitspaal}, {de boete}, {de maximumsnelheid}", W("""
de flitspaal = hız kamerası
geflitst worden = hız kamerasına yakalanmak
de boete = ceza
de maximumsnelheid = azami hız
te hard rijden = hız yapmak
de file = trafik sıkışıklığı
het ongeluk = kaza
de omleiding = alternatif yol
de wegwerkzaamheden = yol çalışması
"""), [
S(("Op de snelweg is de maximumsnelheid overdag honderd.", "Otoyolda gündüz azami hız yüz.", "Wat is de maximumsnelheid overdag?", "Gündüz azami hız ne?"),
  ("Vroeger mocht je op veel snelwegen honderddertig.", "Eskiden birçok otoyolda yüz otuz yapabilirdin.", "Hoe hard mocht je vroeger?", "Eskiden ne kadar hızlı gidebilirdin?"),
  ("Of dat weer verandert, zal de politiek beslissen.", "Bunun yine değişip değişmeyeceğine siyaset karar verecek.", "Wie zal beslissen?", "Kim karar verecek?")),
S(("Papa wordt geflitst op weg naar Rotterdam.", "Babam Rotterdam yolunda hız kamerasına yakalanıyor.", "Wat gebeurt er met papa?", "Babama ne oluyor?"),
  ("Hij reed zes kilometer te hard.", "Altı kilometre fazla hız yaptı.", "Hoeveel te hard reed hij?", "Ne kadar fazla hız yaptı?"),
  ("Over een paar weken krijgt hij de boete thuis.", "Birkaç hafta sonra ceza evine gelecek.", "Wanneer krijgt hij de boete?", "Ceza ne zaman gelecek?")),
S(("Door een ongeluk staat er een lange file op de A2.", "Bir kaza yüzünden A2'de uzun bir trafik sıkışıklığı var.", "Waarom staat er een file?", "Neden trafik var?"),
  ("Het ongeluk gebeurde vanochtend om zeven uur.", "Kaza bu sabah saat yedide oldu.", "Wanneer gebeurde het ongeluk?", "Kaza ne zaman oldu?"),
  ("De weg gaat pas over twee uur weer open.", "Yol ancak iki saat sonra yine açılacak.", "Wanneer gaat de weg weer open?", "Yol ne zaman yine açılacak?")),
S(("Dit weekend zijn er wegwerkzaamheden bij Utrecht.", "Bu hafta sonu Utrecht yakınında yol çalışması var.", "Wat is er dit weekend?", "Bu hafta sonu ne var?"),
  ("Vorig weekend was de weg ook al dicht.", "Geçen hafta sonu da yol kapalıydı.", "Hoe was het vorig weekend?", "Geçen hafta sonu nasıldı?"),
  ("Er komt een omleiding via Amersfoort.", "Amersfoort üzerinden bir alternatif yol olacak.", "Waarlangs gaat de omleiding?", "Alternatif yol nereden geçecek?")),
S(("In de wijk is de maximumsnelheid dertig.", "Mahallede azami hız otuz.", "Hoe hard mag je in de wijk?", "Mahallede ne kadar hızlı gidebilirsin?"),
  ("Vorig jaar was het nog vijftig.", "Geçen yıl daha ellideydi.", "Hoe hard mocht je vorig jaar?", "Geçen yıl ne kadar hızlı gidebilirdin?"),
  ("Volgend jaar wordt het in heel Utrecht dertig.", "Gelecek yıl bütün Utrecht'te otuz olacak.", "Wat gebeurt er volgend jaar?", "Gelecek yıl ne olacak?")),
S(("Op de fiets kun je ook een boete krijgen.", "Bisiklette de ceza alabilirsin.", "Waar kun je ook een boete krijgen?", "Başka nerede ceza alabilirsin?"),
  ("Bram kreeg er een omdat hij met zijn telefoon in zijn hand fietste.", "Bram elinde telefonla bisiklet sürdüğü için bir tane aldı.", "Waarom kreeg Bram een boete?", "Bram neden ceza aldı?"),
  ("Hij zal zijn telefoon voortaan in zijn tas laten.", "Bundan sonra telefonunu çantasında bırakacak.", "Wat zal hij voortaan doen?", "Bundan sonra ne yapacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 374
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=375):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[374:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
