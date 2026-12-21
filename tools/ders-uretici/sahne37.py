# Sahne, hayal ve kalıplar: 215-219 (aşama 2, içerik thread'inin yeni dersleri; kısa satırlar).
import json, sys
H = {
215: {"verstoppertje": "Perdenin arkasında nefesini tutuyorsun. Ayak sesleri yaklaşıyor. Perdenin altından ayakların görünüyor.", "tekenen": "Kalın bir pastel boya kâğıtta kayıyor. Mavi bir gökyüzü, sarı bir güneş.", "goed idee": "Birinin gözleri parlıyor. Parmağını kaldırıyor. Herkes başını sallıyor."},
216: {"de pleister": "Küçük, renkli bir yara bandı dizine yapışıyor. Üstünde bir ayıcık.", "koorts": "Annenin eli alnında. Alnın sıcak, ellerin soğuk, gözlerin ağır.", "het doet pijn": "Parmağını kapıya sıkıştırıyorsun. Bütün vücudun o küçük noktada."},
217: {"de plas": "Kocaman bir su birikintisi. İki ayakla birden zıplıyorsun. Su her yere sıçrıyor.", "het waait": "Saçların yüzüne yapışıyor. Şemsiye ters dönüyor. Yapraklar dans ediyor.", "de laarzen": "Kırmızı lastik çizmeler. İçine ayağını sokuyorsun. Çamurda gıcırdıyor."},
218: {"in bad gaan": "Sıcak su, köpükler, bir sarı ördek. Ayak parmakların buruşuyor.", "slapen": "Yorgan çenene kadar çekilmiş. Biri ışığı söndürüyor. Gözlerin kapanıyor.", "zo meteen": "Biri parmağını kaldırıyor: bir dakika, şimdi geliyorum."},
219: {"ik ben gevallen": "Bir an havadasın. Sonra çimen, toprak kokusu ve sızlayan bir dirsek.", "ik heb gemaakt": "Elinde bir resim. Gururla uzatıyorsun: bunu ben yaptım.", "ik heb gegeten": "Tabak boş. Ağzının kenarında domates sosu. Karnın tok."},
}
K = {
215: [("Zullen we spelen?", "Oynayalım mı?"), ("Kom, laten we tekenen!", "Gel, resim çizelim!"), ("Zullen we naar buiten gaan?", "Dışarı çıkalım mı?"), ("Straks zoek jij mij.", "Birazdan sen beni arayacaksın."), ("Niet spieken!", "Bakmak yok!"), ("Nee, dat is geen goed idee.", "Hayır, bu iyi bir fikir değil."), ("Ik heb te snel geteld.", "Çok hızlı saydım."), ("Gevonden!", "Buldum!")],
216: [("Waar doet het pijn?", "Neren acıyor?"), ("Laat eens zien!", "Göster bakayım!"), ("Zal ik een pleister pakken?", "Yara bandı alayım mı?"), ("Morgen ben je weer beter.", "Yarın yine iyileşirsin."), ("Niet krabben!", "Kaşıma!"), ("Nee, ik ben niet ziek.", "Hayır, hasta değilim."), ("Ik heb te veel snoep gegeten.", "Çok fazla şeker yedim."), ("Ik ben weer beter!", "Yine iyileştim!")],
217: [("Regent het?", "Yağmur yağıyor mu?"), ("Doe je laarzen aan!", "Çizmelerini giy!"), ("Zullen we in de plassen springen?", "Birikintilere atlayalım mı?"), ("Straks schijnt de zon.", "Birazdan güneş çıkacak."), ("Niet in die plas!", "O birikintiye olmaz!"), ("Nee, het sneeuwt niet. Het regent.", "Hayır, kar yağmıyor. Yağmur yağıyor."), ("Ik ben helemaal nat geworden.", "Sırılsıklam oldum."), ("Kijk! De zon!", "Bak! Güneş!")],
218: [("Wat ga je doen?", "Ne yapacaksın?"), ("Ga maar in bad!", "Hadi banyoya!"), ("Zullen we vanavond een boek lezen?", "Bu akşam kitap okuyalım mı?"), ("Ik ga zo meteen slapen.", "Birazdan uyuyacağım."), ("Niet meer springen. We gaan slapen.", "Artık zıplamak yok. Uyuyoruz."), ("Nee, ik ga nog niet slapen!", "Hayır, daha uyumayacağım!"), ("Oeps! Ik ga met mijn sokken in bad!", "Eyvah! Çoraplarımla banyoya giriyorum!"), ("Welterusten!", "İyi geceler!")],
219: [("Wat heb je gedaan?", "Ne yaptın?"), ("Vertel eens!", "Anlat bakalım!"), ("Zal ik laten zien wat ik heb gemaakt?", "Ne yaptığımı göstereyim mi?"), ("Morgen ga ik weer spelen.", "Yarın yine oynayacağım."), ("Niet alles opeten!", "Hepsini yeme!"), ("Nee, ik heb niet gehuild.", "Hayır, ağlamadım."), ("Ik ben gevallen.", "Düştüm."), ("Ik heb het zelf gemaakt!", "Kendim yaptım!")],
}
S = {
215: {"giris": "Yağmurlu bir pazar. Can sıkılıyor. Murat kanepede uyuklamak istiyor. Can'ın başka planları var.",
      "satirlar": [
 ("can", "Papa. Zullen we spelen?", "Baba. Oynayalım mı?"),
 ("papa", "Papa is moe.", "Baba yorgun."),
 ("can", "Laten we verstoppertje doen!", "Hadi saklambaç oynayalım!"),
 ("papa", "Goed idee. Ik tel. Jij verstopt je.", "İyi fikir. Ben sayarım. Sen saklan."),
 ("anlatici", "", "Murat gözlerini kapatıyor. Saymaya başlıyor. Yavaş. Çok yavaş."),
 ("papa", "Een... twee... drie...", "Bir... iki... üç..."),
 ("anlatici", "", "Ses kesiliyor. Murat horlamaya başlıyor. Can perdenin arkasında bekliyor. Bekliyor."),
 ("can", "Papa? Zoek je mij?", "Baba? Beni arıyor musun?"),
 ("anlatici", "", "Cevap yok. Sadece horlama. Can kanepeye tırmanıyor."),
 ("can", "Gevonden! Jij bent het!", "Buldum! Sıra sende!"),
 ("papa", "Eh? Wie? Wat?", "Ha? Kim? Ne?"),
 ("can", "Jij sliep. Nu tel ik.", "Sen uyudun. Şimdi ben sayıyorum."),
 ("anlatici", "", "Can sayıyor. Murat saklanıyor. Can'ın yatağına. Yorganın altına."),
 ("anlatici", "", "Beş dakika sonra Elif içeri bakıyor. Murat yorganın altında yine uyuyor."),
 ("mama", "Can, zullen we samen tekenen?", "Can, birlikte resim çizelim mi?"),
 ("can", "Ja. Papa is toch weg.", "Evet. Babam zaten kayıp.")]},
216: {"giris": "Can bisikletten düşüyor. Dizi kanıyor. Hemen ağlamaya başlamıyor. Önce birinin görmesini bekliyor.",
      "satirlar": [
 ("can", "Mama! Au!", "Anne! Ay!"),
 ("mama", "Wat is er? Waar doet het pijn?", "Ne oldu? Neren acıyor?"),
 ("can", "Hier. Mijn knie. Het doet pijn.", "Burası. Dizim. Acıyor."),
 ("mama", "Laat eens zien. Een klein wondje.", "Göster bakayım. Küçük bir yara."),
 ("can", "Groot! Heel groot!", "Büyük! Çok büyük!"),
 ("mama", "Wil je een pleister?", "Yara bandı ister misin?"),
 ("can", "Met een beer.", "Ayıcıklı olsun."),
 ("anlatici", "", "Elif ayıcıklı yara bandını yapıştırıyor. Can bakıyor. Gözyaşları hemen kuruyor."),
 ("can", "Nog één. Hier.", "Bir tane daha. Buraya."),
 ("mama", "Daar is niks.", "Orada bir şey yok."),
 ("can", "Het doet wel pijn.", "Ama acıyor."),
 ("anlatici", "", "Akşam. Murat eve geliyor. Can'ın kolunda, bacağında, alnında yedi yara bandı."),
 ("papa", "Can! Ben je ziek? Heb je koorts?", "Can! Hasta mısın? Ateşin mi var?"),
 ("can", "Nee. Ik ben gevallen. Eén keer.", "Hayır. Düştüm. Bir kere."),
 ("papa", "Eén keer? Zeven pleisters?", "Bir kere mi? Yedi yara bandı mı?"),
 ("can", "Ze zijn mooi. Wil jij er ook één?", "Çok güzeller. Sen de bir tane ister misin?")]},
217: {"giris": "Okul çıkışı. Yağmur yağıyor. Can kırmızı çizmelerini giymiş. Elif yeni pantolonunu giymiş.",
      "satirlar": [
 ("can", "Mama, het regent!", "Anne, yağmur yağıyor!"),
 ("mama", "Ja. Snel naar huis.", "Evet. Çabuk eve."),
 ("can", "Kijk! Een plas!", "Bak! Bir birikinti!"),
 ("mama", "Niet springen, Can.", "Zıplama, Can."),
 ("anlatici", "", "Can zıplıyor. İki ayakla. Su yukarı fışkırıyor. Elif'in yeni pantolonuna."),
 ("mama", "Can! Mijn broek!", "Can! Pantolonum!"),
 ("can", "Mijn laarzen zijn droog!", "Benim çizmelerim kuru!"),
 ("anlatici", "", "Rüzgâr esiyor. Elif'in şemsiyesi ters dönüyor. Sonra uçup gidiyor."),
 ("can", "Het waait! Je paraplu vliegt!", "Rüzgâr esiyor! Şemsiyen uçuyor!"),
 ("anlatici", "", "Elif şemsiyesinin arkasından koşuyor. Bir birikintiye basıyor. Sonra bir tane daha. Durup Can'a bakıyor."),
 ("mama", "Nou ja. Ik ben toch al nat.", "Neyse. Zaten ıslandım."),
 ("anlatici", "", "Elif de zıplıyor. Can gülüyor. İkisi birlikte zıplıyor. Sonra güneş çıkıyor."),
 ("can", "Kijk, mama! De zon schijnt!", "Bak, anne! Güneş parlıyor!"),
 ("mama", "Natuurlijk. Nu we nat zijn.", "Tabii ki. Biz ıslandıktan sonra.")]},
218: {"giris": "Akşam saat yedi. Can'ın yatma saati. Ama Can'ın her şey için bir planı var, uyku hariç.",
      "satirlar": [
 ("papa", "Can, we gaan in bad.", "Can, banyo yapıyoruz."),
 ("can", "Zo meteen. Ik ga eerst een toren bouwen.", "Birazdan. Önce bir kule yapacağım."),
 ("anlatici", "", "Kule bitiyor. Banyo. Köpükler. Sarı ördek."),
 ("papa", "Nu gaan we slapen.", "Şimdi uyuyoruz."),
 ("can", "Zo meteen. Ik ga eerst water drinken.", "Birazdan. Önce su içeceğim."),
 ("anlatici", "", "Su. Bir yudum. İki yudum."),
 ("papa", "Nu gaan we echt slapen.", "Şimdi gerçekten uyuyoruz."),
 ("can", "Zo meteen. Papa gaat een boek voorlezen.", "Birazdan. Babam kitap okuyacak."),
 ("anlatici", "", "Bir kitap. Sonra bir tane daha. Murat'ın sesi yavaşlıyor."),
 ("can", "Nog één boek. Dan ga ik slapen.", "Bir kitap daha. Sonra uyuyacağım."),
 ("papa", "Goed. Het laatste.", "Tamam. Son kitap."),
 ("anlatici", "", "Murat okuyor. Sesi kesiliyor. Elif içeri bakıyor. Can uyanık. Murat uyuyor."),
 ("mama", "Can, wat doe je?", "Can, ne yapıyorsun?"),
 ("can", "Sst. Papa slaapt. Ik ga hem toedekken.", "Şşş. Babam uyuyor. Üstünü örteceğim."),
 ("anlatici", "", "Can yorganı babasının üstüne çekiyor. Sonra yanına uzanıyor. Bir dakika sonra o da uyuyor."),
 ("mama", "Welterusten, jullie twee.", "İyi geceler, ikinize de.")]},
219: {"giris": "Can anaokulundan geliyor. Elif soruyor: bugün ne yaptın? Can her gün aynı cevabı verir. Bugün başka.",
      "satirlar": [
 ("mama", "Wat heb je vandaag gedaan?", "Bugün ne yaptın?"),
 ("can", "Niks.", "Hiçbir şey."),
 ("mama", "Niks? Heb je gegeten?", "Hiçbir şey mi? Yemek yedin mi?"),
 ("can", "Ja. Ik heb een boterham gegeten.", "Evet. Bir dilim ekmek yedim."),
 ("mama", "Heb je gespeeld?", "Oynadın mı?"),
 ("can", "Ja. Ik heb met Sanne gespeeld.", "Evet. Sanne ile oynadım."),
 ("mama", "En wat heb je gezien?", "Peki ne gördün?"),
 ("can", "Ik heb een brandweerauto gezien. Op het plein.", "Bir itfaiye arabası gördüm. Meydanda."),
 ("anlatici", "", "Can çantasını açıyor. İçinden buruşuk bir kâğıt çıkarıyor."),
 ("can", "En ik heb dit gemaakt. Voor jou.", "Ve bunu yaptım. Senin için."),
 ("anlatici", "", "Bir resim. Bir ev, bir ağaç ve dört insan. Bir de kocaman bir köpek."),
 ("mama", "Wat mooi! Wie zijn dat?", "Ne güzel! Bunlar kim?"),
 ("can", "Papa, mama, Deniz, ik. En Max.", "Babam, annem, Deniz, ben. Ve Max."),
 ("mama", "En wat is dat rode?", "Peki bu kırmızı ne?"),
 ("can", "Mijn knie. Ik ben gevallen. Maar ik heb niet gehuild.", "Dizim. Düştüm. Ama ağlamadım."),
 ("mama", "Niks? Je hebt heel veel gedaan!", "Hiçbir şey mi? Çok şey yapmışsın!")]},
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
