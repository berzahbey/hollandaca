import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Dilek: {ik zou graag}, {zou je kunnen}", W("""
ik zou graag ... willen = ... isterdim
zou je ... kunnen? = ... yapabilir misin? (kibar)
ik zou het niet doen = ben olsam yapmazdım
als ik ... was = ... olsaydım
het zou leuk zijn = güzel olurdu
de wens = dilek
wensen = dilemek
"""), [
S(("Ik zou graag een hond willen.", "Bir köpeğim olsun isterdim.", "Wat zou Can graag willen?", "Can ne isterdi?"),
  ("Ik wilde vroeger een paard.", "Eskiden bir at istiyordum.", "Wat wilde hij vroeger?", "Eskiden ne istiyordu?"),
  ("Misschien krijg ik later een hond.", "Belki ileride bir köpeğim olur.", "Wat krijgt hij misschien later?", "İleride belki neyi olacak?")),
S(("Zou je het raam dicht kunnen doen?", "Pencereyi kapatabilir misin?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Deniz deed het raam meteen dicht.", "Deniz pencereyi hemen kapattı.", "Wat deed Deniz?", "Deniz ne yaptı?"),
  ("Ik doe het straks weer open.", "Birazdan yine açacağım.", "Wat doet ze straks?", "Birazdan ne yapacak?")),
S(("Het zou leuk zijn als oma kwam.", "Anneanne gelse güzel olurdu.", "Wat zou leuk zijn?", "Ne güzel olurdu?"),
  ("Vorig jaar kwam ze in de zomer.", "Geçen yıl yazın geldi.", "Wanneer kwam oma vorig jaar?", "Anneanne geçen yıl ne zaman geldi?"),
  ("Misschien komt ze in de vakantie.", "Belki tatilde gelir.", "Wanneer komt oma misschien?", "Anneanne belki ne zaman gelir?")),
S(("Als ik rijk was, kocht ik een boot.", "Zengin olsaydım bir tekne alırdım.", "Wat zou Can kopen?", "Can ne alırdı?"),
  ("Papa lachte om mijn plan.", "Babam planıma güldü.", "Waarom lachte papa?", "Babası neden güldü?"),
  ("Ik ga eerst sparen.", "Önce para biriktireceğim.", "Wat gaat Can eerst doen?", "Can önce ne yapacak?")),
S(("Ik zou het niet doen.", "Ben olsam yapmazdım.", "Wat zegt Deniz?", "Deniz ne diyor?"),
  ("Can deed het toch en viel.", "Can yine de yaptı ve düştü.", "Wat gebeurde er?", "Ne oldu?"),
  ("Volgende keer luistert hij wel.", "Gelecek sefer dinleyecek.", "Wat doet hij de volgende keer?", "Gelecek sefer ne yapacak?")),
S(("Wat is jouw grootste wens?", "En büyük dileğin ne?", "Wat vraagt de juf?", "Öğretmen ne soruyor?"),
  ("Ik wenste dat iedereen gezond bleef.", "Herkesin sağlıklı kalmasını diledim.", "Wat wenste Deniz?", "Deniz ne diledi?"),
  ("Op mijn verjaardag doe ik weer een wens.", "Doğum günümde yine bir dilek tutacağım.", "Wanneer doet ze een wens?", "Ne zaman dilek tutacak?")),
]))
B.append(("Sıra: {voordat}, {nadat}, {totdat}", W("""
voordat = -meden önce
nadat = -dikten sonra
totdat = -e kadar
zodra = -ir -mez
eerst = önce
daarna = sonra
"""), [
S(("Was je handen voordat je gaat eten.", "Yemeğe oturmadan önce ellerini yıka.", "Wat moet je doen voordat je eet?", "Yemekten önce ne yapmalısın?"),
  ("Ik waste mijn handen voordat ik ging eten.", "Yemeğe oturmadan önce ellerimi yıkadım.", "Wanneer waste hij zijn handen?", "Ellerini ne zaman yıkadı?"),
  ("Ik zal mijn handen wassen voordat ik ga eten.", "Yemeğe oturmadan önce ellerimi yıkayacağım.", "Wat zal hij doen?", "Ne yapacak?")),
S(("Nadat we gegeten hebben, mogen we spelen.", "Yemek yedikten sonra oynayabiliyoruz.", "Wanneer mogen ze spelen?", "Ne zaman oynayabilirler?"),
  ("Nadat we gegeten hadden, gingen we naar buiten.", "Yemek yedikten sonra dışarı çıktık.", "Wat deden ze nadat ze gegeten hadden?", "Yemekten sonra ne yaptılar?"),
  ("Nadat we gegeten hebben, gaan we naar het park.", "Yemekten sonra parka gideceğiz.", "Waar gaan ze heen?", "Nereye gidecekler?")),
S(("Wacht hier totdat ik terug ben.", "Ben dönene kadar burada bekle.", "Hoe lang moet Can wachten?", "Can ne kadar beklemeli?"),
  ("Hij wachtte totdat mama terugkwam.", "Annesi dönene kadar bekledi.", "Hoe lang wachtte hij?", "Ne kadar bekledi?"),
  ("Ik blijf hier totdat de bus komt.", "Otobüs gelene kadar burada kalacağım.", "Hoe lang blijft hij?", "Ne kadar kalacak?")),
S(("Zodra het groen is, steken we over.", "Yeşil yanar yanmaz karşıya geçiyoruz.", "Wanneer steken ze over?", "Ne zaman karşıya geçiyorlar?"),
  ("Zodra papa thuiskwam, rende Can naar hem toe.", "Babası eve gelir gelmez Can ona koştu.", "Wat deed Can?", "Can ne yaptı?"),
  ("Zodra ik klaar ben, bel ik je.", "Bitirir bitirmez seni arayacağım.", "Wanneer belt ze?", "Ne zaman arayacak?")),
S(("Eerst huiswerk, daarna tv.", "Önce ödev, sonra televizyon.", "Wat komt eerst?", "Önce ne geliyor?"),
  ("Eerst maakte ze haar huiswerk, daarna keek ze tv.", "Önce ödevini yaptı, sonra televizyon izledi.", "Wat deed ze daarna?", "Sonra ne yaptı?"),
  ("Eerst ga ik douchen, daarna ga ik slapen.", "Önce duş alacağım, sonra uyuyacağım.", "Wat doet ze daarna?", "Sonra ne yapacak?")),
S(("Lees het boek totdat je moe bent.", "Yorulana kadar kitabı oku.", "Hoe lang mag Deniz lezen?", "Deniz ne kadar okuyabilir?"),
  ("Ze las totdat ze in slaap viel.", "Uyuyakalana kadar okudu.", "Hoe lang las ze?", "Ne kadar okudu?"),
  ("Vanavond lees ik het boek uit.", "Bu akşam kitabı bitireceğim.", "Wat doet ze vanavond?", "Bu akşam ne yapacak?")),
]))
B.append(("Kulüp: {lid worden}, {de training}, {de wedstrijd}", W("""
de club = kulüp
lid worden = üye olmak
de training = antrenman
trainen = antrenman yapmak
de wedstrijd = maç, yarışma
winnen = kazanmak
verliezen = kaybetmek
gelijkspel = beraberlik
het team = takım
de trainer = antrenör
"""), [
S(("Can wil lid worden van de voetbalclub.", "Can futbol kulübüne üye olmak istiyor.", "Waarvan wil Can lid worden?", "Can neye üye olmak istiyor?"),
  ("Hij werd vorige maand lid.", "Geçen ay üye oldu.", "Wanneer werd hij lid?", "Ne zaman üye oldu?"),
  ("Hij blijft vast heel lang lid.", "Kesin çok uzun süre üye kalacak.", "Hoe lang blijft hij lid?", "Ne kadar üye kalacak?")),
S(("Op woensdag heeft hij training.", "Çarşamba günleri antrenmanı var.", "Wanneer heeft hij training?", "Antrenmanı ne zaman?"),
  ("De training was heel zwaar.", "Antrenman çok ağırdı.", "Hoe was de training?", "Antrenman nasıldı?"),
  ("Volgende week traint hij twee keer.", "Gelecek hafta iki kez antrenman yapacak.", "Hoe vaak traint hij volgende week?", "Gelecek hafta kaç kez antrenman yapacak?")),
S(("Zaterdag hebben we een wedstrijd.", "Cumartesi maçımız var.", "Wanneer hebben ze een wedstrijd?", "Maçları ne zaman?"),
  ("We wonnen met drie tegen twee.", "Üçe iki kazandık.", "Hoe wonnen ze?", "Nasıl kazandılar?"),
  ("Volgende week spelen we uit.", "Gelecek hafta deplasmanda oynayacağız.", "Waar spelen ze volgende week?", "Gelecek hafta nerede oynayacaklar?")),
S(("Verliezen is niet leuk.", "Kaybetmek hoş değil.", "Wat is niet leuk?", "Ne hoş değil?"),
  ("We verloren, maar we speelden goed.", "Kaybettik ama iyi oynadık.", "Hoe speelden ze?", "Nasıl oynadılar?"),
  ("De volgende keer winnen we.", "Gelecek sefer kazanacağız.", "Wat doen ze de volgende keer?", "Gelecek sefer ne yapacaklar?")),
S(("De trainer roept ons bij elkaar.", "Antrenör bizi topluyor.", "Wat doet de trainer?", "Antrenör ne yapıyor?"),
  ("Hij zei dat we goed samenwerkten.", "İyi işbirliği yaptığımızı söyledi.", "Wat zei de trainer?", "Antrenör ne dedi?"),
  ("Hij zal ons nieuwe trucs leren.", "Bize yeni numaralar öğretecek.", "Wat zal de trainer doen?", "Antrenör ne yapacak?")),
S(("Het staat gelijk: een tegen een.", "Skor berabere: bire bir.", "Hoe staat het?", "Skor ne?"),
  ("Het werd gelijkspel.", "Maç berabere bitti.", "Hoe eindigde de wedstrijd?", "Maç nasıl bitti?"),
  ("Papa komt de volgende wedstrijd kijken.", "Babam bir sonraki maçı izlemeye gelecek.", "Wie komt kijken?", "Kim izlemeye gelecek?")),
]))
B.append(("Hollanda: {de provincie}, {de dijk}, {de Noordzee}", W("""
de provincie = il, eyalet
de hoofdstad = başkent
de dijk = set, bent
de zee = deniz
de Noordzee = Kuzey Denizi
onder de zeespiegel = deniz seviyesinin altında
het land = ülke; arazi
de rivier = nehir
de molen = yel değirmeni
de grens = sınır
"""), [
S(("Nederland heeft twaalf provincies.", "Hollanda'nın on iki ili var.", "Hoeveel provincies heeft Nederland?", "Hollanda'nın kaç ili var?"),
  ("Vroeger waren het er elf.", "Eskiden on bir taneydi.", "Hoeveel waren het er vroeger?", "Eskiden kaç taneydi?"),
  ("Morgen leren we ze allemaal uit ons hoofd.", "Yarın hepsini ezberleyeceğiz.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
S(("Amsterdam is de hoofdstad.", "Başkent Amsterdam.", "Wat is de hoofdstad?", "Başkent neresi?"),
  ("De regering zat altijd al in Den Haag.", "Hükümet hep Lahey'deydi.", "Waar zat de regering?", "Hükümet neredeydi?"),
  ("Volgende maand gaan we met de klas naar Amsterdam.", "Gelecek ay sınıfça Amsterdam'a gideceğiz.", "Waar gaan ze heen?", "Nereye gidecekler?")),
S(("Een groot deel van Nederland ligt onder de zeespiegel.", "Hollanda'nın büyük kısmı deniz seviyesinin altında.", "Waar ligt een groot deel van Nederland?", "Hollanda'nın büyük kısmı nerede?"),
  ("Vroeger was hier vaak water.", "Eskiden burası sık sık suyla kaplıydı.", "Wat was hier vroeger?", "Eskiden burada ne vardı?"),
  ("De dijken zullen ons beschermen.", "Setler bizi koruyacak.", "Wat zullen de dijken doen?", "Setler ne yapacak?")),
S(("Op de dijk kun je ver kijken.", "Setin üstünden uzağa bakabilirsin.", "Waar kun je ver kijken?", "Nereden uzağa bakabilirsin?"),
  ("We fietsten over de dijk naar zee.", "Setin üstünden denize bisikletle gittik.", "Waarover fietsten ze?", "Nereden bisikletle gittiler?"),
  ("Zondag wandelen we langs de rivier.", "Pazar nehir boyunca yürüyeceğiz.", "Waar wandelen ze zondag?", "Pazar nerede yürüyecekler?")),
S(("Sommige molens pompen nog steeds water weg.", "Bazı değirmenler hâlâ suyu pompalıyor.", "Wat doen sommige molens nog steeds?", "Bazı değirmenler hâlâ ne yapıyor?"),
  ("We bezochten een oude molen.", "Eski bir değirmeni ziyaret ettik.", "Wat bezochten ze?", "Neyi ziyaret ettiler?"),
  ("De molenaar laat ons straks binnen.", "Değirmenci birazdan bizi içeri alacak.", "Wie laat ze binnen?", "Onları kim içeri alacak?")),
S(("België ligt in het zuiden, Duitsland in het oosten.", "Belçika güneyde, Almanya doğuda.", "Waar ligt België?", "Belçika nerede?"),
  ("We reden zomaar over de grens.", "Sınırı öylece geçtik.", "Wat deden ze?", "Ne yaptılar?"),
  ("In de zomer rijden we door Duitsland naar Turkije.", "Yazın Almanya üzerinden Türkiye'ye gideceğiz.", "Waar rijden ze in de zomer heen?", "Yazın nereye gidecekler?")),
]))
B.append(("Hobi: {muziekles}, {optreden}", W("""
de hobby = hobi
de muziekles = müzik dersi
het instrument = enstrüman
gitaar spelen = gitar çalmak
piano spelen = piyano çalmak
het optreden = gösteri, konser
optreden = sahneye çıkmak
het publiek = seyirci
de noten = notalar
"""), [
S(("Deniz speelt gitaar.", "Deniz gitar çalıyor.", "Wat speelt Deniz?", "Deniz ne çalıyor?"),
  ("Ze begon vorig jaar met gitaarles.", "Geçen yıl gitar dersine başladı.", "Wanneer begon ze?", "Ne zaman başladı?"),
  ("Over een jaar speelt ze heel goed.", "Bir yıl sonra çok iyi çalacak.", "Hoe speelt ze over een jaar?", "Bir yıl sonra nasıl çalacak?")),
S(("Wat is jouw hobby?", "Hobin ne?", "Wat vraagt de juf?", "Öğretmen ne soruyor?"),
  ("Vroeger was mijn hobby tekenen.", "Eskiden hobim resim yapmaktı.", "Wat was haar hobby vroeger?", "Eskiden hobisi neydi?"),
  ("Ik wil later ook leren zwemmen op wedstrijdniveau.", "İleride yarışma düzeyinde yüzmeyi de öğrenmek istiyorum.", "Wat wil ze later leren?", "İleride ne öğrenmek istiyor?")),
S(("Ze oefent elke dag een half uur.", "Her gün yarım saat çalışıyor.", "Hoe lang oefent ze?", "Ne kadar çalışıyor?"),
  ("Gisteren oefende ze een uur.", "Dün bir saat çalıştı.", "Hoe lang oefende ze gisteren?", "Dün ne kadar çalıştı?"),
  ("Morgen oefent ze met de juf.", "Yarın öğretmenle çalışacak.", "Met wie oefent ze morgen?", "Yarın kiminle çalışacak?")),
S(("Can leert noten lezen.", "Can nota okumayı öğreniyor.", "Wat leert Can?", "Can ne öğreniyor?"),
  ("Hij vond het eerst moeilijk.", "Önce zor buldu.", "Hoe vond hij het eerst?", "Önce nasıl buldu?"),
  ("Straks kan hij alles spelen.", "Yakında her şeyi çalabilecek.", "Wat kan hij straks?", "Yakında ne yapabilecek?")),
S(("Volgende week is het optreden.", "Gösteri gelecek hafta.", "Wanneer is het optreden?", "Gösteri ne zaman?"),
  ("Het publiek klapte heel hard.", "Seyirciler çok alkışladı.", "Wat deed het publiek?", "Seyirciler ne yaptı?"),
  ("Ik zal niet zenuwachtig zijn.", "Heyecanlanmayacağım.", "Hoe zal ze zijn?", "Nasıl olacak?")),
S(("Welk instrument wil jij leren?", "Hangi enstrümanı öğrenmek istiyorsun?", "Wat vraagt de muziekleraar?", "Müzik öğretmeni ne soruyor?"),
  ("Papa speelde vroeger saz.", "Babam eskiden saz çalardı.", "Wat speelde papa vroeger?", "Babası eskiden ne çalardı?"),
  ("Hij gaat het mij leren.", "Bana öğretecek.", "Wat gaat papa doen?", "Babası ne yapacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 264
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=265):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[264:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
