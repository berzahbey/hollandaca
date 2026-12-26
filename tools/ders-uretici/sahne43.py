# Sahne, hayal ve kalıplar: 245-249 (aşama 3 başı).
import json, sys
H = {
245: {"beloven": "Serçe parmaklar birbirine kenetleniyor. Söz verildi.", "de belofte": "Biri gözlerinin içine bakıyor: söz. Sen de biliyorsun ki tutacak.", "waarschijnlijk": "Biri gökyüzüne bakıp omuz silkiyor: büyük ihtimalle yağar."},
246: {"maar": "Elinde bir top. Dışarı çıkmak istiyorsun. Pencerede yağmur damlaları.", "omdat": "Biri soruyor: neden? Sen bir nefes alıp açıklamaya başlıyorsun.", "toch": "Yorgunsun. Kanepe çağırıyor. Ama yine de ayakkabılarını giyiyorsun."},
247: {"als": "Bulutlar kararıyor. Herkes şemsiyesini hazırlıyor. Yağarsa, içerideyiz.", "toen": "Eski bir fotoğraf. Siyah beyaz. Bir zamanlar böyleydi.", "elke keer": "Kapı her açıldığında köpek koşarak geliyor. Her seferinde."},
248: {"ik denk dat": "Biri çenesini kaşıyor, gözlerini kısıyor. Bir tahmin yürütüyor.", "ik weet niet of": "Biri ellerini iki yana açıyor. Belki evet, belki hayır.", "ik hoop dat": "Biri parmaklarını çaprazlıyor. Gözlerini kapatıyor."},
249: {"de letters": "Tahtada kocaman harfler. Bir çocuk parmağıyla tek tek gösteriyor: m, aa, n.", "lezen": "Küçük bir parmak satırın altında ilerliyor. Dudaklar hece hece kıpırdıyor.", "het rapport": "Bir zarf. İçinde bir karne. Can heyecanla açıyor."},
}
K = {
245: [("Beloof je het?", "Söz veriyor musun?"), ("Beloof het maar!", "Söz ver!"), ("Zal ik je helpen?", "Sana yardım edeyim mi?"), ("Het zal wel regenen.", "Herhalde yağmur yağar."), ("Beloof niets wat je niet kunt doen!", "Yapamayacağın bir şeye söz verme!"), ("Nee, ik ga niet. Ik zal het morgen doen.", "Hayır, gitmiyorum. Yarın yapacağım."), ("Ik had het beloofd, maar ik was het vergeten.", "Söz vermiştim, ama unutmuştum."), ("Ik heb mijn belofte gehouden!", "Sözümü tuttum!")],
246: [("Waarom ben je zo moe?", "Neden bu kadar yorgunsun?"), ("Neem een jas mee, want het is koud!", "Yanına mont al, çünkü hava soğuk!"), ("Zullen we toch gaan?", "Yine de gidelim mi?"), ("Het is laat, dus we gaan zo naar huis.", "Geç oldu, o yüzden birazdan eve gidiyoruz."), ("Niet klagen, want het helpt niet!", "Şikâyet etme, çünkü işe yaramaz!"), ("Nee, ik blijf niet thuis omdat het regent.", "Hayır, yağmur yağıyor diye evde kalmıyorum."), ("Ik wilde komen, maar de bus was te laat.", "Gelmek istedim, ama otobüs geç kaldı."), ("Het regende, maar we hadden toch plezier!", "Yağmur yağdı, ama yine de eğlendik!")],
247: [("Wanneer gaan we naar opa?", "Dedeye ne zaman gidiyoruz?"), ("Bel me als je thuis bent!", "Eve varınca beni ara!"), ("Zullen we gaan als het droog is?", "Hava kuruyunca gidelim mi?"), ("Als het morgen regent, blijven we binnen.", "Yarın yağmur yağarsa, içeride kalırız."), ("Niet oversteken als het rood is!", "Kırmızıyken karşıya geçme!"), ("Nee, toen was ik niet thuis.", "Hayır, o zaman evde değildim."), ("Toen ik klein was, was ik bang in het donker.", "Küçükken karanlıktan korkardım."), ("Elke keer als ik oefen, gaat het beter!", "Her alıştırma yaptığımda daha iyi gidiyor!")],
248: [("Denk je dat het gaat regenen?", "Sence yağmur yağacak mı?"), ("Zeg maar wat je vindt!", "Ne düşündüğünü söyle!"), ("Zal ik vragen of hij meekomt?", "Gelip gelmeyeceğini sorayım mı?"), ("Ik hoop dat oma snel beter wordt.", "Umarım anneanne çabuk iyileşir."), ("Zeg niet dat je het niet kunt!", "Yapamadığını söyleme!"), ("Nee, ik denk niet dat dat klopt.", "Hayır, bunun doğru olduğunu sanmıyorum."), ("Ik dacht dat het zaterdag was.", "Cumartesi sanmıştım."), ("Ik wist dat je het kon!", "Yapabileceğini biliyordum!")],
249: [("In welke groep zit jij?", "Kaçıncı sınıftasın?"), ("Oefen je letters!", "Harflerini çalış!"), ("Zullen we samen lezen?", "Birlikte okuyalım mı?"), ("Morgen hebben we een toets.", "Yarın sınavımız var."), ("Niet spieken bij de toets!", "Sınavda kopya çekme!"), ("Nee, dat is geen b. Dat is een d.", "Hayır, o b değil. O d."), ("Ik had mijn huiswerk thuis laten liggen.", "Ödevimi evde unutmuştum."), ("Ik kan lezen! Helemaal zelf!", "Okuyabiliyorum! Tamamen kendim!")],
}
S = {
245: {"giris": "Murat bütün hafta geç çalıştı. Can'a cumartesi hayvanat bahçesine gideceklerine söz verdi. Cumartesi sabahı patron Willem arıyor.",
      "satirlar": [
 ("can", "Papa, je hebt het beloofd. Zaterdag gaan we naar de dierentuin.", "Baba, söz verdin. Cumartesi hayvanat bahçesine gidiyoruz."),
 ("papa", "Ik weet het. Ik zal er zijn.", "Biliyorum. Orada olacağım."),
 ("anlatici", "", "Cumartesi sabahı. Telefon çalıyor. Willem."),
 ("baas", "Murat, sorry. Er is een probleem met de klant. Kun je vandaag komen?", "Murat, kusura bakma. Müşteriyle bir sorun var. Bugün gelebilir misin?"),
 ("anlatici", "", "Murat Can'a bakıyor. Can kapının önünde, ceketi üstünde, elinde bir zürafa resmi."),
 ("papa", "Willem, ik heb mijn zoon iets beloofd. Ik zal het maandag oplossen.", "Willem, oğluma bir söz verdim. Pazartesi halledeceğim."),
 ("baas", "Maandag? Het zal wel lukken. Goed. Veel plezier.", "Pazartesi mi? Herhalde olur. Tamam. İyi eğlenceler."),
 ("anlatici", "", "Hayvanat bahçesi. Zürafalar. Penguenler. Bir aslan esniyor."),
 ("can", "Papa, gaat het regenen?", "Baba, yağmur yağacak mı?"),
 ("papa", "Waarschijnlijk wel. Het zal wel even duren.", "Büyük ihtimalle evet. Ama herhalde biraz sürer."),
 ("anlatici", "", "Beş dakika sonra yağmur yağıyor. Bardaktan boşanırcasına. Murat ile Can bir sığınağa koşuyor. İçeride bir fil."),
 ("can", "Je zei dat het even zou duren.", "Biraz süreceğini söylemiştin."),
 ("papa", "Ik ben geen weerman. Ik ben ingenieur.", "Ben hava durumu sunucusu değilim. Mühendisim."),
 ("can", "Maar je hebt je belofte gehouden. Dat is beter.", "Ama sözünü tuttun. Bu daha iyi."),
 ("anlatici", "", "Fil hortumunu kaldırıyor ve ikisinin üstüne su püskürtüyor."),
 ("papa", "Nu zijn we toch nat.", "Şimdi yine de ıslandık.")]},
246: {"giris": "Okulda bir sorun var. Deniz eve somurtarak geliyor. Murat ne olduğunu anlamaya çalışıyor. Deniz her cümleye bir ama ekliyor.",
      "satirlar": [
 ("papa", "Wat is er, Deniz?", "Ne oldu, Deniz?"),
 ("deniz", "Niks. Maar ik ben boos.", "Bir şey yok. Ama kızgınım."),
 ("papa", "Waarom ben je boos?", "Neden kızgınsın?"),
 ("deniz", "Omdat Lotte met Emma speelt. En niet met mij.", "Çünkü Lotte Emma ile oynuyor. Benimle değil."),
 ("papa", "Waarom speelt ze met Emma?", "Neden Emma ile oynuyor?"),
 ("deniz", "Want Emma heeft een nieuw spel. Maar dat spel is saai.", "Çünkü Emma'nin yeni bir oyunu var. Ama o oyun sıkıcı."),
 ("papa", "Dus je bent eigenlijk niet boos. Je bent verdrietig.", "Yani aslında kızgın değilsin. Üzgünsün."),
 ("deniz", "Een beetje. Maar ik ga toch niet huilen.", "Biraz. Ama yine de ağlamayacağım."),
 ("anlatici", "", "Murat bir süre düşünüyor."),
 ("papa", "Weet je wat? Je kunt morgen vragen of je mee mag doen.", "Biliyor musun ne? Yarın katılıp katılamayacağını sorabilirsin."),
 ("deniz", "Maar dan zeggen ze misschien nee.", "Ama o zaman belki hayır derler."),
 ("papa", "Misschien. Maar misschien zeggen ze ja. Dus probeer het toch.", "Belki. Ama belki evet derler. O yüzden yine de dene."),
 ("anlatici", "", "Ertesi gün. Deniz eve koşarak geliyor."),
 ("deniz", "Papa! Ik heb het gevraagd en ze zeiden ja!", "Baba! Sordum ve evet dediler!"),
 ("papa", "En het spel? Was het saai?", "Peki oyun? Sıkıcı mıydı?"),
 ("deniz", "Nee. Eigenlijk was het heel leuk.", "Hayır. Aslında çok eğlenceliydi.")]},
247: {"giris": "Akşam yemeği. Can soruyor: baba, sen küçükken ne yapardın? Murat Türkiye'deki çocukluğunu anlatıyor.",
      "satirlar": [
 ("can", "Papa, wat deed jij toen je klein was?", "Baba, sen küçükken ne yapardın?"),
 ("papa", "Toen ik klein was, woonde ik in een dorp. Bij de bergen.", "Küçükken bir köyde yaşardım. Dağların yanında."),
 ("can", "Had je een hond?", "Köpeğin var mıydı?"),
 ("papa", "Nee. Maar we hadden kippen. Elke keer als ik de deur opendeed, renden ze weg.", "Hayır. Ama tavuklarımız vardı. Kapıyı her açtığımda kaçarlardı."),
 ("deniz", "En als het regende?", "Peki yağmur yağınca?"),
 ("papa", "Als het regende, speelden we in de modder. Mijn moeder werd dan heel boos.", "Yağmur yağınca çamurda oynardık. Annem o zaman çok kızardı."),
 ("can", "Mama wordt ook boos als ik in de modder speel.", "Annem de ben çamurda oynayınca kızıyor."),
 ("mama", "Elke keer.", "Her seferinde."),
 ("can", "Wanneer gaan we naar jouw dorp?", "Senin köyüne ne zaman gidiyoruz?"),
 ("papa", "Als het zomer is. Dan gaan we samen.", "Yaz olunca. O zaman birlikte gideriz."),
 ("can", "En als ik dan in de modder speel?", "Peki o zaman çamurda oynarsam?"),
 ("papa", "Dan speel ik mee. Net als toen.", "O zaman ben de oynarım. Tıpkı o zamanki gibi."),
 ("mama", "En wie wast dan de kleren?", "Peki o zaman kıyafetleri kim yıkayacak?"),
 ("papa", "Toen deed oma het. Nu... wij samen?", "O zaman babaannen yapardı. Şimdi... biz birlikte mi?")]},
248: {"giris": "Anneanne hastanede. Küçük bir ameliyat. Aile akşam yemeğinde. Herkes bir şey düşünüyor ama kimse emin değil.",
      "satirlar": [
 ("can", "Is oma heel ziek?", "Anneanne çok mu hasta?"),
 ("mama", "Nee. De dokter zegt dat het een kleine operatie is.", "Hayır. Doktor küçük bir ameliyat olduğunu söylüyor."),
 ("deniz", "Ik denk dat ze bang is.", "Bence korkuyor."),
 ("mama", "Ik weet niet of ze bang is. Maar ik weet dat ze sterk is.", "Korkuyor mu bilmiyorum. Ama güçlü olduğunu biliyorum."),
 ("can", "Ik hoop dat ze snel beter wordt.", "Umarım çabuk iyileşir."),
 ("papa", "Dat hoop ik ook. Zullen we haar een kaart sturen?", "Ben de öyle umuyorum. Ona bir kart gönderelim mi?"),
 ("anlatici", "", "Deniz ve Can bir kart yapıyor. Can bir çiçek çiziyor. Deniz bir şey yazıyor."),
 ("deniz", "Ik schrijf dat we haar missen.", "Onu özlediğimizi yazıyorum."),
 ("can", "En ik vind dat je moet schrijven dat ze geen ziekenhuiseten moet eten.", "Bence hastane yemeği yememesi gerektiğini de yazmalısın."),
 ("deniz", "Waarom?", "Neden?"),
 ("can", "Omdat opa zegt dat het vies is.", "Çünkü dedem iğrenç olduğunu söylüyor."),
 ("anlatici", "", "Telefon çalıyor. Dede. Elif dinliyor. Yüzü aydınlanıyor."),
 ("mama", "Opa zegt dat alles goed is gegaan. Ze is wakker.", "Dede her şeyin iyi geçtiğini söylüyor. Uyandı."),
 ("can", "Zie je wel. Ik wist dat ze sterk was.", "Gördün mü. Güçlü olduğunu biliyordum."),
 ("papa", "En wat zegt ze nog meer?", "Başka ne diyor?"),
 ("mama", "Ze zegt dat het eten vies is.", "Yemeğin iğrenç olduğunu söylüyor.")]},
249: {"giris": "Can artık ilkokulun birinci sınıfında. Okumayı öğreniyor. Her akşam Murat ile birlikte alıştırma yapıyor. Murat da hâlâ öğreniyor.",
      "satirlar": [
 ("can", "Papa, wil je met mij lezen? Het is huiswerk.", "Baba, benimle okur musun? Ödev."),
 ("papa", "Natuurlijk. Wat staat er?", "Tabii. Ne yazıyor?"),
 ("can", "M... aa... n. Maan!", "A... yy... ı. Ay!"),
 ("papa", "Goed zo! En dit?", "Aferin! Peki bu?"),
 ("can", "R... oo... s. Roos!", "G... ü... l. Gül!"),
 ("anlatici", "", "Can bir sonraki sayfayı çeviriyor. Uzun bir kelime. Murat yardım etmek istiyor."),
 ("papa", "Dat is... ver... verzeke... verzekering.", "Bu... si... sigor... sigorta."),
 ("can", "Nee papa. Dat woord staat er niet. Je kijkt naar de krant.", "Hayır baba. O kelime orada yok. Gazeteye bakıyorsun."),
 ("anlatici", "", "Murat gazeteyi kenara koyuyor. Gülüyor."),
 ("papa", "Ik leer ook nog steeds. Net als jij.", "Ben de hâlâ öğreniyorum. Tıpkı senin gibi."),
 ("can", "Zit jij ook in groep drie?", "Sen de birinci sınıfta mısın?"),
 ("papa", "Een beetje. Toen ik hier kwam, kon ik geen woord lezen.", "Biraz. Buraya geldiğimde tek kelime okuyamıyordum."),
 ("anlatici", "", "Bir ay sonra. Can'ın ilk karnesi. Öğretmen bir not yazmış."),
 ("can", "Meester schrijft: Can leest heel goed. Hij oefent elke avond met zijn vader.", "Öğretmen yazmış: Can çok iyi okuyor. Her akşam babasıyla alıştırma yapıyor."),
 ("papa", "Lees dat nog een keer. Langzaam.", "Onu bir kez daha oku. Yavaşça."),
 ("can", "Waarom?", "Neden?"),
 ("papa", "Omdat ik trots ben. Op ons allebei.", "Çünkü gurur duyuyorum. İkimizle de.")]},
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
