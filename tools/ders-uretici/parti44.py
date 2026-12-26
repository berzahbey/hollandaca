import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("{Kwijt}, {zoeken}, {gevonden}", W("""
kwijt = kayıp
ik ben het kwijt = onu kaybettim
zoeken = aramak
vinden = bulmak
gevonden = bulundu, buldum
de sleutel = anahtar
overal = her yerde
nergens = hiçbir yerde
ergens = bir yerde
"""), [
S(("Ik ben mijn knuffel kwijt.", "Oyuncak ayımı kaybettim.", "Wat is Can kwijt?", "Can neyi kaybetti?"),
  ("Hij lag gisteren nog in bed.", "Dün hâlâ yataktaydı.", "Waar lag hij gisteren?", "Dün neredeydi?"),
  ("We gaan hem samen zoeken.", "Onu birlikte arayacağız.", "Wat gaan jullie doen?", "Ne yapacaksınız?")),
S(("Papa zoekt zijn sleutels.", "Babam anahtarlarını arıyor.", "Wat zoekt papa?", "Babası ne arıyor?"),
  ("Hij zocht overal.", "Her yere baktı.", "Waar zocht hij?", "Nereye baktı?"),
  ("Hij legt ze voortaan op de kast.", "Artık onları dolabın üstüne koyacak.", "Waar legt hij ze voortaan?", "Artık onları nereye koyacak?")),
S(("Ik zie hem nergens.", "Hiçbir yerde göremiyorum.", "Waar zie jij hem?", "Onu nerede görüyorsun?"),
  ("Hij lag ergens onder de bank.", "Kanepenin altında bir yerdeydi.", "Waar lag hij?", "Neredeydi?"),
  ("Ik vind hem vast wel.", "Mutlaka bulurum.", "Vind jij hem?", "Onu bulacak mısın?")),
S(("Gevonden!", "Buldum!", "Wat roept Deniz?", "Deniz ne diye bağırıyor?"),
  ("Ik heb hem in de tuin gevonden.", "Onu bahçede buldum.", "Waar heb jij hem gevonden?", "Onu nerede buldun?"),
  ("Ik let er voortaan beter op.", "Artık ona daha iyi dikkat edeceğim.", "Wat doe jij voortaan?", "Artık ne yapacaksın?")),
S(("Help je me zoeken?", "Aramama yardım eder misin?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("We zochten samen in de auto.", "Arabada birlikte aradık.", "Waar zochten jullie?", "Nerede aradınız?"),
  ("Morgen zoeken we op school.", "Yarın okulda arayacağız.", "Waar zoeken jullie morgen?", "Yarın nerede arayacaksınız?")),
S(("Waar is mijn andere schoen?", "Öbür ayakkabım nerede?", "Wat zoekt Can?", "Can ne arıyor?"),
  ("De hond had hem in zijn mand.", "Köpek onu sepetine götürmüştü.", "Waar was de schoen?", "Ayakkabı neredeydi?"),
  ("Ik zet mijn schoenen straks in de kast.", "Ayakkabılarımı birazdan dolaba koyacağım.", "Waar zet jij je schoenen?", "Ayakkabılarını nereye koyacaksın?")),
]))
B.append(("Sinterklaas: {schoen zetten}, {pakjes}", W("""
Sinterklaas = Sinterklaas (5 Aralık bayramı)
de schoen zetten = (hediye için) ayakkabı koymak
het pakje = hediye paketi
de pepernoten = küçük baharatlı kurabiyeler
het liedje = şarkı
de wortel = havuç
het paard = at
de stoomboot = buharlı gemi
cadeautjes = hediyeler
"""), [
S(("Vanavond mag ik mijn schoen zetten.", "Bu akşam ayakkabımı koyabilirim.", "Wat mag Can vanavond doen?", "Can bu akşam ne yapabilir?"),
  ("Ik zette mijn schoen bij de kachel.", "Ayakkabımı sobanın yanına koydum.", "Waar zette jij je schoen?", "Ayakkabını nereye koydun?"),
  ("Morgen kijk ik in mijn schoen.", "Yarın ayakkabıma bakacağım.", "Wat doe jij morgen?", "Yarın ne yapacaksın?")),
S(("Ik doe een wortel in mijn schoen.", "Ayakkabıma bir havuç koyuyorum.", "Wat doe jij in je schoen?", "Ayakkabına ne koyuyorsun?"),
  ("De wortel was weg!", "Havuç gitmişti!", "Wat was weg?", "Ne gitmişti?"),
  ("Het paard eet hem vannacht op.", "At onu bu gece yiyecek.", "Wie eet de wortel op?", "Havucu kim yiyecek?")),
S(("We zingen een liedje voor Sinterklaas.", "Sinterklaas için bir şarkı söylüyoruz.", "Voor wie zingen jullie?", "Kimin için şarkı söylüyorsunuz?"),
  ("We zongen heel hard.", "Çok yüksek sesle söyledik.", "Hoe zongen jullie?", "Nasıl söylediniz?"),
  ("Morgen zingen we weer.", "Yarın yine söyleyeceğiz.", "Wanneer zingen jullie weer?", "Ne zaman yine söyleyeceksiniz?")),
S(("Er zitten pepernoten in mijn schoen!", "Ayakkabımda kurabiyeler var!", "Wat zit er in de schoen?", "Ayakkabıda ne var?"),
  ("Ik at ze allemaal op.", "Hepsini yedim.", "Wat deed jij met de pepernoten?", "Kurabiyeleri ne yaptın?"),
  ("Ik bewaar er straks een paar voor Deniz.", "Birazdan birkaçını Deniz'e ayıracağım.", "Voor wie bewaar jij er een paar?", "Birkaçını kime ayıracaksın?")),
S(("Sinterklaas komt met de stoomboot.", "Sinterklaas buharlı gemiyle geliyor.", "Hoe komt Sinterklaas?", "Sinterklaas nasıl geliyor?"),
  ("We zagen de boot in de haven.", "Gemiyi limanda gördük.", "Waar zagen jullie de boot?", "Gemiyi nerede gördünüz?"),
  ("Volgend jaar gaan we weer kijken.", "Seneye yine izlemeye gideceğiz.", "Wanneer gaan jullie weer kijken?", "Ne zaman yine izlemeye gideceksiniz?")),
S(("Ik pak mijn cadeautje uit.", "Hediyemi açıyorum.", "Wat doe jij?", "Ne yapıyorsun?"),
  ("Ik kreeg een puzzel.", "Bir yapboz aldım.", "Wat kreeg jij?", "Ne aldın?"),
  ("Straks maken we hem samen.", "Birazdan onu birlikte yapacağız.", "Wat doen jullie straks?", "Birazdan ne yapacaksınız?")),
]))
B.append(("Anlatmak: {en toen}, {daarna}, {op het eind}", W("""
en toen = ve sonra (anlatırken)
daarna = ondan sonra
eerst = önce
op het eind = en sonunda
vertellen = anlatmak
wat is er gebeurd? = ne oldu?
plotseling = birden
gelukkig = neyse ki
"""), [
S(("Vertel eens, wat is er gebeurd?", "Anlat bakalım, ne oldu?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Ik ben gevallen en toen huilde ik.", "Düştüm ve sonra ağladım.", "Wat gebeurde er toen?", "Sonra ne oldu?"),
  ("Ik ga het aan papa vertellen.", "Babama anlatacağım.", "Aan wie ga jij het vertellen?", "Kime anlatacaksın?")),
S(("Eerst eten we, daarna spelen we.", "Önce yemek yiyoruz, sonra oynuyoruz.", "Wat doen ze eerst?", "Önce ne yapıyorlar?"),
  ("Eerst hebben we gegeten, daarna gespeeld.", "Önce yemek yedik, sonra oynadık.", "Wat deden ze daarna?", "Sonra ne yaptılar?"),
  ("Eerst gaan we eten, daarna gaan we spelen.", "Önce yemek yiyeceğiz, sonra oynayacağız.", "Wat gaan ze daarna doen?", "Sonra ne yapacaklar?")),
S(("Kijk, de bal rolt weg.", "Bak, top yuvarlanıp gidiyor.", "Wat doet de bal?", "Top ne yapıyor?"),
  ("Plotseling rolde de bal de straat op.", "Birden top sokağa yuvarlandı.", "Waar rolde de bal naartoe?", "Top nereye yuvarlandı?"),
  ("Ik let straks beter op.", "Birazdan daha iyi dikkat edeceğim.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Gelukkig is er niks aan de hand.", "Neyse ki bir şey yok.", "Is er iets aan de hand?", "Bir şey var mı?"),
  ("Gelukkig stopte de auto op tijd.", "Neyse ki araba zamanında durdu.", "Wat deed de auto?", "Araba ne yaptı?"),
  ("Het komt wel goed.", "Her şey yoluna girecek.", "Komt het goed?", "Yoluna girecek mi?")),
S(("Wij lezen een verhaal.", "Bir hikâye okuyoruz.", "Wat lezen jullie?", "Ne okuyorsunuz?"),
  ("Op het eind was de wolf weg.", "Sonunda kurt gitmişti.", "Wat gebeurde er op het eind?", "Sonunda ne oldu?"),
  ("Morgen lezen we het eind nog een keer.", "Yarın sonunu bir kez daha okuyacağız.", "Wat lezen jullie morgen?", "Yarın ne okuyacaksınız?")),
S(("Ik vertel over mijn dag.", "Günümü anlatıyorum.", "Waarover vertel jij?", "Ne hakkında anlatıyorsun?"),
  ("Eerst was ik op school, en toen bij Sanne.", "Önce okuldaydım, sonra Sanne'deydim.", "Waar was jij eerst?", "Önce neredeydin?"),
  ("Morgen vertel ik weer wat ik gedaan heb.", "Yarın yine ne yaptığımı anlatacağım.", "Wat vertel jij morgen?", "Yarın ne anlatacaksın?")),
]))
B.append(("Saymak: {elf} ... {twintig}", W("""
elf = on bir
twaalf = on iki
dertien = on üç
veertien = on dört
vijftien = on beş
zestien = on altı
zeventien = on yedi
achttien = on sekiz
negentien = on dokuz
twintig = yirmi
hoeveel? = kaç tane?
tellen = saymak
"""), [
S(("Ik tel tot twintig.", "Yirmiye kadar sayıyorum.", "Tot hoeveel tel jij?", "Kaça kadar sayıyorsun?"),
  ("Vorig jaar telde ik tot tien.", "Geçen yıl ona kadar sayıyordum.", "Tot hoeveel telde jij vorig jaar?", "Geçen yıl kaça kadar sayıyordun?"),
  ("Straks tel ik tot honderd!", "Birazdan yüze kadar sayacağım!", "Tot hoeveel tel jij straks?", "Birazdan kaça kadar sayacaksın?")),
S(("Er zitten twaalf eieren in de doos.", "Kutuda on iki yumurta var.", "Hoeveel eieren zijn er?", "Kaç yumurta var?"),
  ("Ik brak er één.", "Birini kırdım.", "Hoeveel brak jij?", "Kaç tane kırdın?"),
  ("Nu zijn er nog elf.", "Şimdi on bir tane kaldı.", "Hoeveel zijn er nog?", "Kaç tane kaldı?")),
S(("In mijn klas zitten vijftien kinderen.", "Sınıfımda on beş çocuk var.", "Hoeveel kinderen zitten er in de klas?", "Sınıfta kaç çocuk var?"),
  ("Vandaag waren er maar dertien.", "Bugün sadece on üç kişiydi.", "Hoeveel waren er vandaag?", "Bugün kaç kişiydi?"),
  ("Morgen komt er een nieuw kind.", "Yarın yeni bir çocuk gelecek.", "Wie komt er morgen?", "Yarın kim gelecek?")),
S(("Mijn zus is negen en ik ben vijf.", "Ablam dokuz, ben beş yaşındayım.", "Hoe oud zijn ze?", "Kaç yaşındalar?"),
  ("Opa werd vorige week zeventig.", "Dedem geçen hafta yetmiş yaşına girdi.", "Hoe oud werd opa?", "Dede kaç yaşına girdi?"),
  ("Mijn neef wordt morgen achttien.", "Kuzenim yarın on sekiz yaşına giriyor.", "Hoe oud wordt de neef?", "Kuzen kaç yaşına giriyor?")),
S(("Hoeveel knikkers heb jij?", "Kaç bilyen var?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Ik had er zestien.", "On altı tane vardı.", "Hoeveel had jij er?", "Kaç tane vardı?"),
  ("Ik win er straks nog meer.", "Birazdan daha fazlasını kazanacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Tel je mee? Een, twee, drie!", "Benimle sayar mısın? Bir, iki, üç!", "Wat doen ze?", "Ne yapıyorlar?"),
  ("We telden samen tot twintig.", "Birlikte yirmiye kadar saydık.", "Tot hoeveel telden jullie?", "Kaça kadar saydınız?"),
  ("Bij twintig kom ik je zoeken!", "Yirmide seni aramaya geleceğim!", "Wanneer kom jij zoeken?", "Ne zaman aramaya geleceksin?")),
]))
B.append(("Hayvan bakmak: {voeren}, {aaien}, {uitlaten}", W("""
voeren = beslemek
aaien = okşamak
uitlaten = (köpeği) gezdirmek
het hok = kafes, kulübe
het konijn = tavşan
de vissen = balıklar
het voer = yem, mama
lief = sevimli, uslu
zacht = yumuşak
"""), [
S(("Ik voer het konijn.", "Tavşanı besliyorum.", "Wat doe jij?", "Ne yapıyorsun?"),
  ("Ik gaf hem een wortel.", "Ona bir havuç verdim.", "Wat gaf jij hem?", "Ona ne verdin?"),
  ("Morgen voert Deniz hem.", "Yarın Deniz besleyecek.", "Wie voert hem morgen?", "Yarın kim besleyecek?")),
S(("Mag ik de hond aaien?", "Köpeği okşayabilir miyim?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Ik aaide Max over zijn kop.", "Max'in başını okşadım.", "Wie aaide jij?", "Kimi okşadın?"),
  ("Straks aai ik hem nog een keer.", "Birazdan onu bir kez daha okşayacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Henk laat de hond uit.", "Henk köpeği gezdiriyor.", "Wat doet Henk?", "Henk ne yapıyor?"),
  ("Ik liep mee naar het park.", "Parka kadar onunla yürüdüm.", "Waar liep jij mee naartoe?", "Nereye kadar yürüdün?"),
  ("Vanavond laten we hem samen uit.", "Bu akşam onu birlikte gezdireceğiz.", "Wat doen jullie vanavond?", "Bu akşam ne yapacaksınız?")),
S(("Het konijn is zo zacht.", "Tavşan çok yumuşak.", "Hoe is het konijn?", "Tavşan nasıl?"),
  ("Het konijn sprong uit het hok.", "Tavşan kafesten atladı.", "Waaruit sprong het konijn?", "Tavşan nereden atladı?"),
  ("We doen het hok straks goed dicht.", "Kafesi birazdan iyice kapatacağız.", "Wat doen jullie straks?", "Birazdan ne yapacaksınız?")),
S(("De vissen hebben honger.", "Balıklar aç.", "Wie heeft honger?", "Kim aç?"),
  ("Ik gaf ze te veel voer.", "Onlara çok fazla yem verdim.", "Hoeveel voer gaf jij?", "Ne kadar yem verdin?"),
  ("Morgen geef ik ze een klein beetje.", "Yarın onlara çok az vereceğim.", "Hoeveel geef jij morgen?", "Yarın ne kadar vereceksin?")),
S(("Max is een lieve hond.", "Max uslu bir köpek.", "Wat voor hond is Max?", "Max nasıl bir köpek?"),
  ("Hij likte mijn hand.", "Elimi yaladı.", "Wat likte hij?", "Neyi yaladı?"),
  ("Hij komt morgen weer spelen.", "Yarın yine oynamaya gelecek.", "Wanneer komt hij weer?", "Ne zaman yine gelecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 229
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=230):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[229:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
