# Sahne, hayal ve kalıplar: 325-329 (aşama 4).
import json, sys
H = {
325: {"het lerarentekort": "Bir sınıf kapısında bir kâğıt: bugün öğretmen yok, çocuklar evde kalıyor.", "slagen": "Bir bahçede bayrak direğine asılmış bir okul çantası. Komşular gülümseyerek geçiyor.", "het eindexamen": "Büyük bir spor salonu. Yüzlerce masa. Sadece kalem sesleri."},
326: {"de verblijfsvergunning": "Elinde fotoğraflı küçük plastik bir kart. Üstünde: süresiz. Uzun süre bakıyorsun.", "het asielzoekerscentrum (azc)": "Şehrin kenarında prefabrik binalar. Bir bahçede çocuklar top oynuyor, dilleri farklı, oyun aynı.", "de kennismigrant": "Bir havaalanı. Elinde bir iş sözleşmesi ve iki valiz. Arkanda bütün bir hayat."},
327: {"het datalek": "Bir e-posta: verileriniz çalınmış olabilir. Şifrenizi hemen değiştirin.", "de nepmail": "Bankanın logosu, ama bir harf yanlış. Parmağın bağlantının üstünde duruyor.", "de kunstmatige intelligentie": "Ekranda bir metin kendi kendine yazılıyor. Hızlı, kusursuz görünüyor. Ama bir rakam yanlış."},
328: {"de gouden koets": "Lahey'de bir sokak. Atlar, altın bir araba, el sallayan kalabalık.", "de troonrede": "Kral ağır bir salonda kâğıdından okuyor. Bütün ülke dinliyor.", "de koopkracht": "Market fişine bakıyorsun. Geçen yıl aynı sepet daha ucuzdu."},
329: {"durven te": "Yüzme havuzunun kenarındasın. Derin taraf. Ayak parmakların kenarda.", "zonder te": "Biri kapıdan çıkıyor, hiçbir şey demeden. Kapı yavaşça kapanıyor.", "proberen te": "Bir kez daha deniyorsun. Ve bir kez daha. Sonunda oluyor."},
}
K = {
325: [("Is je juf er vandaag niet?", "Öğretmenin bugün yok mu?"), ("Kom maar binnen, jullie mogen tekenen!", "Gelin içeri, resim yapabilirsiniz!"), ("Zal ik vandaag de klas overnemen?", "Bugün sınıfı ben devralayım mı?"), ("Volgend jaar zijn er nog minder leraren.", "Seneye daha da az öğretmen olacak."), ("Niet de kinderen naar huis sturen zonder de ouders te bellen!", "Velileri aramadan çocukları eve gönderme!"), ("Nee, als onderwijsassistent mag ik geen les geven.", "Hayır, öğretmen yardımcısı olarak ders veremem."), ("Ik had niet gedacht dat het zo erg was.", "Bu kadar kötü olduğunu düşünmemiştim."), ("Geslaagd! De vlag gaat uit!", "Geçti! Bayrak asılıyor!")],
326: [("Waarom zijn jullie naar Nederland gekomen?", "Neden Hollanda'ya geldiniz?"), ("Kom eens kijken op de informatieavond!", "Bilgilendirme akşamına gel bir bak!"), ("Zullen we iets doen voor het nieuwe azc?", "Yeni sığınmacı merkezi için bir şey yapalım mı?"), ("Ze krijgen waarschijnlijk een verblijfsvergunning.", "Muhtemelen oturma izni alacaklar."), ("Niet iedereen over één kam scheren!", "Herkesi aynı kefeye koyma!"), ("Nee, wij zijn geen vluchtelingen. Ik kwam voor mijn werk.", "Hayır, biz mülteci değiliz. Ben iş için geldim."), ("Ik had gedacht dat de buurt boos zou zijn.", "Mahallenin kızacağını düşünmüştüm."), ("Twintig mensen hebben zich aangemeld als vrijwilliger!", "Yirmi kişi gönüllü olarak kaydoldu!")],
327: [("Wat is je wachtwoord?", "Şifren ne?"), ("Verander meteen je wachtwoord!", "Şifreni hemen değiştir!"), ("Zal ik de computer het rapport laten schrijven?", "Raporu bilgisayara yazdırayım mı?"), ("Ik denk dat AI ons werk sneller maakt.", "Bence yapay zekâ işimizi hızlandırıyor."), ("Niet zomaar op een link klikken!", "Öylece bir bağlantıya tıklama!"), ("Nee, een bank vraagt nooit om je pincode.", "Hayır, bir banka asla şifreni sormaz."), ("Ik had hetzelfde wachtwoord overal gebruikt.", "Her yerde aynı şifreyi kullanmıştım."), ("Je hebt de fout gevonden. Goed gezien!", "Hatayı buldun. İyi yakaladın!")],
328: [("Wat staat er in de begroting?", "Bütçede ne var?"), ("Zet de televisie aan, de koning begint!", "Televizyonu aç, kral başlıyor!"), ("Zullen we uitrekenen wat het voor ons betekent?", "Bizim için ne anlama geldiğini hesaplayalım mı?"), ("Volgend jaar gaan de belastingen op werk omlaag.", "Seneye iş üzerindeki vergiler düşecek."), ("Niet geloven dat alles goedkoper wordt!", "Her şeyin ucuzlayacağına inanma!"), ("Nee, de koning schrijft de troonrede niet zelf.", "Hayır, kral tahttan konuşmayı kendisi yazmıyor."), ("Ik had gedacht dat we er meer op vooruit zouden gaan.", "Daha fazla kazançlı çıkacağımızı sanmıştım."), ("Achtentwintig euro per maand erbij!", "Ayda yirmi sekiz avro fazla!")],
329: [("Durf je in het diepe te springen?", "Derin tarafa atlamaya cesaret ediyor musun?"), ("Probeer het nog één keer!", "Bir kere daha dene!"), ("Zullen we samen proberen te zwemmen?", "Birlikte yüzmeyi deneyelim mi?"), ("Ik ben van plan elke week te oefenen.", "Her hafta pratik yapmayı planlıyorum."), ("Niet springen zonder te kijken!", "Bakmadan atlama!"), ("Nee, je hoeft niet meteen te zwemmen. Eerst drijven.", "Hayır, hemen yüzmen gerekmiyor. Önce suyun üstünde kal."), ("Ik was vergeten te zeggen dat ik zelf ook niet goed kan zwemmen.", "Kendimin de iyi yüzemediğini söylemeyi unutmuştum."), ("Hij is gesprongen! Hij heeft zijn diploma!", "Atladı! Diplomasını aldı!")],
}
S = {
325: {"giris": "Elif'in okulda ikinci haftası. Pazartesi sabahı. 6. sınıfın öğretmeni hasta. Yedek öğretmen yok. Müdür Elif'e geliyor.",
      "satirlar": [
 ("mevrouw", "Elif, juf Inge is ziek. Er is geen invaller. Kun jij groep zes vandaag opvangen?", "Elif, Öğretmen Inge hasta. Yedek öğretmen yok. Bugün 6. sınıfa sen bakabilir misin?"),
 ("mama", "Ik ben onderwijsassistent. Ik mag geen les geven.", "Ben öğretmen yardımcısıyım. Ders veremem."),
 ("mevrouw", "Ik weet het. Maar anders moeten ze naar huis. Achtentwintig kinderen. Hun ouders moeten werken.", "Biliyorum. Ama yoksa eve gitmeleri lazım. Yirmi sekiz çocuk. Velileri çalışmak zorunda."),
 ("anlatici", "", "Elif sınıfa giriyor. Yirmi sekiz yüz ona bakıyor. Bir çocuk elini kaldırıyor."),
 ("anlatici", "", "Elif tahtaya bir şey yazmıyor. Bir sandalye çekiyor. Bir kitap açıyor. Okumaya başlıyor."),
 ("anlatici", "", "On dakika sonra sınıf sessiz. Yirmi sekiz çocuk dinliyor."),
 ("mama", "En toen... wat denken jullie dat er gebeurde?", "Ve sonra... sizce ne oldu?"),
 ("anlatici", "", "Yirmi sekiz el havada."),
 ("anlatici", "", "Öğlen. Müdür kapıda duruyor. Bir süredir izliyormuş."),
 ("mevrouw", "Jij hebt dit eerder gedaan.", "Bunu daha önce yapmışsın."),
 ("mama", "Twaalf jaar. In Turkije.", "On iki yıl. Türkiye'de."),
 ("mevrouw", "Er is een lerarentekort van tienduizend in dit land. En jij mag hier niet voor de klas staan. Dat is toch idioot?", "Bu ülkede on bin öğretmen eksik. Ve sen burada sınıfın önünde duramıyorsun. Bu saçma değil mi?"),
 ("mama", "Over vier jaar wel.", "Dört yıl sonra durabileceğim."),
 ("mevrouw", "Dan houd ik een plek voor je vrij. Dat beloof ik.", "O zaman sana bir yer ayırırım. Söz veriyorum."),
 ("anlatici", "", "Akşam. Bir anne okuldan e-posta atmış. Elif okuyup Murat'a uzatıyor."),
 ("papa", "'Mijn zoon praat de hele avond over het verhaal van juf Elif.'", "'Oğlum bütün akşam Öğretmen Elif'in hikâyesinden bahsediyor.'"),
 ("mama", "Juf Elif. Ze noemen me al juf.", "Öğretmen Elif. Bana şimdiden öğretmen diyorlar.")]},
326: {"giris": "Mahalleye yeni bir sığınmacı merkezi geliyor. Belediye bir bilgilendirme akşamı düzenledi. Salon dolu. Bazıları kızgın.",
      "satirlar": [
 ("meneer", "Driehonderd asielzoekers in onze wijk? Niemand heeft ons iets gevraagd!", "Mahallemize üç yüz sığınmacı mı? Kimse bize bir şey sormadı!"),
 ("anlatici", "", "Alkışlar. Ama herkes alkışlamıyor. Murat sessizce oturuyor. Yanında Karim."),
 ("mevrouw", "Het zijn vooral gezinnen met kinderen. Ze blijven hier tot hun procedure klaar is.", "Çoğu çocuklu aileler. İşlemleri bitene kadar burada kalacaklar."),
 ("meneer", "En hoe lang duurt dat?", "Peki bu ne kadar sürüyor?"),
 ("mevrouw", "Soms een jaar. Soms twee.", "Bazen bir yıl. Bazen iki."),
 ("anlatici", "", "Karim elini kaldırıyor. Ayağa kalkıyor. Sesi biraz titriyor."),
 ("meneer", "Mijn neef heeft twee jaar in een azc gewoond. Hij was leraar wiskunde in zijn land. Twee jaar mocht hij niet werken. Hij wilde alleen maar werken.", "Kuzenim iki yıl bir sığınmacı merkezinde yaşadı. Kendi ülkesinde matematik öğretmeniydi. İki yıl çalışmasına izin verilmedi. Tek istediği çalışmaktı."),
 ("anlatici", "", "Salonda bir sessizlik."),
 ("anlatici", "", "Sonra Henk ayağa kalkıyor. Yavaşça."),
 ("henk", "Ik woon hier sinds negentienzeventig. Toen kwamen de Turken en de Marokkanen. Toen waren mensen ook boos. Nu wonen er links en rechts van mij twee gezinnen die ik niet zou willen missen.", "Bin dokuz yüz yetmişten beri burada oturuyorum. O zaman Türkler ve Faslılar geldi. O zaman da insanlar kızgındı. Şimdi sağımda ve solumda kaybetmek istemeyeceğim iki aile oturuyor."),
 ("anlatici", "", "Henk oturuyor. Kimse alkışlamıyor. Ama kimse de bağırmıyor."),
 ("anlatici", "", "Toplantıdan sonra. Kahve. Kızgın adam Murat'ın yanına geliyor."),
 ("meneer", "Bent u ook als vluchteling gekomen?", "Siz de mülteci olarak mı geldiniz?"),
 ("papa", "Nee. Ik ben kennismigrant. Ik bouw bruggen. Maar ik weet hoe het is om nieuw te zijn.", "Hayır. Ben nitelikli göçmenim. Köprü yapıyorum. Ama yeni olmanın nasıl bir şey olduğunu biliyorum."),
 ("meneer", "Ik ben niet tegen mensen. Ik ben bang dat het te veel wordt.", "Ben insanlara karşı değilim. Çok fazla olmasından korkuyorum."),
 ("papa", "Dat begrijp ik. Kom eens kijken als ze er zijn. Dan zijn het geen getallen meer.", "Bunu anlıyorum. Onlar geldiğinde gel bir bak. O zaman artık rakam olmazlar."),
 ("anlatici", "", "Masada bir gönüllü listesi var. Akşamın sonunda üstünde yirmi isim. Biri Elif'in. Biri Karim'in. Biri, en altta, kızgın adamın.")]},
327: {"giris": "Murat'ın şirketi yeni bir yapay zekâ programı aldı. Raporları o yazacak. Aynı hafta bir web mağazasından veri sızıntısı haberi geliyor.",
      "satirlar": [
 ("baas", "Het programma schrijft een rapport in tien minuten. Waar jullie een dag over doen.", "Program sizin bir günde yazdığınız raporu on dakikada yazıyor."),
 ("meneer", "Dan zijn wij straks overbodig.", "O zaman yakında biz gereksiz oluruz."),
 ("anlatici", "", "Murat programa bir köprünün verilerini veriyor. On dakika. Kusursuz bir rapor. Güzel cümleler. Grafikler."),
 ("papa", "Wacht. Hier staat dat de brug veertig ton kan dragen.", "Durun. Burada köprünün kırk ton taşıyabildiği yazıyor."),
 ("mevrouw", "En?", "Ee?"),
 ("papa", "Het is veertien. Veertien ton. Hij heeft het verzonnen.", "On dört. On dört ton. Uydurmuş."),
 ("anlatici", "", "Toplantı odasında bir sessizlik. Sonra Willem bir şey yazıyor."),
 ("baas", "Nieuwe regel. AI mag schrijven. Een ingenieur controleert elk getal. Murat, goed gezien.", "Yeni kural. Yapay zekâ yazabilir. Bir mühendis her rakamı kontrol eder. Murat, iyi yakaladın."),
 ("anlatici", "", "Akşam. Haberlerde bir veri sızıntısı. Büyük bir web mağazası. Milyonlarca e-posta adresi ve şifre."),
 ("mama", "Daar hebben wij een account. Verander je wachtwoord.", "Orada bizim hesabımız var. Şifreni değiştir."),
 ("papa", "Welk wachtwoord?", "Hangi şifreyi?"),
 ("mama", "Alle wachtwoorden. Je gebruikt overal hetzelfde. De verjaardag van Can.", "Bütün şifreleri. Her yerde aynısını kullanıyorsun. Can'ın doğum günü."),
 ("papa", "Hoe weet jij dat?", "Sen bunu nereden biliyorsun?"),
 ("mama", "Iedereen weet dat, Murat. Ook de hackers nu.", "Herkes biliyor, Murat. Artık hackerlar da."),
 ("anlatici", "", "Murat bir saat boyunca şifre değiştiriyor. Banka. E-posta. İş. Belediye. Her birine yeni bir şifre."),
 ("papa", "Klaar. Allemaal anders. Allemaal lang.", "Bitti. Hepsi farklı. Hepsi uzun."),
 ("mama", "En waar heb je ze opgeschreven?", "Peki onları nereye yazdın?"),
 ("anlatici", "", "Murat cebinden küçük bir kâğıt çıkarıyor. Elif ona bakıyor. Murat iç çekiyor. Bir şifre yöneticisi indiriyor.")]},
328: {"giris": "Eylülün üçüncü salısı. Prinsjesdag. Deniz'in sınıfı Lahey'de. Henk her yıl olduğu gibi Murat'ları televizyon izlemeye çağırıyor.",
      "satirlar": [
 ("anlatici", "", "Henk'in salonu. Masada portakal suyu ve tuzlu kraker. Henk'in başında eski bir şapka."),
 ("papa", "Waarom draag je een hoed, Henk?", "Neden şapka takıyorsun, Henk?"),
 ("henk", "Op Prinsjesdag dragen de dames in de Ridderzaal hoeden. Mijn vrouw wil niet. Dus ik doe het.", "Prinsjesdag'da Şövalyeler Salonu'ndaki hanımlar şapka takar. Karım istemiyor. O yüzden ben takıyorum."),
 ("anlatici", "", "Televizyonda altın bir araba. Atlar. Kalabalık. Can ekrana yapışmış."),
 ("can", "Daar! Daar staat Deniz! Met de vlag!", "Orada! Deniz orada! Bayrakla!"),
 ("anlatici", "", "Bir saniyeliğine, kalabalığın içinde turuncu bir şapkalı kız. Belki Deniz. Belki değil. Can emin."),
 ("anlatici", "", "Kral okumaya başlıyor. Ağır kelimeler. Henk her cümleyi tekrar ediyor, daha basit."),
 ("henk", "'De koopkracht van huishoudens verbetert licht.' Dat betekent: je krijgt een paar euro meer. Misschien.", "'Hanelerin alım gücü hafifçe iyileşiyor.' Bunun anlamı: birkaç avro fazla alırsın. Belki."),
 ("papa", "Schrijft de koning dit zelf?", "Bunu kral kendisi mi yazıyor?"),
 ("henk", "Nee, joh. De regering schrijft het. Hij leest het alleen voor. Ook als hij het er niet mee eens is.", "Yok, canım. Hükümet yazıyor. O sadece okuyor. Katılmasa bile."),
 ("papa", "Dat is een moeilijke baan.", "Bu zor bir iş."),
 ("anlatici", "", "Elif bilgisayarda hesap yapıyor. Vergiler, destekler, enerji."),
 ("mama", "Als ik het goed reken, krijgen wij achtentwintig euro per maand meer.", "Doğru hesaplıyorsam ayda yirmi sekiz avro fazla alıyoruz."),
 ("henk", "En de huur gaat vijftig euro omhoog.", "Ve kira elli avro artıyor."),
 ("mama", "... Dan gaan we er tweeëntwintig euro op achteruit.", "... O zaman yirmi iki avro zararımız var."),
 ("henk", "Welkom bij Prinsjesdag. Elk jaar beloven ze meer. Elk jaar kom je bij de kassa uit op hetzelfde.", "Prinsjesdag'a hoş geldiniz. Her yıl daha fazlasını vaat ediyorlar. Her yıl kasada aynı yere çıkıyorsun."),
 ("anlatici", "", "Akşam Deniz geliyor. Yorgun, mutlu, elinde küçük bir bayrak."),
 ("deniz", "Ik heb de koning gezien! Hij zwaaide naar mij!", "Kralı gördüm! Bana el salladı!"),
 ("can", "Ik heb jou gezien! Op televisie!", "Ben de seni gördüm! Televizyonda!")]},
329: {"giris": "Can altı yaşında ve hâlâ yüzme diploması yok. Hollanda'da bu çok önemli: her yerde su var. Ama Can derin tarafa atlamaya cesaret edemiyor. Murat'ın da bir sırrı var.",
      "satirlar": [
 ("anlatici", "", "Yüzme havuzu. Klor kokusu. Yankılanan sesler. Can kenarda duruyor. Derin taraf."),
 ("mevrouw", "Can, spring maar! Ik vang je!", "Can, atla hadi! Seni tutarım!"),
 ("can", "Ik durf niet te springen.", "Atlamaya cesaret edemiyorum."),
 ("anlatici", "", "Üçüncü hafta aynı şey. Diğer çocuklar atlıyor. Can her seferinde geri dönüyor."),
 ("anlatici", "", "Arabada eve dönüş. Can sessiz."),
 ("can", "Iedereen kan het. Behalve ik.", "Herkes yapabiliyor. Ben hariç."),
 ("anlatici", "", "Murat bir süre sürüyor. Sonra arabayı kenara çekiyor."),
 ("papa", "Can, ik moet je iets vertellen. Ik kan ook niet goed zwemmen.", "Can, sana bir şey söylemem lazım. Ben de iyi yüzemiyorum."),
 ("can", "Echt waar?", "Gerçekten mi?"),
 ("papa", "In het dorp was geen zwembad. Alleen een rivier. En mijn moeder zei: je mag niet in de rivier. Dus ik heb het nooit geleerd.", "Köyde havuz yoktu. Sadece bir nehir. Annem de nehre girme derdi. O yüzden hiç öğrenmedim."),
 ("can", "Maar je bent groot.", "Ama sen büyüksün."),
 ("papa", "Grote mensen zijn ook bang. Ze zeggen het alleen niet.", "Büyükler de korkar. Sadece söylemezler."),
 ("anlatici", "", "Ertesi cumartesi. Aynı havuz. Bir kulvarda çocuklar. Yandaki kulvarda yetişkinler için ders. Bir öğrenci kırklı yaşlarda, Türk, biraz utanmış."),
 ("can", "Papa! Jij ook?", "Baba! Sen de mi?"),
 ("papa", "Ik ben van plan mijn diploma te halen. Voor jou.", "Diplomamı almayı planlıyorum. Senin için."),
 ("anlatici", "", "Altı hafta sonra. Can kenarda. Derin taraf. Bu sefer yan kulvardan babası bakıyor."),
 ("papa", "Probeer het! Zonder te denken!", "Dene! Düşünmeden!"),
 ("anlatici", "", "Can gözlerini kapatıyor. Ve atlıyor. Bir sıçrama. Sonra bir kafa, su yüzünde. Gülüyor."),
 ("can", "Ik heb het gedaan! Nu jij, papa!", "Yaptım! Şimdi sen, baba!"),
 ("anlatici", "", "Murat kenarda duruyor. Bütün çocuk kulvarı ona bakıyor. Derin bir nefes. Ve atlıyor.")]},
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
