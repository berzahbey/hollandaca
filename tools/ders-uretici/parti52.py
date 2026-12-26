import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Ergenlik: {verliefd}, {zich schamen}, {ruzie}", W("""
verliefd zijn op = birine âşık olmak
zich schamen = utanmak
ik schaam me = utanıyorum
de puber = ergen
mijn ouders = annem babam
het niet eens zijn met = katılmamak, aynı fikirde olmamak
zich ergeren aan = -e sinir olmak
met rust laten = rahat bırakmak
de privacy = mahremiyet, özel alan
"""), [
S(("Deniz is een beetje verliefd.", "Deniz biraz âşık.", "Hoe is Deniz?", "Deniz nasıl?"),
  ("Ze werd rood toen hij hallo zei.", "O merhaba deyince kızardı.", "Wat gebeurde er toen hij hallo zei?", "O merhaba deyince ne oldu?"),
  ("Ze vertelt het aan niemand.", "Kimseye söylemeyecek.", "Aan wie vertelt ze het?", "Kime söyleyecek?")),
S(("Ik schaam me voor die foto.", "O fotoğraftan utanıyorum.", "Waarvoor schaamt ze zich?", "Neden utanıyor?"),
  ("Papa liet de foto aan iedereen zien.", "Babam fotoğrafı herkese gösterdi.", "Wat deed papa?", "Babası ne yaptı?"),
  ("Ik vraag hem om het niet meer te doen.", "Ondan bunu bir daha yapmamasını isteyeceğim.", "Wat vraagt ze?", "Ne isteyecek?")),
S(("Laat me even met rust.", "Beni biraz rahat bırak.", "Wat zegt Deniz?", "Deniz ne diyor?"),
  ("Ze deed haar deur dicht.", "Kapısını kapattı.", "Wat deed ze?", "Ne yaptı?"),
  ("Over een uurtje praten we wel.", "Bir saat sonra konuşuruz.", "Wanneer praten ze?", "Ne zaman konuşacaklar?")),
S(("Ik ben het niet met mijn ouders eens.", "Annemle babama katılmıyorum.", "Met wie is ze het niet eens?", "Kime katılmıyor?"),
  ("We hadden ruzie over mijn telefoon.", "Telefonum yüzünden tartıştık.", "Waarover hadden ze ruzie?", "Ne yüzünden tartıştılar?"),
  ("We gaan het rustig bespreken.", "Sakin sakin konuşacağız.", "Wat gaan ze doen?", "Ne yapacaklar?")),
S(("Can ergert zich aan zijn zus.", "Can ablasına sinir oluyor.", "Aan wie ergert Can zich?", "Can kime sinir oluyor?"),
  ("Ze zat een uur in de badkamer.", "Bir saat banyoda oturdu.", "Hoe lang zat ze in de badkamer?", "Banyoda ne kadar oturdu?"),
  ("Morgen staat hij eerder op.", "Yarın daha erken kalkacak.", "Wat doet hij morgen?", "Yarın ne yapacak?")),
S(("Iedereen heeft recht op een beetje privacy.", "Herkesin biraz özel alana hakkı var.", "Waar heeft iedereen recht op?", "Herkesin neye hakkı var?"),
  ("Mama klopte voortaan eerst op de deur.", "Annem bundan sonra önce kapıyı çaldı.", "Wat deed mama voortaan?", "Annesi bundan sonra ne yaptı?"),
  ("Ik zal ook beter luisteren.", "Ben de daha iyi dinleyeceğim.", "Wat zal Deniz doen?", "Deniz ne yapacak?")),
]))
B.append(("Okul kampı: {op kamp}, {overnachten}", W("""
op kamp gaan = kampa gitmek
het schoolkamp = okul kampı
overnachten = gece kalmak
de slaapzak = uyku tulumu
de tent = çadır
het heimwee = ev hasreti
de bonte avond = eğlence gecesi
de speurtocht = hazine avı
in slaap vallen = uyuyakalmak
"""), [
S(("Groep acht gaat drie dagen op kamp.", "Sekizinci sınıf üç günlüğüne kampa gidiyor.", "Hoe lang gaat groep acht op kamp?", "Sekizinci sınıf ne kadar kampa gidiyor?"),
  ("Vorig jaar gingen ze naar de Veluwe.", "Geçen yıl Veluwe'ye gittiler.", "Waar gingen ze vorig jaar heen?", "Geçen yıl nereye gittiler?"),
  ("Dit jaar gaan ze naar Texel.", "Bu yıl Texel'e gidecekler.", "Waar gaan ze dit jaar heen?", "Bu yıl nereye gidecekler?")),
S(("Neem een slaapzak en een zaklamp mee.", "Uyku tulumu ve el feneri getir.", "Wat moet je meenemen?", "Ne getirmelisin?"),
  ("Ik vergat mijn kussen.", "Yastığımı unuttum.", "Wat vergat hij?", "Neyi unuttu?"),
  ("Ik pak mijn tas vanavond in.", "Çantamı bu akşam hazırlayacağım.", "Wanneer pakt hij zijn tas in?", "Çantasını ne zaman hazırlayacak?")),
S(("We slapen met zes kinderen op een kamer.", "Bir odada altı çocuk uyuyoruz.", "Met hoeveel slapen ze op een kamer?", "Bir odada kaç kişi uyuyorlar?"),
  ("Niemand viel voor twaalf uur in slaap.", "Saat on ikiden önce kimse uyumadı.", "Wanneer vielen ze in slaap?", "Ne zaman uyudular?"),
  ("Vannacht gaan we eerder slapen.", "Bu gece daha erken uyuyacağız.", "Wat doen ze vannacht?", "Bu gece ne yapacaklar?")),
S(("Ik heb een beetje heimwee.", "Evi biraz özledim.", "Wat heeft Deniz?", "Deniz'in nesi var?"),
  ("Ze belde 's avonds even naar huis.", "Akşam eve kısaca telefon etti.", "Wat deed ze 's avonds?", "Akşam ne yaptı?"),
  ("Morgen is ze weer thuis.", "Yarın yine evde olacak.", "Wanneer is ze weer thuis?", "Ne zaman yine evde olacak?")),
S(("Vanavond is de bonte avond.", "Bu akşam eğlence gecesi var.", "Wat is er vanavond?", "Bu akşam ne var?"),
  ("We deden een toneelstukje over de meester.", "Öğretmen hakkında küçük bir skeç yaptık.", "Waarover ging het toneelstukje?", "Skeç ne hakkındaydı?"),
  ("Iedereen zal heel hard lachen.", "Herkes çok gülecek.", "Wat zal iedereen doen?", "Herkes ne yapacak?")),
S(("We doen een speurtocht in het bos.", "Ormanda hazine avı yapıyoruz.", "Wat doen ze in het bos?", "Ormanda ne yapıyorlar?"),
  ("Ons team vond de schat als eerste.", "Takımımız hazineyi ilk buldu.", "Wie vond de schat?", "Hazineyi kim buldu?"),
  ("Morgen doen we een nachtspel.", "Yarın gece oyunu oynayacağız.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
]))
B.append(("Para: {zakgeld}, {korting}, {in de uitverkoop}", W("""
het zakgeld = harçlık
sparen = biriktirmek
kosten = (fiyat) tutmak
duur = pahalı
goedkoop = ucuz
de korting = indirim
in de uitverkoop = indirimde
de spaarpot = kumbara
uitgeven = harcamak
het wisselgeld = para üstü
"""), [
S(("Ik krijg twee euro zakgeld per week.", "Haftada iki euro harçlık alıyorum.", "Hoeveel zakgeld krijgt Can?", "Can ne kadar harçlık alıyor?"),
  ("Vorig jaar kreeg ik maar één euro.", "Geçen yıl sadece bir euro alıyordum.", "Hoeveel kreeg hij vorig jaar?", "Geçen yıl ne kadar alıyordu?"),
  ("Als ik tien ben, krijg ik drie euro.", "On yaşıma girince üç euro alacağım.", "Wanneer krijgt hij drie euro?", "Ne zaman üç euro alacak?")),
S(("Hoeveel kost dit spel?", "Bu oyun ne kadar?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Het kostte vijftig euro.", "Elli euro tuttu.", "Hoeveel kostte het?", "Ne kadar tuttu?"),
  ("Volgende maand is het in de uitverkoop.", "Gelecek ay indirime girecek.", "Wanneer is het in de uitverkoop?", "Ne zaman indirime girecek?")),
S(("Dat is te duur voor mij.", "O benim için çok pahalı.", "Is het duur?", "Pahalı mı?"),
  ("Ik vond een goedkopere in de tweedehandswinkel.", "İkinci el dükkânında daha ucuzunu buldum.", "Waar vond ze een goedkopere?", "Daha ucuzunu nerede buldu?"),
  ("Ik koop hem zaterdag.", "Cumartesi alacağım.", "Wanneer koopt ze hem?", "Ne zaman alacak?")),
S(("Ik spaar voor een nieuwe fiets.", "Yeni bir bisiklet için para biriktiriyorum.", "Waarvoor spaart Can?", "Can ne için para biriktiriyor?"),
  ("Ik deed al mijn geld in de spaarpot.", "Bütün paramı kumbaraya attım.", "Waar deed hij zijn geld in?", "Parasını nereye attı?"),
  ("Over een half jaar heb ik genoeg.", "Altı ay sonra yeterince olacak.", "Wanneer heeft hij genoeg?", "Ne zaman yeterince olacak?")),
S(("Er is twintig procent korting.", "Yüzde yirmi indirim var.", "Hoeveel korting is er?", "Ne kadar indirim var?"),
  ("Mama kocht twee broeken met korting.", "Annem indirimle iki pantolon aldı.", "Wat kocht mama?", "Annesi ne aldı?"),
  ("Morgen gaan we nog een keer kijken.", "Yarın bir kez daha bakmaya gideceğiz.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
S(("Geef je niet alles in één keer uit.", "Hepsini bir seferde harcama.", "Wat zegt papa?", "Babası ne diyor?"),
  ("Hij gaf alles uit aan snoep.", "Hepsini şekere harcadı.", "Waaraan gaf hij alles uit?", "Hepsini neye harcadı?"),
  ("Volgende week spaar ik de helft.", "Gelecek hafta yarısını biriktireceğim.", "Wat doet hij volgende week?", "Gelecek hafta ne yapacak?")),
]))
B.append(("Tarih: {de ridders}, {de Romeinen}, {het kasteel}", W("""
de geschiedenis = tarih
de ridder = şövalye
het kasteel = şato, kale
de Romeinen = Romalılar
de koning = kral
de oorlog = savaş
de eeuw = yüzyıl
het museum = müze
lang geleden = çok uzun zaman önce
"""), [
S(("Bij geschiedenis leren we over de ridders.", "Tarihte şövalyeleri öğreniyoruz.", "Waarover leren ze?", "Ne öğreniyorlar?"),
  ("Ridders woonden in grote kastelen.", "Şövalyeler büyük şatolarda yaşardı.", "Waar woonden ridders?", "Şövalyeler nerede yaşardı?"),
  ("Volgende week leren we over de Romeinen.", "Gelecek hafta Romalıları öğreneceğiz.", "Waarover leren ze volgende week?", "Gelecek hafta ne öğrenecekler?")),
S(("Je ziet nog steeds Romeinse wegen in Nederland.", "Hollanda'da hâlâ Roma yolları görebilirsin.", "Wat zie je nog steeds?", "Hâlâ ne görebilirsin?"),
  ("De Romeinen kwamen tweeduizend jaar geleden.", "Romalılar iki bin yıl önce geldi.", "Wanneer kwamen de Romeinen?", "Romalılar ne zaman geldi?"),
  ("We gaan naar een museum met Romeinse munten.", "Roma paralarının olduğu bir müzeye gideceğiz.", "Waar gaan ze naartoe?", "Nereye gidecekler?")),
S(("Dit kasteel is achthonderd jaar oud.", "Bu şato sekiz yüz yaşında.", "Hoe oud is het kasteel?", "Şato kaç yaşında?"),
  ("De koning woonde hier in de dertiende eeuw.", "Kral on üçüncü yüzyılda burada yaşadı.", "Wanneer woonde de koning hier?", "Kral burada ne zaman yaşadı?"),
  ("Straks klimmen we op de toren.", "Birazdan kuleye tırmanacağız.", "Wat doen ze straks?", "Birazdan ne yapacaklar?")),
S(("Een ridder draagt een harnas.", "Bir şövalye zırh giyer.", "Wat draagt een ridder?", "Şövalye ne giyer?"),
  ("Het harnas was heel zwaar.", "Zırh çok ağırdı.", "Hoe was het harnas?", "Zırh nasıldı?"),
  ("In het museum mag ik een helm passen.", "Müzede bir miğfer deneyebileceğim.", "Wat mag Can passen?", "Can neyi deneyebilecek?")),
S(("Oorlog is verschrikkelijk.", "Savaş korkunç.", "Wat is verschrikkelijk?", "Ne korkunç?"),
  ("In het museum zagen we foto's van de oorlog.", "Müzede savaşın fotoğraflarını gördük.", "Wat zagen ze in het museum?", "Müzede ne gördüler?"),
  ("Ik hoop dat er nooit meer oorlog komt.", "Umarım bir daha asla savaş olmaz.", "Wat hoopt Deniz?", "Deniz ne umuyor?")),
S(("Geschiedenis is mijn lievelingsvak.", "Tarih en sevdiğim ders.", "Wat is haar lievelingsvak?", "En sevdiği ders ne?"),
  ("Vroeger vond ik het saai.", "Eskiden sıkıcı bulurdum.", "Hoe vond ze het vroeger?", "Eskiden nasıl bulurdu?"),
  ("Later wil ik archeoloog worden.", "İleride arkeolog olmak istiyorum.", "Wat wil ze later worden?", "İleride ne olmak istiyor?")),
]))
B.append(("Medya: {nepnieuws}, {het wachtwoord}", W("""
het nepnieuws = sahte haber
echt = gerçek
nep = sahte
de bron = kaynak
controleren = kontrol etmek
het wachtwoord = şifre
delen = paylaşmak
de reclame = reklam
geloven = inanmak
"""), [
S(("Niet alles op internet is waar.", "İnternetteki her şey doğru değil.", "Is alles op internet waar?", "İnternetteki her şey doğru mu?"),
  ("Ik las een bericht dat nep bleek.", "Sahte çıkan bir haber okudum.", "Wat bleek het bericht te zijn?", "Haber ne çıktı?"),
  ("Voortaan controleer ik eerst de bron.", "Bundan sonra önce kaynağı kontrol edeceğim.", "Wat doet Deniz voortaan?", "Deniz bundan sonra ne yapacak?")),
S(("Deel je wachtwoord met niemand.", "Şifreni kimseyle paylaşma.", "Met wie deel je je wachtwoord?", "Şifreni kiminle paylaşırsın?"),
  ("Iemand had het wachtwoord van Emma geraden.", "Biri Emma'nın şifresini tahmin etmişti.", "Wat had iemand gedaan?", "Biri ne yapmıştı?"),
  ("Ik maak straks een moeilijker wachtwoord.", "Birazdan daha zor bir şifre yapacağım.", "Wat doet ze straks?", "Birazdan ne yapacak?")),
S(("Is dit filmpje echt of nep?", "Bu video gerçek mi sahte mi?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Het was nep, gemaakt met een computer.", "Sahteydi, bilgisayarla yapılmıştı.", "Hoe was het gemaakt?", "Nasıl yapılmıştı?"),
  ("We gaan het samen opzoeken.", "Birlikte araştıracağız.", "Wat gaan ze doen?", "Ne yapacaklar?")),
S(("Dit is reclame, ze willen iets verkopen.", "Bu reklam, bir şey satmak istiyorlar.", "Wat willen ze?", "Ne istiyorlar?"),
  ("Can geloofde de reclame.", "Can reklama inandı.", "Wat geloofde Can?", "Can neye inandı?"),
  ("Hij zal het speelgoed niet kopen.", "Oyuncağı almayacak.", "Wat zal hij niet doen?", "Ne yapmayacak?")),
S(("Deel geen foto's van anderen zonder te vragen.", "Başkalarının fotoğrafını sormadan paylaşma.", "Wat moet je eerst doen?", "Önce ne yapmalısın?"),
  ("Lotte deelde een gekke foto van mij.", "Lotte benim komik bir fotoğrafımı paylaştı.", "Wat deelde Lotte?", "Lotte ne paylaştı?"),
  ("Ze haalt hem vandaag nog weg.", "Bugün kaldıracak.", "Wanneer haalt ze hem weg?", "Ne zaman kaldıracak?")),
S(("Op school leren we over mediawijsheid.", "Okulda medya okuryazarlığını öğreniyoruz.", "Waarover leren ze?", "Ne öğreniyorlar?"),
  ("De meester liet ons nepnieuws zien.", "Öğretmen bize sahte haberler gösterdi.", "Wat liet de meester zien?", "Öğretmen ne gösterdi?"),
  ("Morgen maken we zelf een krant.", "Yarın kendimiz bir gazete yapacağız.", "Wat maken ze morgen?", "Yarın ne yapacaklar?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 269
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=270):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[269:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
