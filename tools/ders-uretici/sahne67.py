# Sahne, hayal ve kalıplar: 360-364 (aşama 4).
import json, sys
H = {
360: {"met pensioen gaan": "Bir ofiste son gün. Bir pasta, bir kart, bir sürü el sıkışma. Sonra boş bir masa.", "opbouwen": "Bir kumbaraya her ay bir bozuk para. Yıllar sonra ağır, dolu bir kumbara.", "gepensioneerd": "Salı sabahı on. Bir bankta yaşlı bir adam, güvercinlere ekmek atıyor. Hiç acelesi yok."},
361: {"de proef": "Bir laboratuvar yatağı. Başında kablolar. Biri camın arkasından not alıyor.", "uit onderzoek blijkt": "Bir grafik. Bir çizgi yukarı gidiyor. Bilim insanları başını sallıyor.", "de ontdekking": "Bir mikroskobun içinde daha önce kimsenin görmediği bir şey. Bir an sessizlik."},
362: {"de verwijzing": "Doktor bir kâğıt yazıyor, imzalıyor. Bununla bir sonraki kapı açılacak.", "het bloedonderzoek": "Kolunda bir lastik. Küçük bir iğne. Üç küçük tüp koyu kırmızı.", "de wachtlijst": "Telefonda bir ses: en erken sekiz hafta sonra. Takvimine bakıyorsun."},
363: {"de inspraakavond": "Bir okul salonu. Plastik sandalyeler. Önde bir masa, bir mikrofon, bir harita.", "de bomen kappen": "Parktaki yaşlı bir ağacın gövdesinde kırmızı boyayla bir çarpı işareti.", "de handtekening": "Bir panoya tutturulmuş bir kâğıt. Bir sürü isim, bir sürü el yazısı."},
364: {"de bijzin": "Uzun bir trenin ortasında küçük bir vagon. Fiil en sonda, vagonun kapısında bekliyor.", "in stukjes knippen": "Bir makas. Uzun bir cümleyi üç parçaya kesiyorsun. Her parça artık anlaşılıyor.", "de komma": "Bir yolda küçük bir tabela: dur. Sonra fiil hemen yola çıkıyor."},
}
K = {
360: [("Wanneer ga jij met pensioen?", "Sen ne zaman emekli oluyorsun?"), ("Begin vroeg met sparen!", "Erken biriktirmeye başla!"), ("Zal ik eens uitrekenen hoeveel AOW ik krijg?", "Ne kadar AOW alacağımı bir hesaplayayım mı?"), ("Over zevenentwintig jaar ga ik met pensioen.", "Yirmi yedi yıl sonra emekli oluyorum."), ("Niet denken dat AOW genoeg is!", "AOW'un yeteceğini sanma!"), ("Nee, mijn vader is niet echt gestopt. Hij werkt nog elke dag op de boerderij.", "Hayır, babam aslında bırakmadı. Hâlâ her gün çiftlikte çalışıyor."), ("Ik had pas op mijn vijfendertigste hier AOW opgebouwd.", "Burada AOW'u ancak otuz beş yaşımdan itibaren biriktirmiştim."), ("Nog maar tweeduizend dagen! Zegt Bram.", "Sadece iki bin gün kaldı! Bram diyor."),],
361: [("Wat blijkt uit het onderzoek?", "Araştırmadan ne çıkıyor?"), ("Doe mee aan de proef!", "Deneye katıl!"), ("Zal ik me aanmelden als vrijwilliger?", "Gönüllü olarak kaydolayım mı?"), ("Volgende maand komen de resultaten.", "Gelecek ay sonuçlar gelecek."), ("Niet alles geloven wat één onderzoek zegt!", "Tek bir araştırmanın söylediği her şeye inanma!"), ("Nee, het onderzoek toont niet aan dat koffie slecht is.", "Hayır, araştırma kahvenin kötü olduğunu kanıtlamıyor."), ("Ik had niet geweten dat ik zo hard snurkte.", "Bu kadar yüksek sesle horladığımı bilmiyordum."), ("Ik heb bijgedragen aan de wetenschap!", "Bilime katkıda bulundum!")],
362: [("Heb je een verwijzing?", "Sevk kâğıdın var mı?"), ("Schrijf je klachten op!", "Şikâyetlerini yaz!"), ("Zal ik je doorverwijzen naar de specialist?", "Seni uzmana sevk edeyim mi?"), ("De uitslag komt over een week.", "Sonuç bir hafta sonra gelecek."), ("Niet zelf op internet zoeken wat je hebt!", "Neyin olduğunu kendin internette arama!"), ("Nee, het is niets ernstigs. Gewoon overbelast.", "Hayır, ciddi bir şey değil. Sadece fazla yüklenmiş."), ("Ik had drie weken gewacht voordat ik belde.", "Aramadan önce üç hafta beklemiştim."), ("Geen operatie nodig! Alleen oefeningen!", "Ameliyat gerekmiyor! Sadece egzersiz!")],
363: [("Mag ik iets zeggen?", "Bir şey söyleyebilir miyim?"), ("Teken hier, alstublieft!", "Buraya imza atın lütfen!"), ("Zullen we samen naar de inspraakavond gaan?", "İstişare toplantısına birlikte gidelim mi?"), ("De wethouder neemt het mee.", "Belediye meclis üyesi bunu dikkate alacak."), ("Niet schreeuwen, dan luistert niemand!", "Bağırma, o zaman kimse dinlemez!"), ("Nee, het plan is nog niet definitief.", "Hayır, plan henüz kesin değil."), ("We hadden het plan niet gelezen voordat we kwamen.", "Gelmeden önce planı okumamıştık."), ("Driehonderd handtekeningen!", "Üç yüz imza!")],
364: [("Waar is het werkwoord?", "Fiil nerede?"), ("Knip de zin in stukjes!", "Cümleyi parçalara ayır!"), ("Zullen we eerst het onderwerp zoeken?", "Önce özneyi arayalım mı?"), ("Na de komma komt het werkwoord eerst.", "Virgülden sonra önce fiil gelir."), ("Niet in paniek raken door een lange zin!", "Uzun bir cümle yüzünden paniğe kapılma!"), ("Nee, in de bijzin staat het werkwoord niet vooraan, maar achteraan.", "Hayır, yan cümlede fiil başta değil, sondadır."), ("Ik had de hele zin drie keer gelezen en nog niks begrepen.", "Bütün cümleyi üç kez okumuştum ve hâlâ hiçbir şey anlamamıştım."), ("Ik snap het! De zin is eigenlijk heel simpel!", "Anladım! Cümle aslında çok basit!")],
}
S = {
360: {"giris": "Ofiste öğle arası. Bram telefonunda yeni bir uygulama gösteriyor: emekliliğe geri sayım. Murat ilk kez kendi emekliliğini düşünüyor.",
      "satirlar": [
 ("meneer", "Kijk. Nog tweeduizend en veertien dagen tot mijn AOW.", "Bak. AOW'uma iki bin on dört gün kaldı."),
 ("papa", "Je telt de dagen?", "Günleri mi sayıyorsun?"),
 ("meneer", "Elke ochtend. Het helpt op maandag.", "Her sabah. Pazartesileri işe yarıyor."),
 ("mevrouw", "En wat ga je dan doen, Bram?", "Peki o zaman ne yapacaksın, Bram?"),
 ("meneer", "Vissen. Zoals mijn vader. Hij kon nooit iets vangen. Ik ook niet. Maar ik heb dan wel de tijd.", "Balık tutmak. Babam gibi. O hiçbir şey tutamazdı. Ben de tutamam. Ama o zaman vaktim olacak."),
 ("anlatici", "", "Murat telefonunu çıkarıyor. Bir site açıyor. Kendi AOW'u. Bir rakam beliriyor. Kaşları çatılıyor."),
 ("papa", "Ik krijg maar vijfenzestig procent. Omdat ik pas op mijn vijfendertigste hier kwam.", "Sadece yüzde altmış beş alacağım. Çünkü buraya ancak otuz beş yaşımda geldim."),
 ("meneer", "Voor elk jaar dat je hier woont, bouw je twee procent op. Daarom heb je ook een pensioen via het werk. Dat telt mee.", "Burada yaşadığın her yıl için yüzde iki biriktiriyorsun. O yüzden işten gelen bir emekliliğin de var. O da sayılıyor."),
 ("anlatici", "", "Akşam. Görüntülü arama. Türkiye. Murat'ın babası, bir traktörün yanında, şapkalı."),
 ("papa", "Baba, hoe gaat het met je pensioen?", "Baba, emeklilik nasıl gidiyor?"),
 ("anlatici", "", "Murat soruyu Türkçeye çeviriyor. Babası gülüyor. Uzun bir cevap veriyor."),
 ("papa", "Hij zegt: 'Ik ben gestopt met werken toen ik vijftig was. Nu werk ik alleen nog van zes tot zes. Voor mijn plezier.'", "Diyor ki: 'Elli yaşında çalışmayı bıraktım. Şimdi sadece altıdan altıya çalışıyorum. Keyfim için.'"),
 ("mama", "Dus hij is helemaal niet gestopt.", "Yani hiç bırakmamış."),
 ("papa", "In het dorp stopt niemand. Je wordt gewoon langzamer.", "Köyde kimse bırakmaz. Sadece yavaşlarsın."),
 ("anlatici", "", "Ertesi gün. Murat Henk'in bahçesinde. Henk güllerini budar."),
 ("henk", "Vijftien jaar met pensioen. Weet je wat ik het meest mis? Iets moeten. Een reden om op te staan.", "On beş yıldır emekliyim. En çok neyi özlüyorum biliyor musun? Bir şey yapmak zorunda olmayı. Kalkmak için bir sebep."),
 ("papa", "Je staat elke dag om zes uur op. Voor de hond. Voor de tuin. Voor ons.", "Her gün saat altıda kalkıyorsun. Köpek için. Bahçe için. Bizim için."),
 ("henk", "Dat is waar. Dan heb ik dus nooit pensioen gehad. Net als je vader.", "Doğru. O zaman ben hiç emekli olmadım. Tıpkı baban gibi.")]},
361: {"giris": "Utrecht Üniversitesi uyku araştırması için gönüllü arıyor. Elif bunu görüyor ve hemen Murat'ı kaydediyor. Nedeni belli.",
      "satirlar": [
 ("mama", "De universiteit zoekt vrijwilligers voor een slaaponderzoek. Ik heb je aangemeld.", "Üniversite bir uyku araştırması için gönüllü arıyor. Seni kaydettim."),
 ("papa", "Waarom ik?", "Neden ben?"),
 ("mama", "Omdat je snurkt als een trekker. En je gelooft me niet.", "Çünkü traktör gibi horluyorsun. Ve bana inanmıyorsun."),
 ("anlatici", "", "Bir salı gecesi. Bir laboratuvar. Bir yatak. Murat'ın başında kablolar, göğsünde bir kemer, parmağında bir klips."),
 ("mevrouw", "Probeer gewoon normaal te slapen. Wij kijken achter het glas.", "Normal uyumaya çalışın. Biz camın arkasından izliyoruz."),
 ("papa", "Normaal? Met twintig kabels?", "Normal mi? Yirmi kabloyla mı?"),
 ("anlatici", "", "Gece yarısı. Murat uyuyor. Camın arkasında genç araştırmacı bir grafiğe bakıyor. Bir çizgi yükseliyor. Ve yükseliyor."),
 ("anlatici", "", "Üç hafta sonra. Bir e-posta. Sonuçlar. Murat mutfakta yüksek sesle okuyor."),
 ("papa", "'Uit het onderzoek blijkt dat u gemiddeld vijftig keer per uur snurkt. Het geluid is vergelijkbaar met...' Met wat?", "'Araştırmadan çıkıyor ki saatte ortalama elli kez horluyorsunuz. Ses şununla karşılaştırılabilir...' Neyle?"),
 ("mama", "Lees verder.", "Okumaya devam et."),
 ("papa", "'... een kleine trekker.'", "'... küçük bir traktörle.'"),
 ("anlatici", "", "Elif bir şey demiyor. Sadece çayını içiyor. Gülümseyerek."),
 ("deniz", "Mama heeft het wetenschappelijk aangetoond!", "Annem bilimsel olarak kanıtladı!"),
 ("papa", "Eén onderzoek bewijst nog niet alles.", "Tek bir araştırma her şeyi kanıtlamaz."),
 ("mama", "Elke nacht in ons bed is ook een onderzoek. Achttien jaar lang.", "Her gece yatağımızda da bir araştırma. On sekiz yıldır."),
 ("anlatici", "", "E-postanın sonunda bir tavsiye: yan yatın. Uyumadan önce alkol yok. Ve bir uzmana gidin."),
 ("papa", "Ik heb in ieder geval bijgedragen aan de wetenschap.", "En azından bilime katkıda bulundum."),
 ("mama", "En aan een stille nacht, hoop ik.", "Ve umarım sessiz bir geceye de.")]},
362: {"giris": "Murat'ın dizi üç haftadır ağrıyor. Polderdeki paten düşüşünden beri. Merdivenlerde daha kötü. Elif sonunda onu doktora gönderiyor.",
      "satirlar": [
 ("mama", "Je loopt al drie weken mank. Bel de huisarts.", "Üç haftadır topallıyorsun. Aile hekimini ara."),
 ("papa", "Het gaat vanzelf over.", "Kendiliğinden geçer."),
 ("mama", "Dat zei je drie weken geleden ook.", "Bunu üç hafta önce de söyledin."),
 ("anlatici", "", "Aile hekimi. Küçük bir oda. Doktor dizi bastırıyor, büküyor, tekrar bastırıyor."),
 ("mevrouw", "Wanneer begonnen de klachten?", "Şikâyetler ne zaman başladı?"),
 ("papa", "Na het schaatsen. Ik viel. Een paar keer.", "Patenden sonra. Düştüm. Birkaç kere."),
 ("mevrouw", "Ik wil een foto laten maken. En bloedonderzoek. En ik verwijs u door naar de orthopeed.", "Bir röntgen çektirmek istiyorum. Ve kan tahlili. Ve sizi ortopediste sevk ediyorum."),
 ("papa", "Een specialist? Is het ernstig?", "Uzman mı? Ciddi mi?"),
 ("mevrouw", "Waarschijnlijk niet. Maar ik wil het zeker weten.", "Muhtemelen değil. Ama emin olmak istiyorum."),
 ("anlatici", "", "Ortopedi. Telefon. Bekleme listesi: sekiz hafta."),
 ("anlatici", "", "Akşam. Murat bilgisayarda. Elif omzunun üstünden bakıyor."),
 ("mama", "Wat doe je?", "Ne yapıyorsun?"),
 ("papa", "Ik zoek op wat ik heb. Volgens deze site is het misschien een gescheurde meniscus. Of artrose. Of...", "Neyim olduğunu arıyorum. Bu siteye göre belki yırtık menisküs. Ya da kireçlenme. Ya da..."),
 ("mama", "Doe dicht. Niet zelf zoeken. Wachten op de uitslag.", "Kapat. Kendin arama. Sonucu bekle."),
 ("anlatici", "", "Bir hafta sonra kan tahlili temiz. Röntgen temiz. Sekiz hafta sonra uzman."),
 ("meneer", "Uw knie is overbelast. Geen scheur. U heeft gewoon te lang gewacht en verkeerd gelopen. Fysiotherapie, zes weken.", "Diziniz fazla yüklenmiş. Yırtık yok. Sadece çok uzun beklemişsiniz ve yanlış yürümüşsünüz. Fizik tedavi, altı hafta."),
 ("papa", "Geen operatie?", "Ameliyat yok mu?"),
 ("meneer", "Geen operatie. En de volgende keer: niet drie weken wachten.", "Ameliyat yok. Ve bir dahaki sefere: üç hafta beklemeyin."),
 ("anlatici", "", "Eve dönüş. Posta kutusunda bir mektup. Sigortadan: kendi payınız, yüz seksen avro."),
 ("papa", "Het eigen risico. Daar gaat de rest van mijn schaatsplezier.", "Kendi payı. Paten keyfimin geri kalanı da gitti.")]},
363: {"giris": "Belediye parktaki yirmi ağacı kesip bir otopark yapmak istiyor. Bu akşam bilgilendirme ve görüş toplantısı var. Bütün sokak orada.",
      "satirlar": [
 ("anlatici", "", "Okul salonu. Plastik sandalyeler. Önde bir masa. Belediye meclis üyesi, bir mikrofon, bir harita. Arka sırada Deniz, elinde bir pano."),
 ("meneer", "Welkom. Het plan is: twintig bomen kappen en een parkeerplaats van zestig plekken aanleggen. Wie wil iets zeggen?", "Hoş geldiniz. Plan şu: yirmi ağaç kesmek ve altmış yerlik bir otopark yapmak. Kim bir şey söylemek ister?"),
 ("anlatici", "", "Yirmi el havada. Biri ayağa kalkıp bağırıyor. Meclis üyesi sakin."),
 ("meneer", "Eén voor één, alstublieft. Als u schreeuwt, kan ik u niet verstaan.", "Tek tek, lütfen. Bağırırsanız sizi anlayamam."),
 ("anlatici", "", "Henk kalkıyor. Mikrofona yürüyor. Yavaşça."),
 ("henk", "Ik ben Henk. Ik woon sinds negentienzeventig in deze straat. Ik spreek namens dertig bewoners. Ik heb hun brieven hier.", "Ben Henk. Bin dokuz yüz yetmişten beri bu sokakta oturuyorum. Otuz sakin adına konuşuyorum. Mektupları burada."),
 ("henk", "Die bomen zijn ouder dan ik. Mijn kinderen hebben erin geklommen. Nu klimmen de kinderen van Murat en Karim erin. Een parkeerplaats kun je ook aan de rand van de wijk maken. Bomen niet.", "Bu ağaçlar benden yaşlı. Çocuklarım onlara tırmandı. Şimdi Murat'ın ve Karim'in çocukları tırmanıyor. Otoparkı mahallenin kenarına da yapabilirsiniz. Ağaçları değil."),
 ("anlatici", "", "Alkış. Bu sefer herkes alkışlıyor. Meclis üyesi not alıyor."),
 ("anlatici", "", "Sonra arka sıradan küçük bir ses. Deniz ayağa kalkmış. Elinde pano."),
 ("deniz", "Mag ik ook iets zeggen? Ik ben negen.", "Ben de bir şey söyleyebilir miyim? Dokuz yaşındayım."),
 ("meneer", "Natuurlijk. Iedereen mag spreken.", "Tabii. Herkes konuşabilir."),
 ("deniz", "Ik heb handtekeningen verzameld. Op school en in de straat. Het zijn er tweehonderdzevenennegentig. Ik heb er nog drie nodig voor driehonderd.", "İmza topladım. Okulda ve sokakta. İki yüz doksan yedi tane. Üç yüz için üç tane daha lazım."),
 ("anlatici", "", "Bir an sessizlik. Sonra Murat kalkıyor. Sonra Elif. Sonra Karim. Deniz'in panosuna imza atıyorlar."),
 ("deniz", "Driehonderd.", "Üç yüz."),
 ("anlatici", "", "Meclis üyesi panoyu alıyor. Bakıyor. Gülümsüyor."),
 ("meneer", "Ik neem het mee naar de gemeenteraad. Dat beloof ik.", "Bunu belediye meclisine götüreceğim. Söz veriyorum."),
 ("henk", "'Ik neem het mee.' Dat zeggen ze altijd. Maar deze keer heeft hij een bord met driehonderd namen. Dat neem je niet zomaar mee. Dat draag je.", "'Dikkate alacağım.' Hep bunu derler. Ama bu sefer elinde üç yüz isimli bir pano var. Onu öylece götüremezsin. Onu taşırsın.")]},
364: {"giris": "Elif öğretmenlik eğitimi için ders kitabı okuyor. Pedagoji. Bir cümle yarım sayfa. Üç kez okudu. Hâlâ anlamadı. Murat'ın bir mühendis yöntemi var.",
      "satirlar": [
 ("mama", "Luister. 'Hoewel uit verschillende onderzoeken blijkt dat kinderen die in een veilige omgeving opgroeien, beter leren, wordt in het onderwijs nog te weinig aandacht besteed aan de relatie tussen leraar en leerling.'", "Dinle. 'Güvenli bir ortamda büyüyen çocukların daha iyi öğrendiği çeşitli araştırmalardan anlaşılsa da, eğitimde öğretmen ile öğrenci arasındaki ilişkiye hâlâ çok az önem veriliyor.'"),
 ("papa", "Nog een keer. Langzaam.", "Bir kere daha. Yavaşça."),
 ("mama", "Ik heb het drie keer gelezen. Ik snap er niks van.", "Üç kez okudum. Hiçbir şey anlamıyorum."),
 ("papa", "Een lange zin is een brug. Je bouwt hem niet in één keer. Stuk voor stuk.", "Uzun bir cümle bir köprüdür. Bir kerede yapmazsın. Parça parça."),
 ("anlatici", "", "Murat bir kâğıt alıyor. Cümleyi yazıyor. Kırmızı kalemle kesiyor."),
 ("papa", "Eerst: waar is de komma? Daar. Na de komma: 'wordt'. Het werkwoord komt meteen. Dus voor de komma is een bijzin.", "Önce: virgül nerede? Orada. Virgülden sonra: 'wordt'. Fiil hemen geliyor. Demek ki virgülden önce bir yan cümle var."),
 ("mama", "En de hoofdzin?", "Peki ana cümle?"),
 ("papa", "Na de komma. 'In het onderwijs wordt te weinig aandacht besteed aan de relatie.' Wat is het onderwerp?", "Virgülden sonra. 'Eğitimde ilişkiye çok az önem veriliyor.' Özne ne?"),
 ("mama", "Er is geen echt onderwerp. Het is passief. Er wordt te weinig aandacht besteed.", "Gerçek bir özne yok. Edilgen. Çok az önem veriliyor."),
 ("papa", "Goed. Nu de bijzin. Hoewel... wat blijkt?", "Güzel. Şimdi yan cümle. 'Hoewel'... ne anlaşılıyor?"),
 ("mama", "Dat kinderen beter leren. Welke kinderen? Die in een veilige omgeving opgroeien. Werkwoord achteraan: opgroeien. En leren.", "Çocukların daha iyi öğrendiği. Hangi çocuklar? Güvenli bir ortamda büyüyenler. Fiil sonda: opgroeien. Ve leren."),
 ("anlatici", "", "Elif kâğıda bakıyor. Üç parça. Her biri artık basit."),
 ("mama", "Dus het betekent: kinderen leren beter als ze zich veilig voelen. Maar scholen doen daar te weinig mee.", "Yani şu demek: çocuklar kendilerini güvende hissedince daha iyi öğrenir. Ama okullar bununla yeterince ilgilenmiyor."),
 ("papa", "Precies. Een halve pagina voor één simpele gedachte.", "Aynen. Basit bir düşünce için yarım sayfa."),
 ("mama", "Dat weet ik al twaalf jaar. Daar had ik geen boek voor nodig.", "Bunu on iki yıldır biliyorum. Bunun için bir kitaba ihtiyacım yoktu."),
 ("anlatici", "", "Elif bir sonraki cümleyi okuyor. Kâğıdı ve kırmızı kalemi kendisi alıyor. Murat'a bakmıyor bile."),
 ("mama", "Komma. Werkwoord. Onderwerp. Bijzin. Klaar. Ik snap het!", "Virgül. Fiil. Özne. Yan cümle. Bitti. Anladım!")]},
}
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
for no in H:
    les = L[no - 1]; assert les["bolum"] == no
    for key, img in H[no].items():
        hits = [w for w in les["kelimeler"] if w["nl"] == key] or \
               [w for w in les["kelimeler"] if key in [p.strip() for p in w["nl"].replace("–", "/").split("/")]]
        assert len(hits) == 1, (no, key)
        hits[0]["hayal"] = img
    les["kaliplar"] = [{"nl": a, "tr": b} for a, b in K[no]]
    les["sahne"] = {"giris": S[no]["giris"], "satirlar": [{"rol": r, "nl": n, "tr": t} for r, n, t in S[no]["satirlar"]]}
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(L))
