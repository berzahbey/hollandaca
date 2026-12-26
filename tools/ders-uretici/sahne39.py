# Sahne, hayal ve kalıplar: 225-229 (aşama 2, kısa satırlar).
import json, sys
H = {
225: {"leuk": "Biri gülüyor, ellerini çırpıyor, bir daha istiyor.", "saai": "Pencereden yağmura bakıyorsun. Saat hiç ilerlemiyor. Esniyorsun.", "eng": "Karanlık bir koridor. Bir gıcırtı. Yorganı başına çekiyorsun."},
226: {"aan": "Bir düğmeye basıyorsun. Tık. Oda birden aydınlanıyor.", "dicht": "Kapı kapanıyor. Rüzgârın sesi kesiliyor. İçerisi sıcak.", "de rits": "Montunun fermuarını çenene kadar çekiyorsun. Zırrt."},
227: {"je moet": "Annen lavaboyu gösteriyor. Sabun kokusu. Ellerin köpük köpük.", "je mag niet": "Bir parmak havada sallanıyor. Hayır hayır hayır.", "schreeuwen": "Biri avazı çıktığı kadar bağırıyor. Herkes kulaklarını kapatıyor."},
228: {"de kring": "Küçük sandalyeler daire şeklinde. Ortada öğretmen. Herkes birbirini görüyor.", "de lijm": "Parmakların yapış yapış. Kâğıt elinden düşmüyor.", "de schaar": "Küçük yuvarlak uçlu bir makas. Kâğıt kesilirken hışırdıyor."},
229: {"groot": "Kapının pervazında kalemle çizgiler. Yenisi bir öncekinden biraz yukarıda.", "toen ik klein was": "Eski bir fotoğraf. Kucakta minicik bir bebek. O sensin.", "de brandweerman": "Kırmızı bir kask, uzun bir hortum, parlak bir kamyon."},
}
K = {
225: [("Vind je het leuk?", "Hoşuna gidiyor mu?"), ("Kom, doe mee!", "Gel, katıl!"), ("Zullen we iets leuks doen?", "Eğlenceli bir şey yapalım mı?"), ("Morgen gaan we iets leuks doen.", "Yarın eğlenceli bir şey yapacağız."), ("Niet zeuren, het is niet saai!", "Mızıldanma, sıkıcı değil!"), ("Nee, dat vind ik niet leuk.", "Hayır, bundan hoşlanmıyorum."), ("Ik dacht dat het eng was.", "Korkunç sanmıştım."), ("Wat leuk! Nog een keer!", "Ne eğlenceli! Bir daha!")],
226: [("Is de deur dicht?", "Kapı kapalı mı?"), ("Doe het licht uit!", "Işığı kapat!"), ("Zal ik het raam open doen?", "Pencereyi açayım mı?"), ("Straks gaat de televisie uit.", "Birazdan televizyon kapanacak."), ("Niet de deur open laten!", "Kapıyı açık bırakma!"), ("Nee, het licht is niet aan. Het is uit.", "Hayır, ışık açık değil. Kapalı."), ("Oeps, ik heb de verkeerde knop gedrukt.", "Eyvah, yanlış düğmeye bastım."), ("Gelukt! Mijn rits is dicht!", "Başardım! Fermuarım kapalı!")],
227: [("Mag ik buiten spelen?", "Dışarıda oynayabilir miyim?"), ("Was je handen!", "Ellerini yıka!"), ("Zullen we buiten rennen?", "Dışarıda koşalım mı?"), ("Straks mag je weer.", "Birazdan yine olur."), ("Binnen mag je niet rennen!", "İçeride koşmak yasak!"), ("Nee, je hoeft niet alles op te eten.", "Hayır, hepsini bitirmen gerekmiyor."), ("Ik heb toch geschreeuwd. Sorry.", "Yine de bağırdım. Özür dilerim."), ("Goed zo! Je hebt het onthouden!", "Aferin! Unutmamışsın!")],
228: [("Mag ik naast jou zitten?", "Yanına oturabilir miyim?"), ("Kom in de kring!", "Halkaya gel!"), ("Zullen we een liedje zingen?", "Bir şarkı söyleyelim mi?"), ("Straks gaan we knutselen.", "Birazdan el işi yapacağız."), ("Niet met de schaar lopen!", "Makasla yürüme!"), ("Nee, de lijm is niet om te eten.", "Hayır, yapıştırıcı yemek için değil."), ("Ik heb in mijn mouw geknipt.", "Kolumu kestim."), ("Kijk, juf! Zelf gemaakt!", "Bak öğretmenim! Kendim yaptım!")],
229: [("Wat word jij later?", "Büyüyünce ne olacaksın?"), ("Eet je groente, dan word je groot!", "Sebzeni ye, o zaman büyürsün!"), ("Zullen we oude foto's kijken?", "Eski fotoğraflara bakalım mı?"), ("Als ik groot ben, word ik dokter.", "Büyüyünce doktor olacağım."), ("Niet zo snel groot worden!", "Bu kadar hızlı büyüme!"), ("Nee, ik ben geen baby meer.", "Hayır, artık bebek değilim."), ("Toen ik klein was, was ik bang voor de hond.", "Küçükken köpekten korkardım."), ("Ik ben gegroeid! Drie centimeter!", "Büyüdüm! Üç santim!")],
}
S = {
225: {"giris": "Pazar günü. Aile ne yapacağına karar veremiyor. Herkes başka bir şey seviyor.",
      "satirlar": [
 ("papa", "Wat zullen we doen?", "Ne yapalım?"),
 ("can", "Zwemmen! Ik vind zwemmen leuk.", "Yüzmek! Yüzmeyi seviyorum."),
 ("deniz", "Zwemmen is saai. Ik wil naar de film.", "Yüzmek sıkıcı. Ben sinemaya gitmek istiyorum."),
 ("can", "Films zijn eng.", "Filmler korkunç."),
 ("mama", "Ik wandel graag. In het bos.", "Ben yürümeyi severim. Ormanda."),
 ("deniz", "Wandelen vind ik niet leuk.", "Yürümekten hoşlanmıyorum."),
 ("papa", "En ik? Ik slaap het liefst.", "Ya ben? Ben en çok uyumayı severim."),
 ("anlatici", "", "Herkes Murat'a bakıyor. Kimse gülmüyor."),
 ("anlatici", "", "Sonra Henk kapıyı çalıyor. Elinde bir sepet."),
 ("henk", "Ik ga pannenkoeken bakken. Wie komt er mee?", "Krep yapacağım. Kim geliyor?"),
 ("can", "Ik!", "Ben!"),
 ("deniz", "Ik ook!", "Ben de!"),
 ("mama", "Ik hou van pannenkoeken.", "Krebi çok severim."),
 ("papa", "Mag ik daarna slapen?", "Sonra uyuyabilir miyim?"),
 ("henk", "Op mijn bank. Dat vind ik prima.", "Benim kanepemde. Bana uyar.")]},
226: {"giris": "Kış. Murat eve geliyor. Bütün ışıklar açık, pencere açık, televizyon açık. Kimse odada yok.",
      "satirlar": [
 ("papa", "Wie heeft het licht aangedaan?", "Işığı kim açtı?"),
 ("can", "Ik niet.", "Ben değil."),
 ("papa", "En het raam? Het is koud!", "Ya pencere? Hava soğuk!"),
 ("deniz", "Ik niet.", "Ben değil."),
 ("papa", "En de televisie?", "Ya televizyon?"),
 ("anlatici", "", "Sessizlik. Sonra mutfaktan Elif'in sesi."),
 ("mama", "Ik. Ik keek naar het nieuws.", "Ben. Haberlere bakıyordum."),
 ("papa", "Doe het licht uit. Doe het raam dicht.", "Işığı kapat. Pencereyi kapat."),
 ("anlatici", "", "Herkes koşuyor. Tık. Tık. Pencere kapanıyor. Ev karanlık ve sessiz."),
 ("can", "Papa. Ik zie niks.", "Baba. Hiçbir şey görmüyorum."),
 ("papa", "Eén lamp mag aan.", "Bir lamba açık kalabilir."),
 ("anlatici", "", "Murat montunu çıkarıyor. Fermuar takılıyor. Çekiyor. Açılmıyor."),
 ("papa", "Mijn rits. Hij gaat niet open.", "Fermuarım. Açılmıyor."),
 ("can", "Ik help. Eerst omhoog. Dan omlaag.", "Ben yardım ederim. Önce yukarı. Sonra aşağı."),
 ("anlatici", "", "Zırrt. Açılıyor."),
 ("can", "Open! Doe jij nu het licht aan?", "Açıldı! Şimdi sen ışığı açar mısın?")]},
227: {"giris": "Henk'in torunu ziyarete geldi. Bebek Henk'in evinde uyuyor. Can ve Max bahçede oynamak istiyor.",
      "satirlar": [
 ("henk", "Sst. De baby slaapt. Niet schreeuwen.", "Şşş. Bebek uyuyor. Bağırmak yok."),
 ("can", "Mag ik rennen?", "Koşabilir miyim?"),
 ("henk", "Buiten mag je rennen. Binnen niet.", "Dışarıda koşabilirsin. İçeride değil."),
 ("anlatici", "", "Can bahçeye çıkıyor. Max arkasından. İkisi koşuyor. Sessizce. Can'ın ağzı kocaman açık ama ses yok."),
 ("can", "Max! Je mag niet blaffen!", "Max! Havlamak yasak!"),
 ("anlatici", "", "Max duruyor. Bir kuş görüyor. Havlıyor. Bir kere. İki kere."),
 ("anlatici", "", "İçeriden bebeğin ağlaması geliyor."),
 ("can", "Henk! Sorry! Dat was Max!", "Henk! Özür dilerim! Max'ti!"),
 ("henk", "En wie schreeuwt er nu?", "Peki şimdi kim bağırıyor?"),
 ("can", "... Ik.", "... Ben."),
 ("anlatici", "", "Henk bebeği kucağına alıyor. Bebek susuyor. Henk gülümsüyor."),
 ("henk", "Je hoeft niet stil te zijn. Ze is wakker.", "Artık sessiz olman gerekmiyor. Uyandı."),
 ("can", "Mag ik haar zien?", "Onu görebilir miyim?"),
 ("henk", "Eerst je handen wassen.", "Önce ellerini yıka."),
 ("can", "Moet dat?", "Şart mı?"),
 ("henk", "Dat moet. Max ook.", "Şart. Max de.")]},
228: {"giris": "Can'ın anaokulunda anneler günü hazırlığı. Herkes el işi yapıyor. Can sır saklamakta pek iyi değil.",
      "satirlar": [
 ("juf", "Kom allemaal in de kring.", "Herkes halkaya gelsin."),
 ("juf", "Vandaag gaan we knutselen. Voor mama.", "Bugün el işi yapacağız. Anne için."),
 ("can", "Mag ik de schaar?", "Makası alabilir miyim?"),
 ("juf", "Ja. Voorzichtig knippen.", "Evet. Dikkatli kes."),
 ("anlatici", "", "Can bir kalp kesiyor. Sonra bir kalp daha. Sonra yanlışlıkla kendi kazağının kolunu."),
 ("can", "Juf. Mijn trui heeft een gat.", "Öğretmenim. Kazağımda delik var."),
 ("juf", "Oei. Dat zien we straks.", "Eyvah. Ona sonra bakarız."),
 ("anlatici", "", "Yapıştırıcı. Kalpler kâğıda. Parmaklar da kâğıda. Ve biraz da saçlar."),
 ("juf", "Het is een geheim. Niets tegen mama zeggen.", "Bu bir sır. Anneye bir şey söylemek yok."),
 ("anlatici", "", "Okul çıkışı. Elif kapıda bekliyor."),
 ("can", "Mama! Ik heb niks gemaakt! Geen hart!", "Anne! Hiçbir şey yapmadım! Kalp yok!"),
 ("mama", "Geen hart?", "Kalp yok mu?"),
 ("can", "Nee. Niet rood. Niet met lijm.", "Yok. Kırmızı değil. Yapıştırıcılı değil."),
 ("mama", "En dat gat in je trui?", "Peki kazağındaki delik?"),
 ("can", "Dat is ook geheim.", "O da sır.")]},
229: {"giris": "Can beş yaşına giriyor. Kapının kenarında boy çizgileri var. Murat Can'ı ölçüyor.",
      "satirlar": [
 ("papa", "Sta stil. Rechtop.", "Kıpırdama. Dik dur."),
 ("anlatici", "", "Murat başının üstüne bir kalem koyuyor. Bir çizgi çiziyor. Geçen yılın çizgisinin üstünde."),
 ("can", "Ben ik groot geworden?", "Büyüdüm mü?"),
 ("papa", "Vijf centimeter. Je wordt groot.", "Beş santim. Büyüyorsun."),
 ("can", "Als ik groot ben, word ik brandweerman.", "Büyüyünce itfaiyeci olacağım."),
 ("deniz", "Vorig jaar wou je dokter worden.", "Geçen yıl doktor olmak istiyordun."),
 ("can", "Toen was ik klein.", "O zaman küçüktüm."),
 ("anlatici", "", "Elif eski bir albüm getiriyor. Minicik bir bebek. Kırmızı bir yüz."),
 ("mama", "Kijk. Dit ben jij. Toen je net geboren was.", "Bak. Bu sensin. Yeni doğduğunda."),
 ("can", "Dat is een baby.", "Bu bir bebek."),
 ("mama", "Ja. Dat was jij.", "Evet. O sendin."),
 ("can", "Nee. Ik ben geen baby. Ik word vijf.", "Hayır. Ben bebek değilim. Beş yaşına giriyorum."),
 ("anlatici", "", "Can sayfayı çeviriyor. Murat'ın eski bir fotoğrafı. Saçlı, ince."),
 ("can", "Wie is dat?", "Bu kim?"),
 ("mama", "Dat is papa. Toen hij jong was.", "Bu baban. Gençken."),
 ("can", "Papa had haar!", "Babamın saçı varmış!"),
 ("papa", "Als jij groot bent, Can, snap je het.", "Sen büyüyünce, Can, anlarsın.")]},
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
