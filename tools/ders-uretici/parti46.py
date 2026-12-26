import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Duygular 2: {schrikken}, {trots}, {verlegen}", W("""
schrikken = irkilmek, korkmak (birden)
ik schrok = irkildim
trots = gururlu
verlegen = utangaç
jaloers = kıskanç
zenuwachtig = heyecanlı, gergin
opgelucht = rahatlamış
lachen = gülmek
huilen = ağlamak
"""), [
S(("Je laat me schrikken!", "Beni korkuttun!", "Wat zegt mama?", "Annesi ne diyor?"),
  ("Ik schrok van de hond.", "Köpekten irkildim.", "Waarvan schrok jij?", "Neyden irkildin?"),
  ("Ik ga hem morgen aaien.", "Yarın onu okşayacağım.", "Wat ga jij morgen doen?", "Yarın ne yapacaksın?")),
S(("Ik ben trots op je!", "Seninle gurur duyuyorum!", "Wat zegt papa?", "Babası ne diyor?"),
  ("Can was trots op zijn tekening.", "Can resmiyle gurur duydu.", "Waarop was Can trots?", "Can neyle gurur duydu?"),
  ("Hij hangt hem straks aan de muur.", "Birazdan onu duvara asacak.", "Wat doet hij straks?", "Birazdan ne yapacak?")),
S(("Deniz is een beetje verlegen.", "Deniz biraz utangaç.", "Hoe is Deniz?", "Deniz nasıl?"),
  ("Ze zei niks tegen de nieuwe juf.", "Yeni öğretmene hiçbir şey demedi.", "Wat zei ze tegen de juf?", "Öğretmene ne dedi?"),
  ("Morgen zegt ze wel hallo.", "Yarın merhaba diyecek.", "Wat zegt ze morgen?", "Yarın ne diyecek?")),
S(("Can is jaloers op de baby.", "Can bebeği kıskanıyor.", "Op wie is Can jaloers?", "Can kimi kıskanıyor?"),
  ("Hij wilde ook op mama's schoot.", "O da annesinin kucağına oturmak istedi.", "Wat wilde Can?", "Can ne istedi?"),
  ("Straks leest mama hem een boek voor.", "Birazdan annesi ona bir kitap okuyacak.", "Wat doet mama straks?", "Annesi birazdan ne yapacak?")),
S(("Ik ben zenuwachtig voor de voorstelling.", "Gösteri için heyecanlıyım.", "Waarvoor is Deniz zenuwachtig?", "Deniz ne için heyecanlı?"),
  ("Ik vergat bijna mijn tekst.", "Neredeyse sözlerimi unutuyordum.", "Wat vergat Deniz bijna?", "Deniz neyi neredeyse unutuyordu?"),
  ("Morgen oefen ik nog een keer.", "Yarın bir kez daha çalışacağım.", "Wat doet Deniz morgen?", "Deniz yarın ne yapacak?")),
S(("Gelukkig, daar ben je!", "Neyse ki buradasın!", "Wat zegt mama?", "Annesi ne diyor?"),
  ("Mama was opgelucht.", "Annem rahatladı.", "Hoe voelde mama zich?", "Annesi nasıl hissetti?"),
  ("Voortaan blijf ik bij haar.", "Artık onun yanında kalacağım.", "Wat doet Can voortaan?", "Can artık ne yapacak?")),
]))
B.append(("Mutfakta yardım: {roeren}, {bakken}", W("""
koken = yemek pişirmek
bakken = fırında pişirmek; kızartmak
roeren = karıştırmak
snijden = kesmek
het deeg = hamur
de koekjes = kurabiyeler
de oven = fırın
het meel = un
de eieren = yumurtalar
"""), [
S(("Mag ik helpen met koken?", "Yemek yapmaya yardım edebilir miyim?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Ik hielp oma met de dolma.", "Anneanneme dolmada yardım ettim.", "Waarmee hielp jij oma?", "Anneanneye neyde yardım ettin?"),
  ("Zaterdag koken we samen.", "Cumartesi birlikte yemek yapacağız.", "Wanneer koken jullie samen?", "Ne zaman birlikte yemek yapacaksınız?")),
S(("Ik roer in de pan.", "Tencereyi karıştırıyorum.", "Wat doe jij?", "Ne yapıyorsun?"),
  ("Ik roerde heel voorzichtig.", "Çok dikkatli karıştırdım.", "Hoe roerde jij?", "Nasıl karıştırdın?"),
  ("Straks mag ik proeven.", "Birazdan tadına bakabileceğim.", "Wat mag jij straks?", "Birazdan ne yapabileceksin?")),
S(("We bakken koekjes.", "Kurabiye pişiriyoruz.", "Wat bakken jullie?", "Ne pişiriyorsunuz?"),
  ("De koekjes waren een beetje zwart.", "Kurabiyeler biraz kararmıştı.", "Hoe waren de koekjes?", "Kurabiyeler nasıldı?"),
  ("Volgende keer letten we beter op.", "Gelecek sefer daha iyi dikkat edeceğiz.", "Wat doen jullie de volgende keer?", "Gelecek sefer ne yapacaksınız?")),
S(("Doe het meel in de kom.", "Unu kaseye koy.", "Wat moet in de kom?", "Kaseye ne konmalı?"),
  ("Ik brak twee eieren.", "İki yumurta kırdım.", "Hoeveel eieren brak jij?", "Kaç yumurta kırdın?"),
  ("Nu gaan we het deeg kneden.", "Şimdi hamuru yoğuracağız.", "Wat gaan jullie doen?", "Ne yapacaksınız?")),
S(("Pas op, de oven is heet.", "Dikkat, fırın sıcak.", "Wat is heet?", "Ne sıcak?"),
  ("Papa haalde de koekjes eruit.", "Babam kurabiyeleri çıkardı.", "Wie haalde de koekjes eruit?", "Kurabiyeleri kim çıkardı?"),
  ("Over tien minuten zijn ze klaar.", "On dakika sonra hazır olacaklar.", "Wanneer zijn ze klaar?", "Ne zaman hazır olacaklar?")),
S(("Papa snijdt de tomaten.", "Babam domatesleri kesiyor.", "Wat snijdt papa?", "Babası ne kesiyor?"),
  ("Ik mocht de komkommer snijden.", "Salatalığı kesmeme izin verildi.", "Wat mocht jij snijden?", "Neyi kesmene izin verildi?"),
  ("Als ik groter ben, mag ik het mes gebruiken.", "Büyüyünce bıçağı kullanabileceğim.", "Wanneer mag jij het mes gebruiken?", "Bıçağı ne zaman kullanabileceksin?")),
]))
B.append(("Hareket: {springen}, {klimmen}, {vallen}", W("""
springen = zıplamak, atlamak
rennen = koşmak
klimmen = tırmanmak
huppelen = sekerek yürümek
vallen = düşmek
opstaan = kalkmak
glijden = kaymak
de gymzaal = spor salonu
het touw = ip
"""), [
S(("Kijk, ik spring heel hoog!", "Bak, çok yükseğe zıplıyorum!", "Wat doet Can?", "Can ne yapıyor?"),
  ("Ik sprong over de plas.", "Su birikintisinin üstünden atladım.", "Waarover sprong jij?", "Neyin üstünden atladın?"),
  ("Straks spring ik nog hoger.", "Birazdan daha da yükseğe zıplayacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("We gaan naar de gymzaal.", "Spor salonuna gidiyoruz.", "Waar gaan ze naartoe?", "Nereye gidiyorlar?"),
  ("Ik klom in het touw.", "İpe tırmandım.", "Waarin klom jij?", "Neye tırmandın?"),
  ("Volgende week klim ik tot boven.", "Gelecek hafta en tepeye tırmanacağım.", "Wat doe jij volgende week?", "Gelecek hafta ne yapacaksın?")),
S(("Deniz huppelt naar school.", "Deniz okula sekerek gidiyor.", "Hoe gaat Deniz naar school?", "Deniz okula nasıl gidiyor?"),
  ("Ze huppelde de hele weg.", "Bütün yol sekti.", "Hoe ging ze?", "Nasıl gitti?"),
  ("Morgen huppelen we samen.", "Yarın birlikte sekeceğiz.", "Wat doen jullie morgen?", "Yarın ne yapacaksınız?")),
S(("Au, ik val!", "Ay, düşüyorum!", "Wat gebeurt er?", "Ne oluyor?"),
  ("Ik viel, maar ik stond meteen op.", "Düştüm ama hemen kalktım.", "Wat deed jij na het vallen?", "Düştükten sonra ne yaptın?"),
  ("Ik ga voortaan rustiger rennen.", "Artık daha sakin koşacağım.", "Hoe ga jij voortaan rennen?", "Artık nasıl koşacaksın?")),
S(("Ik glij van de glijbaan.", "Kaydıraktan kayıyorum.", "Wat doe jij?", "Ne yapıyorsun?"),
  ("Ik gleed heel snel naar beneden.", "Çok hızlı aşağı kaydım.", "Hoe gleed jij?", "Nasıl kaydın?"),
  ("Nog één keer, dan gaan we.", "Bir kez daha, sonra gidiyoruz.", "Hoe vaak nog?", "Kaç kez daha?")),
S(("Wie rent het snelst?", "En hızlı kim koşuyor?", "Wat vraagt de meester?", "Öğretmen ne soruyor?"),
  ("Sanne won de race.", "Yarışı Sanne kazandı.", "Wie won de race?", "Yarışı kim kazandı?"),
  ("Morgen win ik!", "Yarın ben kazanacağım!", "Wie wint morgen?", "Yarın kim kazanacak?")),
]))
B.append(("{Het lukt niet}, {het is gelukt}", W("""
het lukt = başarıyorum, oluyor
het lukt niet = olmuyor, beceremiyorum
het is gelukt = başardım, oldu
kun je me helpen? = bana yardım edebilir misin?
proberen = denemek
nog een keer = bir kez daha
moeilijk = zor
makkelijk = kolay
de veters = ayakkabı bağcıkları
strikken = (bağcık) bağlamak
"""), [
S(("Het lukt niet!", "Olmuyor!", "Wat zegt Can?", "Can ne diyor?"),
  ("Het lukte gisteren ook niet.", "Dün de olmadı.", "Lukte het gisteren?", "Dün oldu mu?"),
  ("Morgen lukt het vast wel.", "Yarın mutlaka olur.", "Lukt het morgen?", "Yarın olacak mı?")),
S(("Kun je me helpen?", "Bana yardım edebilir misin?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Papa hielp me met mijn veters.", "Babam bağcıklarımda bana yardım etti.", "Waarmee hielp papa?", "Babası neyde yardım etti?"),
  ("Straks help ik jou.", "Birazdan ben sana yardım edeceğim.", "Wie helpt straks?", "Birazdan kim yardım edecek?")),
S(("Probeer het nog een keer.", "Bir kez daha dene.", "Wat zegt papa?", "Babası ne diyor?"),
  ("Ik probeerde het tien keer.", "On kez denedim.", "Hoe vaak probeerde jij het?", "Kaç kez denedin?"),
  ("Ik ga het morgen weer proberen.", "Yarın yine deneyeceğim.", "Wat ga jij morgen doen?", "Yarın ne yapacaksın?")),
S(("Veters strikken is moeilijk.", "Bağcık bağlamak zor.", "Hoe is veters strikken?", "Bağcık bağlamak nasıl?"),
  ("Het is gelukt! Ik heb ze zelf gestrikt!", "Başardım! Kendim bağladım!", "Wat is er gelukt?", "Ne başarıldı?"),
  ("Morgen doe ik het weer zelf.", "Yarın yine kendim yapacağım.", "Wie doet het morgen?", "Yarın kim yapacak?")),
S(("Deze puzzel is makkelijk.", "Bu yapboz kolay.", "Hoe is de puzzel?", "Yapboz nasıl?"),
  ("De grote puzzel was te moeilijk.", "Büyük yapboz çok zordu.", "Hoe was de grote puzzel?", "Büyük yapboz nasıldı?"),
  ("Later maak ik hem wel.", "Sonra onu yaparım.", "Wanneer maakt hij hem?", "Onu ne zaman yapacak?")),
S(("Lukt het?", "Oluyor mu?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Ja, het lukte in één keer!", "Evet, bir seferde oldu!", "Hoe lukte het?", "Nasıl oldu?"),
  ("Dan gaan we nu naar buiten.", "O zaman şimdi dışarı çıkıyoruz.", "Wat gaan ze nu doen?", "Şimdi ne yapacaklar?")),
]))
B.append(("Bayram: {Suikerfeest}", W("""
het Suikerfeest = Şeker Bayramı
het Offerfeest = Kurban Bayramı
de ramadan = ramazan
vasten = oruç tutmak
het snoepgoed = şekerleme
nieuwe kleren = yeni kıyafetler
op bezoek gaan = ziyarete gitmek
de hand kussen = el öpmek
fijn feest! = iyi bayramlar!
"""), [
S(("Morgen is het Suikerfeest!", "Yarın Şeker Bayramı!", "Wat is het morgen?", "Yarın ne var?"),
  ("Vorig jaar was het in de zomer.", "Geçen yıl yazdaydı.", "Wanneer was het vorig jaar?", "Geçen yıl ne zamandı?"),
  ("Volgend jaar is het weer iets eerder.", "Seneye yine biraz daha erken olacak.", "Wanneer is het volgend jaar?", "Seneye ne zaman olacak?")),
S(("Papa vast tijdens de ramadan.", "Babam ramazanda oruç tutuyor.", "Wat doet papa?", "Babası ne yapıyor?"),
  ("Hij at de hele dag niks.", "Bütün gün hiçbir şey yemedi.", "Wat at hij?", "Ne yedi?"),
  ("Vanavond eten we samen.", "Bu akşam birlikte yiyeceğiz.", "Wat doen ze vanavond?", "Bu akşam ne yapacaklar?")),
S(("Ik draag nieuwe kleren.", "Yeni kıyafetler giyiyorum.", "Wat draagt Can?", "Can ne giyiyor?"),
  ("Mama kocht ze vorige week.", "Annem onları geçen hafta aldı.", "Wanneer kocht mama ze?", "Annesi onları ne zaman aldı?"),
  ("Morgen doe ik ze aan.", "Yarın onları giyeceğim.", "Wanneer doet hij ze aan?", "Onları ne zaman giyecek?")),
S(("We gaan op bezoek bij opa en oma.", "Dede ve anneanneyi ziyarete gidiyoruz.", "Bij wie gaan ze op bezoek?", "Kimi ziyarete gidiyorlar?"),
  ("Ik kuste de hand van opa.", "Dedemin elini öptüm.", "Wat deed Can?", "Can ne yaptı?"),
  ("Straks krijg ik snoepgoed.", "Birazdan şekerleme alacağım.", "Wat krijgt Can straks?", "Can birazdan ne alacak?")),
S(("Fijn feest!", "İyi bayramlar!", "Wat zeggen ze?", "Ne diyorlar?"),
  ("De buren zeiden ook: fijn feest!", "Komşular da iyi bayramlar dedi.", "Wat zeiden de buren?", "Komşular ne dedi?"),
  ("We brengen ze straks wat baklava.", "Birazdan onlara biraz baklava götüreceğiz.", "Wat brengen ze de buren?", "Komşulara ne götürecekler?")),
S(("Henk proeft de baklava.", "Henk baklavanın tadına bakıyor.", "Wat proeft Henk?", "Henk neyin tadına bakıyor?"),
  ("Hij vond het heel lekker.", "Çok lezzetli buldu.", "Hoe vond hij het?", "Nasıl buldu?"),
  ("Bij het Offerfeest krijgt hij weer wat.", "Kurban Bayramında yine biraz alacak.", "Wanneer krijgt hij weer wat?", "Ne zaman yine biraz alacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 239
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=240):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[239:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
