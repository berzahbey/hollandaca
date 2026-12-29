import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Eğitim haberleri: {het lerarentekort}, {het eindexamen}", W("""
het lerarentekort = öğretmen açığı
het onderwijs = eğitim
de leerling = öğrenci
het eindexamen = mezuniyet sınavı
slagen = geçmek, başarmak
zakken = kalmak (sınavda)
de uitslag = sonuç
het cijfer = not
de basisschool = ilkokul
de middelbare school = ortaokul-lise
"""), [
S(("Er is een groot lerarentekort.", "Büyük bir öğretmen açığı var.", "Wat is er?", "Ne var?"),
  ("Vorig jaar moesten sommige klassen thuisblijven.", "Geçen yıl bazı sınıflar evde kalmak zorunda kaldı.", "Wat moesten sommige klassen doen?", "Bazı sınıflar ne yapmak zorunda kaldı?"),
  ("De minister wil meer mensen opleiden tot leraar.", "Bakan daha çok insanı öğretmen olarak yetiştirmek istiyor.", "Wat wil de minister?", "Bakan ne istiyor?")),
S(("Elif wil helpen het tekort op te lossen.", "Elif açığı kapatmaya yardım etmek istiyor.", "Wat wil Elif?", "Elif ne istiyor?"),
  ("Ze werkte twaalf jaar als juf in Turkije.", "Türkiye'de on iki yıl öğretmen olarak çalıştı.", "Hoe lang werkte ze als juf?", "Ne kadar öğretmenlik yaptı?"),
  ("Over twee jaar staat ze weer voor de klas.", "İki yıl sonra yeniden sınıfın önünde olacak.", "Wanneer staat ze weer voor de klas?", "Ne zaman yine sınıfın önünde olacak?")),
S(("In mei doen de leerlingen eindexamen.", "Öğrenciler mayısta mezuniyet sınavına giriyor.", "Wanneer doen ze eindexamen?", "Sınava ne zaman giriyorlar?"),
  ("Noors buurjongen zakte vorig jaar voor wiskunde.", "Noor'un komşu oğlanı geçen yıl matematikten kaldı.", "Waarvoor zakte hij?", "Neyden kaldı?"),
  ("Dit jaar zal hij zeker slagen.", "Bu yıl kesin geçecek.", "Zal hij dit jaar slagen?", "Bu yıl geçecek mi?")),
S(("De uitslag komt in juni.", "Sonuç haziranda çıkıyor.", "Wanneer komt de uitslag?", "Sonuç ne zaman çıkıyor?"),
  ("Toen hij gebeld werd, hing hij de vlag uit.", "Arandığında bayrağı astı.", "Wat deed hij?", "Ne yaptı?"),
  ("Na de zomer gaat hij studeren in Amsterdam.", "Yazdan sonra Amsterdam'da üniversiteye gidecek.", "Waar gaat hij studeren?", "Nerede okuyacak?")),
S(("Op de basisschool zijn de klassen te groot.", "İlkokulda sınıflar çok kalabalık.", "Hoe zijn de klassen?", "Sınıflar nasıl?"),
  ("In Can's klas zaten vorig jaar dertig kinderen.", "Geçen yıl Can'ın sınıfında otuz çocuk vardı.", "Hoeveel kinderen zaten er?", "Kaç çocuk vardı?"),
  ("Volgend jaar komt er een extra klas bij.", "Seneye fazladan bir sınıf eklenecek.", "Wat komt er volgend jaar bij?", "Seneye ne eklenecek?")),
S(("Volgens een onderzoek lezen kinderen steeds minder.", "Bir araştırmaya göre çocuklar giderek daha az okuyor.", "Wat zegt het onderzoek?", "Araştırma ne diyor?"),
  ("Vroeger lazen kinderen elke avond een boek.", "Eskiden çocuklar her akşam bir kitap okurdu.", "Wat deden kinderen vroeger?", "Çocuklar eskiden ne yapardı?"),
  ("Scholen gaan meer tijd aan lezen besteden.", "Okullar okumaya daha çok vakit ayıracak.", "Waaraan gaan scholen meer tijd besteden?", "Okullar neye daha çok vakit ayıracak?")),
]))
B.append(("Göç haberleri: {de asielzoeker}, {de verblijfsvergunning}", W("""
de asielzoeker = sığınmacı
asiel aanvragen = sığınma başvurusu yapmak
het asielzoekerscentrum (azc) = sığınmacı merkezi
de verblijfsvergunning = oturma izni
de statushouder = oturum izni almış mülteci
de migratie = göç
de kennismigrant = nitelikli göçmen
de opvang = barınma, kabul
de procedure = süreç
het paspoort = pasaport
"""), [
S(("In onze stad komt een nieuw azc.", "Şehrimize yeni bir sığınmacı merkezi geliyor.", "Wat komt er in de stad?", "Şehre ne geliyor?"),
  ("Op de informatieavond waren veel mensen boos.", "Bilgilendirme akşamında birçok insan kızgındı.", "Hoe waren veel mensen?", "Birçok insan nasıldı?"),
  ("De gemeente gaat het plan aanpassen.", "Belediye planı değiştirecek.", "Wat gaat de gemeente doen?", "Belediye ne yapacak?")),
S(("Asielzoekers wachten vaak lang op een beslissing.", "Sığınmacılar genellikle bir karar için uzun bekler.", "Waarop wachten ze?", "Ne bekliyorlar?"),
  ("Karims neef wachtte twee jaar op zijn verblijfsvergunning.", "Karim'in kuzeni oturma izni için iki yıl bekledi.", "Hoe lang wachtte hij?", "Ne kadar bekledi?"),
  ("Hij zal nu eindelijk mogen werken.", "Artık nihayet çalışabilecek.", "Wat zal hij nu mogen?", "Artık neye izni olacak?")),
S(("Statushouders krijgen een woning in een gemeente.", "Oturum izni alanlara bir belediyede konut verilir.", "Wat krijgen statushouders?", "Oturum izni alanlar ne alır?"),
  ("Vorig jaar kwamen er tien gezinnen naar onze wijk.", "Geçen yıl mahallemize on aile geldi.", "Hoeveel gezinnen kwamen er?", "Kaç aile geldi?"),
  ("Fatima gaat ze helpen met Nederlands leren.", "Fatima onlara Hollandaca öğrenmede yardım edecek.", "Wie gaat helpen?", "Kim yardım edecek?")),
S(("Wij zijn geen vluchtelingen. Papa is kennismigrant.", "Biz mülteci değiliz. Babam nitelikli göçmen.", "Wat is papa?", "Babası ne?"),
  ("Papa kwam hier voor zijn werk.", "Babam buraya işi için geldi.", "Waarvoor kwam papa?", "Babası ne için geldi?"),
  ("Over een paar jaar kunnen we Nederlander worden.", "Birkaç yıl sonra Hollanda vatandaşı olabiliriz.", "Wat kunnen ze over een paar jaar worden?", "Birkaç yıl sonra ne olabilirler?")),
S(("Migratie is een groot onderwerp in de politiek.", "Göç siyasette büyük bir konu.", "Wat is een groot onderwerp?", "Büyük konu ne?"),
  ("Bij de laatste verkiezingen ging het debat er vooral over.", "Son seçimlerde tartışma özellikle bunun hakkındaydı.", "Waarover ging het debat?", "Tartışma ne hakkındaydı?"),
  ("Er komt waarschijnlijk een strengere wet.", "Muhtemelen daha sıkı bir yasa gelecek.", "Wat komt er waarschijnlijk?", "Muhtemelen ne gelecek?")),
S(("Iedereen verdient een eerlijke procedure.", "Herkes adil bir süreci hak eder.", "Wat verdient iedereen?", "Herkes neyi hak eder?"),
  ("Henk vertelde dat zijn opa ook ooit vluchtte.", "Henk dedesinin de bir zamanlar kaçtığını anlattı.", "Wat vertelde Henk?", "Henk ne anlattı?"),
  ("Hij zal ons het verhaal een keer vertellen.", "Bir gün bize hikâyeyi anlatacak.", "Wat zal hij vertellen?", "Ne anlatacak?")),
]))
B.append(("Teknoloji haberleri: {de kunstmatige intelligentie}, {het datalek}", W("""
de kunstmatige intelligentie = yapay zekâ
de technologie = teknoloji
het datalek = veri sızıntısı
de hacker = hacker
hacken = hacklemek
de gegevens = veriler, bilgiler
beveiligen = korumak, güvenliğini sağlamak
het wachtwoord = şifre
de oplichter = dolandırıcı
de nepmail = sahte e-posta
"""), [
S(("Kunstmatige intelligentie verandert veel banen.", "Yapay zekâ birçok işi değiştiriyor.", "Wat verandert veel banen?", "Birçok işi ne değiştiriyor?"),
  ("Vroeger deed een computer alleen wat je zei.", "Eskiden bilgisayar sadece söylediğini yapardı.", "Wat deed een computer vroeger?", "Bilgisayar eskiden ne yapardı?"),
  ("Over tien jaar werken we heel anders.", "On yıl sonra çok farklı çalışacağız.", "Hoe werken we over tien jaar?", "On yıl sonra nasıl çalışacağız?")),
S(("Er is een groot datalek bij een webwinkel.", "Bir internet mağazasında büyük bir veri sızıntısı var.", "Wat is er bij de webwinkel?", "İnternet mağazasında ne var?"),
  ("Hackers stalen de gegevens van een miljoen klanten.", "Hackerlar bir milyon müşterinin bilgilerini çaldı.", "Wat stalen de hackers?", "Hackerlar ne çaldı?"),
  ("De klanten krijgen vandaag een mail.", "Müşteriler bugün bir e-posta alacak.", "Wat krijgen de klanten?", "Müşteriler ne alacak?")),
S(("Verander meteen je wachtwoord.", "Şifreni hemen değiştir.", "Wat moet je doen?", "Ne yapmalısın?"),
  ("Papa gebruikte overal hetzelfde wachtwoord.", "Babam her yerde aynı şifreyi kullanıyordu.", "Wat deed papa?", "Babası ne yapıyordu?"),
  ("Nu gaat hij een wachtwoordmanager gebruiken.", "Şimdi bir şifre yöneticisi kullanacak.", "Wat gaat hij gebruiken?", "Ne kullanacak?")),
S(("Oplichters sturen nepmails die echt lijken.", "Dolandırıcılar gerçek gibi görünen sahte e-postalar gönderiyor.", "Wat sturen oplichters?", "Dolandırıcılar ne gönderiyor?"),
  ("Opa klikte bijna op een link van de 'bank'.", "Dede 'banka'dan gelen bir bağlantıya neredeyse tıklıyordu.", "Waarop klikte opa bijna?", "Dede neye neredeyse tıklıyordu?"),
  ("Elif zal hem uitleggen hoe je het herkent.", "Elif ona nasıl anlaşılacağını anlatacak.", "Wat zal Elif uitleggen?", "Elif ne anlatacak?")),
S(("Een bank vraagt nooit om je pincode.", "Banka asla şifreni sormaz.", "Wat vraagt een bank nooit?", "Banka neyi asla sormaz?"),
  ("Henks buurvrouw verloor tweeduizend euro.", "Henk'in komşu kadını iki bin avro kaybetti.", "Hoeveel verloor de buurvrouw?", "Komşu kadın ne kadar kaybetti?"),
  ("De politie gaat de oplichters zoeken.", "Polis dolandırıcıları arayacak.", "Wie gaat de politie zoeken?", "Polis kimi arayacak?")),
S(("Bedrijven moeten onze gegevens goed beveiligen.", "Şirketler verilerimizi iyi korumalı.", "Wat moeten bedrijven doen?", "Şirketler ne yapmalı?"),
  ("Het bedrijf had de gegevens niet goed beveiligd.", "Şirket verileri iyi korumamıştı.", "Wat had het bedrijf niet gedaan?", "Şirket ne yapmamıştı?"),
  ("Het zal een hoge boete krijgen.", "Yüksek bir ceza alacak.", "Wat zal het krijgen?", "Ne alacak?")),
]))
B.append(("Prinsjesdag: {de troonrede}, {de begroting}", W("""
Prinsjesdag = Hollanda bütçe günü (eylül)
de troonrede = kralın tahttan konuşması
de koning = kral
de begroting = bütçe
de koopkracht = alım gücü
de belastingen = vergiler
bezuinigen = tasarruf etmek (devlet)
investeren = yatırım yapmak
de gouden koets = altın fayton
"""), [
S(("Op Prinsjesdag leest de koning de troonrede voor.", "Bütçe gününde kral tahttan konuşmayı okur.", "Wat doet de koning op Prinsjesdag?", "Kral bütçe gününde ne yapar?"),
  ("Vroeger reed de koning in de gouden koets.", "Eskiden kral altın faytonla giderdi.", "Waarin reed de koning vroeger?", "Kral eskiden neyle giderdi?"),
  ("Dit jaar zal er weer veel publiek zijn.", "Bu yıl yine çok seyirci olacak.", "Wat zal er dit jaar zijn?", "Bu yıl ne olacak?")),
S(("De regering presenteert de begroting voor volgend jaar.", "Hükümet gelecek yılın bütçesini sunuyor.", "Wat presenteert de regering?", "Hükümet ne sunuyor?"),
  ("Vorig jaar ging er meer geld naar defensie.", "Geçen yıl savunmaya daha çok para gitti.", "Waarnaar ging meer geld?", "Daha çok para nereye gitti?"),
  ("Volgend jaar gaat er meer geld naar het onderwijs.", "Seneye eğitime daha çok para gidecek.", "Waarnaar gaat volgend jaar meer geld?", "Seneye daha çok para nereye gidecek?")),
S(("Iedereen wil weten wat er met de koopkracht gebeurt.", "Herkes alım gücüne ne olacağını bilmek istiyor.", "Wat wil iedereen weten?", "Herkes neyi bilmek istiyor?"),
  ("Vorig jaar daalde de koopkracht.", "Geçen yıl alım gücü düştü.", "Wat gebeurde er vorig jaar?", "Geçen yıl ne oldu?"),
  ("Volgend jaar stijgt hij een beetje.", "Seneye biraz artacak.", "Wat gebeurt er volgend jaar?", "Seneye ne olacak?")),
S(("De regering moet bezuinigen.", "Hükümet tasarruf etmek zorunda.", "Wat moet de regering doen?", "Hükümet ne yapmak zorunda?"),
  ("Op de zorg werd vorig jaar al bezuinigd.", "Geçen yıl sağlıkta zaten kesinti yapıldı.", "Waarop werd bezuinigd?", "Nerede kesinti yapıldı?"),
  ("Dit jaar wordt er op andere dingen bezuinigd.", "Bu yıl başka şeylerden kesinti yapılacak.", "Waarop wordt dit jaar bezuinigd?", "Bu yıl nerede kesinti yapılacak?")),
S(("De belastingen op werk gaan omlaag.", "Çalışan üzerindeki vergiler düşüyor.", "Welke belastingen gaan omlaag?", "Hangi vergiler düşüyor?"),
  ("Papa rekende uit wat het voor ons betekende.", "Babam bunun bizim için ne demek olduğunu hesapladı.", "Wat rekende papa uit?", "Babası neyi hesapladı?"),
  ("We houden elke maand twintig euro meer over.", "Her ay yirmi avro fazla kalacak.", "Hoeveel houden ze over?", "Ne kadar kalacak?")),
S(("Het land investeert in groene energie.", "Ülke yeşil enerjiye yatırım yapıyor.", "Waarin investeert het land?", "Ülke neye yatırım yapıyor?"),
  ("Er werden vorig jaar duizend windmolens gebouwd.", "Geçen yıl bin rüzgâr türbini yapıldı.", "Wat werd er gebouwd?", "Ne yapıldı?"),
  ("In 2030 komt de helft van de stroom uit wind.", "2030'da elektriğin yarısı rüzgârdan gelecek.", "Waar komt de stroom in 2030 vandaan?", "2030'da elektrik nereden gelecek?")),
]))
B.append(("{te} ile fiil: {zonder te}, {in plaats van te}, {proberen te}", W("""
proberen te = -meye çalışmak
beginnen te = -meye başlamak
vergeten te = -meyi unutmak
hoeven te = -mesi gerekmemek
zonder te = -meden
in plaats van te = -mek yerine
van plan zijn te = niyetinde olmak
durven te = cesaret etmek
weigeren te = reddetmek
"""), [
S(("Ik probeer elke dag Nederlands te spreken.", "Her gün Hollandaca konuşmaya çalışıyorum.", "Wat probeert papa?", "Babası ne yapmaya çalışıyor?"),
  ("Het begon te regenen toen we vertrokken.", "Çıktığımızda yağmur yağmaya başladı.", "Wat begon er?", "Ne başladı?"),
  ("Ik ben van plan om volgend jaar Arabisch te leren.", "Seneye Arapça öğrenmeyi düşünüyorum.", "Wat is hij van plan?", "Ne yapmayı düşünüyor?")),
S(("Je hoeft morgen niet vroeg op te staan.", "Yarın erken kalkman gerekmiyor.", "Wat hoeft hij niet?", "Ne yapması gerekmiyor?"),
  ("Ik vergat de deur op slot te doen.", "Kapıyı kilitlemeyi unuttum.", "Wat vergat hij?", "Neyi unuttu?"),
  ("Ik zal niet vergeten het licht uit te doen.", "Işığı kapatmayı unutmayacağım.", "Wat zal hij niet vergeten?", "Neyi unutmayacak?")),
S(("Hij gaat weg zonder iets te zeggen.", "Hiçbir şey söylemeden gidiyor.", "Hoe gaat hij weg?", "Nasıl gidiyor?"),
  ("Ze stak over zonder te kijken.", "Bakmadan karşıya geçti.", "Hoe stak ze over?", "Nasıl geçti?"),
  ("Ik ga niet weg zonder je gedag te zeggen.", "Sana veda etmeden gitmeyeceğim.", "Wat doet ze niet?", "Ne yapmayacak?")),
S(("In plaats van te klagen, kunnen we iets doen.", "Şikâyet etmek yerine bir şey yapabiliriz.", "Wat kunnen ze in plaats van klagen?", "Şikâyet etmek yerine ne yapabilirler?"),
  ("In plaats van de bus te nemen, liepen we.", "Otobüse binmek yerine yürüdük.", "Wat deden ze in plaats van de bus te nemen?", "Otobüs yerine ne yaptılar?"),
  ("In plaats van tv te kijken, gaan we lezen.", "Televizyon izlemek yerine okuyacağız.", "Wat gaan ze doen?", "Ne yapacaklar?")),
S(("Can durft niet in het diepe te zwemmen.", "Can derin suda yüzmeye cesaret edemiyor.", "Wat durft Can niet?", "Can neye cesaret edemiyor?"),
  ("Oma's kat Minoş weigerde in de mand te gaan.", "Anneannenin kedisi Minoş sepete girmeyi reddetti.", "Wat weigerde Minoş?", "Minoş neyi reddetti?"),
  ("Volgende zomer durft hij het vast.", "Gelecek yaz kesin cesaret edecek.", "Wanneer durft hij het?", "Ne zaman cesaret edecek?")),
S(("Het is moeilijk om een nieuwe taal te leren.", "Yeni bir dil öğrenmek zor.", "Wat is moeilijk?", "Ne zor?"),
  ("Het was leuk om je weer te zien.", "Seni yeniden görmek güzeldi.", "Wat was leuk?", "Ne güzeldi?"),
  ("Het wordt makkelijker om het nieuws te begrijpen.", "Haberleri anlamak daha kolay olacak.", "Wat wordt makkelijker?", "Ne daha kolay olacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 324
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=325):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[324:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
