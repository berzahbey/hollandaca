# Sahne, hayal ve kalıplar: 270-274 (aşama 3).
import json, sys
H = {
270: {"verliefd zijn op": "Biri sınıfa giriyor. Yanakların ısınıyor. Gözlerini defterinden ayıramıyorsun.", "zich schamen": "Herkesin önünde baban el sallıyor ve sana tatlım diye bağırıyor. Yerin dibine giriyorsun.", "met rust laten": "Kapı kapanıyor. Üstünde elle yazılmış bir kâğıt: girmek yasak."},
271: {"de slaapzak": "Kayan bir fermuar, naylon hışırtısı. Burnuna kadar kapanan sıcak bir tulum.", "het heimwee": "Gece, yabancı bir odada. Annenin sesi kulağında. Bir damla gözyaşı.", "de bonte avond": "Bir sahne, sarılı çarşaflar, karton taçlar. Gülmekten kırılan bir salon."},
272: {"de spaarpot": "Seramik bir domuzcuk. Salladıkça içinde paralar şıngırdıyor.", "de korting": "Kırmızı bir etiket: yüzde elli. Kalbin hızlanıyor.", "het wisselgeld": "Kasiyer avucuna birkaç bozuk para koyuyor. Sayıyorsun."},
273: {"het kasteel": "Taş duvarlar, bir hendek, ağır bir ahşap köprü. İçerisi soğuk ve loş.", "de ridder": "Parlak bir zırh. Kalkan ve kılıç. Yürüdükçe metal sesi.", "de Romeinen": "Toprağın altından çıkan bir sikke. Üstünde iki bin yıllık bir yüz."},
274: {"het nepnieuws": "Telefonda bir mesaj: bomba haber! Bir sürü ünlem işareti. Bir şeyler yanlış kokuyor.", "het wachtwoord": "Bir ekranda yıldızlar: sekiz tane. Parmakların gizlice yazıyor.", "de bron": "Biri haberin altına bakıyor: kim yazmış, nereden geliyor?"},
}
K = {
270: [("Ben je verliefd?", "Âşık mısın?"), ("Laat me even met rust!", "Beni biraz rahat bırak!"), ("Zullen we het er later over hebben?", "Bunu sonra konuşalım mı?"), ("Morgen zie ik hem weer.", "Yarın onu yine göreceğim."), ("Niet in mijn kamer komen zonder kloppen!", "Kapıyı çalmadan odama girme!"), ("Nee, ik ben niet verliefd. Hij is gewoon aardig.", "Hayır, âşık değilim. Sadece iyi biri."), ("Ik schaamde me zo.", "O kadar utandım ki."), ("Hij zei hoi tegen mij!", "Bana merhaba dedi!")],
271: [("Wat neem je mee op kamp?", "Kampa ne götürüyorsun?"), ("Vergeet je zaklamp niet!", "El fenerini unutma!"), ("Zullen we naast elkaar slapen?", "Yan yana uyuyalım mı?"), ("Vanavond is de bonte avond.", "Bu akşam eğlence gecesi var."), ("Niet na tien uur praten!", "Saat ondan sonra konuşmak yok!"), ("Nee, ik heb geen heimwee. Een klein beetje.", "Hayır, evi özlemedim. Birazcık."), ("Ik had mijn slaapzak thuis laten liggen.", "Uyku tulumumu evde bırakmıştım."), ("Het was het beste kamp ooit!", "Şimdiye kadarki en iyi kamptı!")],
272: [("Hoeveel kost het?", "Ne kadar?"), ("Spaar je geld!", "Paranı biriktir!"), ("Zullen we wachten tot de uitverkoop?", "İndirimleri bekleyelim mi?"), ("Volgende maand heb ik genoeg gespaard.", "Gelecek ay yeterince biriktirmiş olacağım."), ("Niet al je zakgeld aan snoep uitgeven!", "Bütün harçlığını şekere harcama!"), ("Nee, dat is niet goedkoop. Dat is duur.", "Hayır, bu ucuz değil. Pahalı."), ("Ik had te veel uitgegeven.", "Çok fazla harcamıştım."), ("Gekocht! Met mijn eigen geld!", "Aldım! Kendi paramla!")],
273: [("Hoe oud is dit kasteel?", "Bu kale kaç yaşında?"), ("Kijk eens naar dat harnas!", "Şu zırha bir bak!"), ("Zullen we naar het museum gaan?", "Müzeye gidelim mi?"), ("Volgende week leren we over de Romeinen.", "Gelecek hafta Romalıları öğreneceğiz."), ("Niet aankomen! Het is heel oud!", "Dokunma! Çok eski!"), ("Nee, de ridders leefden niet bij de Romeinen. Dat was later.", "Hayır, şövalyeler Romalılar zamanında yaşamadı. O daha sonraydı."), ("Ze hadden het kasteel nooit veroverd.", "Kaleyi hiç ele geçirememişlerdi."), ("Wat een mooi kasteel!", "Ne güzel bir kale!")],
274: [("Is dit echt of nep?", "Bu gerçek mi, sahte mi?"), ("Controleer eerst de bron!", "Önce kaynağı kontrol et!"), ("Zal ik het even opzoeken?", "Bir arayıp bakayım mı?"), ("Ik denk dat het nepnieuws is.", "Bence bu sahte haber."), ("Deel je wachtwoord met niemand!", "Şifreni kimseyle paylaşma!"), ("Nee, dat is geen nieuws. Dat is reclame.", "Hayır, bu haber değil. Bu reklam."), ("Ik had het gedeeld zonder het te controleren.", "Kontrol etmeden paylaşmıştım."), ("Goed gezien! Het was nep!", "İyi yakaladın! Sahteydi!")],
}
S = {
270: {"giris": "Sınıfa yeni bir çocuk geldi: Daan. Deniz eve gelince odasına kapanıyor. Murat bir şey olduğunu anlıyor ama ne olduğunu anlamıyor.",
      "satirlar": [
 ("papa", "Deniz? Alles goed?", "Deniz? Her şey yolunda mı?"),
 ("deniz", "Ja. Laat me even met rust.", "Evet. Beni biraz rahat bırak."),
 ("anlatici", "", "Murat mutfağa dönüyor. Elif gülümsüyor."),
 ("mama", "Ze is een beetje verliefd. Op een jongen in de klas.", "Biraz âşık. Sınıftaki bir çocuğa."),
 ("papa", "Verliefd? Ze is negen!", "Âşık mı? Dokuz yaşında!"),
 ("mama", "Jij was ook negen. Op dat meisje uit je straat. Dat heeft je moeder me verteld.", "Sen de dokuzdun. Sokağınızdaki o kıza. Annen bana anlattı."),
 ("papa", "... Dat is privacy.", "... Bu özel hayat."),
 ("anlatici", "", "Ertesi sabah. Okul kapısı. Murat Deniz'i bırakıyor. Kapıda bir çocuk duruyor. Deniz donup kalıyor."),
 ("papa", "Is dat hem? Hallo! Ik ben de vader van Deniz!", "O mu? Merhaba! Ben Deniz'in babasıyım!"),
 ("deniz", "Papa! Nee!", "Baba! Hayır!"),
 ("papa", "Dag schatje! Fijne dag! Ik hou van je!", "Hoşça kal tatlım! İyi günler! Seni seviyorum!"),
 ("anlatici", "", "Deniz kıpkırmızı. Hızla içeri koşuyor. Akşam eve geliyor. Murat'a bakmıyor."),
 ("deniz", "Ik schaam me zo. Iedereen heeft het gezien.", "O kadar utandım ki. Herkes gördü."),
 ("papa", "Sorry. Ik wilde alleen aardig zijn.", "Özür dilerim. Sadece nazik olmak istedim."),
 ("deniz", "Maar weet je wat? Daan zei: jouw vader is grappig.", "Ama biliyor musun? Daan dedi ki: baban çok komik."),
 ("papa", "Zie je wel. Ik heb geholpen.", "Gördün mü. Yardım ettim."),
 ("deniz", "Doe het nooit meer.", "Bir daha asla yapma.")]},
271: {"giris": "Deniz'in sınıfı iki gece kampa gidiyor. Deniz ilk kez evden uzakta uyuyacak. Valizini üç kez topluyor.",
      "satirlar": [
 ("mama", "Slaapzak? Zaklamp? Tandenborstel?", "Uyku tulumu? El feneri? Diş fırçası?"),
 ("deniz", "Alles. Drie keer gecontroleerd.", "Hepsi. Üç kere kontrol ettim."),
 ("can", "Mag ik je kamer gebruiken als je weg bent?", "Sen yokken odanı kullanabilir miyim?"),
 ("deniz", "Nee.", "Hayır."),
 ("anlatici", "", "Otobüs gidiyor. Deniz camdan el sallıyor. Elif'in gözleri doluyor."),
 ("anlatici", "", "Kampta ilk gece. Altı kız bir odada. Fısıltılar. Gülüşmeler. Sonra ışıklar sönüyor. Deniz uyuyamıyor."),
 ("sanne", "Deniz? Slaap je?", "Deniz? Uyuyor musun?"),
 ("deniz", "Nee. Ik heb een beetje heimwee.", "Hayır. Evi biraz özledim."),
 ("sanne", "Ik ook. Zullen we elkaars hand vasthouden?", "Ben de. El ele tutuşalım mı?"),
 ("anlatici", "", "İki kız el ele. Beş dakika sonra ikisi de uyuyor."),
 ("anlatici", "", "İkinci akşam. Eğlence gecesi. Deniz ve Lotte sahnede. Çarşaftan elbiseler, kartondan taçlar."),
 ("deniz", "Wij zijn twee prinsessen. En we zijn op zoek naar een prins.", "Biz iki prensesiz. Ve bir prens arıyoruz."),
 ("anlatici", "", "Sahneye bir çocuk çıkıyor. Elinde bir havuç. Daan. Salon kahkahalarla yıkılıyor."),
 ("anlatici", "", "Üçüncü gün. Otobüs geri geliyor. Deniz iniyor. Elif'e koşuyor."),
 ("mama", "Had je heimwee?", "Evi özledin mi?"),
 ("deniz", "Een beetje. Maar het was het beste kamp ooit. Mag ik volgend jaar weer?", "Biraz. Ama şimdiye kadarki en iyi kamptı. Seneye yine gidebilir miyim?"),
 ("can", "Ik heb in je bed geslapen. Eén nacht.", "Senin yatağında uyudum. Bir gece."),
 ("deniz", "Can!", "Can!")]},
272: {"giris": "Can kendi futbol topunu istiyor. Yirmi avro. Haftada iki avro harçlık alıyor. Domuzcuk kumbarasında yedi avro var.",
      "satirlar": [
 ("can", "Papa, hoeveel weken moet ik nog sparen?", "Baba, daha kaç hafta biriktirmem lazım?"),
 ("papa", "Twintig min zeven is dertien. Gedeeld door twee... ongeveer zeven weken.", "Yirmiden yedi çıkarsa on üç. İkiye bölersen... yaklaşık yedi hafta."),
 ("can", "Zeven weken! Dat is een jaar!", "Yedi hafta! Bu bir yıl!"),
 ("anlatici", "", "Can sabırla biriktiriyor. Bir hafta. İki hafta. Sonra market. Kasanın yanında şekerler."),
 ("can", "Mag ik een zakje snoep? Van mijn eigen geld?", "Bir paket şeker alabilir miyim? Kendi paramla?"),
 ("papa", "Het is jouw geld. Maar dan duurt de bal langer.", "Senin paran. Ama o zaman top daha uzun sürer."),
 ("anlatici", "", "Can şekerlere bakıyor. Uzun uzun. Sonra elini geri çekiyor."),
 ("can", "Nee. De bal.", "Hayır. Top."),
 ("anlatici", "", "Beşinci hafta. Can'ın kumbarasında on yedi avro. Bir spor mağazasının önünden geçiyorlar. Vitrinde kırmızı bir etiket."),
 ("deniz", "Can, kijk! Uitverkoop! Vijfentwintig procent korting op ballen!", "Can, bak! İndirim! Toplarda yüzde yirmi beş indirim!"),
 ("can", "Wat betekent dat?", "Bu ne demek?"),
 ("deniz", "Dat de bal nu vijftien euro kost.", "Topun artık on beş avro olduğu demek."),
 ("anlatici", "", "Can domuzcuğu açıyor. Paraları kasaya döküyor. Kasiyer sayıyor."),
 ("meneer", "Vijftien euro. Hier is je wisselgeld. Twee euro.", "On beş avro. İşte paran üstü. İki avro."),
 ("can", "Mijn eigen bal! Met mijn eigen geld!", "Kendi topum! Kendi paramla!"),
 ("papa", "En de twee euro?", "Peki iki avro?"),
 ("can", "Die zijn voor snoep. Nu mag het.", "O şeker için. Artık olur.")]},
273: {"giris": "Okul gezisi: eski bir kale. Murat gönüllü veli olarak gidiyor. Can'ın sınıfı tarih öğreniyor. Murat da.",
      "satirlar": [
 ("juf", "Dit kasteel is zevenhonderd jaar oud. Hier woonden ridders.", "Bu kale yedi yüz yaşında. Burada şövalyeler yaşarmış."),
 ("can", "Echte ridders? Met zwaarden?", "Gerçek şövalyeler mi? Kılıçlı mı?"),
 ("juf", "Met zwaarden en harnassen. Kijk, daar staat er een.", "Kılıçlı ve zırhlı. Bak, işte orada bir tane duruyor."),
 ("anlatici", "", "Bir köşede parlak bir zırh. Can yaklaşıyor. Murat da."),
 ("papa", "Dat is zwaar, denk ik. Zo'n harnas.", "Bence ağırdır. Böyle bir zırh."),
 ("juf", "Dertig kilo.", "Otuz kilo."),
 ("papa", "Dertig? Dan zou ik niet kunnen lopen.", "Otuz mu? O zaman yürüyemezdim."),
 ("can", "Jij kunt al niet lopen na het wandelen met Henk.", "Sen zaten Henk'le yürüyüşten sonra yürüyemiyorsun."),
 ("anlatici", "", "Çocuklar gülüyor. Öğretmen hendeği gösteriyor."),
 ("juf", "Hier was water omheen. Zo konden vijanden niet binnenkomen. Ze hebben het kasteel nooit veroverd.", "Etrafında su varmış. Böylece düşmanlar içeri giremezmiş. Kaleyi hiç ele geçirememişler."),
 ("can", "Net als bij de dijk. Water houdt alles tegen.", "Tıpkı setteki gibi. Su her şeyi durduruyor."),
 ("papa", "Nee, Can. Bij de dijk houden we het water tegen.", "Hayır, Can. Sette suyu biz durduruyoruz."),
 ("anlatici", "", "Gezinin sonunda müze dükkânı. Can plastik bir kılıç alıyor. Murat bir kitap: Hollanda'nın tarihi."),
 ("juf", "U leert ook mee, meneer?", "Siz de mi öğreniyorsunuz, beyefendi?"),
 ("papa", "Mijn kinderen weten meer over dit land dan ik. Dat moet veranderen.", "Çocuklarım bu ülke hakkında benden daha çok şey biliyor. Bunun değişmesi lazım."),
 ("can", "Ik heb een zwaard. Ik ben nu ridder. Jij moet buigen.", "Benim bir kılıcım var. Artık şövalyeyim. Sen eğilmelisin."),
 ("papa", "Ja, meneer de ridder.", "Peki, şövalye bey.")]},
274: {"giris": "Henk'in telefonuna bir mesaj geliyor ve hemen bütün sokağa yolluyor. Deniz okulda medya okuryazarlığı öğreniyor.",
      "satirlar": [
 ("henk", "Murat! Heb je het gezien? De supermarkt geeft iedereen honderd euro!", "Murat! Gördün mü? Süpermarket herkese yüz avro veriyor!"),
 ("papa", "Echt? Waar staat dat?", "Gerçekten mi? Nerede yazıyor?"),
 ("henk", "In dit bericht. Je moet alleen op de link klikken. En je wachtwoord invullen.", "Bu mesajda. Sadece bağlantıya tıklaman lazım. Ve şifreni yazman."),
 ("deniz", "Henk, stop! Niet klikken!", "Henk, dur! Tıklama!"),
 ("henk", "Waarom niet? Het is gratis geld.", "Neden? Bedava para."),
 ("deniz", "Niemand geeft gratis geld. Kijk naar de bron. Wie heeft het gestuurd?", "Kimse bedava para vermez. Kaynağa bak. Kim göndermiş?"),
 ("henk", "Een nummer dat ik niet ken.", "Tanımadığım bir numara."),
 ("deniz", "En kijk naar de fouten. 'Supermarket geeft iedereen 100 euro!!!' Met drie uitroeptekens.", "Ve hatalara bak. Süpermarket herkese yüz avro veriyor, üç ünlemle."),
 ("anlatici", "", "Henk gözlüğünü takıyor. Bir daha okuyor. Yavaşça telefonunu indiriyor."),
 ("henk", "Het is nep, hè?", "Sahte, değil mi?"),
 ("deniz", "Helemaal nep. Ze willen je wachtwoord.", "Tamamen sahte. Şifreni istiyorlar."),
 ("henk", "En ik heb het al naar de hele straat gestuurd.", "Ve ben onu bütün sokağa gönderdim bile."),
 ("anlatici", "", "Deniz ile Henk bütün sokağa yeni bir mesaj yazıyor: dikkat, sahte haber, tıklamayın."),
 ("papa", "Henk, wat is eigenlijk je wachtwoord?", "Henk, aslında şifren ne?"),
 ("henk", "Max123.", "{Max123}."),
 ("deniz", "Henk! Dat zeg je tegen niemand! En dat moet je meteen veranderen.", "Henk! Bunu kimseye söylemezsin! Ve hemen değiştirmen lazım."),
 ("henk", "Goed. Dan wordt het Max1234.", "Tamam. O zaman {Max1234} olsun.")]},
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
