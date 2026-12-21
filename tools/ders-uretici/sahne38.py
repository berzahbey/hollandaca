# Sahne, hayal ve kalıplar: 220-224 (aşama 2, kısa satırlar).
import json, sys
H = {
220: {"opruimen": "Yerde bloklar, arabalar, bir ayıcık. Hepsini tek tek kutuya atıyorsun. Yer görünüyor.", "de doos": "Büyük bir karton kutu. Kapağını açıyorsun. İçi oyuncaklarla dolu.", "netjes": "Oda tertemiz. Yatak düzgün. Ayakkabılar yan yana. Derin bir nefes alıyorsun."},
221: {"veel": "Avucunda bir sürü şeker. Taşıyor, yere düşüyor.", "weinig": "Şişenin dibinde birazcık süt kalmış. Bardağın yarısı bile dolmuyor.", "een paar": "Masada üç dört tane kurabiye. Fazla değil, ama var."},
222: {"de beurt": "Kaydırağın merdiveninde bir sıra çocuk. Biri kayıyor, sonra sıradaki.", "delen": "Bir kurabiyeyi ikiye bölüyorsun. Yarısını arkadaşına uzatıyorsun.", "sorry": "Biri başını öne eğiyor. Sessizce elini uzatıyor."},
223: {"straks": "Biri saati gösteriyor: şimdi değil, biraz sonra.", "nog niet": "Kek fırında. Kapağı açıyorsun. Ortası hâlâ cıvık.", "al": "Daha sen ayakkabını bağlarken o kapının önünde bekliyor."},
224: {"het stoplicht": "Bir direkte kırmızı bir adam yanıyor. Sonra yeşil bir adam. Bir bip sesi.", "het zebrapad": "Yolda beyaz çizgiler. Bir araba yavaşlıyor ve duruyor.", "pas op!": "Biri kolundan çekiyor. Hemen önünden bir bisiklet vızır vızır geçiyor."},
}
K = {
220: [("Help je mee?", "Yardım eder misin?"), ("Ruim je speelgoed op!", "Oyuncaklarını topla!"), ("Zullen we samen opruimen?", "Birlikte toplayalım mı?"), ("Straks is alles netjes.", "Birazdan her şey derli toplu olacak."), ("Niet alles in één doos!", "Her şeyi tek kutuya koyma!"), ("Nee, de auto hoort niet in bed.", "Hayır, araba yatağa ait değil."), ("Oeps, ik heb het in de verkeerde doos gelegd.", "Eyvah, yanlış kutuya koydum."), ("Klaar! Wat netjes!", "Bitti! Ne kadar derli toplu!")],
221: [("Mag ik meer?", "Biraz daha alabilir miyim?"), ("Neem er maar een paar!", "Birkaç tane al!"), ("Zullen we ze allemaal delen?", "Hepsini paylaşalım mı?"), ("Straks is er niks meer.", "Birazdan hiç kalmayacak."), ("Niet zoveel!", "Bu kadar çok değil!"), ("Nee, dat is niet genoeg.", "Hayır, bu yeterli değil."), ("Ik heb te veel gepakt.", "Çok fazla aldım."), ("Genoeg voor allemaal!", "Herkese yetecek kadar!")],
222: [("Mag ik jouw stift lenen?", "Kalemini ödünç alabilir miyim?"), ("Wacht op je beurt!", "Sıranı bekle!"), ("Zullen we om de beurt?", "Sırayla mı yapalım?"), ("Straks is het jouw beurt.", "Birazdan senin sıran."), ("Niet duwen!", "İtme!"), ("Nee, het is niet jouw beurt. Het is mijn beurt.", "Hayır, senin sıran değil. Benim sıram."), ("Sorry, dat wilde ik niet.", "Özür dilerim, istemedim."), ("Het geeft niet. Samen!", "Önemli değil. Birlikte!")],
223: [("Ben je al klaar?", "Bitirdin mi?"), ("Nog even wachten!", "Biraz daha bekle!"), ("Zullen we straks gaan?", "Birazdan gidelim mi?"), ("Morgen gaan we zwemmen.", "Yarın yüzmeye gideceğiz."), ("Niet nu! Straks.", "Şimdi değil! Birazdan."), ("Nee, het is nog niet morgen.", "Hayır, daha yarın olmadı."), ("Ik dacht dat het al zondag was.", "Pazar oldu sanmıştım."), ("Nu mag het!", "Şimdi olur!")],
224: [("Mogen we al oversteken?", "Karşıya geçebilir miyiz?"), ("Geef me je hand!", "Elini ver!"), ("Zullen we bij het zebrapad oversteken?", "Yaya geçidinden geçelim mi?"), ("Straks wordt het groen.", "Birazdan yeşil yanacak."), ("Niet rennen! Pas op!", "Koşma! Dikkat et!"), ("Nee, rood is stoppen. Groen is lopen.", "Hayır, kırmızı dur demek. Yeşil yürü demek."), ("Ik had niet goed gekeken.", "İyi bakmamıştım."), ("Goed gedaan! Veilig overgestoken!", "Aferin! Güvenle geçtik!")],
}
S = {
220: {"giris": "Anneanne gelecek. Ev dağınık. Elif herkesi topluyor. Can yardım etmek istiyor, kendi usulünce.",
      "satirlar": [
 ("mama", "Oma komt zo. Ruim je speelgoed op.", "Anneanne birazdan geliyor. Oyuncaklarını topla."),
 ("can", "Help je mee?", "Yardım eder misin?"),
 ("mama", "Ik help papa. Papa ruimt zijn papieren op.", "Ben babana yardım ediyorum. Baban kâğıtlarını topluyor."),
 ("papa", "Zijn al mijn papieren nodig?", "Bütün kâğıtlarım gerekli mi?"),
 ("mama", "Ja. Leg ze in de la.", "Evet. Çekmeceye koy."),
 ("anlatici", "", "Can bir kutu alıyor. İçine bloklar, arabalar. Sonra Murat'ın terlikleri. Sonra Murat'ın telefonu."),
 ("can", "Klaar! Alles in de doos!", "Bitti! Her şey kutuda!"),
 ("mama", "Wat netjes, Can!", "Ne kadar derli toplu, Can!"),
 ("anlatici", "", "Zil çalıyor. Anneanne içeri giriyor. Murat'ın cebi titriyor. Boş."),
 ("papa", "Waar is mijn telefoon?", "Telefonum nerede?"),
 ("anlatici", "", "Bir zil sesi. Oyuncak kutusundan geliyor."),
 ("can", "Opgeruimd!", "Toplandı!"),
 ("oma", "Dus hier ligt je telefoon, Murat. Netjes in de doos.", "Telefonun burada demek, Murat. Kutuda, derli toplu."),
 ("papa", "Can ruimt beter op dan ik.", "Can benden iyi topluyor.")]},
221: {"giris": "Deniz'in doğum gününden sonra bir torba şeker kaldı. Can ve Deniz paylaştırıyor. Can matematiği yeni öğreniyor.",
      "satirlar": [
 ("can", "Ik heb weinig. Jij hebt veel.", "Bende az var. Sende çok var."),
 ("deniz", "We hebben er allebei vijf.", "İkimizde de beş tane var."),
 ("can", "Mijn snoepjes zijn klein.", "Benim şekerlerim küçük."),
 ("deniz", "Goed. Jij krijgt er nog een paar.", "Tamam. Sana birkaç tane daha."),
 ("anlatici", "", "Deniz iki şeker veriyor. Can sayıyor. Parmaklarıyla."),
 ("can", "Zeven! Nu heb ik meer!", "Yedi! Şimdi bende daha çok var!"),
 ("deniz", "Ja. Nu heb ik minder.", "Evet. Şimdi bende daha az."),
 ("anlatici", "", "Murat mutfağa giriyor. Masadaki şekerlere bakıyor."),
 ("papa", "Mag ik er ook een?", "Ben de bir tane alabilir miyim?"),
 ("can", "Nee. Jij hebt drop.", "Hayır. Senin meyankökü şekerin var."),
 ("papa", "Mijn drop is op. Allemaal.", "Benim şekerim bitti. Hepsi."),
 ("anlatici", "", "Can şekerlerine bakıyor. Babasına bakıyor. Uzun bir sessizlik."),
 ("can", "Eén. Een kleine.", "Bir tane. Küçük bir tane."),
 ("deniz", "Ik geef er ook een. Dan is het genoeg.", "Ben de bir tane veriyorum. O zaman yeter."),
 ("papa", "Twee snoepjes. Ik ben rijk.", "İki şeker. Zenginim.")]},
222: {"giris": "Can ve Lotte'nin küçük kardeşi parkta. Tek bir salıncak var. İkisi de istiyor.",
      "satirlar": [
 ("can", "Mijn beurt!", "Benim sıram!"),
 ("sanne", "Nee, mijn beurt!", "Hayır, benim sıram!"),
 ("anlatici", "", "İkisi de salıncağın zincirini tutuyor. Çekiştiriyorlar. Kimse bırakmıyor."),
 ("mama", "Ho. Jullie hebben ruzie.", "Dur. Kavga ediyorsunuz."),
 ("can", "Zij duwde mij.", "O beni itti."),
 ("mama", "Zullen we om de beurt gaan? Tien keer schommelen. Dan de ander.", "Sırayla mı yapalım? On kere sallanma. Sonra öbürü."),
 ("anlatici", "", "Can önce biniyor. Elif sayıyor. Bir, iki, üç... on."),
 ("mama", "Nu is het jouw beurt.", "Şimdi senin sıran."),
 ("anlatici", "", "Can iniyor. Kız biniyor. Can kızı sallıyor. Kız gülüyor."),
 ("can", "Sorry dat ik trok.", "Çektiğim için özür dilerim."),
 ("sanne", "Het geeft niet. Wil je mijn emmer lenen?", "Önemli değil. Kovamı ödünç ister misin?"),
 ("can", "Ja! Dank je.", "Evet! Teşekkürler."),
 ("anlatici", "", "Yarım saat sonra. Salıncak boş. İkisi de kum havuzunda, aynı kovayla."),
 ("mama", "En de schommel?", "Peki salıncak?"),
 ("can", "Die mag papa.", "O babamın olsun.")]},
223: {"giris": "Cumartesi sabahı. Bugün havuza gidecekler. Ama öğleden sonra. Can saat altıda uyanıyor.",
      "satirlar": [
 ("can", "Gaan we nu zwemmen?", "Şimdi yüzmeye mi gidiyoruz?"),
 ("papa", "Nee. Nog niet. Straks.", "Hayır. Daha değil. Birazdan."),
 ("anlatici", "", "Saat yedi. Can mayosunu giymiş."),
 ("can", "Is het al straks?", "Birazdan oldu mu?"),
 ("papa", "Nee. Eerst ontbijt.", "Hayır. Önce kahvaltı."),
 ("anlatici", "", "Saat dokuz. Can havlusunu kapının önüne koymuş."),
 ("can", "Nu?", "Şimdi?"),
 ("mama", "Nog niet. Na het eten.", "Daha değil. Yemekten sonra."),
 ("anlatici", "", "Saat on bir. Can gözlüğünü takmış, kanepede oturuyor."),
 ("can", "Ik ben al klaar.", "Ben hazırım bile."),
 ("deniz", "Hij is al vijf uur klaar.", "Beş saattir hazır."),
 ("anlatici", "", "Sonunda saat iki. Arabaya biniyorlar. Beş dakika sonra Can uyuyor."),
 ("papa", "Can? We zijn er.", "Can? Geldik."),
 ("can", "Nog even slapen...", "Biraz daha uyuyayım..."),
 ("deniz", "Nu wil hij straks.", "Şimdi de birazdan istiyor.")]},
224: {"giris": "Can ilk kez Murat ile okula yürüyerek gidiyor. Büyük bir cadde var. Can çok heyecanlı. Biraz da aceleci.",
      "satirlar": [
 ("papa", "Geef me je hand.", "Elini ver."),
 ("can", "Ik ben groot. Ik kan alleen.", "Ben büyüdüm. Tek başıma yapabilirim."),
 ("papa", "Dan houd jij mijn hand vast.", "O zaman sen benim elimi tut."),
 ("anlatici", "", "Stoplicht. Kırmızı adam yanıyor. Can bir adım atıyor."),
 ("papa", "Wacht! Het is rood.", "Dur! Kırmızı."),
 ("can", "Er komt niks.", "Hiçbir şey gelmiyor."),
 ("anlatici", "", "Bir zil sesi. Hızlı bir bisiklet geçiyor. Tam önlerinden."),
 ("papa", "Pas op! Zie je? Een fiets.", "Dikkat! Gördün mü? Bir bisiklet."),
 ("can", "Die was snel.", "Çok hızlıydı."),
 ("anlatici", "", "Bip sesi. Yeşil adam yanıyor."),
 ("papa", "Groen. Nu kijken we eerst links en rechts.", "Yeşil. Şimdi önce sola ve sağa bakıyoruz."),
 ("can", "Links. Rechts. Links. Mag het?", "Sol. Sağ. Sol. Olur mu?"),
 ("papa", "Nu mag het.", "Şimdi olur."),
 ("anlatici", "", "Karşıya geçiyorlar. Okul kapısında Can babasına dönüyor."),
 ("can", "Morgen help ik jou oversteken.", "Yarın ben sana karşıya geçmekte yardım ederim."),
 ("papa", "Afgesproken. Jij bent de baas van het zebrapad.", "Anlaştık. Yaya geçidinin patronu sensin.")]},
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
