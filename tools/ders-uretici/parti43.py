import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Sevmek: {ik vind het leuk}, {ik hou van}", W("""
leuk = hoş, eğlenceli
ik vind het leuk = hoşuma gidiyor
ik vind het niet leuk = hoşuma gitmiyor
saai = sıkıcı
ik hou van = seviyorum
graag = seve seve, severek
het liefst = en çok (tercih)
eng = ürkütücü
"""), [
S(("Ik vind zwemmen leuk.", "Yüzmeyi seviyorum.", "Wat vind jij leuk?", "Neyi seviyorsun?"),
  ("Het zwembad was heel leuk.", "Havuz çok eğlenceliydi.", "Hoe was het zwembad?", "Havuz nasıldı?"),
  ("Zaterdag gaan we weer zwemmen.", "Cumartesi yine yüzmeye gideceğiz.", "Wanneer gaan jullie zwemmen?", "Ne zaman yüzmeye gideceksiniz?")),
S(("Ik hou van mijn mama.", "Annemi seviyorum.", "Van wie hou jij?", "Kimi seviyorsun?"),
  ("Mama gaf me een dikke knuffel.", "Annem bana kocaman sarıldı.", "Wat gaf mama?", "Annesi ne verdi?"),
  ("Ik geef haar straks een tekening.", "Birazdan ona bir resim vereceğim.", "Wat geef jij haar straks?", "Birazdan ona ne vereceksin?")),
S(("Dit spel vind ik saai.", "Bu oyunu sıkıcı buluyorum.", "Hoe vind jij het spel?", "Oyunu nasıl buluyorsun?"),
  ("Het boek was ook saai.", "Kitap da sıkıcıydı.", "Hoe was het boek?", "Kitap nasıldı?"),
  ("Straks doen we iets leuks.", "Birazdan eğlenceli bir şey yapacağız.", "Wat doen jullie straks?", "Birazdan ne yapacaksınız?")),
S(("Ik teken graag.", "Resim yapmayı severim.", "Wat doe jij graag?", "Ne yapmayı seversin?"),
  ("Ik tekende de hele ochtend.", "Bütün sabah resim yaptım.", "Hoe lang tekende jij?", "Ne kadar resim yaptın?"),
  ("Ik ga straks nog meer tekenen.", "Birazdan daha da çok resim yapacağım.", "Wat ga jij straks doen?", "Birazdan ne yapacaksın?")),
S(("Ik eet het liefst pannenkoeken.", "En çok krep yemeyi severim.", "Wat eet jij het liefst?", "En çok ne yemeyi seversin?"),
  ("Oma bakte gisteren pannenkoeken.", "Anneanne dün krep yaptı.", "Wat bakte oma?", "Anneanne ne yaptı?"),
  ("Ik eet er morgen nog een.", "Yarın bir tane daha yiyeceğim.", "Wat eet jij morgen?", "Yarın ne yiyeceksin?")),
S(("Die film vind ik eng.", "O filmi korkutucu buluyorum.", "Hoe vind jij de film?", "Filmi nasıl buluyorsun?"),
  ("Ik keek niet naar het enge stuk.", "Korkunç kısma bakmadım.", "Keek jij naar het enge stuk?", "Korkunç kısma baktın mı?"),
  ("Ik kijk morgen een grappige film.", "Yarın komik bir film izleyeceğim.", "Wat kijk jij morgen?", "Yarın ne izleyeceksin?")),
]))
B.append(("{Aan}/{uit}, {open}/{dicht}", W("""
aan = açık (lamba, cihaz); giyili
uit = kapalı (lamba, cihaz); çıkarılmış
open = açık (kapı, pencere)
dicht = kapalı (kapı, pencere)
doe het licht aan = ışığı aç
doe de deur dicht = kapıyı kapat
de rits = fermuar
de televisie = televizyon
"""), [
S(("Doe het licht aan.", "Işığı aç.", "Wat moet Can doen?", "Can ne yapmalı?"),
  ("Het licht was de hele nacht aan.", "Işık bütün gece açıktı.", "Hoe lang was het licht aan?", "Işık ne kadar açıktı?"),
  ("Ik doe het straks uit.", "Birazdan kapatacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Doe de deur dicht, het is koud.", "Kapıyı kapat, soğuk.", "Waarom moet de deur dicht?", "Kapı neden kapanmalı?"),
  ("De deur stond open.", "Kapı açıktı.", "Hoe stond de deur?", "Kapı nasıldı?"),
  ("Ik doe hem straks wel dicht.", "Birazdan kapatırım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("De televisie is uit.", "Televizyon kapalı.", "Is de televisie aan?", "Televizyon açık mı?"),
  ("Papa deed de televisie uit.", "Babam televizyonu kapattı.", "Wie deed de televisie uit?", "Televizyonu kim kapattı?"),
  ("Na het eten mag hij weer aan.", "Yemekten sonra yine açılabilir.", "Wanneer mag hij aan?", "Ne zaman açılabilir?")),
S(("Doe je rits dicht.", "Fermuarını kapat.", "Wat moet dicht?", "Ne kapanmalı?"),
  ("Mijn rits ging niet dicht.", "Fermuarım kapanmadı.", "Wat ging niet dicht?", "Ne kapanmadı?"),
  ("Mama maakt hem straks.", "Annem birazdan onu tamir edecek.", "Wie maakt de rits?", "Fermuarı kim tamir edecek?")),
S(("Het raam is open.", "Pencere açık.", "Is het raam dicht?", "Pencere kapalı mı?"),
  ("Er vloog een vlieg naar binnen.", "İçeri bir sinek uçtu.", "Wat vloog er naar binnen?", "İçeri ne uçtu?"),
  ("Ik doe het raam straks dicht.", "Pencereyi birazdan kapatacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Doe je schoenen uit.", "Ayakkabılarını çıkar.", "Wat moet Deniz uitdoen?", "Deniz neyi çıkarmalı?"),
  ("Ik deed mijn jas al uit.", "Montumu çoktan çıkardım.", "Wat deed jij al uit?", "Neyi çoktan çıkardın?"),
  ("Ik doe straks mijn pyjama aan.", "Birazdan pijamamı giyeceğim.", "Wat doe jij straks aan?", "Birazdan ne giyeceksin?")),
]))
B.append(("Kurallar: {je moet}, {je mag niet}", W("""
je moet = yapmalısın, zorundasın
je hoeft niet = zorunda değilsin
je mag = yapabilirsin, izin var
je mag niet = yapamazsın, izin yok
dat mag niet = buna izin yok
binnen = içeride
buiten = dışarıda
rennen = koşmak
schreeuwen = bağırmak
"""), [
S(("Je moet je handen wassen.", "Ellerini yıkamalısın.", "Wat moet Can doen?", "Can ne yapmalı?"),
  ("Ik moest ook mijn handen wassen.", "Benim de ellerimi yıkamam gerekti.", "Wat moest jij doen?", "Ne yapman gerekti?"),
  ("Na het spelen moet je ze weer wassen.", "Oyundan sonra yine yıkamalısın.", "Wanneer moet je ze weer wassen?", "Ne zaman yine yıkamalısın?")),
S(("Binnen mag je niet rennen.", "İçeride koşamazsın.", "Waar mag je niet rennen?", "Nerede koşamazsın?"),
  ("Can rende toch door de gang.", "Can yine de koridorda koştu.", "Waar rende Can?", "Can nerede koştu?"),
  ("Buiten mag je straks rennen.", "Birazdan dışarıda koşabilirsin.", "Waar mag je straks rennen?", "Birazdan nerede koşabilirsin?")),
S(("Dat mag niet!", "Buna izin yok!", "Wat zegt juf?", "Öğretmen ne diyor?"),
  ("Hij mocht geen snoep voor het eten.", "Yemekten önce şeker yemesine izin yoktu.", "Wat mocht hij niet?", "Neye izin yoktu?"),
  ("Na het eten mag hij één snoepje.", "Yemekten sonra bir şeker yiyebilir.", "Wat mag hij na het eten?", "Yemekten sonra neye izin var?")),
S(("Je hoeft niet alles op te eten.", "Hepsini bitirmek zorunda değilsin.", "Moet Can alles opeten?", "Can hepsini bitirmeli mi?"),
  ("Ik hoefde niet naar bed.", "Yatmak zorunda değildim.", "Moest jij naar bed?", "Yatmak zorunda mıydın?"),
  ("Morgen hoef ik niet naar school.", "Yarın okula gitmek zorunda değilim.", "Moet jij morgen naar school?", "Yarın okula gitmek zorunda mısın?")),
S(("Niet schreeuwen, de baby slaapt.", "Bağırma, bebek uyuyor.", "Waarom niet schreeuwen?", "Neden bağırmamalı?"),
  ("De baby werd wakker.", "Bebek uyandı.", "Wat gebeurde er?", "Ne oldu?"),
  ("Ik ga zachtjes praten.", "Yavaş konuşacağım.", "Hoe ga jij praten?", "Nasıl konuşacaksın?")),
S(("Mag ik buiten spelen?", "Dışarıda oynayabilir miyim?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Ik mocht tot zes uur buiten blijven.", "Saat altıya kadar dışarıda kalabildim.", "Tot hoe laat mocht jij buiten blijven?", "Saat kaça kadar dışarıda kalabildin?"),
  ("Morgen mag ik bij Sanne spelen.", "Yarın Sanne'de oynayabileceğim.", "Waar mag jij morgen spelen?", "Yarın nerede oynayabileceksin?")),
]))
B.append(("Anaokulunda: {de kring}, {knutselen}", W("""
de kleuterklas = anaokulu sınıfı
de kring = halka, çember (sınıfta oturma)
knutselen = el işi yapmak
de schaar = makas
de lijm = yapıştırıcı
plakken = yapıştırmak
knippen = makasla kesmek
het liedje = şarkı
de juf = öğretmen (kadın)
"""), [
S(("We zitten in de kring.", "Halkada oturuyoruz.", "Waar zitten de kinderen?", "Çocuklar nerede oturuyor?"),
  ("In de kring vertelde ik over oma.", "Halkada anneannemi anlattım.", "Waarover vertelde jij?", "Ne hakkında anlattın?"),
  ("Morgen vertel ik over mijn kat.", "Yarın kedimi anlatacağım.", "Waarover vertel jij morgen?", "Yarın ne anlatacaksın?")),
S(("We gaan knutselen.", "El işi yapacağız.", "Wat gaan ze doen?", "Ne yapacaklar?"),
  ("Ik heb een kroon geknutseld.", "Bir taç yaptım.", "Wat heb jij geknutseld?", "Ne yaptın?"),
  ("Morgen maken we een vlinder.", "Yarın bir kelebek yapacağız.", "Wat maken jullie morgen?", "Yarın ne yapacaksınız?")),
S(("Ik knip met de schaar.", "Makasla kesiyorum.", "Waarmee knip jij?", "Neyle kesiyorsun?"),
  ("Ik knipte een rondje.", "Bir daire kestim.", "Wat knipte jij?", "Ne kestin?"),
  ("Straks plak ik het op papier.", "Birazdan onu kâğıda yapıştıracağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("De lijm plakt aan mijn vingers.", "Yapıştırıcı parmaklarıma yapışıyor.", "Waar plakt de lijm?", "Yapıştırıcı nereye yapışıyor?"),
  ("Ik had overal lijm.", "Her yerim yapıştırıcı olmuştu.", "Waar had jij lijm?", "Neren yapıştırıcı olmuştu?"),
  ("Ik ga straks mijn handen wassen.", "Birazdan ellerimi yıkayacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Juf zingt een liedje.", "Öğretmen bir şarkı söylüyor.", "Wat doet juf?", "Öğretmen ne yapıyor?"),
  ("We zongen samen een liedje.", "Birlikte bir şarkı söyledik.", "Wat deden jullie?", "Ne yaptınız?"),
  ("Morgen leren we een nieuw liedje.", "Yarın yeni bir şarkı öğreneceğiz.", "Wat leren jullie morgen?", "Yarın ne öğreneceksiniz?")),
S(("Mag ik naast jou zitten?", "Senin yanına oturabilir miyim?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Sanne zat vandaag naast mij.", "Sanne bugün yanımda oturdu.", "Wie zat naast jou?", "Yanında kim oturdu?"),
  ("Morgen zit ik naast Deniz.", "Yarın Deniz'in yanına oturacağım.", "Naast wie zit jij morgen?", "Yarın kimin yanına oturacaksın?")),
]))
B.append(("Büyümek: {ik word}, {als ik groot ben}", W("""
worden = olmak (değişerek), -leşmek
ik word vijf = beş yaşına giriyorum
groot = büyük
toen ik klein was = küçükken
als ik groot ben = büyüyünce
de brandweerman = itfaiyeci
de dokter = doktor
de baby = bebek
"""), [
S(("Ik ben vier jaar.", "Dört yaşındayım.", "Hoe oud ben jij?", "Kaç yaşındasın?"),
  ("Vorig jaar was ik drie.", "Geçen yıl üç yaşındaydım.", "Hoe oud was jij vorig jaar?", "Geçen yıl kaç yaşındaydın?"),
  ("Volgende week word ik vijf!", "Gelecek hafta beş yaşına giriyorum!", "Wanneer word jij vijf?", "Ne zaman beş yaşına gireceksin?")),
S(("Ik word al groot.", "Artık büyüyorum.", "Wat word jij?", "Ne oluyorsun?"),
  ("Toen ik klein was, sliep ik veel.", "Küçükken çok uyurdum.", "Wat deed jij toen je klein was?", "Küçükken ne yapardın?"),
  ("Later word ik nog groter.", "İleride daha da büyüyeceğim.", "Wat word jij later?", "İleride ne olacaksın?")),
S(("Als ik groot ben, word ik brandweerman.", "Büyüyünce itfaiyeci olacağım.", "Wat word jij later?", "Büyüyünce ne olacaksın?"),
  ("Ik wilde eerst dokter worden.", "Önce doktor olmak istiyordum.", "Wat wilde jij eerst worden?", "Önce ne olmak istiyordun?"),
  ("Later rijd ik in een grote rode auto.", "İleride büyük kırmızı bir araba süreceğim.", "Waarin rijd jij later?", "İleride neyle gideceksin?")),
S(("Mijn broek is te klein.", "Pantolonum küçük geliyor.", "Hoe is de broek?", "Pantolon nasıl?"),
  ("Ik ben veel gegroeid.", "Çok uzadım.", "Wat is er gebeurd?", "Ne oldu?"),
  ("We kopen morgen een nieuwe.", "Yarın yenisini alacağız.", "Wat kopen jullie morgen?", "Yarın ne alacaksınız?")),
S(("Het wordt donker.", "Hava kararıyor.", "Wat gebeurt er?", "Ne oluyor?"),
  ("Het werd vroeg donker.", "Hava erken karardı.", "Wanneer werd het donker?", "Hava ne zaman karardı?"),
  ("Straks wordt het weer licht.", "Birazdan yine aydınlanacak.", "Wat gebeurt er straks?", "Birazdan ne olacak?")),
S(("Papa wordt boos.", "Babam kızıyor.", "Wat wordt papa?", "Babası ne oluyor?"),
  ("Hij werd boos om de rommel.", "Dağınıklık yüzünden kızdı.", "Waarom werd hij boos?", "Neden kızdı?"),
  ("Als we opruimen, wordt hij weer blij.", "Toplarsak yine sevinecek.", "Wanneer wordt hij weer blij?", "Ne zaman yine sevinecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 224
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=225):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[224:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
