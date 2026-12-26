import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Pişmanlık: {had moeten}, {had kunnen}", W("""
had moeten = -meliydi (ama yapılmadı)
had kunnen = -ebilirdi (ama olmadı)
had willen = isterdi
zou hebben = -ardı (olsaydı)
de spijt = pişmanlık
spijt hebben van = pişman olmak
achteraf = sonradan, sonradan bakınca
de kans = fırsat, şans
missen = kaçırmak
"""), [
S(("Ik heb spijt dat ik niet eerder Nederlands leerde.", "Hollandacayı daha önce öğrenmediğime pişmanım.", "Waarvan heeft papa spijt?", "Babası neye pişman?"),
  ("Ik had in Turkije al moeten beginnen.", "Türkiye'de başlamam gerekirdi.", "Wanneer had papa moeten beginnen?", "Babası ne zaman başlamalıydı?"),
  ("Nu ga ik elke dag een half uur oefenen.", "Şimdi her gün yarım saat çalışacağım.", "Wat gaat papa doen?", "Babası ne yapacak?")),
S(("Achteraf is alles makkelijk.", "Sonradan bakınca her şey kolaydır.", "Wanneer is alles makkelijk?", "Her şey ne zaman kolaydır?"),
  ("We hadden het huis kunnen kopen, maar we twijfelden te lang.", "Evi alabilirdik ama çok uzun tereddüt ettik.", "Waarom kochten ze het huis niet?", "Evi neden almadılar?"),
  ("De volgende keer beslissen we sneller.", "Gelecek sefer daha hızlı karar vereceğiz.", "Hoe beslissen ze de volgende keer?", "Gelecek sefer nasıl karar verecekler?")),
S(("Je had me moeten bellen!", "Beni araman gerekirdi!", "Wat had hij moeten doen?", "Ne yapması gerekirdi?"),
  ("Ik wist niet dat je ziek was.", "Hasta olduğunu bilmiyordum.", "Wat wist mama niet?", "Annesi neyi bilmiyordu?"),
  ("Voortaan bel ik je meteen.", "Bundan sonra seni hemen arayacağım.", "Wat doet hij voortaan?", "Bundan sonra ne yapacak?")),
S(("Die kans moet je niet missen.", "O fırsatı kaçırmamalısın.", "Wat moet je niet missen?", "Neyi kaçırmamalısın?"),
  ("Opa had arts willen worden.", "Dede doktor olmak isterdi.", "Wat had opa willen worden?", "Dede ne olmak isterdi?"),
  ("Hij zegt: jullie zullen wel kunnen kiezen.", "Diyor ki: siz seçebileceksiniz.", "Wat zegt opa?", "Dede ne diyor?")),
S(("Met een kaart hadden we het sneller gevonden.", "Haritayla daha hızlı bulurduk.", "Wat had geholpen?", "Ne yardımcı olurdu?"),
  ("We reden een uur in de verkeerde richting.", "Bir saat yanlış yöne gittik.", "Hoe lang reden ze verkeerd?", "Ne kadar yanlış gittiler?"),
  ("Volgende keer zetten we de navigatie aan.", "Gelecek sefer navigasyonu açacağız.", "Wat doen ze volgende keer?", "Gelecek sefer ne yapacaklar?")),
S(("Het had erger kunnen zijn.", "Daha kötü olabilirdi.", "Wat zegt Henk?", "Henk ne diyor?"),
  ("Niemand raakte gewond bij het ongeluk.", "Kazada kimse yaralanmadı.", "Raakte er iemand gewond?", "Yaralanan oldu mu?"),
  ("De auto wordt volgende week gerepareerd.", "Araba gelecek hafta tamir edilecek.", "Wanneer wordt de auto gerepareerd?", "Araba ne zaman tamir edilecek?")),
]))
B.append(("İşte değerlendirme: {het functioneringsgesprek}", W("""
het functioneringsgesprek = performans görüşmesi
de leidinggevende = amir, yönetici
de loonsverhoging = zam
de doelen = hedefler
de feedback = geri bildirim
de cursus = kurs
zich ontwikkelen = kendini geliştirmek
de verantwoordelijkheid = sorumluluk
onderhandelen = pazarlık etmek
"""), [
S(("Papa heeft vandaag zijn functioneringsgesprek.", "Babamın bugün performans görüşmesi var.", "Wat heeft papa vandaag?", "Babasının bugün ne var?"),
  ("Hij had zich er goed op voorbereid.", "Buna iyi hazırlanmıştı.", "Hoe had hij zich voorbereid?", "Nasıl hazırlanmıştı?"),
  ("Na het gesprek belt hij mama.", "Görüşmeden sonra annemi arayacak.", "Wie belt hij na het gesprek?", "Görüşmeden sonra kimi arayacak?")),
S(("Zijn leidinggevende is Willem.", "Amiri Willem.", "Wie is zijn leidinggevende?", "Amiri kim?"),
  ("Willem gaf hem veel positieve feedback.", "Willem ona çok olumlu geri bildirim verdi.", "Wat gaf Willem hem?", "Willem ona ne verdi?"),
  ("Volgend jaar krijgt hij meer verantwoordelijkheid.", "Seneye daha çok sorumluluk alacak.", "Wat krijgt hij volgend jaar?", "Seneye ne alacak?")),
S(("Welke doelen heb je voor volgend jaar?", "Gelecek yıl için hedeflerin ne?", "Wat vraagt Willem?", "Willem ne soruyor?"),
  ("Vorig jaar was mijn doel beter Nederlands spreken.", "Geçen yıl hedefim daha iyi Hollandaca konuşmaktı.", "Wat was zijn doel vorig jaar?", "Geçen yılki hedefi neydi?"),
  ("Ik wil me verder ontwikkelen als leider.", "Lider olarak kendimi daha da geliştirmek istiyorum.", "Hoe wil hij zich ontwikkelen?", "Kendini nasıl geliştirmek istiyor?")),
S(("Het bedrijf betaalt een cursus voor hem.", "Şirket onun için bir kursu ödüyor.", "Wat betaalt het bedrijf?", "Şirket neyi ödüyor?"),
  ("Sophie volgde vorig jaar dezelfde cursus.", "Sophie geçen yıl aynı kursa gitti.", "Wie volgde de cursus vorig jaar?", "Kursa geçen yıl kim gitti?"),
  ("De cursus begint in maart.", "Kurs martta başlıyor.", "Wanneer begint de cursus?", "Kurs ne zaman başlıyor?")),
S(("Papa vraagt om loonsverhoging.", "Babam zam istiyor.", "Waarom vraagt papa?", "Babası ne istiyor?"),
  ("In Turkije onderhandelde hij altijd op de markt.", "Türkiye'de pazarda hep pazarlık ederdi.", "Waar onderhandelde hij altijd?", "Nerede hep pazarlık ederdi?"),
  ("Willem zal er volgende week op terugkomen.", "Willem gelecek hafta bu konuya dönecek.", "Wanneer komt Willem erop terug?", "Willem bu konuya ne zaman dönecek?")),
S(("Hij krijgt vijf procent meer salaris.", "Yüzde beş daha fazla maaş alıyor.", "Hoeveel meer krijgt hij?", "Ne kadar fazla alıyor?"),
  ("Hij had om acht procent gevraagd.", "Yüzde sekiz istemişti.", "Om hoeveel had hij gevraagd?", "Ne kadar istemişti?"),
  ("Vanavond gaan we het vieren.", "Bu akşam kutlayacağız.", "Wat doen ze vanavond?", "Bu akşam ne yapacaklar?")),
]))
B.append(("Bağlayıcı cümleler: {die}, {dat}, {waar}", W("""
die = ki o (de-kelimeleri ve çoğul için)
dat = ki o (het-kelimeleri için)
waar = ki orada, nerede
waarmee = ki onunla
waarover = ki onun hakkında
wie = kim (ki)
wat = ne (ki)
degene die = ... olan kişi
"""), [
S(("De man die naast Henk woont, heet Karim.", "Henk'in yanında oturan adamın adı Karim.", "Hoe heet de man die naast Henk woont?", "Henk'in yanında oturan adamın adı ne?"),
  ("De vrouw die ons hielp, was heel aardig.", "Bize yardım eden kadın çok kibardı.", "Hoe was de vrouw die hielp?", "Yardım eden kadın nasıldı?"),
  ("De collega die morgen begint, komt uit Polen.", "Yarın başlayacak iş arkadaşı Polonyalı.", "Waar komt de nieuwe collega vandaan?", "Yeni iş arkadaşı nereli?")),
S(("Het huis dat we willen kopen, heeft een tuin.", "Almak istediğimiz evin bahçesi var.", "Wat heeft het huis?", "Evin ne var?"),
  ("Het boek dat je me gaf, was prachtig.", "Bana verdiğin kitap harikaydı.", "Hoe was het boek?", "Kitap nasıldı?"),
  ("Het plan dat we maken, gaat veel geld kosten.", "Yaptığımız plan çok paraya mal olacak.", "Wat gaat het plan kosten?", "Plan neye mal olacak?")),
S(("Dat is de school waar mama werkt.", "Bu annemin çalıştığı okul.", "Wat is dat?", "Bu ne?"),
  ("Dit is het dorp waar papa geboren werd.", "Bu babamın doğduğu köy.", "Wat is dit?", "Bu ne?"),
  ("Dat wordt de straat waar we straks gaan wonen.", "Orası yakında oturacağımız sokak olacak.", "Wat wordt dat?", "Orası ne olacak?")),
S(("Dit is de pen waarmee ik altijd schrijf.", "Bu hep yazdığım kalem.", "Wat is dit?", "Bu ne?"),
  ("Dat was het onderwerp waarover we ruzie hadden.", "Kavga ettiğimiz konu oydu.", "Wat was dat?", "O neydi?"),
  ("Dit wordt de auto waarmee we naar Turkije rijden.", "Türkiye'ye gideceğimiz araba bu olacak.", "Wat wordt dit?", "Bu ne olacak?")),
S(("Wie te laat komt, moet wachten.", "Geç kalan beklemek zorunda.", "Wie moet wachten?", "Kim beklemek zorunda?"),
  ("Wat je zei, was niet aardig.", "Söylediğin şey kibar değildi.", "Hoe was wat hij zei?", "Söylediği şey nasıldı?"),
  ("Degene die wint, krijgt een prijs.", "Kazanan kişi bir ödül alacak.", "Wie krijgt een prijs?", "Kim ödül alacak?")),
S(("Ken je de vrouw met wie papa praat?", "Babamın konuştuğu kadını tanıyor musun?", "Wat vraagt Deniz?", "Deniz ne soruyor?"),
  ("Dat is de juf bij wie ik in de klas zat.", "Sınıfında olduğum öğretmen o.", "Wie is dat?", "O kim?"),
  ("Dat wordt de buurman aan wie we de sleutel geven.", "Anahtarı vereceğimiz komşu o olacak.", "Wie wordt dat?", "O kim olacak?")),
]))
B.append(("Ev almak: {de hypotheek}, {de makelaar}", W("""
een huis kopen = ev satın almak
de hypotheek = konut kredisi
de makelaar = emlakçı
de bezichtiging = evi gezme
een bod doen = teklif vermek
overbieden = fiyatın üstünde teklif vermek
de vraagprijs = istenen fiyat
de notaris = noter
de sleutel krijgen = anahtarı almak
de koopwoning = satılık ev
"""), [
S(("We willen een huis kopen.", "Bir ev satın almak istiyoruz.", "Wat willen ze?", "Ne istiyorlar?"),
  ("We huurden vijf jaar lang.", "Beş yıl boyunca kirada oturduk.", "Hoe lang huurden ze?", "Ne kadar kirada oturdular?"),
  ("Volgend jaar wonen we misschien in ons eigen huis.", "Seneye belki kendi evimizde oturacağız.", "Waar wonen ze misschien volgend jaar?", "Seneye belki nerede oturacaklar?")),
S(("Eerst gaan we naar de bank voor een hypotheek.", "Önce kredi için bankaya gidiyoruz.", "Waarvoor gaan ze naar de bank?", "Bankaya ne için gidiyorlar?"),
  ("De adviseur rekende uit hoeveel we kunnen lenen.", "Danışman ne kadar borç alabileceğimizi hesapladı.", "Wat rekende de adviseur uit?", "Danışman neyi hesapladı?"),
  ("We zullen dertig jaar lang betalen.", "Otuz yıl boyunca ödeyeceğiz.", "Hoe lang zullen ze betalen?", "Ne kadar ödeyecekler?")),
S(("De makelaar laat ons het huis zien.", "Emlakçı bize evi gösteriyor.", "Wie laat het huis zien?", "Evi kim gösteriyor?"),
  ("Bij de bezichtiging waren tien andere gezinnen.", "Ev gezmesinde on başka aile vardı.", "Hoeveel gezinnen waren er?", "Kaç aile vardı?"),
  ("Morgen doen we een bod.", "Yarın teklif vereceğiz.", "Wat doen ze morgen?", "Yarın ne yapacaklar?")),
S(("De vraagprijs is driehonderdvijftigduizend euro.", "İstenen fiyat üç yüz elli bin avro.", "Wat is de vraagprijs?", "İstenen fiyat ne?"),
  ("Iemand anders had twintigduizend euro overboden.", "Başka biri yirmi bin avro fazla teklif vermişti.", "Wat had iemand anders gedaan?", "Başka biri ne yapmıştı?"),
  ("We gaan niet meer bieden dan we kunnen betalen.", "Ödeyebileceğimizden fazla teklif vermeyeceğiz.", "Wat gaan ze niet doen?", "Ne yapmayacaklar?")),
S(("Bij de notaris tekenen we de papieren.", "Noterde kâğıtları imzalıyoruz.", "Waar tekenen ze de papieren?", "Kâğıtları nerede imzalıyorlar?"),
  ("Mama's hand trilde toen ze tekende.", "Annem imzalarken eli titredi.", "Wat trilde?", "Ne titredi?"),
  ("Daarna krijgen we de sleutel.", "Ondan sonra anahtarı alacağız.", "Wat krijgen ze daarna?", "Ondan sonra ne alacaklar?")),
S(("Een eigen huis is een grote stap.", "Kendi evin büyük bir adımdır.", "Wat is een grote stap?", "Büyük adım nedir?"),
  ("Opa kocht zijn eerste huis toen hij vijftig was.", "Dede ilk evini elli yaşındayken aldı.", "Wanneer kocht opa zijn eerste huis?", "Dede ilk evini ne zaman aldı?"),
  ("De kinderen gaan elk een eigen kamer krijgen.", "Çocukların her birinin kendi odası olacak.", "Wat gaan de kinderen krijgen?", "Çocuklara ne olacak?")),
]))
B.append(("Çocuk yetiştirmek: {opvoeden}, {grenzen stellen}", W("""
opvoeden = yetiştirmek, terbiye etmek
de opvoeding = terbiye, yetiştirme
grenzen stellen = sınır koymak
de regel = kural
consequent zijn = tutarlı olmak
straffen = cezalandırmak
belonen = ödüllendirmek
het vertrouwen = güven
de schermtijd = ekran süresi
toegeven = boyun eğmek, vazgeçmek
"""), [
S(("Kinderen opvoeden is niet makkelijk.", "Çocuk yetiştirmek kolay değil.", "Wat is niet makkelijk?", "Ne kolay değil?"),
  ("Onze ouders voedden ons heel streng op.", "Annemizle babamız bizi çok sıkı yetiştirdi.", "Hoe voedden de ouders hen op?", "Onları nasıl yetiştirdiler?"),
  ("Wij gaan het een beetje anders doen.", "Biz biraz farklı yapacağız.", "Wat gaan zij doen?", "Onlar ne yapacak?")),
S(("In ons huis geldt een regel: geen telefoon aan tafel.", "Evimizde bir kural var: masada telefon yok.", "Welke regel geldt er?", "Hangi kural var?"),
  ("Papa brak die regel zelf gisteren.", "Babam dün bu kuralı kendisi bozdu.", "Wie brak de regel?", "Kuralı kim bozdu?"),
  ("Hij zal het niet meer doen.", "Bir daha yapmayacak.", "Wat belooft papa?", "Babası ne söz veriyor?")),
S(("Je moet consequent zijn.", "Tutarlı olmalısın.", "Hoe moet je zijn?", "Nasıl olmalısın?"),
  ("Toen Can bleef zeuren, gaf mama toe.", "Can sızlanmaya devam edince annem boyun eğdi.", "Wat deed mama toen?", "Annesi o zaman ne yaptı?"),
  ("De volgende keer blijft ze bij haar nee.", "Gelecek sefer hayırında kalacak.", "Wat doet ze de volgende keer?", "Gelecek sefer ne yapacak?")),
S(("Hoeveel schermtijd krijgen jullie kinderen?", "Çocuklarınız ne kadar ekran süresi alıyor?", "Wat vraagt Fatima?", "Fatima ne soruyor?"),
  ("Vroeger mocht Deniz onbeperkt kijken.", "Eskiden Deniz sınırsız izleyebiliyordu.", "Wat mocht Deniz vroeger?", "Deniz eskiden ne yapabiliyordu?"),
  ("Vanaf nu krijgen ze één uur per dag.", "Bundan sonra günde bir saat alacaklar.", "Hoeveel krijgen ze vanaf nu?", "Bundan sonra ne kadar alacaklar?")),
S(("Belonen werkt beter dan straffen.", "Ödüllendirmek cezalandırmaktan daha iyi işler.", "Wat werkt beter?", "Ne daha iyi işler?"),
  ("Als Can zijn kamer opruimde, kreeg hij een sticker.", "Can odasını topladığında bir çıkartma alırdı.", "Wat kreeg Can?", "Can ne alırdı?"),
  ("Bij tien stickers mag hij een uitje kiezen.", "On çıkartmada bir gezi seçebilecek.", "Wat mag hij bij tien stickers?", "On çıkartmada ne yapabilecek?")),
S(("Vertrouwen is het belangrijkste.", "Güven en önemli şey.", "Wat is het belangrijkste?", "En önemli şey ne?"),
  ("Deniz vertelde eerlijk dat ze een vaas had gebroken.", "Deniz bir vazo kırdığını dürüstçe söyledi.", "Wat vertelde Deniz?", "Deniz ne söyledi?"),
  ("Daarom krijgt ze geen straf.", "Bu yüzden ceza almayacak.", "Waarom krijgt ze geen straf?", "Neden ceza almayacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 299
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=300):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[299:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
