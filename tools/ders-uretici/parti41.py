import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Öneri: {zullen we} ...? {laten we} ...", W("""
zullen we = ... yapalım mı?
laten we = hadi ... yapalım
samen = birlikte
spelen = oynamak
verstoppertje = saklambaç
tekenen = resim çizmek
een spelletje = bir oyun
goed idee = iyi fikir
"""), [
S(("Zullen we samen spelen?", "Birlikte oynayalım mı?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Gisteren speelden we de hele middag.", "Dün bütün öğleden sonra oynadık.", "Wanneer speelden jullie?", "Ne zaman oynadınız?"),
  ("Morgen spelen we weer samen.", "Yarın yine birlikte oynayacağız.", "Wanneer spelen jullie weer?", "Ne zaman yine oynayacaksınız?")),
S(("Laten we verstoppertje doen!", "Hadi saklambaç oynayalım!", "Wat willen ze doen?", "Ne yapmak istiyorlar?"),
  ("Ik verstopte me achter de deur.", "Kapının arkasına saklandım.", "Waar verstopte jij je?", "Nereye saklandın?"),
  ("Straks zoek jij mij.", "Birazdan sen beni arayacaksın.", "Wie zoekt straks?", "Birazdan kim arayacak?")),
S(("Zullen we tekenen?", "Resim çizelim mi?", "Wat willen ze doen?", "Ne yapmak istiyorlar?"),
  ("Ik tekende een huis.", "Bir ev çizdim.", "Wat tekende jij?", "Ne çizdin?"),
  ("Ik teken straks een hond.", "Birazdan bir köpek çizeceğim.", "Wat teken jij straks?", "Birazdan ne çizeceksin?")),
S(("Goed idee!", "İyi fikir!", "Wat zegt Deniz?", "Deniz ne diyor?"),
  ("Papa had een goed idee.", "Babamın iyi bir fikri vardı.", "Wie had een goed idee?", "Kimin iyi bir fikri vardı?"),
  ("We gaan straks naar het park.", "Birazdan parka gideceğiz.", "Waar gaan jullie straks heen?", "Birazdan nereye gideceksiniz?")),
S(("Laten we een spelletje doen.", "Hadi bir oyun oynayalım.", "Wat stelt mama voor?", "Annesi ne öneriyor?"),
  ("Ik won het spelletje.", "Oyunu ben kazandım.", "Wie won het spelletje?", "Oyunu kim kazandı?"),
  ("Morgen win jij misschien.", "Yarın belki sen kazanırsın.", "Wie wint morgen misschien?", "Yarın belki kim kazanır?")),
S(("Zullen we naar buiten gaan?", "Dışarı çıkalım mı?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("We gingen naar buiten.", "Dışarı çıktık.", "Waar gingen jullie heen?", "Nereye gittiniz?"),
  ("Na het eten gaan we naar buiten.", "Yemekten sonra dışarı çıkacağız.", "Wanneer gaan jullie naar buiten?", "Ne zaman dışarı çıkacaksınız?")),
]))
B.append(("{Au}! {pijn}, {ziek}, {beter}", W("""
au = ay! (acıyınca)
pijn = ağrı, acı
het doet pijn = acıyor
ziek = hasta
beter = iyileşmiş, daha iyi
de pleister = yara bandı
mijn buik = karnım
mijn hoofd = başım
koorts = ateş (hastalık)
"""), [
S(("Au! Mijn knie doet pijn.", "Ay! Dizim acıyor.", "Wat doet pijn?", "Ne acıyor?"),
  ("Ik viel van mijn fiets.", "Bisikletimden düştüm.", "Waar viel jij van?", "Nereden düştün?"),
  ("Mama doet er straks een pleister op.", "Annem birazdan üstüne yara bandı yapıştıracak.", "Wat doet mama erop?", "Annesi üstüne ne yapıştıracak?")),
S(("Ik heb pijn in mijn buik.", "Karnım ağrıyor.", "Waar heb jij pijn?", "Neren ağrıyor?"),
  ("Ik at te veel snoep.", "Çok fazla şeker yedim.", "Wat at jij te veel?", "Neyi çok yedin?"),
  ("Morgen eet ik minder snoep.", "Yarın daha az şeker yiyeceğim.", "Wat doe jij morgen?", "Yarın ne yapacaksın?")),
S(("Can is ziek.", "Can hasta.", "Wie is ziek?", "Kim hasta?"),
  ("Hij had vannacht koorts.", "Dün gece ateşi vardı.", "Wat had hij vannacht?", "Dün gece neyi vardı?"),
  ("Hij blijft morgen thuis.", "Yarın evde kalacak.", "Waar blijft hij morgen?", "Yarın nerede kalacak?")),
S(("Mijn hoofd doet pijn.", "Başım ağrıyor.", "Wat doet pijn?", "Ne ağrıyor?"),
  ("Ik sliep heel slecht.", "Çok kötü uyudum.", "Hoe sliep jij?", "Nasıl uyudun?"),
  ("Ik ga vroeg naar bed.", "Erken yatacağım.", "Wanneer ga jij naar bed?", "Ne zaman yatacaksın?")),
S(("Ben je weer beter?", "İyileştin mi?", "Wat vraagt de juf?", "Öğretmen ne soruyor?"),
  ("Ik was drie dagen ziek.", "Üç gün hastaydım.", "Hoe lang was jij ziek?", "Ne kadar hastaydın?"),
  ("Morgen ga ik weer naar school.", "Yarın yine okula gideceğim.", "Waar ga jij morgen heen?", "Yarın nereye gideceksin?")),
S(("Mag ik een pleister?", "Yara bandı alabilir miyim?", "Wat wil Can?", "Can ne istiyor?"),
  ("Ik kreeg een pleister met een beer.", "Ayılı bir yara bandı aldım.", "Wat kreeg jij?", "Ne aldın?"),
  ("Straks doet het geen pijn meer.", "Birazdan artık acımayacak.", "Doet het straks nog pijn?", "Birazdan hâlâ acıyacak mı?")),
]))
B.append(("Hava: {het regent}, {de zon schijnt}", W("""
het regent = yağmur yağıyor
de zon schijnt = güneş parlıyor
het waait = rüzgâr esiyor
het sneeuwt = kar yağıyor
de paraplu = şemsiye
de laarzen = çizmeler
nat = ıslak
droog = kuru
de plas = su birikintisi
"""), [
S(("Kijk, het regent!", "Bak, yağmur yağıyor!", "Wat doet het weer?", "Hava ne yapıyor?"),
  ("Het regende de hele dag.", "Bütün gün yağmur yağdı.", "Hoe lang regende het?", "Ne kadar yağmur yağdı?"),
  ("Morgen gaat het weer regenen.", "Yarın yine yağmur yağacak.", "Wat doet het morgen?", "Yarın hava ne yapacak?")),
S(("Doe je laarzen aan.", "Çizmelerini giy.", "Wat moet Can aandoen?", "Can ne giymeli?"),
  ("Ik sprong in een grote plas.", "Büyük bir su birikintisine atladım.", "Waar sprong jij in?", "Nereye atladın?"),
  ("Straks spring ik weer in de plassen.", "Birazdan yine birikintilere atlayacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Mijn sokken zijn nat.", "Çoraplarım ıslak.", "Hoe zijn de sokken?", "Çoraplar nasıl?"),
  ("Mijn broek werd ook nat.", "Pantolonum da ıslandı.", "Wat werd ook nat?", "Ne de ıslandı?"),
  ("Mama hangt ze straks te drogen.", "Annem birazdan onları kurumaya asacak.", "Wat doet mama straks?", "Annesi birazdan ne yapacak?")),
S(("De zon schijnt!", "Güneş parlıyor!", "Wat doet de zon?", "Güneş ne yapıyor?"),
  ("Gisteren scheen de zon niet.", "Dün güneş parlamadı.", "Scheen de zon gisteren?", "Dün güneş parladı mı?"),
  ("Morgen gaan we naar het strand.", "Yarın plaja gideceğiz.", "Waar gaan jullie morgen heen?", "Yarın nereye gideceksiniz?")),
S(("Het waait heel hard.", "Rüzgâr çok sert esiyor.", "Hoe waait het?", "Rüzgâr nasıl esiyor?"),
  ("Mijn paraplu waaide weg.", "Şemsiyem uçup gitti.", "Wat waaide weg?", "Ne uçup gitti?"),
  ("Ik houd hem straks goed vast.", "Birazdan onu sıkı tutacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Het sneeuwt! Alles is wit.", "Kar yağıyor! Her yer beyaz.", "Wat doet het weer?", "Hava ne yapıyor?"),
  ("We maakten een sneeuwpop.", "Kardan adam yaptık.", "Wat maakten jullie?", "Ne yaptınız?"),
  ("Morgen gaan we sleeën.", "Yarın kızakla kayacağız.", "Wat gaan jullie morgen doen?", "Yarın ne yapacaksınız?")),
]))
B.append(("Gelecek: {ik ga} ... (yapacağım)", W("""
ik ga = gideceğim; yapacağım
we gaan = gideceğiz; yapacağız
straks = birazdan
zo meteen = hemen şimdi, birazdan
vanavond = bu akşam
in bad gaan = banyo yapmak (küvet)
slapen = uyumak
"""), [
S(("Ik ga in bad.", "Banyoya giriyorum.", "Wat doe jij nu?", "Şimdi ne yapıyorsun?"),
  ("Ik ging gisteren ook in bad.", "Dün de banyo yaptım.", "Wanneer ging jij in bad?", "Ne zaman banyo yaptın?"),
  ("Ik ga zo meteen in bad.", "Birazdan banyoya gireceğim.", "Wat ga jij zo meteen doen?", "Birazdan ne yapacaksın?")),
S(("Wij eten nu.", "Şimdi yemek yiyoruz.", "Wat doen jullie nu?", "Şimdi ne yapıyorsunuz?"),
  ("Wij hebben al gegeten.", "Biz yemek yedik bile.", "Hebben jullie al gegeten?", "Yemek yediniz mi?"),
  ("Wij gaan straks eten.", "Birazdan yemek yiyeceğiz.", "Wat gaan jullie straks doen?", "Birazdan ne yapacaksınız?")),
S(("Can slaapt.", "Can uyuyor.", "Wat doet Can?", "Can ne yapıyor?"),
  ("Can heeft lang geslapen.", "Can uzun uyudu.", "Hoe lang heeft Can geslapen?", "Can ne kadar uyudu?"),
  ("Can gaat vanavond vroeg slapen.", "Can bu akşam erken uyuyacak.", "Wanneer gaat Can slapen?", "Can ne zaman uyuyacak?")),
S(("Ik bouw een toren.", "Bir kule yapıyorum.", "Wat bouw jij?", "Ne yapıyorsun?"),
  ("Mijn toren viel om.", "Kulem devrildi.", "Wat gebeurde er met de toren?", "Kuleye ne oldu?"),
  ("Ik ga een nieuwe toren bouwen.", "Yeni bir kule yapacağım.", "Wat ga jij bouwen?", "Ne yapacaksın?")),
S(("Papa leest een boek voor.", "Babam kitap okuyor.", "Wat doet papa?", "Babası ne yapıyor?"),
  ("Papa heeft twee boeken voorgelezen.", "Babam iki kitap okudu.", "Hoeveel boeken las papa voor?", "Babası kaç kitap okudu?"),
  ("Papa gaat nog één boek voorlezen.", "Babam bir kitap daha okuyacak.", "Wat gaat papa doen?", "Babası ne yapacak?")),
S(("Oma komt op bezoek.", "Anneannem ziyarete geliyor.", "Wie komt op bezoek?", "Kim ziyarete geliyor?"),
  ("Oma is gisteren gekomen.", "Anneannem dün geldi.", "Wanneer is oma gekomen?", "Anneanne ne zaman geldi?"),
  ("Oma gaat morgen weer naar huis.", "Anneannem yarın yine eve dönecek.", "Wanneer gaat oma naar huis?", "Anneanne ne zaman eve dönecek?")),
]))
B.append(("Ne yaptın? {ik heb} ... {ge-} ...", W("""
ik heb gegeten = yedim
ik heb gedronken = içtim
ik heb gespeeld = oynadım
ik heb gemaakt = yaptım
ik heb gezien = gördüm
ik ben gevallen = düştüm
wat heb je gedaan? = ne yaptın?
"""), [
S(("Ik eet een boterham.", "Bir dilim ekmek yiyorum.", "Wat eet jij?", "Ne yiyorsun?"),
  ("Ik heb een boterham gegeten.", "Bir dilim ekmek yedim.", "Wat heb jij gegeten?", "Ne yedin?"),
  ("Ik ga straks een appel eten.", "Birazdan bir elma yiyeceğim.", "Wat ga jij straks eten?", "Birazdan ne yiyeceksin?")),
S(("Ik drink melk.", "Süt içiyorum.", "Wat drink jij?", "Ne içiyorsun?"),
  ("Ik heb al melk gedronken.", "Süt içtim bile.", "Wat heb jij gedronken?", "Ne içtin?"),
  ("Ik ga nu water drinken.", "Şimdi su içeceğim.", "Wat ga jij drinken?", "Ne içeceksin?")),
S(("Ik speel met Sanne.", "Sanne ile oynuyorum.", "Met wie speel jij?", "Kiminle oynuyorsun?"),
  ("Ik heb met Sanne gespeeld.", "Sanne ile oynadım.", "Met wie heb jij gespeeld?", "Kiminle oynadın?"),
  ("Morgen ga ik met Sanne spelen.", "Yarın Sanne ile oynayacağım.", "Met wie ga jij morgen spelen?", "Yarın kiminle oynayacaksın?")),
S(("Kijk, ik maak een tekening!", "Bak, resim yapıyorum!", "Wat maak jij?", "Ne yapıyorsun?"),
  ("Ik heb een tekening voor jou gemaakt.", "Senin için bir resim yaptım.", "Wat heb jij gemaakt?", "Ne yaptın?"),
  ("Ik ga er nog één maken.", "Bir tane daha yapacağım.", "Wat ga jij doen?", "Ne yapacaksın?")),
S(("Ik zie een vliegtuig!", "Bir uçak görüyorum!", "Wat zie jij?", "Ne görüyorsun?"),
  ("Ik heb een grote hond gezien.", "Büyük bir köpek gördüm.", "Wat heb jij gezien?", "Ne gördün?"),
  ("Morgen gaan we de koeien zien.", "Yarın inekleri görmeye gideceğiz.", "Wat gaan jullie morgen zien?", "Yarın ne göreceksiniz?")),
S(("Wat doe je?", "Ne yapıyorsun?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Wat heb je vandaag gedaan?", "Bugün ne yaptın?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("Wat ga je morgen doen?", "Yarın ne yapacaksın?", "Wat vraagt oma?", "Anneanne ne soruyor?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 214
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=215):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[214:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
