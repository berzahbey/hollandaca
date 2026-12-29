import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Havaalanında: {de vertraging}, {de compensatie}", W("""
het vliegveld = havaalanı
de vlucht = uçuş
de vertraging = rötar, gecikme
geannuleerd = iptal edilmiş
de compensatie = tazminat
inchecken = check-in yapmak
de bagage = bagaj
de handbagage = el bagajı
de gate = biniş kapısı
"""), [
S(("Onze vlucht naar Istanbul heeft drie uur vertraging.", "İstanbul uçuşumuzun üç saat rötarı var.", "Hoeveel vertraging heeft de vlucht?", "Uçuşun ne kadar rötarı var?"),
  ("Vorige zomer werd onze vlucht zelfs geannuleerd.", "Geçen yaz uçuşumuz iptal bile edildi.", "Wat gebeurde er vorige zomer?", "Geçen yaz ne oldu?"),
  ("We zullen pas om middernacht aankomen.", "Ancak gece yarısı varacağız.", "Wanneer komen ze aan?", "Ne zaman varacaklar?")),
S(("Bij meer dan drie uur vertraging heb je recht op compensatie.", "Üç saatten fazla rötarda tazminat hakkın var.", "Wanneer heb je recht op compensatie?", "Ne zaman tazminat hakkın olur?"),
  ("Mama vroeg vorig jaar online vierhonderd euro terug.", "Annem geçen yıl internetten dört yüz avro geri istedi.", "Hoeveel vroeg mama terug?", "Annem ne kadar geri istedi?"),
  ("Dit keer zal papa het formulier invullen.", "Bu sefer formu babam dolduracak.", "Wie zal het formulier invullen?", "Formu kim dolduracak?")),
S(("Je moet twee uur van tevoren op Schiphol zijn.", "Schiphol'de iki saat önceden olmalısın.", "Wanneer moet je op Schiphol zijn?", "Schiphol'de ne zaman olmalısın?"),
  ("Vorig jaar stonden we een uur in de rij bij de beveiliging.", "Geçen yıl güvenlikte bir saat kuyrukta bekledik.", "Hoe lang stonden ze in de rij?", "Ne kadar kuyrukta beklediler?"),
  ("Daarom vertrekken we morgen om vijf uur 's ochtends.", "Bu yüzden yarın sabah beşte çıkacağız.", "Hoe laat vertrekken ze morgen?", "Yarın saat kaçta çıkacaklar?")),
S(("In je handbagage mag geen fles water.", "El bagajında su şişesi olamaz.", "Wat mag niet in je handbagage?", "El bagajında ne olamaz?"),
  ("Oma's honing werd vorige keer afgepakt.", "Geçen sefer anneannemin balına el kondu.", "Wat werd er afgepakt?", "Neye el kondu?"),
  ("Deze keer gaat de honing in de koffer.", "Bu sefer bal bavula girecek.", "Waar gaat de honing in?", "Bal nereye girecek?")),
S(("Onze koffer is te zwaar: vierentwintig kilo.", "Bavulumuz çok ağır: yirmi dört kilo.", "Hoe zwaar is de koffer?", "Bavul ne kadar ağır?"),
  ("Mama haalde er gisteren al drie potten olijven uit.", "Annem dün içinden üç kavanoz zeytin çıkardı.", "Wat haalde mama eruit?", "Annem içinden ne çıkardı?"),
  ("Papa zal de rest in zijn rugzak stoppen.", "Babam gerisini sırt çantasına koyacak.", "Waar stopt papa de rest?", "Babam gerisini nereye koyacak?")),
S(("De gate verandert van D7 naar F3.", "Biniş kapısı D7'den F3'e değişiyor.", "Waarheen verandert de gate?", "Kapı nereye değişiyor?"),
  ("Vorig jaar renden we door het hele vliegveld.", "Geçen yıl bütün havaalanında koştuk.", "Wat deden ze vorig jaar?", "Geçen yıl ne yaptılar?"),
  ("Dit keer letten we beter op de schermen.", "Bu sefer ekranlara daha iyi dikkat edeceğiz.", "Waarop letten ze dit keer?", "Bu sefer neye dikkat edecekler?")),
]))
B.append(("Etiket okumak: {de suiker}, {het vet}, {het zout}", W("""
het etiket = etiket
de ingrediënten = içindekiler
de suiker = şeker
het vet = yağ
het zout = tuz
de calorieën = kalori
houdbaar tot = son kullanma tarihi
ten minste houdbaar tot = tercihen ... tarihine kadar tüketin
het voedingswaardenlabel = besin değeri etiketi
"""), [
S(("Mama leest het etiket voordat ze iets koopt.", "Annem bir şey almadan önce etiketi okuyor.", "Wat leest mama?", "Annem ne okuyor?"),
  ("Vroeger keek ze alleen naar de prijs.", "Eskiden sadece fiyata bakardı.", "Waar keek ze vroeger naar?", "Eskiden neye bakardı?"),
  ("Voortaan let ze ook op suiker.", "Bundan sonra şekere de dikkat edecek.", "Waar let ze voortaan op?", "Bundan sonra neye dikkat edecek?")),
S(("In deze yoghurt zit veel suiker.", "Bu yoğurtta çok şeker var.", "Wat zit er in de yoghurt?", "Yoğurtta ne var?"),
  ("De kinderen aten hem vorig jaar elke dag.", "Çocuklar onu geçen yıl her gün yiyordu.", "Wanneer aten de kinderen hem?", "Çocuklar onu ne zaman yiyordu?"),
  ("Mama gaat gewone yoghurt met fruit kopen.", "Annem meyveli normal yoğurt alacak.", "Wat gaat mama kopen?", "Annem ne alacak?")),
S(("De ingrediënten staan van veel naar weinig.", "İçindekiler çoktan aza doğru sıralanır.", "Hoe staan de ingrediënten?", "İçindekiler nasıl sıralanır?"),
  ("Papa zag dat suiker als eerste stond.", "Babam şekerin ilk sırada olduğunu gördü.", "Wat zag papa?", "Babam ne gördü?"),
  ("Hij zal die koekjes niet meer kopen.", "O kurabiyeleri artık almayacak.", "Wat zal hij niet meer kopen?", "Neyi artık almayacak?")),
S(("Op het etiket staat of er varkensvlees in zit.", "Etikette domuz eti olup olmadığı yazıyor.", "Wat staat er op het etiket?", "Etikette ne yazıyor?"),
  ("In het begin vroeg mama het aan iedere verkoper.", "Başta annem bunu her satıcıya sorardı.", "Wat deed mama in het begin?", "Başta annem ne yapardı?"),
  ("Nu leest ze het zelf, ook de E-nummers.", "Şimdi kendisi okuyor, E kodlarını da.", "Wat leest ze nu zelf?", "Şimdi kendisi ne okuyor?")),
S(("'Ten minste houdbaar tot' betekent niet dat het daarna slecht is.", "'Tercihen ... tarihine kadar tüketin' bundan sonra bozuk olduğu anlamına gelmez.", "Wat betekent het niet?", "Ne anlamına gelmez?"),
  ("Vroeger gooiden we alles na die datum weg.", "Eskiden o tarihten sonra her şeyi atardık.", "Wat deden ze vroeger?", "Eskiden ne yaparlardı?"),
  ("Voortaan ruiken en proeven we eerst.", "Bundan sonra önce koklayıp tadına bakacağız.", "Wat doen ze voortaan eerst?", "Bundan sonra önce ne yapacaklar?")),
S(("Een volwassene heeft ongeveer tweeduizend calorieën per dag nodig.", "Bir yetişkinin günde yaklaşık iki bin kaloriye ihtiyacı var.", "Hoeveel calorieën heeft een volwassene nodig?", "Bir yetişkinin kaç kaloriye ihtiyacı var?"),
  ("Papa telde vorige maand een week lang alles.", "Babam geçen ay bir hafta boyunca her şeyi saydı.", "Wat deed papa vorige maand?", "Babam geçen ay ne yaptı?"),
  ("Hij zal minder baklava eten, zegt hij.", "Daha az baklava yiyeceğini söylüyor.", "Wat zal hij minder eten?", "Neyi daha az yiyecek?")),
]))
B.append(("Lehçeler ve aksanlar: {het dialect}, {het accent}", W("""
het dialect = lehçe, ağız
het accent = aksan, şive
het Fries = Frizce
Limburgs = Limburg ağzı
Rotterdams = Rotterdam ağzı
Vlaams = Flamanca (Belçika Hollandacası)
de zachte g = yumuşak g
de harde g = sert g
verstaanbaar = anlaşılır
"""), [
S(("In Friesland spreken veel mensen ook Fries.", "Friesland'da birçok insan Frizce de konuşuyor.", "Wat spreken mensen in Friesland ook?", "Friesland'da insanlar başka ne konuşuyor?"),
  ("Op vakantie daar verstond papa er niets van.", "Orada tatildeyken babam hiçbir şey anlamadı.", "Wat verstond papa?", "Babam ne anladı?"),
  ("Deniz zal er later misschien een paar woorden van leren.", "Deniz ileride belki birkaç kelime öğrenecek.", "Wat zal Deniz misschien leren?", "Deniz belki ne öğrenecek?")),
S(("In het zuiden spreken mensen met een zachte g.", "Güneyde insanlar yumuşak g ile konuşuyor.", "Hoe spreken mensen in het zuiden?", "Güneyde insanlar nasıl konuşuyor?"),
  ("Bram komt uit Limburg en had vroeger een sterk accent.", "Bram Limburglu ve eskiden aksanı çok belirgindi.", "Waar komt Bram vandaan?", "Bram nereli?"),
  ("Als hij moe is, hoor je het weer.", "Yorulduğunda yine duyulacak.", "Wanneer hoor je het weer?", "Ne zaman yine duyulacak?")),
S(("Opa praat Nederlands met een Rotterdams accent.", "Dedem Hollandacayı Rotterdam aksanıyla konuşuyor.", "Met welk accent praat opa?", "Dedem hangi aksanla konuşuyor?"),
  ("Hij leerde het van zijn collega's in de haven.", "Bunu limandaki iş arkadaşlarından öğrendi.", "Van wie leerde hij het?", "Bunu kimden öğrendi?"),
  ("Can zal het vast ook overnemen.", "Can da kesin bunu kapacak.", "Wie zal het overnemen?", "Bunu kim kapacak?")),
S(("Iedereen hoort dat papa een accent heeft.", "Herkes babamın aksanı olduğunu duyuyor.", "Wat hoort iedereen?", "Herkes ne duyuyor?"),
  ("In het begin schaamde hij zich daarvoor.", "Başta bundan utanıyordu.", "Waarvoor schaamde hij zich?", "Neden utanıyordu?"),
  ("Hij zal altijd een beetje accent houden, en dat is goed.", "Hep biraz aksanı kalacak ve bu iyi.", "Wat zal hij altijd houden?", "Neyi hep koruyacak?")),
S(("Een accent is geen probleem, als je verstaanbaar bent.", "Anlaşılır olduğun sürece aksan sorun değil.", "Wanneer is een accent geen probleem?", "Aksan ne zaman sorun değil?"),
  ("Willem zei dat gisteren tegen papa.", "Willem bunu dün babama söyledi.", "Wie zei dat gisteren?", "Bunu dün kim söyledi?"),
  ("Papa gaat het opschrijven in zijn schrift.", "Babam bunu defterine yazacak.", "Wat gaat papa doen?", "Babam ne yapacak?")),
S(("In België spreken ze Vlaams.", "Belçika'da Flamanca konuşuyorlar.", "Wat spreken ze in België?", "Belçika'da ne konuşuyorlar?"),
  ("In Antwerpen vonden we het eerst moeilijk te volgen.", "Antwerp'te önce takip etmeyi zor bulduk.", "Wat vonden ze moeilijk in Antwerpen?", "Antwerp'te neyi zor buldular?"),
  ("Volgende keer kijken we eerst een Vlaamse serie.", "Gelecek sefer önce bir Flaman dizisi izleyeceğiz.", "Wat kijken ze volgende keer eerst?", "Gelecek sefer önce ne izleyecekler?")),
]))
B.append(("Sebep edatları: {dankzij}, {vanwege}, {door}", W("""
dankzij = sayesinde
vanwege = yüzünden, nedeniyle
door = yüzünden, -den dolayı
wegens = nedeniyle (resmî)
ondanks = -e rağmen
in plaats van = yerine
volgens = -e göre
tijdens = sırasında
"""), [
S(("Dankzij Henk is onze fiets weer heel.", "Henk sayesinde bisikletimiz yine sağlam.", "Dankzij wie is de fiets weer heel?", "Bisiklet kimin sayesinde sağlam?"),
  ("Dankzij Ruben kreeg opa eerder een afspraak.", "Ruben sayesinde dedem daha erken randevu aldı.", "Dankzij wie kreeg opa eerder een afspraak?", "Dedem kimin sayesinde erken randevu aldı?"),
  ("Dankzij de cursus zal papa beter Deens spreken.", "Kurs sayesinde babam daha iyi Danca konuşacak.", "Waardoor zal papa beter Deens spreken?", "Babam ne sayesinde daha iyi Danca konuşacak?")),
S(("Vanwege de storm gaat de school vandaag niet open.", "Fırtına yüzünden okul bugün açılmıyor.", "Waarom gaat de school niet open?", "Okul neden açılmıyor?"),
  ("Vanwege de sneeuw reden er gisteren geen bussen.", "Kar yüzünden dün otobüsler çalışmadı.", "Waarom reden er geen bussen?", "Otobüsler neden çalışmadı?"),
  ("Vanwege de feestdag is de winkel morgen dicht.", "Bayram nedeniyle dükkân yarın kapalı olacak.", "Waarom is de winkel morgen dicht?", "Dükkân yarın neden kapalı?")),
S(("Door het ongeluk staat er een file.", "Kaza yüzünden trafik var.", "Waardoor staat er een file?", "Trafik neden var?"),
  ("Door de regen werden we kletsnat.", "Yağmur yüzünden sırılsıklam olduk.", "Waardoor werden ze nat?", "Neden ıslandılar?"),
  ("Door de werkzaamheden duurt de reis morgen langer.", "Çalışmalar yüzünden yolculuk yarın daha uzun sürecek.", "Waardoor duurt de reis langer?", "Yolculuk neden daha uzun sürecek?")),
S(("Wegens ziekte is de dokter vandaag afwezig.", "Hastalık nedeniyle doktor bugün yok.", "Waarom is de dokter afwezig?", "Doktor neden yok?"),
  ("Wegens onderhoud was het zwembad vorige week dicht.", "Bakım nedeniyle havuz geçen hafta kapalıydı.", "Waarom was het zwembad dicht?", "Havuz neden kapalıydı?"),
  ("Wegens drukte zal de bezorging later komen.", "Yoğunluk nedeniyle teslimat daha geç gelecek.", "Waarom komt de bezorging later?", "Teslimat neden geç gelecek?")),
S(("Tijdens het eten kijken we geen tv.", "Yemek sırasında televizyon izlemiyoruz.", "Wat doen ze tijdens het eten niet?", "Yemek sırasında ne yapmıyorlar?"),
  ("Tijdens de vergadering viel papa bijna in slaap.", "Toplantı sırasında babam neredeyse uyuyakaldı.", "Wat gebeurde er tijdens de vergadering?", "Toplantı sırasında ne oldu?"),
  ("Tijdens de vakantie zet papa zijn werkmail uit.", "Tatil sırasında babam iş e-postasını kapatacak.", "Wat doet papa tijdens de vakantie?", "Babam tatil sırasında ne yapacak?")),
S(("In plaats van de auto nemen we de fiets.", "Araba yerine bisiklete biniyoruz.", "Wat nemen ze in plaats van de auto?", "Araba yerine neye biniyorlar?"),
  ("In plaats van chips aten de kinderen gisteren fruit.", "Çocuklar dün cips yerine meyve yedi.", "Wat aten ze in plaats van chips?", "Cips yerine ne yediler?"),
  ("Volgens Can zal dat nooit meer gebeuren.", "Can'a göre bu bir daha asla olmayacak.", "Wat zegt Can?", "Can ne diyor?")),
]))
B.append(("Yas ve cenaze: {de uitvaart}, {de crematie}, {troosten}", W("""
de uitvaart = cenaze töreni
de crematie = yakma (cenazede)
de begrafenis = defin
de condoleance = taziye
troosten = teselli etmek
het verdriet = üzüntü, keder
de rouwkaart = vefat duyurusu kartı
het condoleanceregister = taziye defteri
herinneringen ophalen = anıları paylaşmak
"""), [
S(("Henk krijgt een rouwkaart van de familie van Gerrit.", "Henk Gerrit'in ailesinden vefat kartı alıyor.", "Wat krijgt Henk?", "Henk ne alıyor?"),
  ("Gerrit overleed vorige week, op zijn eenentachtigste.", "Gerrit geçen hafta seksen bir yaşında vefat etti.", "Wanneer overleed Gerrit?", "Gerrit ne zaman vefat etti?"),
  ("De uitvaart is volgende week dinsdag.", "Cenaze töreni gelecek salı.", "Wanneer is de uitvaart?", "Cenaze ne zaman?")),
S(("In Nederland kiezen veel mensen voor een crematie.", "Hollanda'da birçok kişi yakılmayı seçiyor.", "Waarvoor kiezen veel mensen?", "Birçok kişi neyi seçiyor?"),
  ("Bij ons in Turkije werd opa's broer binnen een dag begraven.", "Bizde Türkiye'de dedemin kardeşi bir gün içinde defnedildi.", "Wanneer werd hij begraven?", "Ne zaman defnedildi?"),
  ("Papa zal Henk uitleggen hoe dat bij moslims gaat.", "Babam Henk'e Müslümanlarda bunun nasıl olduğunu açıklayacak.", "Wat zal papa uitleggen?", "Babam ne açıklayacak?")),
S(("Op de uitvaart halen mensen herinneringen op.", "Cenazede insanlar anılarını paylaşıyor.", "Wat doen mensen op de uitvaart?", "Cenazede insanlar ne yapıyor?"),
  ("Jan vertelde een grappig verhaal over Gerrit op zee.", "Jan Gerrit'in denizdeki komik bir hikâyesini anlattı.", "Wat vertelde Jan?", "Jan ne anlattı?"),
  ("Henk zal ook iets zeggen.", "Henk de bir şey söyleyecek.", "Wie zal ook iets zeggen?", "Kim de bir şey söyleyecek?")),
S(("Na de uitvaart is er koffie met cake.", "Cenazeden sonra kahve ve kek var.", "Wat is er na de uitvaart?", "Cenazeden sonra ne var?"),
  ("Papa schreef iets in het condoleanceregister.", "Babam taziye defterine bir şey yazdı.", "Waarin schreef papa iets?", "Babam nereye bir şey yazdı?"),
  ("Mama gaat Henk en zijn vrouw volgende week een maaltijd brengen.", "Annem gelecek hafta Henk ile karısına yemek götürecek.", "Wat gaat mama doen?", "Annem ne yapacak?")),
S(("Je hoeft niet veel te zeggen om iemand te troosten.", "Birini teselli etmek için çok şey söylemen gerekmez.", "Moet je veel zeggen?", "Çok şey söylemen gerekir mi?"),
  ("Can gaf Henk gisteren gewoon een knuffel.", "Can dün Henk'e sadece sarıldı.", "Wat deed Can gisteren?", "Can dün ne yaptı?"),
  ("Henk zal dat nooit vergeten.", "Henk bunu asla unutmayacak.", "Wat zal Henk nooit vergeten?", "Henk neyi asla unutmayacak?")),
S(("Verdriet gaat niet snel over.", "Keder çabuk geçmez.", "Gaat verdriet snel over?", "Keder çabuk geçer mi?"),
  ("Toen Murats oom overleed, was hij maandenlang stil.", "Murat'ın amcası vefat ettiğinde aylarca sessizdi.", "Hoe was Murat toen?", "Murat o zaman nasıldı?"),
  ("Henk zal ook tijd nodig hebben.", "Henk'in de zamana ihtiyacı olacak.", "Wat zal Henk nodig hebben?", "Henk'in neye ihtiyacı olacak?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 379
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=380):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[379:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
