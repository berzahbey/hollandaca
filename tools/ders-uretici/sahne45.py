# Sahne, hayal ve kalıplar: 255-259 (aşama 3).
import json, sys
H = {
255: {"het kopje": "Minicik bir fincan. İçinde buharı tüten çay. İki parmakla tutuyorsun.", "het briefje": "Katlanmış küçük bir kâğıt. Üstünde aceleyle yazılmış birkaç kelime.", "het boompje": "Bahçede bir fidan. Senin boyunda bile değil. Üç yaprağı var."},
256: {"laten vallen": "Tabak elinden kayıyor. Bir an havada. Sonra paramparça.", "laten zien": "Biri avucunu yavaşça açıyor. İçinde parlak bir taş.", "de kapper": "Makas sesi, sprey kokusu, omuzlarına düşen saç tutamları."},
257: {"iets lekkers": "Fırından bir koku geliyor. Tatlı, sıcak, tarçınlı. Ağzın sulanıyor.", "niets bijzonders": "Biri omuz silkiyor: her zamanki gibi, bir şey yok.", "iets anders": "Aynı yemek, üçüncü gün. Tabağı kenara itiyorsun."},
258: {"onze": "Kapıda bir isim tabelası. Ailenin soyadı. Burası bizim.", "de buren": "Çitin öbür tarafında bir yüz. El sallıyor. Bahçede bir köpek havlıyor.", "hun": "Komşuların bisikletleri yan yana duruyor. Hepsi onların."},
259: {"hoe laat?": "Biri bileğine bakıyor ama saati yok. Herkese soruyor.", "hoe vaak?": "Takvimde her pazartesi bir işaret. Her hafta, hep aynı.", "waarmee?": "Masada bir kalem, bir fırça, bir pastel. Hangisiyle?"},
}
K = {
255: [("Wil je een kopje thee?", "Bir fincan çay ister misin?"), ("Wacht even!", "Bir dakika bekle!"), ("Zal ik een briefje schrijven?", "Bir not yazayım mı?"), ("Straks plant opa een boompje.", "Birazdan dede bir fidan dikecek."), ("Niet zo'n klein stukje! Een beetje meer!", "Bu kadar küçük bir parça değil! Biraz daha!"), ("Nee, het is geen huis. Het is een huisje.", "Hayır, ev değil. Küçük bir ev."), ("Ik had het briefje vergeten.", "Notu unutmuştum."), ("Wat een lief huisje!", "Ne şirin bir evcik!")],
256: [("Laat eens zien!", "Göster bakalım!"), ("Laat het niet vallen!", "Düşürme!"), ("Laten we gaan!", "Hadi gidelim!"), ("Morgen laat ik mijn haar knippen.", "Yarın saçımı kestireceğim."), ("Laat je spullen niet overal liggen!", "Eşyalarını her yerde bırakma!"), ("Nee, laat maar. Het is niet belangrijk.", "Hayır, boş ver. Önemli değil."), ("Ik heb mijn tas in de bus laten liggen.", "Çantamı otobüste bıraktım."), ("Laat het me weten als het gelukt is!", "Başarınca bana haber ver!")],
257: [("Heb je iets leuks gedaan?", "Eğlenceli bir şey yaptın mı?"), ("Neem iets lekkers mee!", "Yanına güzel bir şey al!"), ("Zullen we iets anders doen?", "Başka bir şey yapalım mı?"), ("Straks gebeurt er iets bijzonders.", "Birazdan özel bir şey olacak."), ("Zeg niets tegen niemand!", "Kimseye bir şey söyleme!"), ("Nee, er is niets aan de hand.", "Hayır, bir şey yok."), ("Ik had niets gezien.", "Hiçbir şey görmemiştim."), ("Alles is goed gegaan!", "Her şey iyi gitti!")],
258: [("Is dit jullie hond?", "Bu sizin köpeğiniz mi?"), ("Pak je eigen jas, niet die van haar!", "Kendi montunu al, onunkini değil!"), ("Zullen we hun kat eten geven?", "Onların kedisine mama verelim mi?"), ("Volgend jaar krijgen wij onze eigen tuin.", "Seneye kendi bahçemiz olacak."), ("Niet aan hun fietsen komen!", "Onların bisikletlerine dokunma!"), ("Nee, dat is niet zijn tas. Dat is haar tas.", "Hayır, o onun (erkeğin) çantası değil. Onun (kadının) çantası."), ("Ik had per ongeluk haar sleutels gepakt.", "Yanlışlıkla onun anahtarlarını almıştım."), ("Dit is ons huis! Welkom!", "Burası bizim evimiz! Hoş geldin!")],
259: [("Hoe laat is het?", "Saat kaç?"), ("Vraag maar hoe laat de film begint!", "Filmin kaçta başladığını sor!"), ("Welke zullen we nemen?", "Hangisini alalım?"), ("Hoe vaak ga je volgende week zwemmen?", "Gelecek hafta kaç kez yüzmeye gideceksin?"), ("Niet steeds dezelfde vraag stellen!", "Sürekli aynı soruyu sorma!"), ("Nee, ik bedoel niet welke kleur. Ik bedoel wat voor fiets.", "Hayır, hangi renk demiyorum. Ne tür bir bisiklet diyorum."), ("Ik had niet gevraagd hoe laat het begon.", "Kaçta başladığını sormamıştım."), ("Goede vraag!", "İyi soru!")],
}
S = {
255: {"giris": "Anneanne ve dede hafta sonu misafir. Anneanne her şeyi küçültme ekiyle söylüyor. Murat bunu çok komik buluyor.",
      "satirlar": [
 ("oma", "Wil je een kopje koffie, Murat? Met een koekje?", "Bir fincancık kahve ister misin, Murat? Bir kurabiyecikle?"),
 ("papa", "Graag. Maar een grote kop. Geen kopje.", "Memnuniyetle. Ama büyük bir fincan. Fincancık değil."),
 ("oma", "En voor Can een glaasje melk. En een stukje taart.", "Can'a da bir bardacık süt. Ve bir dilimcik pasta."),
 ("can", "Een groot stuk!", "Büyük bir dilim!"),
 ("oma", "Een stukje. Een beetje taart is genoeg.", "Bir dilimcik. Biraz pasta yeter."),
 ("anlatici", "", "Anneanne bahçeye bakıyor. Dede yeni bir fidan dikiyor."),
 ("oma", "Kijk, opa plant een boompje. Voor ons nieuwe huisje in Utrecht.", "Bak, dede bir fidancık dikiyor. {Utrecht} şehrindeki yeni evciğimiz için."),
 ("papa", "Huisje? Het heeft vier slaapkamers.", "Evcik mi? Dört yatak odası var."),
 ("oma", "Toch is het een huisje. Zo voelt het.", "Yine de evcik. Öyle hissettiriyor."),
 ("anlatici", "", "Akşam. Murat yatmaya gidiyor. Anneanne Can'a bir not bırakmış."),
 ("can", "Er ligt een briefje. Van oma.", "Bir not var. Anneanneden."),
 ("deniz", "Er staat: Lieve Can, onder je kussentje ligt een cadeautje.", "Yazıyor ki: Sevgili Can, yastığının altında bir hediyecik var."),
 ("anlatici", "", "Can yastığı kaldırıyor. Bir çikolata. Bir de küçük bir oyuncak araba."),
 ("can", "Een autootje!", "Bir arabacık!"),
 ("papa", "Nu praat jij ook al zo.", "Şimdi sen de böyle konuşuyorsun.")]},
256: {"giris": "Murat saçını kestirmek için berbere gidiyor. Ne istediğini tam anlatamıyor. Sonuç sürpriz.",
      "satirlar": [
 ("meneer", "Goedemiddag. Wat mag het zijn?", "İyi günler. Ne yapalım?"),
 ("papa", "Ik wil mijn haar laten knippen. Een beetje korter.", "Saçımı kestirmek istiyorum. Biraz daha kısa."),
 ("meneer", "Laat eens zien. Hoeveel korter?", "Bir göster bakayım. Ne kadar kısa?"),
 ("papa", "Eh... laat maar. U weet het beter.", "Iı... boş verin. Siz daha iyi bilirsiniz."),
 ("anlatici", "", "Makas. Makine. Sprey. Murat telefonuna bakıyor. Yirmi dakika boyunca."),
 ("meneer", "Klaar. Laat het me weten als u het mooi vindt.", "Bitti. Beğenirseniz bana söyleyin."),
 ("anlatici", "", "Murat aynaya bakıyor. Neredeyse saçı kalmamış. Telefonunu düşürüyor."),
 ("papa", "O.", "Ah."),
 ("meneer", "U zei: u weet het beter.", "Siz daha iyi bilirsiniz dediniz."),
 ("anlatici", "", "Eve geliyor. Can kapıyı açıyor. Bir an bakıyor. Sonra bağırıyor."),
 ("can", "Mama! Er staat een vreemde man voor de deur!", "Anne! Kapıda yabancı bir adam var!"),
 ("mama", "Murat? Wat heb je laten doen?", "Murat? Ne yaptırdın?"),
 ("papa", "Ik heb het de kapper laten beslissen.", "Kararı berbere bıraktım."),
 ("deniz", "Laat me een foto maken. Voor oma.", "Bir fotoğraf çekeyim. Anneanne için."),
 ("papa", "Nee! Laat dat!", "Hayır! Bırak onu!"),
 ("mama", "Eigenlijk... staat het je goed. Je ziet er jonger uit.", "Aslında... sana yakışmış. Daha genç görünüyorsun.")]},
257: {"giris": "Deniz her gün okuldan gelince aynı şeyi söyler: hiçbir şey olmadı. Ama bugün Murat bir şey duymuş.",
      "satirlar": [
 ("papa", "Hoe was school? Iets leuks gedaan?", "Okul nasıldı? Eğlenceli bir şey yaptın mı?"),
 ("deniz", "Niets bijzonders.", "Özel bir şey yok."),
 ("papa", "Niets? Helemaal niets?", "Hiçbir şey mi? Hiç mi?"),
 ("deniz", "Nee. Alles was normaal.", "Hayır. Her şey normaldi."),
 ("anlatici", "", "Murat telefonuna bakıyor. Okulun veli grubunda bir mesaj var."),
 ("papa", "Hier staat iets anders. De juf schrijft: Deniz heeft vandaag de voorleeswedstrijd gewonnen.", "Burada başka bir şey yazıyor. Öğretmen yazmış: Deniz bugün kitap okuma yarışmasını kazandı."),
 ("deniz", "O. Dat.", "Ha. O mu."),
 ("papa", "Dat is toch iets bijzonders!", "Bu özel bir şey ama!"),
 ("deniz", "Iedereen zegt dat ik goed lees. Dat is niets nieuws.", "Herkes iyi okuduğumu söylüyor. Bu yeni bir şey değil."),
 ("mama", "Wil je iets lekkers? Om het te vieren?", "Güzel bir şey ister misin? Kutlamak için?"),
 ("deniz", "Iets lekkers wil ik wel.", "Güzel bir şey isterim tabii."),
 ("anlatici", "", "Elif dondurma çıkarıyor. Deniz gülümsüyor, sonunda."),
 ("can", "Ik heb ook iets bijzonders gedaan.", "Ben de özel bir şey yaptım."),
 ("papa", "Wat dan?", "Ne?"),
 ("can", "Ik heb niemand gebeten.", "Kimseyi ısırmadım."),
 ("mama", "Dat is... ook iets. Jij krijgt ook een ijsje.", "Bu da... bir şey. Sen de dondurma alıyorsun.")]},
258: {"giris": "Yeni komşular taşınıyor. Henk kim kimdir anlatıyor. Murat isimleri ve sahiplikleri karıştırıyor.",
      "satirlar": [
 ("henk", "Dat zijn de nieuwe buren. Hun naam is Bakker.", "Onlar yeni komşular. Soyadları {Bakker}."),
 ("papa", "Is die rode auto van hem?", "O kırmızı araba onun mu?"),
 ("henk", "Nee. Die is van haar. Zijn auto is de blauwe.", "Hayır. O kadının. Adamın arabası mavi olan."),
 ("papa", "En de hond?", "Ya köpek?"),
 ("henk", "Hun hond. Van allebei. Hij heet Bobbie.", "Onların köpeği. İkisinin de. Adı {Bobbie}."),
 ("anlatici", "", "Bobbie Max'i görüyor. Max Bobbie'yi görüyor. İkisi çitin iki yanında kuyruk sallıyor."),
 ("can", "Max heeft een vriend!", "Max'in bir arkadaşı var!"),
 ("anlatici", "", "Yeni komşu kadın el sallıyor. Murat bir kutu baklava götürüyor."),
 ("papa", "Welkom! Dit is voor jullie. Van ons.", "Hoş geldiniz! Bu sizin için. Bizden."),
 ("mevrouw", "Wat lief! Is dit jullie huis? Met die mooie tuin?", "Ne kadar nazik! Sizin eviniz bu mu? O güzel bahçeli?"),
 ("papa", "Nee. Dat is zijn tuin. Van Henk. Onze tuin is... minder mooi.", "Hayır. O onun bahçesi. Henk'in. Bizim bahçemiz... daha az güzel."),
 ("henk", "Hun tuin is vol speelgoed. En onkruid.", "Onların bahçesi oyuncak dolu. Ve yabani ot."),
 ("anlatici", "", "Komşu kadın gülüyor. Sonra Can koşarak geliyor."),
 ("can", "Mama zegt: is mijn sleutel bij jou, papa? Haar sleutel?", "Annem diyor ki: anahtarım sende mi, baba? Onun anahtarı?"),
 ("anlatici", "", "Murat cebine bakıyor. İki anahtar destesi. Biri onun, biri Elif'in."),
 ("papa", "Ik heb haar sleutels. En die van mij. Allebei.", "Onun anahtarları bende. Benimkiler de. İkisi de."),
 ("henk", "Eén keer heb je niet te weinig sleutels. Maar te veel.", "Bir kez olsun az değil, fazla anahtarın var.")]},
259: {"giris": "Deniz okul ödevi için ailesiyle röportaj yapıyor. Bir defter, bir kalem ve bir sürü soru.",
      "satirlar": [
 ("deniz", "Eerste vraag. Papa, wat voor werk doe je?", "İlk soru. Baba, ne tür bir iş yapıyorsun?"),
 ("papa", "Ik ben ingenieur. Ik werk aan bruggen.", "Mühendisim. Köprüler üzerinde çalışıyorum."),
 ("deniz", "Hoe vaak ga je naar je werk?", "Ne sıklıkla işe gidiyorsun?"),
 ("papa", "Vier dagen per week. Op vrijdag werk ik thuis.", "Haftada dört gün. Cuma günleri evden çalışıyorum."),
 ("deniz", "Waarmee ga je naar je werk?", "İşe neyle gidiyorsun?"),
 ("papa", "Met de fiets. Als het niet regent.", "Bisikletle. Yağmur yağmazsa."),
 ("deniz", "Dus met de auto.", "Yani arabayla."),
 ("papa", "... Meestal met de auto.", "... Genellikle arabayla."),
 ("deniz", "Mama, hoe laat sta je op?", "Anne, saat kaçta kalkıyorsun?"),
 ("mama", "Om zes uur. Voor iedereen.", "Altıda. Herkesten önce."),
 ("deniz", "Welke dag vind je het leukst?", "En çok hangi günü seviyorsun?"),
 ("mama", "Zondag. Dan slaapt papa uit en is het stil.", "Pazar. O gün baban geç kalkar ve ortalık sessiz olur."),
 ("deniz", "Can. Waarover droom je?", "Can. Ne hakkında rüya görüyorsun?"),
 ("can", "Over dinosaurussen. En over Max. En over ijs.", "Dinozorlar hakkında. Max hakkında. Ve dondurma hakkında."),
 ("deniz", "Hoeveel ijs?", "Ne kadar dondurma?"),
 ("can", "Heel veel. Wat voor vraag is dat?", "Çok fazla. Bu ne biçim soru?")]},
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
