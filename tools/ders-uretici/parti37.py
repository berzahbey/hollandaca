# Aşama 1 temel bölümleri (195-199): 2-3 yaş çocuğun ilk dili. Kısa cümleler, bağlaç yok.
import json, sys; sys.path.insert(0, "/home/user/gen")
from common import S, W
B = []
B.append(("Ja, nee, niet, geen (evet, hayır, değil, yok)", W("""
ja = evet
nee = hayır
niet = değil, -me (fiille)
geen = hiç, yok (isimle)
wel = (aslında) evet, -iyor işte
ook = de, da
ook niet = o da değil
lekker = lezzetli, güzel
koud = soğuk
warm = sıcak
moe = yorgun
het eten = yemek
de jas = mont
de honger = açlık
"""), [
S(("Nee, ik wil niet.", "Hayır, istemiyorum.", "Wil jij?", "İstiyor musun?"),
  ("Nee, ik wilde niet.", "Hayır, istemedim.", "Wilde jij?", "İstedin mi?"),
  ("Nee, ik ga het niet doen.", "Hayır, yapmayacağım.", "Ga jij het doen?", "Yapacak mısın?")),
S(("Ja, het is lekker.", "Evet, lezzetli.", "Is het lekker?", "Lezzetli mi?"),
  ("Ja, het was lekker.", "Evet, lezzetliydi.", "Was het lekker?", "Lezzetli miydi?"),
  ("Het wordt vast lekker.", "Kesin lezzetli olacak.", "Wordt het lekker?", "Lezzetli olacak mı?")),
S(("Ik heb geen honger.", "Aç değilim.", "Heb jij honger?", "Aç mısın?"),
  ("Ik had geen honger.", "Aç değildim.", "Had jij honger?", "Aç mıydın?"),
  ("Straks heb ik wel honger.", "Birazdan acıkacağım.", "Heb jij straks honger?", "Birazdan acıkacak mısın?")),
S(("Ik ben niet moe.", "Yorgun değilim.", "Ben jij moe?", "Yorgun musun?"),
  ("Ik was gisteren wel moe.", "Dün ama yorgundum.", "Was jij gisteren moe?", "Dün yorgun muydun?"),
  ("Morgen ben ik vast moe.", "Yarın kesin yorgun olacağım.", "Ben jij morgen moe?", "Yarın yorgun olacak mısın?")),
S(("Het eten is niet warm.", "Yemek sıcak değil.", "Is het eten warm?", "Yemek sıcak mı?"),
  ("Het eten was koud.", "Yemek soğuktu.", "Was het eten warm?", "Yemek sıcak mıydı?"),
  ("Ik ga het eten warm maken.", "Yemeği ısıtacağım.", "Wat ga jij doen?", "Ne yapacaksın?")),
S(("Ik heb geen jas aan.", "Üstümde mont yok.", "Heb jij een jas aan?", "Üstünde mont var mı?"),
  ("Ik had geen jas bij me.", "Yanımda mont yoktu.", "Had jij een jas bij je?", "Yanında mont var mıydı?"),
  ("Morgen doe ik wel een jas aan.", "Yarın mont giyeceğim.", "Doe jij morgen een jas aan?", "Yarın mont giyecek misin?")),
S(("Ik wil ook water.", "Ben de su istiyorum.", "Wat wil jij?", "Ne istiyorsun?"),
  ("Ik heb ook water gedronken.", "Ben de su içtim.", "Wat heb jij gedronken?", "Ne içtin?"),
  ("Ik ga ook water drinken.", "Ben de su içeceğim.", "Wat ga jij drinken?", "Ne içeceksin?")),
S(("Ik ook niet.", "Ben de değil.", "Jij ook niet?", "Sen de mi değil?"),
  ("Zij wilde ook niet.", "O da istemedi.", "Wilde zij?", "O istedi mi?"),
  ("Hij gaat ook niet mee.", "O da gelmeyecek.", "Gaat hij mee?", "O geliyor mu?")),
S(("Nee, dat mag niet.", "Hayır, o yasak.", "Mag dat?", "Bu olur mu?"),
  ("Dat mocht niet.", "O yasaktı.", "Mocht dat?", "O serbest miydi?"),
  ("Dat mag morgen wel.", "Yarın olur.", "Mag dat morgen?", "Yarın olur mu?")),
S(("Er is geen melk.", "Süt yok.", "Is er melk?", "Süt var mı?"),
  ("Er was geen melk.", "Süt yoktu.", "Was er melk?", "Süt var mıydı?"),
  ("Ik ga melk kopen.", "Süt alacağım.", "Wat ga jij kopen?", "Ne alacaksın?")),
]))
B.append(("Kijk! dit, dat, hier, daar", W("""
kijk = bak
dit = bu (yakında, het kelimeleri)
dat = şu, o (uzakta, het kelimeleri)
deze = bu (de kelimeleri)
die = şu, o (de kelimeleri)
hier = burada
daar = orada
wat is dat? = o ne?
de bal = top
de hond = köpek
de auto = araba
het boek = kitap
groot = büyük
klein = küçük
mooi = güzel
"""), [
S(("Kijk, een hond!", "Bak, bir köpek!", "Wat zie jij?", "Ne görüyorsun?"),
  ("Ik heb een hond gezien.", "Bir köpek gördüm.", "Wat heb jij gezien?", "Ne gördün?"),
  ("We gaan de hond zien.", "Köpeği göreceğiz.", "Wat gaan we zien?", "Ne göreceğiz?")),
S(("Wat is dat?", "O ne?", "Wat vraagt hij?", "Ne soruyor?"),
  ("Wat was dat?", "O neydi?", "Wat vroeg hij?", "Ne sordu?"),
  ("Dat ga ik vragen.", "Onu soracağım.", "Wat ga jij doen?", "Ne yapacaksın?")),
S(("Dat is een auto.", "O bir araba.", "Wat is dat?", "O ne?"),
  ("Dat was een grote auto.", "O büyük bir arabaydı.", "Wat was dat?", "O neydi?"),
  ("Dat wordt mijn auto.", "O benim arabam olacak.", "Wat wordt jouw auto?", "Senin araban hangisi olacak?")),
S(("De bal is hier.", "Top burada.", "Waar is de bal?", "Top nerede?"),
  ("De bal was daar.", "Top oradaydı.", "Waar was de bal?", "Top neredeydi?"),
  ("Ik leg de bal hier.", "Topu buraya koyacağım.", "Waar leg jij de bal?", "Topu nereye koyacaksın?")),
S(("Dit boek is mooi.", "Bu kitap güzel.", "Is dit boek mooi?", "Bu kitap güzel mi?"),
  ("Dat boek was mooi.", "O kitap güzeldi.", "Was dat boek mooi?", "O kitap güzel miydi?"),
  ("Ik ga dit boek lezen.", "Bu kitabı okuyacağım.", "Welk boek ga jij lezen?", "Hangi kitabı okuyacaksın?")),
S(("Deze hond is klein.", "Bu köpek küçük.", "Is deze hond groot?", "Bu köpek büyük mü?"),
  ("Die hond was groot.", "O köpek büyüktü.", "Was die hond klein?", "O köpek küçük müydü?"),
  ("Deze hond wordt groot.", "Bu köpek büyüyecek.", "Wordt deze hond groot?", "Bu köpek büyüyecek mi?")),
S(("Ik wil deze.", "Bunu istiyorum.", "Welke wil jij?", "Hangisini istiyorsun?"),
  ("Ik wilde die.", "Onu istedim.", "Welke wilde jij?", "Hangisini istedin?"),
  ("Ik neem deze.", "Bunu alacağım.", "Welke neem jij?", "Hangisini alacaksın?")),
S(("Kom hier!", "Buraya gel!", "Wat zegt mama?", "Annem ne diyor?"),
  ("Ik kwam hier.", "Buraya geldim.", "Waar kwam jij?", "Nereye geldin?"),
  ("Ik kom zo.", "Birazdan geliyorum.", "Wanneer kom jij?", "Ne zaman geliyorsun?")),
S(("Papa zit daar.", "Babam orada oturuyor.", "Waar zit papa?", "Babam nerede oturuyor?"),
  ("Papa zat daar.", "Babam orada oturuyordu.", "Waar zat papa?", "Babam nerede oturuyordu?"),
  ("Papa gaat daar zitten.", "Babam oraya oturacak.", "Waar gaat papa zitten?", "Babam nereye oturacak?")),
S(("Kijk, dit is mijn huis.", "Bak, bu benim evim.", "Wat is dit?", "Bu ne?"),
  ("Dit was mijn school.", "Burası benim okulumdu.", "Wat was dit?", "Burası neydi?"),
  ("Hier komt ons nieuwe huis.", "Yeni evimiz buraya yapılacak.", "Wat komt hier?", "Buraya ne yapılacak?")),
]))
B.append(("ik, jij, hij, zij, wij: mijn, jouw", W("""
ik = ben
jij, je = sen
hij = o (erkek)
zij, ze = o (kadın)
wij, we = biz
jullie = siz
zij, ze = onlar
mijn = benim
jouw, je = senin
zijn = onun (erkek)
haar = onun (kadın)
ons, onze = bizim
mij = bana, beni
jou = sana, seni
"""), [
S(("Ik ben thuis.", "Evdeyim.", "Waar ben jij?", "Neredesin?"),
  ("Ik was gisteren thuis.", "Dün evdeydim.", "Waar was jij gisteren?", "Dün neredeydin?"),
  ("Ik ben straks thuis.", "Birazdan evde olacağım.", "Wanneer ben jij thuis?", "Ne zaman evde olacaksın?")),
S(("Hij is mijn zoon.", "O benim oğlum.", "Wie is hij?", "O kim?"),
  ("Hij was een lieve baby.", "O tatlı bir bebekti.", "Wat was hij?", "O neydi?"),
  ("Hij wordt een grote jongen.", "Kocaman bir oğlan olacak.", "Wat wordt hij?", "O ne olacak?")),
S(("Zij is mijn vrouw.", "O benim karım.", "Wie is zij?", "O kim?"),
  ("Zij was gisteren ziek.", "O dün hastaydı.", "Wie was ziek?", "Kim hastaydı?"),
  ("Zij gaat morgen werken.", "O yarın çalışacak.", "Wat gaat zij doen?", "O ne yapacak?")),
S(("Dat is mijn jas.", "O benim montum.", "Van wie is die jas?", "O mont kimin?"),
  ("Dat was jouw jas.", "O senin montundu.", "Van wie was die jas?", "O mont kimindi?"),
  ("Dit wordt jouw nieuwe jas.", "Bu senin yeni montun olacak.", "Wat wordt dit?", "Bu ne olacak?")),
S(("Waar is je fiets?", "Bisikletin nerede?", "Wat vraagt hij?", "Ne soruyor?"),
  ("Mijn fiets stond hier.", "Bisikletim buradaydı.", "Waar stond jouw fiets?", "Bisikletin neredeydi?"),
  ("Ik ga mijn fiets zoeken.", "Bisikletimi arayacağım.", "Wat ga jij zoeken?", "Ne arayacaksın?")),
S(("Wij eten samen.", "Birlikte yiyoruz.", "Wat doen jullie?", "Ne yapıyorsunuz?"),
  ("Wij hebben samen gegeten.", "Birlikte yedik.", "Wat hebben jullie gedaan?", "Ne yaptınız?"),
  ("Wij gaan samen eten.", "Birlikte yiyeceğiz.", "Wat gaan jullie doen?", "Ne yapacaksınız?")),
S(("Zij spelen buiten.", "Onlar dışarıda oynuyor.", "Waar spelen zij?", "Onlar nerede oynuyor?"),
  ("Zij hebben buiten gespeeld.", "Onlar dışarıda oynadı.", "Waar hebben zij gespeeld?", "Onlar nerede oynadı?"),
  ("Zij gaan buiten spelen.", "Onlar dışarıda oynayacak.", "Waar gaan zij spelen?", "Onlar nerede oynayacak?")),
S(("Help je mij?", "Bana yardım eder misin?", "Wat vraagt zij?", "Ne soruyor?"),
  ("Jij hebt mij geholpen.", "Sen bana yardım ettin.", "Wie heeft jou geholpen?", "Sana kim yardım etti?"),
  ("Ik ga jou helpen.", "Sana yardım edeceğim.", "Wie gaat mij helpen?", "Bana kim yardım edecek?")),
S(("Zijn bal is rood.", "Onun topu kırmızı.", "Welke kleur heeft zijn bal?", "Onun topu ne renk?"),
  ("Haar tas was zwaar.", "Onun çantası ağırdı.", "Hoe was haar tas?", "Onun çantası nasıldı?"),
  ("Onze kinderen gaan mee.", "Bizim çocuklar da gelecek.", "Wie gaat mee?", "Kim geliyor?")),
S(("Jullie zijn welkom.", "Hoş geldiniz.", "Wat zegt hij?", "Ne diyor?"),
  ("Jullie waren te laat.", "Siz geç kaldınız.", "Wie was te laat?", "Kim geç kaldı?"),
  ("Jullie gaan morgen mee.", "Siz yarın geleceksiniz.", "Wie gaat morgen mee?", "Yarın kim gelecek?")),
]))
B.append(("Waar is ...? in, op, onder, naast", W("""
waar = nerede
waar is ...? = ... nerede?
in = içinde
op = üstünde
onder = altında
naast = yanında
achter = arkasında
voor = önünde
de tafel = masa
de stoel = sandalye
de kast = dolap
de doos = kutu
de sleutel = anahtar
de schoen = ayakkabı
de kat = kedi
"""), [
S(("Waar is de kat?", "Kedi nerede?", "Wat vraagt hij?", "Ne soruyor?"),
  ("Waar was de kat?", "Kedi neredeydi?", "Wat vroeg hij?", "Ne sordu?"),
  ("Ik ga de kat zoeken.", "Kediyi arayacağım.", "Wat ga jij zoeken?", "Ne arayacaksın?")),
S(("De kat zit onder de tafel.", "Kedi masanın altında.", "Waar zit de kat?", "Kedi nerede?"),
  ("De kat zat onder de stoel.", "Kedi sandalyenin altındaydı.", "Waar zat de kat?", "Kedi neredeydi?"),
  ("De kat gaat onder het bed liggen.", "Kedi yatağın altına yatacak.", "Waar gaat de kat liggen?", "Kedi nereye yatacak?")),
S(("De sleutel ligt op de tafel.", "Anahtar masanın üstünde.", "Waar ligt de sleutel?", "Anahtar nerede?"),
  ("De sleutel lag op de kast.", "Anahtar dolabın üstündeydi.", "Waar lag de sleutel?", "Anahtar neredeydi?"),
  ("Ik leg de sleutel op de kast.", "Anahtarı dolabın üstüne koyacağım.", "Waar leg jij de sleutel?", "Anahtarı nereye koyacaksın?")),
S(("Het speelgoed zit in de doos.", "Oyuncaklar kutunun içinde.", "Waar zit het speelgoed?", "Oyuncaklar nerede?"),
  ("Het speelgoed zat in de kast.", "Oyuncaklar dolaptaydı.", "Waar zat het speelgoed?", "Oyuncaklar neredeydi?"),
  ("Ik doe het speelgoed in de doos.", "Oyuncakları kutuya koyacağım.", "Waar doe jij het speelgoed?", "Oyuncakları nereye koyacaksın?")),
S(("Mijn schoen staat naast de deur.", "Ayakkabım kapının yanında.", "Waar staat jouw schoen?", "Ayakkabın nerede?"),
  ("Mijn schoen stond achter de deur.", "Ayakkabım kapının arkasındaydı.", "Waar stond jouw schoen?", "Ayakkabın neredeydi?"),
  ("Ik zet mijn schoenen naast de deur.", "Ayakkabılarımı kapının yanına koyacağım.", "Waar zet jij je schoenen?", "Ayakkabılarını nereye koyacaksın?")),
S(("Ik zit naast mama.", "Annemin yanında oturuyorum.", "Naast wie zit jij?", "Kimin yanında oturuyorsun?"),
  ("Ik zat naast papa.", "Babamın yanında oturdum.", "Naast wie zat jij?", "Kimin yanında oturdun?"),
  ("Ik ga naast oma zitten.", "Babaannemin yanına oturacağım.", "Naast wie ga jij zitten?", "Kimin yanına oturacaksın?")),
S(("De auto staat voor het huis.", "Araba evin önünde.", "Waar staat de auto?", "Araba nerede?"),
  ("De auto stond achter het huis.", "Araba evin arkasındaydı.", "Waar stond de auto?", "Araba neredeydi?"),
  ("Ik zet de auto voor het huis.", "Arabayı evin önüne koyacağım.", "Waar zet jij de auto?", "Arabayı nereye koyacaksın?")),
S(("Waar zijn mijn sleutels?", "Anahtarlarım nerede?", "Wat zoekt hij?", "Ne arıyor?"),
  ("Ze waren in mijn jas.", "Montumun içindeydiler.", "Waar waren ze?", "Neredeydiler?"),
  ("Ik ga ze in mijn tas doen.", "Onları çantama koyacağım.", "Waar ga jij ze doen?", "Onları nereye koyacaksın?")),
S(("Wat zit in de doos?", "Kutunun içinde ne var?", "Wat vraagt zij?", "Ne soruyor?"),
  ("Er zat een cadeau in.", "İçinde bir hediye vardı.", "Wat zat erin?", "İçinde ne vardı?"),
  ("Ik ga de doos openmaken.", "Kutuyu açacağım.", "Wat ga jij doen?", "Ne yapacaksın?")),
S(("Het boek ligt onder het bed.", "Kitap yatağın altında.", "Waar ligt het boek?", "Kitap nerede?"),
  ("Het boek lag in de tas.", "Kitap çantadaydı.", "Waar lag het boek?", "Kitap neredeydi?"),
  ("Ik leg het boek op de tafel.", "Kitabı masaya koyacağım.", "Waar leg jij het boek?", "Kitabı nereye koyacaksın?")),
]))
B.append(("İlk sözler: meer, op, kapot, klaar, weg, nog een keer", W("""
meer = daha, daha çok
nog = daha, hâlâ
nog een keer = bir daha
op = bitti (yemek için: het is op)
kapot = bozuk, kırık
klaar = hazır, bitti (iş için)
weg = gitti, kayboldu
uit = kapalı, bitti
aan = açık (ışık, TV)
vies = kirli, iğrenç
schoon = temiz
pijn = acı, ağrı
au = ah, of (acıyınca)
helpen = yardım etmek
"""), [
S(("Nog een keer!", "Bir daha!", "Wat wil het kind?", "Çocuk ne istiyor?"),
  ("We hebben het nog een keer gedaan.", "Bir daha yaptık.", "Wat hebben jullie gedaan?", "Ne yaptınız?"),
  ("We gaan het nog een keer doen.", "Bir daha yapacağız.", "Wat gaan jullie doen?", "Ne yapacaksınız?")),
S(("Mag ik meer?", "Biraz daha alabilir miyim?", "Wat vraagt het kind?", "Çocuk ne istiyor?"),
  ("Ik heb meer gekregen.", "Daha fazla aldım.", "Wat heb jij gekregen?", "Ne aldın?"),
  ("Je krijgt straks meer.", "Birazdan daha alacaksın.", "Wanneer krijg ik meer?", "Ne zaman daha alacağım?")),
S(("De koekjes zijn op.", "Kurabiyeler bitti.", "Zijn er nog koekjes?", "Hâlâ kurabiye var mı?"),
  ("De melk was op.", "Süt bitmişti.", "Was er nog melk?", "Hâlâ süt var mıydı?"),
  ("Morgen koop ik nieuwe koekjes.", "Yarın yeni kurabiye alacağım.", "Wat koop jij morgen?", "Yarın ne alacaksın?")),
S(("Mijn auto is kapot.", "Arabam bozuk.", "Wat is er met jouw auto?", "Arabana ne oldu?"),
  ("Het speelgoed is kapot gegaan.", "Oyuncak kırıldı.", "Wat is kapot gegaan?", "Ne kırıldı?"),
  ("Papa gaat het maken.", "Babam onu tamir edecek.", "Wie gaat het maken?", "Onu kim tamir edecek?")),
S(("Ik ben klaar!", "Bitirdim!", "Ben jij klaar?", "Bitirdin mi?"),
  ("Ik was snel klaar.", "Çabuk bitirdim.", "Was jij snel klaar?", "Çabuk bitirdin mi?"),
  ("Ik ben zo klaar.", "Birazdan bitiriyorum.", "Ben jij zo klaar?", "Birazdan bitiriyor musun?")),
S(("De vogel is weg.", "Kuş gitti.", "Waar is de vogel?", "Kuş nerede?"),
  ("Mijn sleutel was weg.", "Anahtarım kaybolmuştu.", "Wat was weg?", "Ne kaybolmuştu?"),
  ("Wij gaan straks weg.", "Birazdan çıkıyoruz.", "Wanneer gaan jullie weg?", "Ne zaman çıkıyorsunuz?")),
S(("Het licht is uit.", "Işık kapalı.", "Is het licht aan?", "Işık açık mı?"),
  ("Ik heb het licht uitgedaan.", "Işığı kapattım.", "Wat heb jij gedaan?", "Ne yaptın?"),
  ("Ik doe het licht aan.", "Işığı açacağım.", "Wat doe jij?", "Ne yapıyorsun?")),
S(("Au, dat doet pijn!", "Of, acıyor!", "Doet het pijn?", "Acıyor mu?"),
  ("Mijn knie deed pijn.", "Dizim ağrıdı.", "Wat deed pijn?", "Neren ağrıdı?"),
  ("Het gaat zo over.", "Birazdan geçecek.", "Gaat het over?", "Geçecek mi?")),
S(("Je handen zijn vies.", "Ellerin kirli.", "Zijn mijn handen schoon?", "Ellerim temiz mi?"),
  ("Mijn broek was vies.", "Pantolonum kirliydi.", "Wat was vies?", "Ne kirliydi?"),
  ("We gaan je handen wassen.", "Ellerini yıkayacağız.", "Wat gaan we doen?", "Ne yapacağız?")),
S(("Kun je mij helpen?", "Bana yardım edebilir misin?", "Wat vraagt het kind?", "Çocuk ne istiyor?"),
  ("Mama heeft mij geholpen.", "Annem bana yardım etti.", "Wie heeft jou geholpen?", "Sana kim yardım etti?"),
  ("Ik ga jou helpen.", "Sana yardım edeceğim.", "Wie gaat mij helpen?", "Bana kim yardım edecek?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 194
for n, (title, words, sents) in enumerate(B, start=195):
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
T = lambda x: {"tr": x}
N = lambda x: {"nl": x}
A = {
195: [T("Hayır demenin iki yolu var. Fiille niet kullanılır."), N("Ik wil niet."),
      T("İsimle, yani bir şeyin olmadığını söylerken geen kullanılır."), N("Ik heb geen honger."), N("Er is geen melk.")],
196: [T("Bu ve şu için iki çift kelime var. Het kelimeleri için dit ve dat, de kelimeleri için deze ve die."),
      N("Dit boek."), N("Deze hond."),
      T("Dit ve deze yakındaki şey, dat ve die uzaktaki şey için. Hier burada, daar orada demek.")],
197: [T("Konuşurken kısa şekiller çok duyulur: jij yerine je, zij yerine ze, wij yerine we."), N("Help je mij?"),
      T("Hij erkek, zij kadın için. Zij çoğulda onlar da demek."), N("Zij spelen buiten.")],
198: [T("Eşyalar için Hollandacada üç fiil duyacaksın. Dik duran için staan, yatan için liggen, içinde ya da oturan için zitten."),
      N("De schoen staat naast de deur."), N("De sleutel ligt op de tafel."), N("De kat zit onder de tafel.")],
199: [T("Yemek ya da içecek bittiyse op denir. Bir iş bittiyse klaar denir."), N("De koekjes zijn op."), N("Ik ben klaar.")],
}
for l in L:
    if l["bolum"] in A: l["aciklama"] = A[l["bolum"]]
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[194:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L))
