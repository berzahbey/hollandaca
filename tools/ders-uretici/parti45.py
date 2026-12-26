import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("{Ik heb honger}, {ik heb het koud}", W("""
ik heb honger = acıktım
ik heb dorst = susadım
ik heb het koud = üşüyorum
ik heb het warm = sıcakladım
ik heb slaap = uykum var
ik ben moe = yorgunum
het jasje = ceket, mont (küçük)
de deken = battaniye
"""), [
S(("Mama, ik heb honger!", "Anne, acıktım!", "Wat heeft Can?", "Can'ın nesi var?"),
  ("Ik had zo'n honger na het zwemmen.", "Yüzmeden sonra çok acıkmıştım.", "Wanneer had jij honger?", "Ne zaman acıkmıştın?"),
  ("Straks eten we, dan heb je geen honger meer.", "Birazdan yiyeceğiz, o zaman aç olmayacaksın.", "Wanneer eten ze?", "Ne zaman yiyecekler?")),
S(("Ik heb dorst.", "Susadım.", "Wat heeft Deniz?", "Deniz'in nesi var?"),
  ("Ik dronk twee glazen water.", "İki bardak su içtim.", "Hoeveel glazen dronk jij?", "Kaç bardak içtin?"),
  ("Ik neem morgen een flesje mee.", "Yarın yanıma bir şişe alacağım.", "Wat neem jij morgen mee?", "Yarın yanına ne alacaksın?")),
S(("Ik heb het koud.", "Üşüyorum.", "Wat zegt Can?", "Can ne diyor?"),
  ("Ik had het koud in het zwembad.", "Havuzda üşüdüm.", "Waar had jij het koud?", "Nerede üşüdün?"),
  ("Ik doe straks een dikke trui aan.", "Birazdan kalın bir kazak giyeceğim.", "Wat doe jij straks aan?", "Birazdan ne giyeceksin?")),
S(("Ik heb het warm, mag mijn jas uit?", "Sıcakladım, montumu çıkarabilir miyim?", "Wat wil Deniz?", "Deniz ne istiyor?"),
  ("In de auto had ik het heel warm.", "Arabada çok sıcakladım.", "Waar had jij het warm?", "Nerede sıcakladın?"),
  ("We doen straks het raam open.", "Birazdan pencereyi açacağız.", "Wat doen jullie straks?", "Birazdan ne yapacaksınız?")),
S(("Ik heb slaap.", "Uykum var.", "Wat heeft Can?", "Can'ın nesi var?"),
  ("Can viel in de auto in slaap.", "Can arabada uyuyakaldı.", "Waar viel Can in slaap?", "Can nerede uyuyakaldı?"),
  ("Hij gaat vanavond vroeg naar bed.", "Bu akşam erken yatacak.", "Wanneer gaat hij naar bed?", "Ne zaman yatacak?")),
S(("Ben je moe?", "Yorgun musun?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("Ik was zo moe na het feest.", "Partiden sonra çok yorgundum.", "Wanneer was jij moe?", "Ne zaman yorgundun?"),
  ("Morgen slapen we lekker uit.", "Yarın keyifle geç kalkacağız.", "Wat doen jullie morgen?", "Yarın ne yapacaksınız?")),
]))
B.append(("Otobüs ve tren: {instappen}, {uitstappen}", W("""
de bus = otobüs
de trein = tren
instappen = binmek
uitstappen = inmek
de halte = durak
het perron = peron
achterop = (bisiklette) arkada
de stoel = koltuk
wachten op = beklemek
"""), [
S(("Daar komt de bus. Instappen!", "İşte otobüs geliyor. Binin!", "Wat moeten ze doen?", "Ne yapmalılar?"),
  ("We stapten bij de school in.", "Okulun orada bindik.", "Waar stapten jullie in?", "Nereden bindiniz?"),
  ("We stappen bij de volgende halte uit.", "Bir sonraki durakta ineceğiz.", "Waar stappen jullie uit?", "Nerede ineceksiniz?")),
S(("We wachten op de trein.", "Treni bekliyoruz.", "Waarop wachten ze?", "Neyi bekliyorlar?"),
  ("De trein was te laat.", "Tren gecikti.", "Was de trein op tijd?", "Tren zamanında mıydı?"),
  ("Hij komt over vijf minuten.", "Beş dakika sonra gelecek.", "Wanneer komt de trein?", "Tren ne zaman gelecek?")),
S(("Ik wil bij het raam zitten.", "Pencere kenarında oturmak istiyorum.", "Waar wil Can zitten?", "Can nerede oturmak istiyor?"),
  ("Ik zat bij het raam en zag koeien.", "Pencere kenarında oturdum ve inekleri gördüm.", "Wat zag jij?", "Ne gördün?"),
  ("Op de terugweg zit jij bij het raam.", "Dönüşte sen pencere kenarında oturacaksın.", "Wie zit op de terugweg bij het raam?", "Dönüşte kim pencere kenarında oturacak?")),
S(("Ik zit achterop bij papa.", "Babamın bisikletinin arkasında oturuyorum.", "Waar zit Can?", "Can nerede oturuyor?"),
  ("Ik zat de hele weg achterop.", "Bütün yol arkada oturdum.", "Waar zat jij?", "Nerede oturdun?"),
  ("Volgend jaar fiets ik zelf.", "Seneye kendim bisiklet süreceğim.", "Wat doe jij volgend jaar?", "Seneye ne yapacaksın?")),
S(("Hou je goed vast!", "Sıkı tutun!", "Wat moet Can doen?", "Can ne yapmalı?"),
  ("De bus remde heel hard.", "Otobüs çok sert fren yaptı.", "Wat deed de bus?", "Otobüs ne yaptı?"),
  ("Ik hou me straks goed vast.", "Birazdan sıkı tutunacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Hier moeten we eruit.", "Burada inmemiz lazım.", "Wat moeten ze doen?", "Ne yapmaları lazım?"),
  ("We stapten te laat uit.", "Çok geç indik.", "Wanneer stapten jullie uit?", "Ne zaman indiniz?"),
  ("We lopen straks terug.", "Birazdan geri yürüyeceğiz.", "Wat doen jullie straks?", "Birazdan ne yapacaksınız?")),
]))
B.append(("{Zelf}, {alleen}, {samen}", W("""
zelf = kendim, kendin
alleen = yalnız, tek başına
samen = birlikte
iedereen = herkes
niemand = hiç kimse
met z'n tweeën = iki kişi, ikimiz
helemaal = tamamen
"""), [
S(("Ik kan het zelf!", "Kendim yapabilirim!", "Wat zegt Can?", "Can ne diyor?"),
  ("Ik heb mijn veters zelf gestrikt.", "Bağcıklarımı kendim bağladım.", "Wat heb jij zelf gedaan?", "Neyi kendin yaptın?"),
  ("Morgen smeer ik zelf mijn brood.", "Yarın ekmeğimi kendim süreceğim.", "Wat doe jij morgen zelf?", "Yarın neyi kendin yapacaksın?")),
S(("Ik wil niet alleen slapen.", "Yalnız uyumak istemiyorum.", "Wat wil Can niet?", "Can ne istemiyor?"),
  ("Ik sliep gisteren bij Deniz.", "Dün Deniz'in yanında uyudum.", "Waar sliep jij gisteren?", "Dün nerede uyudun?"),
  ("Vannacht slaap ik weer alleen.", "Bu gece yine yalnız uyuyacağım.", "Hoe slaap jij vannacht?", "Bu gece nasıl uyuyacaksın?")),
S(("We doen het samen.", "Birlikte yapıyoruz.", "Hoe doen ze het?", "Nasıl yapıyorlar?"),
  ("We bouwden samen een kasteel.", "Birlikte bir kale yaptık.", "Wat bouwden jullie?", "Ne yaptınız?"),
  ("Morgen bouwen we een nog groter kasteel.", "Yarın daha da büyük bir kale yapacağız.", "Wat bouwen jullie morgen?", "Yarın ne yapacaksınız?")),
S(("Iedereen is er.", "Herkes burada.", "Wie is er?", "Kim burada?"),
  ("Niemand was te laat.", "Kimse geç kalmadı.", "Wie was te laat?", "Kim geç kaldı?"),
  ("Straks gaat iedereen naar huis.", "Birazdan herkes eve gidecek.", "Wie gaat straks naar huis?", "Birazdan kim eve gidecek?")),
S(("We zijn met z'n tweeën.", "İki kişiyiz.", "Met hoeveel zijn ze?", "Kaç kişiler?"),
  ("We speelden met z'n vieren.", "Dört kişi oynadık.", "Met hoeveel speelden jullie?", "Kaç kişi oynadınız?"),
  ("Morgen zijn we met z'n drieën.", "Yarın üç kişi olacağız.", "Met hoeveel zijn jullie morgen?", "Yarın kaç kişi olacaksınız?")),
S(("Ik heb mijn bord helemaal leeg!", "Tabağımı tamamen bitirdim!", "Hoe is het bord?", "Tabak nasıl?"),
  ("Ik heb het helemaal alleen gedaan.", "Tamamen tek başıma yaptım.", "Wie heeft het gedaan?", "Kim yaptı?"),
  ("Straks doe ik het weer zelf.", "Birazdan yine kendim yapacağım.", "Wie doet het straks?", "Birazdan kim yapacak?")),
]))
B.append(("Görüntülü arama: {hoor je me?}", W("""
bellen = telefon etmek, aramak
videobellen = görüntülü aramak
hoor je me? = beni duyuyor musun?
ik zie je niet = seni göremiyorum
zwaaien = el sallamak
doei = hoşça kal (samimi)
de telefoon = telefon
ophangen = telefonu kapatmak
"""), [
S(("We bellen met oma.", "Anneanneyle konuşuyoruz.", "Met wie bellen ze?", "Kiminle konuşuyorlar?"),
  ("We belden gisteren ook.", "Dün de konuştuk.", "Wanneer belden jullie?", "Ne zaman konuştunuz?"),
  ("Zondag bellen we weer.", "Pazar yine arayacağız.", "Wanneer bellen jullie weer?", "Ne zaman yine arayacaksınız?")),
S(("Oma, hoor je me?", "Anneanne, beni duyuyor musun?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Oma hoorde ons niet.", "Anneanne bizi duymadı.", "Wie hoorde jullie niet?", "Sizi kim duymadı?"),
  ("Papa zet het geluid straks harder.", "Babam birazdan sesi açacak.", "Wat doet papa straks?", "Babası birazdan ne yapacak?")),
S(("Ik zie je niet!", "Seni göremiyorum!", "Wat zegt oma?", "Anneanne ne diyor?"),
  ("Oma had haar vinger op de camera.", "Anneanne parmağını kameraya koymuştu.", "Waar had oma haar vinger?", "Anneanne parmağını nereye koymuştu?"),
  ("Ze haalt haar vinger straks weg.", "Birazdan parmağını çekecek.", "Wat doet oma straks?", "Anneanne birazdan ne yapacak?")),
S(("Can zwaait naar opa.", "Can dedesine el sallıyor.", "Naar wie zwaait Can?", "Can kime el sallıyor?"),
  ("Opa zwaaide terug.", "Dede de el salladı.", "Wat deed opa?", "Dede ne yaptı?"),
  ("Straks laat ik mijn tekening zien.", "Birazdan resmimi göstereceğim.", "Wat laat Can straks zien?", "Can birazdan ne gösterecek?")),
S(("Doei oma! Dag opa!", "Hoşça kal anneanne! Güle güle dede!", "Wat zegt Can?", "Can ne diyor?"),
  ("Mama hing op.", "Annem telefonu kapattı.", "Wat deed mama?", "Annesi ne yaptı?"),
  ("Volgende week komen ze op bezoek.", "Gelecek hafta ziyarete gelecekler.", "Wanneer komen ze op bezoek?", "Ne zaman ziyarete gelecekler?")),
S(("Mag ik de telefoon vasthouden?", "Telefonu tutabilir miyim?", "Wat wil Can?", "Can ne istiyor?"),
  ("De telefoon viel op de grond.", "Telefon yere düştü.", "Wat viel er?", "Ne düştü?"),
  ("Ik houd hem straks met twee handen vast.", "Birazdan iki elimle tutacağım.", "Hoe houdt hij hem straks vast?", "Birazdan onu nasıl tutacak?")),
]))
B.append(("Masal: {er was eens}", W("""
er was eens = bir varmış bir yokmuş
lang geleden = çok uzun zaman önce
de koning = kral
de prinses = prenses
de draak = ejderha
het bos = orman
de heks = cadı
en ze leefden nog lang en gelukkig = ve sonsuza dek mutlu yaşadılar
het sprookje = masal
"""), [
S(("Papa leest een sprookje voor.", "Babam bir masal okuyor.", "Wat leest papa voor?", "Babası ne okuyor?"),
  ("Er was eens een koning.", "Bir varmış bir yokmuş, bir kral varmış.", "Wie was er eens?", "Bir zamanlar kim varmış?"),
  ("Morgen lees ik een ander sprookje.", "Yarın başka bir masal okuyacağım.", "Wat leest papa morgen?", "Babası yarın ne okuyacak?")),
S(("Ik ben bang voor de draak.", "Ejderhadan korkuyorum.", "Waar is Can bang voor?", "Can neden korkuyor?"),
  ("De draak woonde in een grot.", "Ejderha bir mağarada yaşarmış.", "Waar woonde de draak?", "Ejderha nerede yaşarmış?"),
  ("Straks komt de ridder.", "Birazdan şövalye gelecek.", "Wie komt er straks?", "Birazdan kim gelecek?")),
S(("Het meisje loopt door het bos.", "Kız ormanda yürüyor.", "Waar loopt het meisje?", "Kız nerede yürüyor?"),
  ("Lang geleden woonde er een heks in het bos.", "Çok uzun zaman önce ormanda bir cadı yaşarmış.", "Wie woonde er in het bos?", "Ormanda kim yaşarmış?"),
  ("Wat gaat er nu gebeuren?", "Şimdi ne olacak?", "Wat vraagt Can?", "Can ne soruyor?")),
S(("De prinses zit in de toren.", "Prenses kulede.", "Waar zit de prinses?", "Prenses nerede?"),
  ("De prinses had heel lang haar.", "Prensesin çok uzun saçı varmış.", "Wat had de prinses?", "Prensesin neyi varmış?"),
  ("Morgen hoor je hoe het afloopt.", "Yarın nasıl bittiğini duyacaksın.", "Wanneer hoort Can het eind?", "Can sonunu ne zaman duyacak?")),
S(("Dit sprookje vind ik mooi.", "Bu masalı güzel buluyorum.", "Hoe vindt Deniz het sprookje?", "Deniz masalı nasıl buluyor?"),
  ("En ze leefden nog lang en gelukkig.", "Ve sonsuza dek mutlu yaşadılar.", "Hoe leefden ze?", "Nasıl yaşadılar?"),
  ("Morgen wil ik het nog een keer horen.", "Yarın bir kez daha dinlemek istiyorum.", "Wat wil Deniz morgen?", "Deniz yarın ne istiyor?")),
S(("Nog één sprookje, alsjeblieft!", "Bir masal daha, lütfen!", "Wat wil Can?", "Can ne istiyor?"),
  ("Papa las er gisteren drie.", "Babam dün üç tane okudu.", "Hoeveel las papa gisteren?", "Babası dün kaç tane okudu?"),
  ("Vanavond leest mama.", "Bu akşam annem okuyacak.", "Wie leest vanavond?", "Bu akşam kim okuyacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 234
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=235):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[234:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
