import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Tarım haberleri: {de boeren}, {het protest}", W("""
de boer = çiftçi
de landbouw = tarım
het boerenbedrijf = çiftlik işletmesi
het protest = protesto
demonstreren = gösteri yapmak
de trekker = traktör
de stikstof = azot
de natuur = doğa
de regels = kurallar
uitkopen = satın alıp kapatmak
"""), [
S(("Boeren protesteren in Den Haag.", "Çiftçiler Lahey'de protesto yapıyor.", "Wie protesteren er?", "Kim protesto yapıyor?"),
  ("Ze kwamen met honderden trekkers.", "Yüzlerce traktörle geldiler.", "Waarmee kwamen ze?", "Neyle geldiler?"),
  ("Morgen staan de snelwegen weer vol.", "Yarın otoyollar yine dolu olacak.", "Hoe zijn de snelwegen morgen?", "Yarın otoyollar nasıl olacak?")),
S(("De regering wil minder stikstof.", "Hükümet daha az azot istiyor.", "Wat wil de regering?", "Hükümet ne istiyor?"),
  ("Te veel stikstof was slecht voor de natuur.", "Fazla azot doğa için kötüydü.", "Waarvoor was stikstof slecht?", "Azot ne için kötüydü?"),
  ("Er komen strengere regels voor boeren.", "Çiftçiler için daha sıkı kurallar gelecek.", "Wat komt er voor boeren?", "Çiftçiler için ne gelecek?")),
S(("Veel boeren zijn bang voor hun bedrijf.", "Birçok çiftçi işletmesi için endişeli.", "Waarvoor zijn boeren bang?", "Çiftçiler neyden korkuyor?"),
  ("Hun opa begon de boerderij honderd jaar geleden.", "Dedeleri çiftliği yüz yıl önce kurdu.", "Wanneer begon de boerderij?", "Çiftlik ne zaman kuruldu?"),
  ("Sommige bedrijven worden uitgekocht.", "Bazı işletmeler satın alınıp kapatılacak.", "Wat gebeurt er met sommige bedrijven?", "Bazı işletmelere ne olacak?")),
S(("Nederland is na Amerika de grootste exporteur van voedsel.", "Hollanda, Amerika'dan sonra en büyük gıda ihracatçısı.", "Wat is Nederland?", "Hollanda ne?"),
  ("Papa geloofde dat eerst niet.", "Babam önce buna inanmadı.", "Wat geloofde papa niet?", "Babası neye inanmadı?"),
  ("Hij gaat het opzoeken.", "Bunu araştıracak.", "Wat gaat hij doen?", "Ne yapacak?")),
S(("In het dorp van dede zijn bijna alleen boeren.", "Dedenin köyünde neredeyse sadece çiftçiler var.", "Wie wonen er in het dorp?", "Köyde kimler yaşıyor?"),
  ("Dede had vroeger twintig koeien.", "Dedenin eskiden yirmi ineği vardı.", "Hoeveel koeien had dede?", "Dedenin kaç ineği vardı?"),
  ("Papa's broer neemt de boerderij over.", "Babamın kardeşi çiftliği devralacak.", "Wie neemt de boerderij over?", "Çiftliği kim devralacak?")),
S(("Er wordt gezocht naar een oplossing voor boeren en natuur.", "Çiftçiler ve doğa için bir çözüm aranıyor.", "Waarnaar wordt gezocht?", "Ne aranıyor?"),
  ("Het overleg mislukte vorige maand.", "Görüşmeler geçen ay başarısız oldu.", "Wat gebeurde er vorige maand?", "Geçen ay ne oldu?"),
  ("Na de zomer praten ze opnieuw.", "Yazdan sonra yeniden konuşacaklar.", "Wanneer praten ze opnieuw?", "Ne zaman yeniden konuşacaklar?")),
]))
B.append(("Gazetede görüş: {enerzijds}, {anderzijds}, {kortom}", W("""
de column = köşe yazısı
de columnist = köşe yazarı
enerzijds = bir yandan
anderzijds = öte yandan
daarentegen = buna karşılık
bovendien = üstelik
kortom = kısacası
volgens de schrijver = yazara göre
het standpunt = görüş, tutum
het argument = argüman
"""), [
S(("Papa leest elke zaterdag een column in de krant.", "Babam her cumartesi gazetede bir köşe yazısı okuyor.", "Wat leest papa?", "Babası ne okuyor?"),
  ("Vorige week ging de column over fietsen.", "Geçen hafta köşe yazısı bisiklet hakkındaydı.", "Waarover ging de column?", "Köşe yazısı ne hakkındaydı?"),
  ("Volgende week schrijft ze over migratie.", "Gelecek hafta göç hakkında yazacak.", "Waarover schrijft ze volgende week?", "Gelecek hafta ne hakkında yazacak?")),
S(("Enerzijds is thuiswerken fijn, anderzijds mis je je collega's.", "Bir yandan evden çalışmak güzel, öte yandan iş arkadaşlarını özlüyorsun.", "Wat is het nadeel?", "Dezavantajı ne?"),
  ("Enerzijds was het een goed plan, anderzijds was het te duur.", "Bir yandan iyi bir plandı, öte yandan çok pahalıydı.", "Wat was het probleem?", "Sorun neydi?"),
  ("We zullen beide kanten moeten bekijken.", "İki tarafa da bakmamız gerekecek.", "Wat zullen ze moeten doen?", "Ne yapmaları gerekecek?")),
S(("De auto is snel; de fiets is daarentegen gezond.", "Araba hızlı; bisiklet ise buna karşılık sağlıklı.", "Wat is de fiets daarentegen?", "Bisiklet buna karşılık ne?"),
  ("Het huis was klein; de tuin was daarentegen groot.", "Ev küçüktü; buna karşılık bahçe büyüktü.", "Hoe was de tuin?", "Bahçe nasıldı?"),
  ("De zomer wordt warm; de winter wordt daarentegen mild.", "Yaz sıcak olacak; buna karşılık kış ılıman olacak.", "Hoe wordt de winter?", "Kış nasıl olacak?")),
S(("Het is goedkoop en bovendien gezond.", "Ucuz ve üstelik sağlıklı.", "Wat is het bovendien?", "Üstelik ne?"),
  ("Hij kwam te laat en bovendien was hij zijn tas vergeten.", "Geç geldi, üstelik çantasını da unutmuştu.", "Wat was hij bovendien vergeten?", "Üstelik neyi unutmuştu?"),
  ("Het wordt duur en bovendien zal het lang duren.", "Pahalı olacak, üstelik uzun sürecek.", "Wat zal het bovendien doen?", "Üstelik ne olacak?")),
S(("Kortom: we moeten nu kiezen.", "Kısacası: şimdi seçmemiz gerekiyor.", "Wat moeten ze nu?", "Şimdi ne yapmaları gerekiyor?"),
  ("Kortom, het was een geslaagde dag.", "Kısacası, başarılı bir gündü.", "Hoe was de dag?", "Gün nasıldı?"),
  ("Kortom, het wordt een druk jaar.", "Kısacası, yoğun bir yıl olacak.", "Hoe wordt het jaar?", "Yıl nasıl olacak?")),
S(("Volgens de schrijver moeten we minder vliegen.", "Yazara göre daha az uçmalıyız.", "Wat vindt de schrijver?", "Yazar ne düşünüyor?"),
  ("Papa was het er niet mee eens.", "Babam buna katılmadı.", "Was papa het ermee eens?", "Babası buna katıldı mı?"),
  ("Hij gaat een reactie naar de krant sturen.", "Gazeteye bir yanıt gönderecek.", "Wat gaat hij sturen?", "Ne gönderecek?")),
]))
B.append(("Haberde zaman: {voorlopig}, {uiteindelijk}, {tot nu toe}", W("""
voorlopig = şimdilik
uiteindelijk = sonunda, nihayetinde
tot nu toe = şimdiye kadar
onlangs = geçenlerde
inmiddels = bu arada, artık
intussen = bu sırada
binnenkort = yakında
sindsdien = o zamandan beri
destijds = o zamanlar
"""), [
S(("De weg blijft voorlopig dicht.", "Yol şimdilik kapalı kalıyor.", "Hoe lang blijft de weg dicht?", "Yol ne kadar kapalı kalacak?"),
  ("De weg was gisteren ook al dicht.", "Yol dün de zaten kapalıydı.", "Was de weg gisteren dicht?", "Yol dün kapalı mıydı?"),
  ("Binnenkort gaat hij weer open.", "Yakında yine açılacak.", "Wanneer gaat hij weer open?", "Ne zaman yine açılacak?")),
S(("Tot nu toe zijn er drie gewonden.", "Şimdiye kadar üç yaralı var.", "Hoeveel gewonden zijn er tot nu toe?", "Şimdiye kadar kaç yaralı var?"),
  ("Onlangs gebeurde er op dezelfde plek een ongeluk.", "Geçenlerde aynı yerde bir kaza oldu.", "Wat gebeurde er onlangs?", "Geçenlerde ne oldu?"),
  ("De gemeente zal er een stoplicht plaatsen.", "Belediye oraya bir trafik lambası koyacak.", "Wat zal de gemeente plaatsen?", "Belediye ne koyacak?")),
S(("De brand is inmiddels geblust.", "Yangın artık söndürüldü.", "Hoe is het met de brand?", "Yangın ne durumda?"),
  ("Intussen werden de bewoners opgevangen in een school.", "Bu sırada sakinler bir okulda barındırıldı.", "Waar werden de bewoners opgevangen?", "Sakinler nerede barındırıldı?"),
  ("Vanavond mogen ze terug naar huis.", "Bu akşam evlerine dönebilecekler.", "Wanneer mogen ze terug?", "Ne zaman dönebilecekler?")),
S(("Uiteindelijk wint de beste.", "Sonunda en iyisi kazanır.", "Wie wint er uiteindelijk?", "Sonunda kim kazanır?"),
  ("Na lang praten kwamen ze uiteindelijk tot een akkoord.", "Uzun konuşmalardan sonra sonunda anlaşmaya vardılar.", "Wat gebeurde er uiteindelijk?", "Sonunda ne oldu?"),
  ("Uiteindelijk zal alles goedkomen.", "Sonunda her şey yoluna girecek.", "Wat zal er uiteindelijk gebeuren?", "Sonunda ne olacak?")),
S(("Destijds was er nog geen internet.", "O zamanlar henüz internet yoktu.", "Wat was er destijds niet?", "O zamanlar ne yoktu?"),
  ("Opa schreef destijds brieven naar zijn familie.", "Dede o zamanlar ailesine mektup yazardı.", "Wat schreef opa?", "Dede ne yazardı?"),
  ("Nu belt hij morgen weer met video.", "Şimdi yarın yine görüntülü arayacak.", "Hoe belt hij morgen?", "Yarın nasıl arayacak?")),
S(("Sindsdien woont het gezin in Nederland.", "O zamandan beri aile Hollanda'da yaşıyor.", "Waar woont het gezin sindsdien?", "Aile o zamandan beri nerede?"),
  ("Vijf jaar geleden kwamen ze aan op Schiphol.", "Beş yıl önce Schiphol'e vardılar.", "Waar kwamen ze aan?", "Nereye vardılar?"),
  ("Over vijf jaar is dit misschien hun echte thuis.", "Beş yıl sonra burası belki gerçek yuvaları olacak.", "Wat is het over vijf jaar?", "Beş yıl sonra burası ne olacak?")),
]))
B.append(("Haberde din: {de moskee}, {de vrijheid van godsdienst}", W("""
de godsdienst = din
het geloof = inanç
gelovig = dindar, inançlı
de moskee = cami
de kerk = kilise
de imam = imam
de dominee = papaz (Protestan)
de vrijheid van godsdienst = din özgürlüğü
de feestdag = bayram günü
respecteren = saygı duymak
"""), [
S(("In Nederland is er vrijheid van godsdienst.", "Hollanda'da din özgürlüğü var.", "Wat is er in Nederland?", "Hollanda'da ne var?"),
  ("Dat werd lang geleden in de grondwet geschreven.", "Bu uzun zaman önce anayasaya yazıldı.", "Waar werd het geschreven?", "Nereye yazıldı?"),
  ("Dat zal altijd belangrijk blijven.", "Bu her zaman önemli kalacak.", "Wat zal belangrijk blijven?", "Ne önemli kalacak?")),
S(("In onze wijk staan een moskee en een kerk naast elkaar.", "Mahallemizde bir cami ve bir kilise yan yana duruyor.", "Wat staat er naast elkaar?", "Yan yana ne duruyor?"),
  ("De imam en de dominee organiseerden samen een buurtfeest.", "İmam ve papaz birlikte bir mahalle şenliği düzenledi.", "Wat organiseerden ze?", "Ne düzenlediler?"),
  ("Volgend jaar doen ze het weer.", "Seneye yine yapacaklar.", "Wanneer doen ze het weer?", "Ne zaman yine yapacaklar?")),
S(("Steeds minder Nederlanders gaan naar de kerk.", "Giderek daha az Hollandalı kiliseye gidiyor.", "Wie gaan steeds minder naar de kerk?", "Kim kiliseye daha az gidiyor?"),
  ("Vroeger ging bijna iedereen op zondag.", "Eskiden neredeyse herkes pazar günü giderdi.", "Wanneer ging iedereen vroeger?", "Eskiden herkes ne zaman giderdi?"),
  ("Sommige kerken worden een bibliotheek of een winkel.", "Bazı kiliseler kütüphane ya da dükkân olacak.", "Wat worden sommige kerken?", "Bazı kiliseler ne olacak?")),
S(("Henk is niet gelovig, maar hij respecteert ieders geloof.", "Henk dindar değil ama herkesin inancına saygı duyuyor.", "Wat respecteert Henk?", "Henk neye saygı duyuyor?"),
  ("Hij vroeg papa veel over de ramadan.", "Babama ramazan hakkında çok şey sordu.", "Waarover vroeg hij?", "Ne hakkında sordu?"),
  ("Hij komt dit jaar weer naar het Suikerfeest.", "Bu yıl yine Ramazan Bayramı'na gelecek.", "Waarnaar komt hij?", "Neye gelecek?")),
S(("Op de radio is er een debat over geloof en school.", "Radyoda inanç ve okul hakkında bir tartışma var.", "Waarover is het debat?", "Tartışma ne hakkında?"),
  ("Een moeder zei dat haar dochter een hoofddoek mocht dragen.", "Bir anne kızının başörtüsü takabildiğini söyledi.", "Wat mocht de dochter?", "Kız ne yapabiliyordu?"),
  ("De school zal de regels uitleggen.", "Okul kuralları açıklayacak.", "Wat zal de school uitleggen?", "Okul neyi açıklayacak?")),
S(("Mensen met een ander geloof kunnen goede buren zijn.", "Farklı inançtan insanlar iyi komşu olabilir.", "Wat kunnen ze zijn?", "Ne olabilirler?"),
  ("Toen dede ziek was, bad Henks vrouw voor hem.", "Dede hastayken Henk'in karısı onun için dua etti.", "Wat deed Henks vrouw?", "Henk'in karısı ne yaptı?"),
  ("Dat zal papa nooit vergeten.", "Babam bunu asla unutmayacak.", "Wat zal papa nooit vergeten?", "Babası neyi asla unutmayacak?")),
]))
B.append(("Kültür haberleri: {de voorstelling}, {uitverkocht}", W("""
de voorstelling = gösteri, oyun
het theater = tiyatro
het museum = müze
de première = gala, ilk gösterim
uitverkocht = tükenmiş (bilet)
de recensie = eleştiri yazısı
het publiek = seyirci
de kunstenaar = sanatçı
het kaartje = bilet
de sterren = yıldızlar (puan)
"""), [
S(("De voorstelling is helemaal uitverkocht.", "Gösterinin biletleri tamamen tükendi.", "Hoe is de voorstelling?", "Gösteri ne durumda?"),
  ("Elif kocht de kaartjes drie maanden geleden.", "Elif biletleri üç ay önce aldı.", "Wanneer kocht Elif de kaartjes?", "Elif biletleri ne zaman aldı?"),
  ("Zaterdag gaan ze samen naar het theater.", "Cumartesi birlikte tiyatroya gidecekler.", "Waar gaan ze zaterdag naartoe?", "Cumartesi nereye gidecekler?")),
S(("De krant geeft de film vier sterren.", "Gazete filme dört yıldız veriyor.", "Hoeveel sterren geeft de krant?", "Gazete kaç yıldız veriyor?"),
  ("De recensie was heel positief.", "Eleştiri çok olumluydu.", "Hoe was de recensie?", "Eleştiri nasıldı?"),
  ("We gaan hem volgende week zien.", "Gelecek hafta onu izleyeceğiz.", "Wanneer gaan ze de film zien?", "Filmi ne zaman izleyecekler?")),
S(("In het museum is een nieuwe tentoonstelling over Turkije.", "Müzede Türkiye hakkında yeni bir sergi var.", "Waarover is de tentoonstelling?", "Sergi ne hakkında?"),
  ("Op de opening waren veel Turkse families.", "Açılışta birçok Türk ailesi vardı.", "Wie waren er op de opening?", "Açılışta kim vardı?"),
  ("Deniz' klas gaat er volgende maand naartoe.", "Deniz'in sınıfı gelecek ay oraya gidecek.", "Wie gaat er naartoe?", "Oraya kim gidecek?")),
S(("Het publiek geeft een staande ovatie.", "Seyirci ayakta alkışlıyor.", "Wat doet het publiek?", "Seyirci ne yapıyor?"),
  ("Na de première kwamen de acteurs naar buiten.", "Galadan sonra oyuncular dışarı çıktı.", "Wie kwamen er naar buiten?", "Dışarı kim çıktı?"),
  ("De voorstelling gaat door het hele land touren.", "Gösteri bütün ülkede turneye çıkacak.", "Wat gaat de voorstelling doen?", "Gösteri ne yapacak?")),
S(("De kunstenaar maakt beelden van oud plastic.", "Sanatçı eski plastikten heykeller yapıyor.", "Waarvan maakt de kunstenaar beelden?", "Sanatçı heykelleri neyden yapıyor?"),
  ("Hij was vroeger vuilnisman.", "Eskiden çöpçüydü.", "Wat was hij vroeger?", "Eskiden ne işi yapardı?"),
  ("Zijn werk komt in een groot museum te staan.", "Eserleri büyük bir müzede sergilenecek.", "Waar komt zijn werk te staan?", "Eserleri nerede sergilenecek?")),
S(("Met een museumkaart ga je gratis naar veel musea.", "Müze kartıyla birçok müzeye bedava gidersin.", "Waarmee ga je gratis?", "Neyle bedava gidersin?"),
  ("Vorig jaar bezochten we tien musea.", "Geçen yıl on müze gezdik.", "Hoeveel musea bezochten ze?", "Kaç müze gezdiler?"),
  ("Dit jaar willen we het Rijksmuseum zien.", "Bu yıl Rijksmuseum'u görmek istiyoruz.", "Wat willen ze dit jaar zien?", "Bu yıl neyi görmek istiyorlar?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 334
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=335):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[334:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
