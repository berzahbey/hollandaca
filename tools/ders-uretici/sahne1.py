# Deneme: 195-197'ye hayal (kelime "hayal"), farklı kalıplar ("kaliplar") ve aile sahnesi ("sahne") ekler.
# Dizi karakterleri: papa Murat, mama Elif, Deniz (kız, 9), Can (oğlan, 5), buurman Henk. "anlatici" Türkçe sahne notu.
import json, sys
H = {
195: {"koud": "Elinde bir buz parçası tuttuğunu düşün. Parmakların üşüyor, sızlıyor.",
      "warm": "Kışın sıcak bir sobaya ellerini uzattığını düşün. Yüzün ısınıyor.",
      "moe": "Uzun bir günün sonu. Gözlerin kapanıyor, kolların ağır.",
      "lekker": "Sıcak, taze bir ekmeğin kokusunu düşün. Bir ısırık alıyorsun. Mmm.",
      "de jas": "Kapının yanındaki kalın, sıcak montunu düşün. Fermuarını çekiyorsun.",
      "de honger": "Öğle oldu, sabahtan beri bir şey yemedin. Midenden ses geliyor."},
196: {"kijk": "Biri parmağıyla bir şey gösteriyor ve heyecanla sesleniyor: bak!",
      "de hond": "Kuyruğunu sallayan, havlayan bir köpek düşün. Sana koşuyor.",
      "de bal": "Bahçede yuvarlanan kırmızı bir top düşün. Ayağınla vuruyorsun.",
      "groot": "Kocaman bir kamyonun yanında durduğunu düşün. Başını kaldırıp bakıyorsun.",
      "klein": "Avucunun içinde minicik bir kuş yavrusu düşün.",
      "hier": "Ayağının dibini gösteriyorsun: burası.",
      "daar": "Kolunu uzatıp uzaktaki bir evi gösteriyorsun: orası."},
197: {"ik": "Parmağınla kendi göğsünü göster: ik, ben.",
      "jij, je": "Karşındaki kişiyi parmağınla göster: jij, sen.",
      "hij": "Yanında duran bir adamı göster: hij, o.",
      "zij, ze": "Yanında duran bir kadını göster: zij, o.",
      "wij, we": "Kolunu ailenin etrafına sar: wij, biz.",
      "mijn": "Telefonunu elinde sıkıca tut: mijn telefoon, benim telefonum.",
      "jouw, je": "Telefonu karşındakine uzat: jouw telefoon, senin telefonun."},
}
K = {
195: [("Heb je honger?", "Aç mısın?"), ("Eet je brood op.", "Ekmeğini bitir."),
      ("Zullen we iets eten?", "Bir şey yiyelim mi?"), ("Niet eten op de bank!", "Kanepede yemek yok!"),
      ("Je moet wel iets eten.", "Bir şey yemen lazım ama."), ("Ik heb geen honger.", "Aç değilim."),
      ("Can heeft ook geen honger.", "Can da aç değil."), ("Goed zo, alles op!", "Aferin, hepsini bitirdin!")],
196: [("Kijk eens!", "Şuna bir bak!"), ("Kijk niet zo boos.", "Öyle kızgın bakma."),
      ("Zullen we daar kijken?", "Oraya bakalım mı?"), ("Wat is dit?", "Bu ne?"),
      ("Dat is niet van jou.", "O senin değil."), ("Ik kijk even hier.", "Ben burada bir bakayım."),
      ("Oma kijkt tv.", "Babaannem televizyon izliyor."), ("Goed gezien!", "İyi gördün!")],
197: [("Help jij mij?", "Bana yardım eder misin?"), ("Help je zus even.", "Kardeşine biraz yardım et."),
      ("Zullen wij samen gaan?", "Birlikte gidelim mi?"), ("Dat is van hem, niet van jou.", "O onun, senin değil."),
      ("Jij moet het zeggen.", "Sen söylemelisin."), ("Ik doe het zelf.", "Ben kendim yaparım."),
      ("Zij heeft haar sleutels niet.", "Onun anahtarları yanında değil."), ("Wij hebben het gedaan!", "Biz yaptık!")],
}
S = {
195: {"giris": "Sabah, kahvaltı masası. Baba Murat işe gidecek, oğlu Can okula. Herkes biraz uykulu.",
      "satirlar": [
 ("mama", "Can, wil je brood?", "Can, ekmek ister misin?"),
 ("can", "Nee.", "Hayır."),
 ("mama", "Heb je geen honger?", "Aç değil misin?"),
 ("can", "Nee. Ik ben moe.", "Hayır. Yorgunum."),
 ("papa", "Ik wel! Is er nog melk?", "Ben açım! Hâlâ süt var mı?"),
 ("mama", "Nee, de melk is op.", "Hayır, süt bitti."),
 ("papa", "Geen melk? En koffie?", "Süt yok mu? Ya kahve?"),
 ("mama", "Koffie wel. Hij is koud.", "Kahve var. Ama soğuk."),
 ("papa", "Koud? Bah.", "Soğuk mu? Iyy."),
 ("mama", "Doe je jas aan. Het is koud.", "Montunu giy. Hava soğuk."),
 ("papa", "Nee, ik heb het warm.", "Hayır, ben sıcakladım."),
 ("mama", "Jas aan! Niet zeuren.", "Mont giyilecek! Mızmızlanma."),
 ("anlatici", "", "Kapı çalıyor. Komşu Henk geliyor, elinde boş bir fincan."),
 ("henk", "Goedemorgen! Hebben jullie melk?", "Günaydın! Sizde süt var mı?"),
 ("papa", "Nee! Wij ook niet.", "Hayır! Bizde de yok."),
 ("henk", "Ook geen koffie?", "Kahve de mi yok?"),
 ("papa", "Koude koffie. Wil je?", "Soğuk kahve var. İster misin?"),
 ("henk", "Nee, dank je!", "Yok, sağ ol!")]},
196: {"giris": "Cumartesi, bahçe. Can çitin yanında bir şey buluyor. Komşu Henk'in bahçesi hemen yanda.",
      "satirlar": [
 ("can", "Papa, kijk! Een bal!", "Baba, bak! Bir top!"),
 ("papa", "Dat is niet jouw bal.", "O senin topun değil."),
 ("can", "Wel! Hij ligt hier.", "Benim! Burada duruyor."),
 ("papa", "Hij is van Henk. Kijk, daar is Henk.", "O Henk'in. Bak, Henk orada."),
 ("henk", "Hé! Is dat mijn bal?", "Hey! O benim topum mu?"),
 ("can", "Nee... ja.", "Hayır... evet."),
 ("henk", "Hij is van mijn hond.", "O benim köpeğimin."),
 ("can", "U hebt een hond?", "Sizin köpeğiniz mi var?"),
 ("henk", "Ja. Kijk, daar. Die grote.", "Evet. Bak, orada. Şu büyük olan."),
 ("anlatici", "", "Bahçenin ucunda kocaman, tüylü bir köpek. Can'dan bile büyük."),
 ("can", "Dat is geen hond! Dat is een paard!", "O köpek değil! O bir at!"),
 ("henk", "Haha. Nee, het is een hond. Hij heet Max.", "Haha. Hayır, o bir köpek. Adı Max."),
 ("papa", "Can, geef de bal maar.", "Can, topu ver hadi."),
 ("can", "Hier, meneer Henk.", "Buyrun, Henk Bey."),
 ("henk", "Dank je wel. Goed zo, jongen.", "Çok teşekkürler. Aferin oğlum."),
 ("can", "Mag ik Max aaien?", "Max'i sevebilir miyim?"),
 ("henk", "Ja hoor. Kom maar hier.", "Tabii. Gel buraya.")]},
197: {"giris": "Akşam. Aile babaanneye gidecek, herkes kapıda hazır. Ama anne Elif telefonunu bulamıyor.",
      "satirlar": [
 ("mama", "Waar is mijn telefoon?", "Telefonum nerede?"),
 ("papa", "Ik weet het niet.", "Bilmiyorum."),
 ("mama", "Deniz, heb jij mijn telefoon?", "Deniz, telefonum sende mi?"),
 ("deniz", "Nee, ik niet. Can misschien?", "Hayır, bende değil. Belki Can'dadır?"),
 ("can", "Nee! Ik heb hem niet!", "Hayır! Bende değil!"),
 ("mama", "Wie heeft hem dan?", "Kimde o zaman?"),
 ("deniz", "Bel hem, mama.", "Ara onu, anne."),
 ("mama", "Goed idee. Murat, bel jij mij?", "İyi fikir. Murat, beni arar mısın?"),
 ("papa", "Ja, ik bel je.", "Tamam, arıyorum."),
 ("anlatici", "", "Telefon çalıyor... babanın montunun cebinden!"),
 ("deniz", "Papa! Hij zit in jouw jas!", "Baba! Senin montunda!"),
 ("papa", "In mijn jas? Oei. Sorry, Elif.", "Benim montumda mı? Hay aksi. Özür dilerim, Elif."),
 ("mama", "Jij! Altijd jij!", "Sen! Hep sen!"),
 ("can", "Papa is stout!", "Babam yaramaz!"),
 ("papa", "Ja, papa is stout. Geen toetje voor mij.", "Evet, baba yaramaz. Bana tatlı yok."),
 ("deniz", "Wij krijgen wel een toetje!", "Biz ama tatlı alacağız!")]},
}
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) >= 199
for no in H:
    les = L[no - 1]; assert les["bolum"] == no
    names = {w["nl"] for w in les["kelimeler"]}
    for w in les["kelimeler"]:
        if w["nl"] in H[no]:
            w["hayal"] = H[no][w["nl"]]
    missing = set(H[no]) - names
    assert not missing, (no, missing)
    les["kaliplar"] = [{"nl": a, "tr": b} for a, b in K[no]]
    les["sahne"] = {"giris": S[no]["giris"],
                    "satirlar": [{"rol": r, "nl": n, "tr": t} for r, n, t in S[no]["satirlar"]]}
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
