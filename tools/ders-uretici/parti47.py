import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Gelecek: {zal} mı {gaan} mı?", W("""
ik zal = -eceğim (söz, kesin niyet)
jij zult / je zal = -eceksin
het zal wel = herhalde öyledir
beloven = söz vermek
de belofte = söz
ik ga = -eceğim (plan, yakın gelecek)
waarschijnlijk = muhtemelen
vast = kesin, mutlaka
"""), [
S(("Ik beloof het.", "Söz veriyorum.", "Wat doet Can?", "Can ne yapıyor?"),
  ("Ik had het beloofd.", "Söz vermiştim.", "Wat had Can gedaan?", "Can ne yapmıştı?"),
  ("Ik zal mijn kamer opruimen, echt waar.", "Odamı toplayacağım, gerçekten.", "Wat zal Can doen?", "Can ne yapacak?")),
S(("Mama helpt me met mijn huiswerk.", "Annem ödevimde bana yardım ediyor.", "Wie helpt Deniz?", "Deniz'e kim yardım ediyor?"),
  ("Mama hielp me gisteren ook.", "Annem dün de yardım etti.", "Wanneer hielp mama ook?", "Annesi ne zaman da yardım etti?"),
  ("Ik zal je straks helpen, schat.", "Birazdan sana yardım edeceğim, canım.", "Wat zegt mama?", "Annesi ne diyor?")),
S(("Het regent al de hele dag.", "Bütün gündür yağmur yağıyor.", "Hoe lang regent het al?", "Ne zamandır yağmur yağıyor?"),
  ("Het regende gisteren ook.", "Dün de yağdı.", "Regende het gisteren?", "Dün yağmur yağdı mı?"),
  ("Het zal morgen wel weer regenen.", "Herhalde yarın yine yağacak.", "Wat denkt papa over morgen?", "Babası yarın için ne düşünüyor?")),
S(("Papa is nog niet thuis.", "Babam henüz evde değil.", "Is papa thuis?", "Babası evde mi?"),
  ("Hij stond gisteren ook in de file.", "Dün de trafikteydi.", "Waar stond hij gisteren?", "Dün neredeydi?"),
  ("Hij zal wel in de file staan.", "Herhalde trafikte.", "Waar is papa waarschijnlijk?", "Babası muhtemelen nerede?")),
S(("We gaan zaterdag naar de dierentuin.", "Cumartesi hayvanat bahçesine gidiyoruz.", "Waar gaan ze zaterdag heen?", "Cumartesi nereye gidiyorlar?"),
  ("We gingen vorig jaar ook.", "Geçen yıl da gittik.", "Wanneer gingen ze ook?", "Ne zaman da gittiler?"),
  ("Je zult de olifanten zien!", "Filleri göreceksin!", "Wat zal Can zien?", "Can ne görecek?")),
S(("Ik vergeet het niet.", "Unutmuyorum.", "Wat zegt Deniz?", "Deniz ne diyor?"),
  ("Ik vergat het bijna.", "Neredeyse unutuyordum.", "Wat gebeurde er bijna?", "Neredeyse ne oluyordu?"),
  ("Ik zal het nooit vergeten.", "Onu asla unutmayacağım.", "Wat zal Deniz nooit doen?", "Deniz neyi asla yapmayacak?")),
]))
B.append(("Bağlamak: {maar} ve {omdat}", W("""
maar = ama, fakat
omdat = çünkü (fiil sona gider)
want = çünkü (sıra değişmez)
dus = yani, bu yüzden
toch = yine de
eigenlijk = aslında
"""), [
S(("Ik wil buiten spelen, maar het regent.", "Dışarıda oynamak istiyorum ama yağmur yağıyor.", "Waarom speelt Can niet buiten?", "Can neden dışarıda oynamıyor?"),
  ("Ik wilde buiten spelen, maar het regende.", "Dışarıda oynamak istedim ama yağmur yağıyordu.", "Wat wilde Can?", "Can ne istedi?"),
  ("Ik ga morgen buiten spelen, als het droog is.", "Yarın hava kuru olursa dışarıda oynayacağım.", "Wanneer gaat Can buiten spelen?", "Can ne zaman dışarıda oynayacak?")),
S(("Deniz is moe, omdat ze laat naar bed ging.", "Deniz yorgun, çünkü geç yattı.", "Waarom is Deniz moe?", "Deniz neden yorgun?"),
  ("Ze was moe, omdat ze slecht had geslapen.", "Yorgundu, çünkü kötü uyumuştu.", "Waarom was ze moe?", "Neden yorgundu?"),
  ("Vanavond gaat ze vroeg slapen, omdat ze morgen een toets heeft.", "Bu akşam erken yatacak, çünkü yarın sınavı var.", "Waarom gaat ze vroeg slapen?", "Neden erken yatacak?")),
S(("Ik neem een jas mee, want het is koud.", "Mont alıyorum, çünkü hava soğuk.", "Waarom neemt hij een jas mee?", "Neden mont alıyor?"),
  ("Ik nam een jas mee, want het was koud.", "Mont aldım, çünkü hava soğuktu.", "Waarom nam hij een jas mee?", "Neden mont aldı?"),
  ("Ik neem morgen een paraplu mee, want het gaat regenen.", "Yarın şemsiye alacağım, çünkü yağmur yağacak.", "Wat neemt hij morgen mee?", "Yarın ne alacak?")),
S(("Het is laat, dus we gaan naar huis.", "Geç oldu, yani eve gidiyoruz.", "Waarom gaan ze naar huis?", "Neden eve gidiyorlar?"),
  ("Het was laat, dus we gingen naar huis.", "Geç olmuştu, bu yüzden eve gittik.", "Wat deden ze?", "Ne yaptılar?"),
  ("Het wordt laat, dus we gaan zo naar huis.", "Geç oluyor, yani birazdan eve gideceğiz.", "Wanneer gaan ze naar huis?", "Ne zaman eve gidecekler?")),
S(("Ik ben moe, maar ik ga toch mee.", "Yorgunum ama yine de geliyorum.", "Gaat hij mee?", "Geliyor mu?"),
  ("Hij was ziek, maar hij ging toch naar school.", "Hastaydı ama yine de okula gitti.", "Ging hij naar school?", "Okula gitti mi?"),
  ("Het wordt koud, maar we gaan toch zwemmen.", "Hava soğuyacak ama yine de yüzmeye gideceğiz.", "Gaan ze zwemmen?", "Yüzmeye gidecekler mi?")),
S(("Eigenlijk vind ik spinazie wel lekker.", "Aslında ıspanağı seviyorum.", "Wat vindt Can eigenlijk lekker?", "Can aslında neyi seviyor?"),
  ("Eigenlijk wilde ik thuis blijven.", "Aslında evde kalmak istiyordum.", "Wat wilde Deniz eigenlijk?", "Deniz aslında ne istiyordu?"),
  ("Eigenlijk ga ik liever morgen.", "Aslında yarın gitmeyi tercih ederim.", "Wanneer gaat hij liever?", "Ne zaman gitmeyi tercih eder?")),
]))
B.append(("{Als}, {toen}, {wanneer}", W("""
als = -ince, -se (şimdi, gelecek, her zaman)
toen = -dığında (geçmişte bir kez)
wanneer = ne zaman? ; -dığında
vroeger = eskiden
elke keer = her seferinde
"""), [
S(("Als het regent, blijven we binnen.", "Yağmur yağınca içeride kalıyoruz.", "Wat doen ze als het regent?", "Yağmur yağınca ne yapıyorlar?"),
  ("Toen het regende, bleven we binnen.", "Yağmur yağdığında içeride kaldık.", "Wat deden ze toen het regende?", "Yağmur yağdığında ne yaptılar?"),
  ("Als het morgen regent, gaan we naar de bioscoop.", "Yarın yağmur yağarsa sinemaya gideceğiz.", "Wat doen ze als het morgen regent?", "Yarın yağmur yağarsa ne yapacaklar?")),
S(("Als ik thuiskom, eet ik eerst iets.", "Eve gelince önce bir şey yiyorum.", "Wat doet Deniz als ze thuiskomt?", "Deniz eve gelince ne yapıyor?"),
  ("Toen ik thuiskwam, was niemand thuis.", "Eve geldiğimde kimse evde değildi.", "Wie was er thuis?", "Evde kim vardı?"),
  ("Als ik straks thuiskom, bel ik oma.", "Birazdan eve gelince anneanneyi arayacağım.", "Wat doet ze als ze thuiskomt?", "Eve gelince ne yapacak?")),
S(("Wanneer gaan we naar opa?", "Dedeye ne zaman gidiyoruz?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Toen we bij opa waren, gingen we vissen.", "Dedede olduğumuzda balık tutmaya gittik.", "Wat deden ze bij opa?", "Dedede ne yaptılar?"),
  ("Als we bij opa zijn, gaan we weer vissen.", "Dedeye gidince yine balık tutacağız.", "Wat doen ze bij opa?", "Dedede ne yapacaklar?")),
S(("Elke keer als ik zing, lacht Can.", "Her şarkı söylediğimde Can gülüyor.", "Wat doet Can als Deniz zingt?", "Deniz şarkı söyleyince Can ne yapıyor?"),
  ("Vroeger, als papa zong, moest ik huilen.", "Eskiden babam şarkı söyleyince ağlardım.", "Wat gebeurde er vroeger?", "Eskiden ne olurdu?"),
  ("Als ik later groot ben, word ik zangeres.", "İleride büyüyünce şarkıcı olacağım.", "Wat wordt Deniz later?", "Deniz ileride ne olacak?")),
S(("Als je wilt, mag je mee.", "İstersen gelebilirsin.", "Mag Can mee?", "Can gelebilir mi?"),
  ("Toen ik klein was, mocht ik nooit mee.", "Küçükken hiç gelemezdim.", "Mocht hij vroeger mee?", "Eskiden gelebilir miydi?"),
  ("Als je klaar bent, gaan we.", "Hazır olunca gidiyoruz.", "Wanneer gaan ze?", "Ne zaman gidecekler?")),
S(("Wanneer ben je jarig?", "Doğum günün ne zaman?", "Wat vraagt Sanne?", "Sanne ne soruyor?"),
  ("Toen ik jarig was, kreeg ik een fiets.", "Doğum günümde bir bisiklet aldım.", "Wat kreeg hij toen hij jarig was?", "Doğum gününde ne aldı?"),
  ("Als jij jarig bent, kom ik op je feest.", "Senin doğum gününde partine geleceğim.", "Wat doet Can als Sanne jarig is?", "Sanne'nin doğum gününde Can ne yapacak?")),
]))
B.append(("{Ik denk dat} ..., {ik weet dat} ...", W("""
ik denk dat = bence, sanırım ki
ik weet dat = biliyorum ki
hij zegt dat = diyor ki
ik hoop dat = umarım ki
ik vind dat = bence (fikir)
ik weet niet of = ... mı bilmiyorum
"""), [
S(("Ik denk dat het gaat regenen.", "Bence yağmur yağacak.", "Wat denkt Deniz?", "Deniz ne düşünüyor?"),
  ("Ik dacht dat het droog zou blijven.", "Kuru kalacağını sanmıştım.", "Wat dacht ze?", "Ne sanmıştı?"),
  ("Ik denk dat het morgen mooi weer wordt.", "Bence yarın hava güzel olacak.", "Wat denkt ze over morgen?", "Yarın için ne düşünüyor?")),
S(("Ik weet dat je het kunt.", "Yapabileceğini biliyorum.", "Wat weet papa?", "Babası ne biliyor?"),
  ("Ik wist dat je het kon.", "Yapabileceğini biliyordum.", "Wat wist papa?", "Babası ne biliyordu?"),
  ("Ik weet zeker dat het morgen lukt.", "Yarın olacağından eminim.", "Wat weet papa zeker?", "Babası neyden emin?")),
S(("Juf zegt dat we buiten mogen spelen.", "Öğretmen dışarıda oynayabileceğimizi söylüyor.", "Wat zegt juf?", "Öğretmen ne diyor?"),
  ("Juf zei dat we stil moesten zijn.", "Öğretmen sessiz olmamız gerektiğini söyledi.", "Wat zei juf?", "Öğretmen ne dedi?"),
  ("Juf zegt morgen vast dat we een toets hebben.", "Öğretmen yarın kesin sınav olduğunu söyleyecek.", "Wat zegt juf morgen?", "Öğretmen yarın ne diyecek?")),
S(("Ik hoop dat oma snel beter wordt.", "Umarım anneanne çabuk iyileşir.", "Wat hoopt Can?", "Can ne umuyor?"),
  ("Ik hoopte dat ze zou komen.", "Geleceğini umuyordum.", "Wat hoopte hij?", "Ne umuyordu?"),
  ("Ik hoop dat ze volgende week komt.", "Umarım gelecek hafta gelir.", "Wanneer hoopt hij dat ze komt?", "Ne zaman gelmesini umuyor?")),
S(("Ik vind dat iedereen mag meedoen.", "Bence herkes katılabilmeli.", "Wat vindt Deniz?", "Deniz ne düşünüyor?"),
  ("Ik vond dat het niet eerlijk was.", "Bunun adil olmadığını düşündüm.", "Wat vond ze?", "Ne düşündü?"),
  ("Ik ga zeggen dat het niet eerlijk is.", "Bunun adil olmadığını söyleyeceğim.", "Wat gaat ze zeggen?", "Ne söyleyecek?")),
S(("Ik weet niet of Sanne komt.", "Sanne gelir mi bilmiyorum.", "Wat weet Can niet?", "Can neyi bilmiyor?"),
  ("Ik wist niet of ze thuis was.", "Evde olup olmadığını bilmiyordum.", "Wat wist hij niet?", "Neyi bilmiyordu?"),
  ("Ik vraag straks of ze mee wil.", "Birazdan gelmek isteyip istemediğini soracağım.", "Wat vraagt hij straks?", "Birazdan ne soracak?")),
]))
B.append(("Okulda: {groep drie}, {lezen}, {rekenen}", W("""
groep drie = 1. sınıf (6 yaş)
lezen = okumak
schrijven = yazmak
rekenen = hesap yapmak, matematik
de letters = harfler
het huiswerk = ödev
de toets = sınav, test
het rapport = karne
oefenen = alıştırma yapmak
de meester = öğretmen (erkek)
"""), [
S(("Can zit nu in groep drie.", "Can şimdi birinci sınıfta.", "In welke groep zit Can?", "Can hangi sınıfta?"),
  ("Vorig jaar zat hij in groep twee.", "Geçen yıl anaokulunun son yılındaydı.", "Waar zat hij vorig jaar?", "Geçen yıl neredeydi?"),
  ("Volgend jaar gaat hij naar groep vier.", "Seneye ikinci sınıfa geçecek.", "Waar gaat hij volgend jaar heen?", "Seneye nereye geçecek?")),
S(("In groep drie leer je lezen.", "Birinci sınıfta okumayı öğrenirsin.", "Wat leer je in groep drie?", "Birinci sınıfta ne öğrenirsin?"),
  ("Can las vandaag zijn eerste boekje.", "Can bugün ilk kitapçığını okudu.", "Wat las Can vandaag?", "Can bugün ne okudu?"),
  ("Straks kan hij alles zelf lezen.", "Yakında her şeyi kendisi okuyabilecek.", "Wat kan hij straks?", "Yakında ne yapabilecek?")),
S(("We oefenen de letters.", "Harfleri çalışıyoruz.", "Wat oefenen ze?", "Ne çalışıyorlar?"),
  ("Ik schreef mijn naam op het bord.", "Adımı tahtaya yazdım.", "Wat schreef Can?", "Can ne yazdı?"),
  ("Morgen leren we de letter z.", "Yarın z harfini öğreneceğiz.", "Welke letter leren ze morgen?", "Yarın hangi harfi öğrenecekler?")),
S(("Deniz maakt haar huiswerk.", "Deniz ödevini yapıyor.", "Wat doet Deniz?", "Deniz ne yapıyor?"),
  ("Ze moest tien sommen maken.", "On işlem yapması gerekti.", "Hoeveel sommen moest ze maken?", "Kaç işlem yapması gerekti?"),
  ("Morgen heeft ze een toets rekenen.", "Yarın matematik sınavı var.", "Wat heeft ze morgen?", "Yarın ne var?")),
S(("Rekenen vind ik moeilijk.", "Matematiği zor buluyorum.", "Wat vindt Can moeilijk?", "Can neyi zor buluyor?"),
  ("De meester legde het nog een keer uit.", "Öğretmen bir kez daha açıkladı.", "Wat deed de meester?", "Öğretmen ne yaptı?"),
  ("Ik ga thuis met papa oefenen.", "Evde babamla çalışacağım.", "Met wie gaat Can oefenen?", "Can kiminle çalışacak?")),
S(("Vandaag krijgen we ons rapport.", "Bugün karnemizi alıyoruz.", "Wat krijgen ze vandaag?", "Bugün ne alıyorlar?"),
  ("Mijn rapport was heel goed.", "Karnem çok iyiydi.", "Hoe was het rapport?", "Karne nasıldı?"),
  ("Papa zal heel blij zijn.", "Babam çok sevinecek.", "Hoe zal papa zijn?", "Babası nasıl olacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 244
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=245):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[244:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
