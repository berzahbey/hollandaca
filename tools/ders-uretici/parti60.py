import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("İş ve hastalık: {zich ziek melden}, {thuiswerken}", W("""
zich ziek melden = hastalık bildirmek
zich beter melden = iyileştiğini bildirmek
het verzuim = devamsızlık
thuiswerken = evden çalışmak
de videovergadering = görüntülü toplantı
de bedrijfsarts = işyeri hekimi
overwerkt = aşırı yorgun (çok çalışmaktan)
de burn-out = tükenmişlik
de balans = denge
"""), [
S(("Papa meldt zich vandaag ziek.", "Babam bugün hastalık bildiriyor.", "Wat doet papa vandaag?", "Babası bugün ne yapıyor?"),
  ("Hij belde om acht uur naar Willem.", "Saat sekizde Willem'i aradı.", "Wie belde hij?", "Kimi aradı?"),
  ("Over twee dagen meldt hij zich weer beter.", "İki gün sonra iyileştiğini bildirecek.", "Wanneer meldt hij zich beter?", "Ne zaman iyileştiğini bildirecek?")),
S(("Op woensdag werk ik thuis.", "Çarşambaları evden çalışıyorum.", "Wanneer werkt papa thuis?", "Babası ne zaman evden çalışıyor?"),
  ("Voor corona werkte niemand thuis.", "Koronadan önce kimse evden çalışmazdı.", "Wie werkte voor corona thuis?", "Koronadan önce kim evden çalışırdı?"),
  ("Misschien ga ik straks twee dagen thuiswerken.", "Belki ileride iki gün evden çalışacağım.", "Hoeveel dagen gaat hij misschien thuiswerken?", "Belki kaç gün evden çalışacak?")),
S(("Can loopt door de videovergadering heen.", "Can görüntülü toplantının ortasından geçiyor.", "Wat doet Can?", "Can ne yapıyor?"),
  ("Iedereen zag hem in zijn pyjama.", "Herkes onu pijamasıyla gördü.", "Wat zag iedereen?", "Herkes ne gördü?"),
  ("Vanaf nu doet papa de deur op slot.", "Bundan sonra babam kapıyı kilitleyecek.", "Wat doet papa vanaf nu?", "Babası bundan sonra ne yapacak?")),
S(("Sophie is overwerkt.", "Sophie aşırı yorgun.", "Hoe is Sophie?", "Sophie nasıl?"),
  ("Ze werkte maandenlang elke avond door.", "Aylarca her akşam çalışmaya devam etti.", "Wat deed ze maandenlang?", "Aylarca ne yaptı?"),
  ("Ze gaat met de bedrijfsarts praten.", "İşyeri hekimiyle konuşacak.", "Met wie gaat ze praten?", "Kiminle konuşacak?")),
S(("Een burn-out kan maanden duren.", "Tükenmişlik aylarca sürebilir.", "Hoe lang kan een burn-out duren?", "Tükenmişlik ne kadar sürebilir?"),
  ("Een collega van mama zat een half jaar thuis.", "Annemin bir iş arkadaşı yarım yıl evde kaldı.", "Hoe lang zat de collega thuis?", "İş arkadaşı ne kadar evde kaldı?"),
  ("Ze begint volgende maand weer met een paar uur.", "Gelecek ay birkaç saatle yeniden başlayacak.", "Hoe begint ze weer?", "Nasıl yeniden başlayacak?")),
S(("Werk en privé moeten in balans zijn.", "İş ve özel hayat dengede olmalı.", "Wat moet in balans zijn?", "Ne dengede olmalı?"),
  ("Papa nam zijn laptop altijd mee op vakantie.", "Babam dizüstüsünü hep tatile götürürdü.", "Wat nam papa mee?", "Babası ne götürürdü?"),
  ("Deze zomer laat hij hem thuis.", "Bu yaz onu evde bırakacak.", "Wat doet hij deze zomer?", "Bu yaz ne yapacak?")),
]))
B.append(("İşte ramazan: {vasten}, {iftar}", W("""
vasten = oruç tutmak
de ramadan = ramazan
het vasten = oruç
de iftar = iftar
de suikerfeest = Ramazan Bayramı
uitleggen = açıklamak
rekening houden met = göz önünde bulundurmak
de vrije dag = izin günü
respect = saygı
"""), [
S(("Papa vast tijdens de ramadan.", "Babam ramazanda oruç tutuyor.", "Wat doet papa tijdens de ramadan?", "Babası ramazanda ne yapıyor?"),
  ("Vorig jaar viel de ramadan in de zomer.", "Geçen yıl ramazan yaza denk geldi.", "Wanneer viel de ramadan vorig jaar?", "Geçen yıl ramazan ne zamana denk geldi?"),
  ("Over een paar jaar valt hij in de winter.", "Birkaç yıl sonra kışa denk gelecek.", "Wanneer valt hij over een paar jaar?", "Birkaç yıl sonra ne zamana denk gelecek?")),
S(("Mijn collega's vragen waarom ik niet eet.", "İş arkadaşlarım neden yemediğimi soruyor.", "Wat vragen de collega's?", "İş arkadaşları ne soruyor?"),
  ("Papa legde uit wat vasten betekent.", "Babam orucun ne demek olduğunu anlattı.", "Wat legde papa uit?", "Babası neyi anlattı?"),
  ("Volgend jaar zal niemand het meer vragen.", "Seneye artık kimse sormayacak.", "Wat gebeurt er volgend jaar?", "Seneye ne olacak?")),
S(("Willem houdt rekening met mensen die vasten.", "Willem oruç tutanları göz önünde bulunduruyor.", "Met wie houdt Willem rekening?", "Willem kimi göz önünde bulunduruyor?"),
  ("Hij verzette de lunchvergadering naar de ochtend.", "Öğle toplantısını sabaha aldı.", "Wat verzette hij?", "Neyi değiştirdi?"),
  ("Op het Suikerfeest neemt papa een vrije dag.", "Ramazan Bayramı'nda babam izin alacak.", "Wanneer neemt papa een vrije dag?", "Babası ne zaman izin alacak?")),
S(("We nodigen het team uit voor een iftar.", "Ekibi iftara davet ediyoruz.", "Waarvoor nodigen ze het team uit?", "Ekibi neye davet ediyorlar?"),
  ("Mama kookte de hele dag.", "Annem bütün gün yemek yaptı.", "Wat deed mama de hele dag?", "Annesi bütün gün ne yaptı?"),
  ("Bram neemt een taart mee.", "Bram bir pasta getirecek.", "Wat neemt Bram mee?", "Bram ne getirecek?")),
S(("Sophie wil een dag meevasten.", "Sophie bir gün oruç tutmak istiyor.", "Wat wil Sophie?", "Sophie ne istiyor?"),
  ("Om drie uur had ze al vreselijke honger.", "Saat üçte şimdiden korkunç acıkmıştı.", "Hoe voelde ze zich om drie uur?", "Saat üçte nasıldı?"),
  ("Ze zal nooit meer zeggen dat het makkelijk is.", "Bir daha asla kolay olduğunu söylemeyecek.", "Wat zal ze nooit meer zeggen?", "Bir daha neyi söylemeyecek?")),
S(("Respect gaat twee kanten op.", "Saygı iki yönlüdür.", "Hoe gaat respect?", "Saygı nasıldır?"),
  ("Papa at nooit voor hun ogen, maar hij vond het ook niet erg als zij aten.", "Babam onların gözü önünde yemezdi ama onların yemesini de dert etmezdi.", "Wat vond papa niet erg?", "Babası neyi dert etmezdi?"),
  ("Zo blijft het gezellig op het werk.", "Böylece işte hava güzel kalacak.", "Hoe blijft het op het werk?", "İşte hava nasıl kalacak?")),
]))
B.append(("Gerçek dışı: {als ik ... was}, {zou}", W("""
als ik rijk was = zengin olsaydım
zou = -ardı, -erdi
zouden = -ardık, -lardı
stel dat = diyelim ki
in jouw plaats = senin yerinde
de wens = dilek
dromen = hayal kurmak
als ik jou was = senin yerinde olsaydım
"""), [
S(("Als ik rijk was, zou ik een huis aan zee kopen.", "Zengin olsaydım deniz kenarında bir ev alırdım.", "Wat zou papa doen als hij rijk was?", "Babası zengin olsaydı ne yapardı?"),
  ("Als ik toen had geweten hoe koud het hier is, was ik in Turkije gebleven.", "Burasının ne kadar soğuk olduğunu o zaman bilseydim Türkiye'de kalırdım.", "Wat zou papa gedaan hebben?", "Babası ne yapardı?"),
  ("Maar ik zou het toch weer doen.", "Ama yine de tekrar yapardım.", "Zou hij het weer doen?", "Yine yapar mıydı?")),
S(("Als ik jou was, zou ik het doen.", "Senin yerinde olsam yapardım.", "Wat zegt mama?", "Annesi ne diyor?"),
  ("In jouw plaats had ik direct ja gezegd.", "Senin yerinde olsam hemen evet derdim.", "Wat had mama gedaan?", "Annesi ne yapardı?"),
  ("Dan zul je er later geen spijt van hebben.", "O zaman sonra pişman olmayacaksın.", "Waarvan zul je geen spijt hebben?", "Neye pişman olmayacaksın?")),
S(("Stel dat je de loterij wint.", "Diyelim ki piyangoyu kazandın.", "Wat moet je je voorstellen?", "Ne hayal etmelisin?"),
  ("Henk won ooit honderd euro.", "Henk bir zamanlar yüz avro kazandı.", "Wat won Henk ooit?", "Henk bir zamanlar ne kazandı?"),
  ("Wat zou je met het geld doen?", "Parayla ne yapardın?", "Wat vraagt Deniz?", "Deniz ne soruyor?")),
S(("Ik zou graag meer tijd hebben.", "Daha çok vaktim olmasını isterdim.", "Wat zou mama graag hebben?", "Annesi neyi isterdi?"),
  ("Vroeger dacht ik dat ik later veel tijd zou hebben.", "Eskiden ileride çok vaktim olacağını düşünürdüm.", "Wat dacht mama vroeger?", "Annesi eskiden ne düşünürdü?"),
  ("Na mijn opleiding zal het rustiger worden.", "Eğitimimden sonra daha sakin olacak.", "Wanneer wordt het rustiger?", "Ne zaman daha sakin olacak?")),
S(("Als het niet regende, zouden we gaan fietsen.", "Yağmur yağmasaydı bisiklete binerdik.", "Wat zouden ze doen?", "Ne yaparlardı?"),
  ("Als we eerder vertrokken waren, hadden we de trein gehaald.", "Daha erken çıksaydık treni yakalardık.", "Wat hadden ze gehaald?", "Neyi yakalardılar?"),
  ("Morgen vertrekken we een kwartier eerder.", "Yarın on beş dakika erken çıkacağız.", "Wanneer vertrekken ze morgen?", "Yarın ne zaman çıkacaklar?")),
S(("Iedereen heeft wel een wens.", "Herkesin bir dileği vardır.", "Wat heeft iedereen?", "Herkesin neyi vardır?"),
  ("Can wenste een hond, maar in ons huurhuis mag dat niet.", "Can bir köpek diledi ama kiralık evimizde buna izin yok.", "Wat wenste Can?", "Can ne diledi?"),
  ("Misschien krijgt hij ooit een vis.", "Belki bir gün bir balığı olur.", "Wat krijgt hij misschien?", "Belki neyi olacak?")),
]))
B.append(("Karşıtlık: {hoewel}, {ondanks}, {tenzij}", W("""
hoewel = -e rağmen, gerçi
ondanks = -e rağmen (isimle)
toch = yine de
tenzij = -medikçe, meğer ki
zelfs als = -se bile
in plaats van = yerine
behalve = hariç
terwijl = oysa, -iken
"""), [
S(("Hoewel het regent, gaat papa fietsen.", "Yağmur yağmasına rağmen babam bisiklete biniyor.", "Wat doet papa hoewel het regent?", "Babası yağmura rağmen ne yapıyor?"),
  ("Hoewel hij moe was, hielp hij Henk.", "Yorgun olmasına rağmen Henk'e yardım etti.", "Wat deed hij hoewel hij moe was?", "Yorgun olmasına rağmen ne yaptı?"),
  ("Hoewel het duur is, gaan we op vakantie.", "Pahalı olmasına rağmen tatile gideceğiz.", "Wat doen ze hoewel het duur is?", "Pahalı olmasına rağmen ne yapacaklar?")),
S(("Ondanks de regen gaat papa fietsen.", "Yağmura rağmen babam bisiklete biniyor.", "Wat doet papa ondanks de regen?", "Babası yağmura rağmen ne yapıyor?"),
  ("Ondanks de file kwamen we op tijd.", "Trafik sıkışıklığına rağmen zamanında geldik.", "Kwamen ze op tijd?", "Zamanında geldiler mi?"),
  ("Ondanks alles zal het goedkomen.", "Her şeye rağmen düzelecek.", "Wat zal goedkomen?", "Ne düzelecek?")),
S(("Het is koud, maar toch zwemt Henk in zee.", "Hava soğuk ama Henk yine de denizde yüzüyor.", "Wat doet Henk toch?", "Henk yine de ne yapıyor?"),
  ("Ze had geen zin, maar ze ging toch.", "Canı istemiyordu ama yine de gitti.", "Ging ze?", "Gitti mi?"),
  ("Ik ben bang, maar ik doe het toch.", "Korkuyorum ama yine de yapacağım.", "Doet ze het?", "Yapacak mı?")),
S(("We gaan naar het strand, tenzij het regent.", "Yağmur yağmazsa plaja gidiyoruz.", "Wanneer gaan ze niet?", "Ne zaman gitmiyorlar?"),
  ("Ik kom niet, tenzij je me nodig hebt, zei opa.", "Bana ihtiyacın olmadıkça gelmem, dedi dede.", "Wat zei opa?", "Dede ne dedi?"),
  ("Ik bel je morgen, tenzij ik het vergeet.", "Unutmazsam yarın seni ararım.", "Wanneer belt ze niet?", "Ne zaman aramayacak?")),
S(("Iedereen komt, behalve Bram.", "Bram hariç herkes geliyor.", "Wie komt er niet?", "Kim gelmiyor?"),
  ("In plaats van de auto namen we de trein.", "Araba yerine treni aldık.", "Wat namen ze?", "Neye bindiler?"),
  ("Zelfs als het sneeuwt, gaat de school open.", "Kar yağsa bile okul açık olacak.", "Gaat de school open als het sneeuwt?", "Kar yağarsa okul açılacak mı?")),
S(("Deniz leest, terwijl Can tv kijkt.", "Can televizyon izlerken Deniz okuyor.", "Wat doet Deniz?", "Deniz ne yapıyor?"),
  ("Hij zei dat hij klaar was, terwijl hij nog niets had gedaan.", "Henüz hiçbir şey yapmamışken bittiğini söyledi.", "Was hij klaar?", "Bitirmiş miydi?"),
  ("Terwijl jij kookt, zal ik de tafel dekken.", "Sen yemek yaparken ben sofrayı kuracağım.", "Wat zal hij doen?", "O ne yapacak?")),
]))
B.append(("Seçim: {stemmen}, {de gemeenteraad}", W("""
stemmen = oy vermek
de stempas = oy pusulası kartı
het stembureau = sandık yeri
de gemeenteraad = belediye meclisi
de kandidaat = aday
de partij = parti
het stemrecht = oy hakkı
de uitslag = sonuç
de opkomst = katılım oranı
"""), [
S(("Mama mag voor het eerst stemmen.", "Annem ilk kez oy verebiliyor.", "Wat mag mama?", "Annesi ne yapabiliyor?"),
  ("Ze kreeg vorige week haar stempas.", "Geçen hafta oy kartını aldı.", "Wat kreeg ze?", "Ne aldı?"),
  ("Woensdag gaat ze naar het stembureau.", "Çarşamba sandığa gidecek.", "Waar gaat ze woensdag naartoe?", "Çarşamba nereye gidecek?")),
S(("Na vijf jaar heb je stemrecht voor de gemeenteraad.", "Beş yıl sonra belediye meclisi için oy hakkın olur.", "Wanneer heb je stemrecht?", "Ne zaman oy hakkın olur?"),
  ("Papa wist dat niet eens.", "Babam bunu bilmiyordu bile.", "Wat wist papa niet?", "Babası neyi bilmiyordu?"),
  ("Hij gaat ook stemmen.", "O da oy verecek.", "Wat gaat papa doen?", "Babası ne yapacak?")),
S(("Op welke partij stem jij?", "Hangi partiye oy veriyorsun?", "Wat vraagt Henk?", "Henk ne soruyor?"),
  ("In Nederland vraag je dat eigenlijk niet.", "Hollanda'da aslında bunu sormazsın.", "Wat vraag je eigenlijk niet?", "Aslında neyi sormazsın?"),
  ("Dat houd ik voor mezelf, lacht mama.", "Onu kendime saklayacağım, diye gülüyor annem.", "Wat doet mama?", "Annesi ne yapıyor?")),
S(("Er is een kandidaat uit onze wijk.", "Bizim mahalleden bir aday var.", "Waar komt de kandidaat vandaan?", "Aday nereli?"),
  ("Ze kwam langs met een folder.", "Bir broşürle uğradı.", "Waarmee kwam ze langs?", "Neyle uğradı?"),
  ("Ze wil meer speelplekken in de buurt maken.", "Mahallede daha çok oyun alanı yapmak istiyor.", "Wat wil ze maken?", "Ne yapmak istiyor?")),
S(("Het stembureau is in de school van Can.", "Sandık Can'ın okulunda.", "Waar is het stembureau?", "Sandık nerede?"),
  ("Can mocht mee het stemhokje in.", "Can oy kabinine birlikte girebildi.", "Waar mocht Can mee naartoe?", "Can nereye girebildi?"),
  ("Hij zegt dat hij later ook gaat stemmen.", "İleride o da oy vereceğini söylüyor.", "Wat gaat Can later doen?", "Can ileride ne yapacak?")),
S(("De uitslag komt vanavond op tv.", "Sonuç bu akşam televizyonda.", "Wanneer komt de uitslag?", "Sonuç ne zaman çıkacak?"),
  ("De opkomst was laag, maar in onze wijk hoger dan vorige keer.", "Katılım düşüktü ama mahallemizde geçen seferkinden yüksekti.", "Hoe was de opkomst?", "Katılım nasıldı?"),
  ("Over vier jaar stemmen we weer.", "Dört yıl sonra yine oy vereceğiz.", "Wanneer stemmen ze weer?", "Ne zaman yine oy verecekler?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 309
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=310):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[309:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
