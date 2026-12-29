import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Grev haberleri: {de staking}, {de vakbond}", W("""
de staking = grev
staken = grev yapmak
de vakbond = sendika
de cao = toplu iş sözleşmesi
de werkgever = işveren
de werknemer = çalışan
eisen = talep etmek
het akkoord = anlaşma
uitvallen = (sefer) iptal olmak
het openbaar vervoer = toplu taşıma
"""), [
S(("Morgen staken de machinisten van de NS.", "Yarın NS makinistleri grev yapıyor.", "Wie staken er morgen?", "Yarın kim grev yapıyor?"),
  ("Vorige maand staakte het streekvervoer al.", "Geçen ay bölgesel ulaşım zaten grev yapmıştı.", "Wie staakte vorige maand?", "Geçen ay kim grev yaptı?"),
  ("Er zullen bijna geen treinen rijden.", "Neredeyse hiç tren çalışmayacak.", "Hoeveel treinen rijden er?", "Kaç tren çalışacak?")),
S(("De vakbond eist vijf procent meer loon.", "Sendika yüzde beş daha fazla maaş talep ediyor.", "Wat eist de vakbond?", "Sendika ne talep ediyor?"),
  ("De werkgevers boden drie procent.", "İşverenler yüzde üç teklif etti.", "Wat boden de werkgevers?", "İşverenler ne teklif etti?"),
  ("Volgende week praten ze verder over de cao.", "Gelecek hafta toplu sözleşme hakkında konuşmaya devam edecekler.", "Waarover praten ze verder?", "Ne hakkında konuşmaya devam edecekler?")),
S(("Door de staking vallen veel treinen uit.", "Grev yüzünden birçok tren seferi iptal.", "Wat gebeurt er door de staking?", "Grev yüzünden ne oluyor?"),
  ("Papa werkte die dag thuis.", "Babam o gün evden çalıştı.", "Wat deed papa die dag?", "Babası o gün ne yaptı?"),
  ("Mama gaat met de fiets naar school.", "Annem okula bisikletle gidecek.", "Hoe gaat mama naar school?", "Annesi okula nasıl gidecek?")),
S(("De werknemers willen ook minder werkdruk.", "Çalışanlar daha az iş yükü de istiyor.", "Wat willen de werknemers ook?", "Çalışanlar başka ne istiyor?"),
  ("In de zorg werd vorig jaar ook gestaakt.", "Geçen yıl sağlıkta da grev yapıldı.", "Waar werd vorig jaar gestaakt?", "Geçen yıl nerede grev yapıldı?"),
  ("Misschien gaan de leraren ook staken.", "Belki öğretmenler de grev yapacak.", "Wie gaan misschien ook staken?", "Belki kim de grev yapacak?")),
S(("Er is een akkoord!", "Anlaşma var!", "Wat is er?", "Ne var?"),
  ("Na lange gesprekken werden ze het eens.", "Uzun görüşmelerden sonra anlaştılar.", "Wat gebeurde er na lange gesprekken?", "Uzun görüşmelerden sonra ne oldu?"),
  ("De treinen rijden vanaf morgen weer normaal.", "Trenler yarından itibaren yine normal çalışacak.", "Wanneer rijden de treinen weer normaal?", "Trenler ne zaman normal çalışacak?")),
S(("In Nederland wordt niet zo vaak gestaakt.", "Hollanda'da o kadar sık grev yapılmaz.", "Hoe vaak wordt er gestaakt?", "Ne sıklıkla grev yapılır?"),
  ("In Turkije zag papa vaker grote stakingen.", "Babam Türkiye'de daha sık büyük grevler gördü.", "Wat zag papa in Turkije?", "Babası Türkiye'de ne gördü?"),
  ("Hier wordt eerst lang gepraat.", "Burada önce uzun uzun konuşulur.", "Wat gebeurt hier eerst?", "Burada önce ne olur?")),
]))
B.append(("Enerji haberleri: {de warmtepomp}, {de gasprijs}", W("""
de gasprijs = gaz fiyatı
de stroomprijs = elektrik fiyatı
de warmtepomp = ısı pompası
de zonnepanelen = güneş panelleri
het stroomnet = elektrik şebekesi
de netcongestie = şebeke tıkanıklığı
duurzaam = sürdürülebilir
van het gas af = doğalgazdan kurtulmak
de subsidie = devlet teşviki
isoleren = yalıtmak
"""), [
S(("De gasprijs stijgt weer.", "Gaz fiyatı yine artıyor.", "Wat stijgt er weer?", "Ne yine artıyor?"),
  ("Twee jaar geleden was gas nog veel goedkoper.", "İki yıl önce gaz hâlâ çok daha ucuzdu.", "Hoe was gas twee jaar geleden?", "Gaz iki yıl önce nasıldı?"),
  ("Deze winter wordt de rekening hoger.", "Bu kış fatura daha yüksek olacak.", "Hoe wordt de rekening?", "Fatura nasıl olacak?")),
S(("Nederland wil van het gas af.", "Hollanda doğalgazdan kurtulmak istiyor.", "Wat wil Nederland?", "Hollanda ne istiyor?"),
  ("Henk liet vorig jaar een warmtepomp installeren.", "Henk geçen yıl bir ısı pompası taktırdı.", "Wat liet Henk installeren?", "Henk ne taktırdı?"),
  ("Hij krijgt er subsidie voor.", "Bunun için devlet teşviki alacak.", "Wat krijgt hij ervoor?", "Bunun için ne alacak?")),
S(("Het stroomnet is op veel plekken vol.", "Elektrik şebekesi birçok yerde dolu.", "Hoe is het stroomnet?", "Elektrik şebekesi nasıl?"),
  ("Een nieuw bedrijf kon geen aansluiting krijgen.", "Yeni bir şirket bağlantı alamadı.", "Wat kon het bedrijf niet krijgen?", "Şirket neyi alamadı?"),
  ("Het net wordt de komende jaren uitgebreid.", "Şebeke önümüzdeki yıllarda genişletilecek.", "Wat gebeurt er de komende jaren?", "Önümüzdeki yıllarda ne olacak?")),
S(("Een goed geïsoleerd huis kost minder energie.", "İyi yalıtılmış bir ev daha az enerji harcar.", "Wat kost minder energie?", "Ne daha az enerji harcar?"),
  ("Onze verhuurder isoleerde vorig jaar het dak.", "Ev sahibimiz geçen yıl çatıyı yalıttı.", "Wat isoleerde de verhuurder?", "Ev sahibi neyi yalıttı?"),
  ("Volgend jaar komen er nieuwe ramen.", "Seneye yeni pencereler takılacak.", "Wat komt er volgend jaar?", "Seneye ne gelecek?")),
S(("Op zonnige dagen is stroom soms gratis.", "Güneşli günlerde elektrik bazen bedava.", "Wanneer is stroom soms gratis?", "Elektrik bazen ne zaman bedava?"),
  ("Afgelopen zomer was er te veel zonnestroom.", "Geçen yaz çok fazla güneş elektriği vardı.", "Wat was er afgelopen zomer?", "Geçen yaz ne vardı?"),
  ("Straks slaan we stroom op in grote batterijen.", "Yakında elektriği büyük bataryalarda depolayacağız.", "Waarin slaan ze stroom op?", "Elektriği nerede depolayacaklar?")),
S(("Duurzaam leven is niet altijd duur.", "Sürdürülebilir yaşamak her zaman pahalı değil.", "Is duurzaam leven altijd duur?", "Sürdürülebilir yaşam her zaman pahalı mı?"),
  ("Opa repareerde zijn spullen altijd zelf.", "Dede eşyalarını hep kendisi tamir ederdi.", "Wat deed opa altijd?", "Dede hep ne yapardı?"),
  ("Wij gaan ook minder nieuwe dingen kopen.", "Biz de daha az yeni şey alacağız.", "Wat gaan ze doen?", "Ne yapacaklar?")),
]))
B.append(("Haberde sayılar: {procent}, {de helft}, {gemiddeld}", W("""
het procent = yüzde
de helft = yarısı
een derde = üçte bir
een kwart = çeyrek
gemiddeld = ortalama
het miljoen = milyon
het miljard = milyar
ruim = -den fazla, rahat
bijna = neredeyse
ongeveer = yaklaşık
"""), [
S(("Ruim de helft van de Nederlanders fietst elke week.", "Hollandalıların yarısından fazlası her hafta bisiklete biniyor.", "Hoeveel Nederlanders fietsen elke week?", "Kaç Hollandalı her hafta bisiklete biniyor?"),
  ("Tien jaar geleden was dat nog een derde.", "On yıl önce bu hâlâ üçte birdi.", "Hoeveel was het tien jaar geleden?", "On yıl önce ne kadardı?"),
  ("Over tien jaar is het misschien twee derde.", "On yıl sonra belki üçte iki olacak.", "Hoeveel is het misschien over tien jaar?", "On yıl sonra belki ne kadar olacak?")),
S(("Nederland heeft bijna achttien miljoen inwoners.", "Hollanda'nın neredeyse on sekiz milyon nüfusu var.", "Hoeveel inwoners heeft Nederland?", "Hollanda'nın nüfusu ne kadar?"),
  ("In 1950 waren het er ongeveer tien miljoen.", "1950'de yaklaşık on milyondu.", "Hoeveel waren het in 1950?", "1950'de ne kadardı?"),
  ("In 2040 worden het er misschien twintig miljoen.", "2040'ta belki yirmi milyon olacak.", "Hoeveel worden het in 2040?", "2040'ta ne kadar olacak?")),
S(("De prijzen stijgen met drie procent.", "Fiyatlar yüzde üç artıyor.", "Met hoeveel stijgen de prijzen?", "Fiyatlar ne kadar artıyor?"),
  ("Vorig jaar was de inflatie bijna tien procent.", "Geçen yıl enflasyon neredeyse yüzde ondu.", "Hoe hoog was de inflatie?", "Enflasyon ne kadardı?"),
  ("Volgend jaar daalt hij naar twee procent.", "Seneye yüzde ikiye düşecek.", "Waarnaar daalt de inflatie?", "Enflasyon neye düşecek?")),
S(("Gemiddeld werkt een Nederlander tweeëndertig uur per week.", "Bir Hollandalı ortalama haftada otuz iki saat çalışıyor.", "Hoeveel uur werkt een Nederlander gemiddeld?", "Bir Hollandalı ortalama kaç saat çalışıyor?"),
  ("In Turkije werkte papa vijftig uur per week.", "Babam Türkiye'de haftada elli saat çalışıyordu.", "Hoeveel uur werkte papa in Turkije?", "Babası Türkiye'de kaç saat çalışıyordu?"),
  ("Mama gaat vier dagen per week werken.", "Annem haftada dört gün çalışacak.", "Hoeveel dagen gaat mama werken?", "Annesi kaç gün çalışacak?")),
S(("De regering geeft een miljard euro uit aan wegen.", "Hükümet yollara bir milyar avro harcıyor.", "Hoeveel geeft de regering uit?", "Hükümet ne kadar harcıyor?"),
  ("Een kwart daarvan ging naar fietspaden.", "Bunun dörtte biri bisiklet yollarına gitti.", "Hoeveel ging naar fietspaden?", "Ne kadarı bisiklet yollarına gitti?"),
  ("Volgend jaar komt er nog eens een half miljard bij.", "Seneye yarım milyar daha eklenecek.", "Hoeveel komt er volgend jaar bij?", "Seneye ne kadar eklenecek?")),
S(("Eén op de vijf kinderen gaat zonder ontbijt naar school.", "Her beş çocuktan biri kahvaltı etmeden okula gidiyor.", "Hoeveel kinderen gaan zonder ontbijt?", "Kaç çocuk kahvaltısız gidiyor?"),
  ("Op Deniz' school kregen vorig jaar alle kinderen ontbijt.", "Geçen yıl Deniz'in okulunda bütün çocuklara kahvaltı verildi.", "Wat kregen de kinderen?", "Çocuklara ne verildi?"),
  ("Dat gaat volgend jaar door.", "Bu seneye de devam edecek.", "Gaat het door?", "Devam edecek mi?")),
]))
B.append(("Haberde edilgen: {is aangehouden}, {wordt onderzocht}", W("""
aanhouden = gözaltına almak
oppakken = yakalamak
onderzoeken = soruşturmak
verdenken van = -den şüphelenmek
vrijlaten = serbest bırakmak
afsluiten = kapatmak (yol)
afgelasten = iptal etmek
uitstellen = ertelemek
redden = kurtarmak
melden = bildirmek
"""), [
S(("De zaak wordt nog onderzocht.", "Dava hâlâ soruşturuluyor.", "Wat gebeurt er met de zaak?", "Davaya ne oluyor?"),
  ("Gisteren werden twee mannen aangehouden.", "Dün iki adam gözaltına alındı.", "Wat gebeurde er gisteren?", "Dün ne oldu?"),
  ("Ze worden morgen voorgeleid.", "Yarın hâkim önüne çıkarılacaklar.", "Wat gebeurt er morgen?", "Yarın ne olacak?")),
S(("Een man wordt verdacht van diefstal.", "Bir adam hırsızlıktan şüpheleniliyor.", "Waarvan wordt de man verdacht?", "Adamdan neyle şüpheleniliyor?"),
  ("Hij is vanochtend in Utrecht opgepakt.", "Bu sabah Utrecht'te yakalandı.", "Waar is hij opgepakt?", "Nerede yakalandı?"),
  ("Hij wordt waarschijnlijk snel vrijgelaten.", "Muhtemelen yakında serbest bırakılacak.", "Wat gebeurt er waarschijnlijk?", "Muhtemelen ne olacak?")),
S(("De weg wordt afgesloten voor werkzaamheden.", "Yol çalışmalar için kapatılıyor.", "Wat gebeurt er met de weg?", "Yola ne oluyor?"),
  ("Het concert werd afgelast door de storm.", "Konser fırtına yüzünden iptal edildi.", "Waardoor werd het concert afgelast?", "Konser neden iptal edildi?"),
  ("Het wordt uitgesteld tot volgende maand.", "Gelecek aya ertelenecek.", "Tot wanneer wordt het uitgesteld?", "Ne zamana ertelenecek?")),
S(("De zwemmer wordt door een boot gered.", "Yüzücü bir tekne tarafından kurtarılıyor.", "Door wie wordt hij gered?", "Kim tarafından kurtarılıyor?"),
  ("Het ongeluk werd door een voorbijganger gemeld.", "Kaza yoldan geçen biri tarafından bildirildi.", "Door wie werd het gemeld?", "Kim tarafından bildirildi?"),
  ("Hij zal in het ziekenhuis worden onderzocht.", "Hastanede muayene edilecek.", "Waar zal hij worden onderzocht?", "Nerede muayene edilecek?")),
S(("Er wordt gezocht naar een vermiste vrouw.", "Kayıp bir kadın aranıyor.", "Naar wie wordt er gezocht?", "Kim aranıyor?"),
  ("Ze is vanochtend gevonden.", "Bu sabah bulundu.", "Wanneer is ze gevonden?", "Ne zaman bulundu?"),
  ("Ze wordt naar huis gebracht.", "Eve götürülecek.", "Waarheen wordt ze gebracht?", "Nereye götürülecek?")),
S(("In het nieuws hoor je vaak: wordt, werd, is ... geworden.", "Haberlerde sık duyarsın: wordt, werd, is ... geworden.", "Wat hoor je vaak in het nieuws?", "Haberlerde ne sık duyulur?"),
  ("Papa begreep die zinnen eerst niet.", "Babam bu cümleleri önce anlamıyordu.", "Wat begreep papa eerst niet?", "Babası önce neyi anlamıyordu?"),
  ("Nu zal hij ze herkennen.", "Artık onları tanıyacak.", "Wat zal hij nu doen?", "Artık ne yapacak?")),
]))
B.append(("Spor haberleri: {het schaatsen}, {de Olympische Spelen}", W("""
de Olympische Spelen = Olimpiyat Oyunları
de medaille = madalya
goud, zilver, brons = altın, gümüş, bronz
het schaatsen = buz pateni
het wielrennen = bisiklet yarışı
de wedstrijd = yarışma, maç
het record = rekor
winnen = kazanmak
de kampioen = şampiyon
de sporter = sporcu
"""), [
S(("Nederland wint goud bij het schaatsen.", "Hollanda buz pateninde altın kazanıyor.", "Wat wint Nederland?", "Hollanda ne kazanıyor?"),
  ("Bij de vorige Spelen wonnen ze acht medailles.", "Önceki oyunlarda sekiz madalya kazandılar.", "Hoeveel medailles wonnen ze?", "Kaç madalya kazandılar?"),
  ("Dit jaar winnen ze er misschien nog meer.", "Bu yıl belki daha da fazla kazanacaklar.", "Hoeveel winnen ze dit jaar misschien?", "Bu yıl belki kaç kazanacaklar?")),
S(("De schaatsster rijdt een nieuw wereldrecord.", "Patenci yeni bir dünya rekoru kırıyor.", "Wat rijdt de schaatsster?", "Patenci ne yapıyor?"),
  ("Het oude record stond al tien jaar.", "Eski rekor on yıldır duruyordu.", "Hoe lang stond het oude record?", "Eski rekor ne zamandır duruyordu?"),
  ("Morgen rijdt ze de vijf kilometer.", "Yarın beş kilometrede yarışacak.", "Wat rijdt ze morgen?", "Yarın ne koşacak?")),
S(("Het wielrennen is populair in Nederland.", "Bisiklet yarışı Hollanda'da popüler.", "Wat is populair?", "Ne popüler?"),
  ("In juli keek Henk elke dag naar de Tour de France.", "Temmuzda Henk her gün Fransa Bisiklet Turu'nu izledi.", "Waarnaar keek Henk?", "Henk neyi izledi?"),
  ("Volgend jaar start de Tour in Nederland.", "Seneye tur Hollanda'da başlayacak.", "Waar start de Tour volgend jaar?", "Tur seneye nerede başlayacak?")),
S(("Turkije wint brons bij het worstelen.", "Türkiye güreşte bronz kazanıyor.", "Wat wint Turkije?", "Türkiye ne kazanıyor?"),
  ("Papa juichte zo hard dat Can wakker werd.", "Babam o kadar yüksek sesle sevindi ki Can uyandı.", "Wat gebeurde er toen papa juichte?", "Babası sevinince ne oldu?"),
  ("Bij de finale gaan ze samen kijken.", "Finalde birlikte izleyecekler.", "Wat gaan ze bij de finale doen?", "Finalde ne yapacaklar?")),
S(("De kampioen wordt gehuldigd in zijn dorp.", "Şampiyon köyünde onurlandırılıyor.", "Waar wordt de kampioen gehuldigd?", "Şampiyon nerede onurlandırılıyor?"),
  ("Duizenden mensen stonden langs de weg.", "Binlerce insan yol kenarında duruyordu.", "Wie stonden er langs de weg?", "Yol kenarında kim vardı?"),
  ("Hij krijgt een straat naar zich vernoemd.", "Adı bir sokağa verilecek.", "Wat krijgt hij?", "Ne alacak?")),
S(("Veel sporters trainen elke dag zes uur.", "Birçok sporcu her gün altı saat antrenman yapıyor.", "Hoeveel trainen veel sporters?", "Birçok sporcu ne kadar antrenman yapıyor?"),
  ("Deniz zwom vroeger drie keer per week.", "Deniz eskiden haftada üç kez yüzerdi.", "Hoe vaak zwom Deniz vroeger?", "Deniz eskiden kaç kez yüzerdi?"),
  ("Misschien zit zij ooit bij de Spelen.", "Belki bir gün o da oyunlarda olacak.", "Waar zit Deniz misschien ooit?", "Deniz belki bir gün nerede olacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 329
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=330):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[329:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
