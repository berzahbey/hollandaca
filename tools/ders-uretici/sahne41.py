# Sahne, hayal ve kalıplar: 235-239 (aşama 2, kısa satırlar).
import json, sys
H = {
235: {"ik heb honger": "Karnın guruldıyor. Mutfaktan kızarmış ekmek kokusu geliyor.", "ik heb het koud": "Parmakların uyuşmuş. Burnun kıpkırmızı. Nefesin buhar oluyor.", "de deken": "Kalın, yumuşak bir battaniyeye sarılıyorsun. Yavaş yavaş ısınıyorsun."},
236: {"de halte": "Bir direk, bir bank, bir saat tablosu. Uzaktan bir otobüs görünüyor.", "het perron": "Uzun bir peron. Bir anons. Raylar titriyor, bir tren yaklaşıyor.", "instappen": "Kapılar açılıyor. Bir adım atıyorsun. İçerisi sıcak ve kalabalık."},
237: {"zelf": "Küçük eller süt şişesini tutuyor. Dil dışarıda. Bardak yavaş yavaş doluyor.", "samen": "Dört el aynı kuleyi yapıyor. Bir blok, sonra öbürü.", "niemand": "Oyun parkı bomboş. Salıncak rüzgârda kendi kendine sallanıyor."},
238: {"videobellen": "Ekranda anneannenin yüzü. Çok yakın. Sadece burnu ve bir gözü görünüyor.", "zwaaien": "Küçük bir el ekrana doğru sallanıyor. Öbür taraftan da bir el.", "doei": "Biri öpücük gönderiyor. Ekran kararıyor."},
239: {"de draak": "Mağaranın ağzından duman çıkıyor. İki sarı göz parlıyor.", "de heks": "Sivri bir şapka, kıvrık bir burun, kaynayan yeşil bir kazan.", "er was eens": "Işık loş. Biri yatağın kenarına oturuyor ve kitabı açıyor."},
}
K = {
235: [("Heb je honger?", "Acıktın mı?"), ("Doe je jas aan!", "Montunu giy!"), ("Zal ik een deken pakken?", "Battaniye getireyim mi?"), ("Straks eten we.", "Birazdan yemek yiyeceğiz."), ("Niet zeuren, we zijn er bijna!", "Mızıldanma, neredeyse geldik!"), ("Nee, ik heb het niet koud. Ik heb het warm.", "Hayır, üşümüyorum. Sıcakladım."), ("Ik had mijn jas thuis gelaten.", "Montumu evde bırakmıştım."), ("Lekker warm!", "Oh, sıcacık!")],
236: [("Waar is de halte?", "Durak nerede?"), ("Snel, instappen!", "Çabuk, binin!"), ("Zullen we bij het raam zitten?", "Pencere kenarına oturalım mı?"), ("We wachten op de trein.", "Treni bekliyoruz."), ("Niet over de lijn staan!", "Çizginin ötesinde durma!"), ("Nee, dit is niet onze halte.", "Hayır, bu bizim durağımız değil."), ("We waren te laat uitgestapt.", "Geç inmiştik."), ("We zijn er! Uitstappen!", "Geldik! İniyoruz!")],
237: [("Kun je het zelf?", "Kendin yapabilir misin?"), ("Doe het samen!", "Birlikte yapın!"), ("Zullen we het met z'n tweeën doen?", "İkimiz yapalım mı?"), ("Straks kan ik het helemaal alleen.", "Yakında tamamen kendim yapabileceğim."), ("Niet iedereen tegelijk!", "Herkes aynı anda değil!"), ("Nee, niemand heeft het gezien.", "Hayır, kimse görmedi."), ("Ik wilde het zelf doen, maar het ging mis.", "Kendim yapmak istedim, ama ters gitti."), ("Ik heb het zelf gedaan!", "Kendim yaptım!")],
238: [("Hoor je me?", "Beni duyuyor musun?"), ("Zwaai naar oma!", "Anneanneye el salla!"), ("Zullen we opa bellen?", "Dedeyi arayalım mı?"), ("Straks bellen we weer.", "Birazdan yine ararız."), ("Niet ophangen!", "Kapatma!"), ("Nee, ik zie je niet. Ik zie je vinger.", "Hayır, seni görmüyorum. Parmağını görüyorum."), ("Oeps, ik had opgehangen.", "Eyvah, kapatmışım."), ("Doei! Tot morgen!", "Hoşça kal! Yarın görüşürüz!")],
239: [("Lees je een sprookje voor?", "Bir masal okur musun?"), ("Doe je ogen dicht!", "Gözlerini kapat!"), ("Zullen we nog één sprookje lezen?", "Bir masal daha okuyalım mı?"), ("Straks komt de prins.", "Birazdan prens gelecek."), ("Niet het bos in gaan!", "Ormana girme!"), ("Nee, de draak is niet echt.", "Hayır, ejderha gerçek değil."), ("De heks had de weg niet gevonden.", "Cadı yolu bulamamıştı."), ("En ze leefden nog lang en gelukkig.", "Ve sonsuza dek mutlu yaşadılar.")],
}
S = {
235: {"giris": "Kış. Aile ormanda yürüyüşte. Elif yürüyüşü sever. Can sevmez. Her beş dakikada bir şikâyet var.",
      "satirlar": [
 ("can", "Mama, ik heb het koud.", "Anne, üşüyorum."),
 ("mama", "Doe je muts op.", "Bereni tak."),
 ("anlatici", "", "Beş dakika sonra."),
 ("can", "Ik heb honger.", "Acıktım."),
 ("mama", "Hier. Een appel.", "Al. Bir elma."),
 ("anlatici", "", "Beş dakika sonra."),
 ("can", "Ik heb dorst.", "Susadım."),
 ("deniz", "Hier. Water.", "Al. Su."),
 ("anlatici", "", "Beş dakika sonra Can yere oturuyor."),
 ("can", "Ik ben moe. Ik kan niet meer.", "Yoruldum. Daha fazla yapamam."),
 ("papa", "Kom maar. Op mijn schouders.", "Gel bakalım. Omuzlarıma."),
 ("anlatici", "", "Can babasının omuzlarında. Yirmi dakika. Şikâyet yok. Sonra Murat duruyor."),
 ("papa", "Elif. Ik heb het warm. Ik heb dorst. Ik heb honger.", "Elif. Sıcakladım. Susadım. Acıktım."),
 ("papa", "En ik ben moe.", "Ve yoruldum."),
 ("mama", "Nu klink je net als Can.", "Şimdi tıpkı Can gibi konuşuyorsun."),
 ("can", "Papa heeft slaap. Ik loop wel.", "Babamın uykusu gelmiş. Ben yürürüm.")]},
236: {"giris": "Can, Murat ile trenle anneanneye gidiyor. İlk kez. Önce otobüs, sonra tren.",
      "satirlar": [
 ("papa", "Daar komt de bus. Instappen!", "İşte otobüs geliyor. Biniyoruz!"),
 ("can", "Mag ik op de knop drukken?", "Düğmeye basabilir miyim?"),
 ("papa", "Bij het station. Niet nu.", "İstasyonda. Şimdi değil."),
 ("anlatici", "", "Can düğmeye bakıyor. Bir durak. İki durak. Parmağı kıpırdıyor. Basıyor."),
 ("anlatici", "", "Otobüs duruyor. Kapılar açılıyor. Kimse inmiyor. Şoför dönüp bakıyor."),
 ("papa", "Sorry! Hij is vijf.", "Pardon! Beş yaşında."),
 ("anlatici", "", "İstasyon. Peron. Bir anons. Tren geliyor."),
 ("papa", "Nu wachten op de trein.", "Şimdi treni bekliyoruz."),
 ("can", "Hij is er al! Instappen!", "Geldi bile! Binelim!"),
 ("anlatici", "", "Pencere kenarı. Can burnunu cama dayıyor. İnekler. Kanallar. Yel değirmenleri."),
 ("can", "Papa, een koe! Nog een koe! Twintig koeien!", "Baba, bir inek! Bir inek daha! Yirmi inek!"),
 ("anlatici", "", "Anons: bir sonraki istasyon Rotterdam. Can ayağa kalkıyor."),
 ("papa", "Wacht. Eerst stopt de trein.", "Bekle. Önce tren duracak."),
 ("anlatici", "", "Tren duruyor. Kapılar açılıyor. Peronda anneanne el sallıyor."),
 ("can", "Oma! Ik heb op de knop gedrukt! In de bus!", "Anneanne! Düğmeye bastım! Otobüste!"),
 ("oma", "Goed zo. Was het jouw halte?", "Aferin. Senin durağın mıydı?"),
 ("can", "Nee. Maar het was leuk.", "Hayır. Ama eğlenceliydi.")]},
237: {"giris": "Kahvaltı. Can artık her şeyi kendisi yapmak istiyor. Süt şişesi büyük, bardak küçük.",
      "satirlar": [
 ("papa", "Zal ik je melk inschenken?", "Sütünü koyayım mı?"),
 ("can", "Nee! Ik kan het zelf!", "Hayır! Kendim yapabilirim!"),
 ("anlatici", "", "Can şişeyi kaldırıyor. Ağır. Dili dışarıda. Süt bardağa akıyor. Sonra masaya. Sonra yere."),
 ("can", "Oeps.", "Eyvah."),
 ("papa", "Zullen we het samen doen?", "Birlikte yapalım mı?"),
 ("can", "Nee. Ik doe het alleen.", "Hayır. Tek başıma yapıyorum."),
 ("anlatici", "", "Can bir bez alıyor. Masayı siliyor. Yeri siliyor. Max da yardım ediyor, dilini kullanarak."),
 ("mama", "Wie heeft hier gemorst?", "Burayı kim döktü?"),
 ("can", "Niemand.", "Kimse."),
 ("deniz", "Iedereen weet dat jij het was.", "Herkes senin yaptığını biliyor."),
 ("anlatici", "", "Can yine şişeyi alıyor. Bu sefer iki eliyle. Çok yavaş. Bardak doluyor. Bir damla bile düşmüyor."),
 ("can", "Kijk! Helemaal zelf!", "Bak! Tamamen kendim!"),
 ("papa", "Knap, Can. Mag ik ook wat melk?", "Aferin, Can. Ben de biraz süt alabilir miyim?"),
 ("can", "Die mag je zelf pakken.", "Onu kendin alabilirsin.")]},
238: {"giris": "Pazar akşamı. Anneanne ile görüntülü arama. Anneanne teknolojiyle pek anlaşamıyor.",
      "satirlar": [
 ("can", "Oma! Hoor je me?", "Anneanne! Beni duyuyor musun?"),
 ("oma", "Ja! Maar ik zie je niet. Alles is zwart.", "Evet! Ama seni görmüyorum. Her şey siyah."),
 ("deniz", "Oma, je vinger zit op de camera.", "Anneanne, parmağın kameranın üstünde."),
 ("anlatici", "", "Ekranda kocaman bir parmak. Sonra bir burun. Sonra tavan."),
 ("oma", "Zo? Zie je me nu?", "Böyle mi? Şimdi görüyor musun?"),
 ("can", "Ik zie het plafond.", "Tavanı görüyorum."),
 ("opa", "Geef mij die telefoon.", "Ver şu telefonu bana."),
 ("anlatici", "", "Ekran sallanıyor. Sonra dedenin yüzü. Çok yakın. Sadece bir göz ve bir kaş."),
 ("can", "Opa! Ik zie je oog!", "Dede! Gözünü görüyorum!"),
 ("opa", "Een oog is genoeg.", "Bir göz yeter."),
 ("anlatici", "", "Sonunda ikisi de görünüyor. Can el sallıyor. Anneanne el sallıyor. Dede de."),
 ("oma", "Wat ben je groot geworden!", "Ne kadar büyümüşsün!"),
 ("can", "Vijf centimeter.", "Beş santim."),
 ("anlatici", "", "Konuşuyorlar. Gülüyorlar. Sonra ekran donuyor. Anneannenin ağzı açık kalmış."),
 ("can", "Oma? Oma!", "Anneanne? Anneanne!"),
 ("deniz", "Ze heeft opgehangen. Per ongeluk.", "Kapattı. Yanlışlıkla."),
 ("can", "Doei, oma.", "Hoşça kal, anneanne.")]},
239: {"giris": "Yatma saati. Murat masal anlatıyor. Ama masalı tam hatırlamıyor. Can her kelimeyi biliyor.",
      "satirlar": [
 ("papa", "Er was eens een prinses. Ze woonde in een toren.", "Bir varmış bir yokmuş, bir prenses varmış. Bir kulede yaşarmış."),
 ("can", "Met een draak.", "Bir ejderhayla."),
 ("papa", "Met een draak. En op een dag kwam er een heks.", "Bir ejderhayla. Ve bir gün bir cadı gelmiş."),
 ("can", "Nee, papa. Eerst kwam de prins.", "Hayır, baba. Önce prens geldi."),
 ("papa", "Eerst de prins. Hij had een paard.", "Önce prens. Bir atı varmış."),
 ("can", "Een wit paard.", "Beyaz bir at."),
 ("papa", "Wie vertelt dit sprookje? Jij of ik?", "Bu masalı kim anlatıyor? Sen mi ben mi?"),
 ("can", "Jij. Maar goed.", "Sen. Ama doğru anlat."),
 ("anlatici", "", "Murat devam ediyor. Prens ormana giriyor. Ejderha kükrüyor. Can yorganı burnuna kadar çekiyor."),
 ("papa", "De draak was heel groot. En heel boos.", "Ejderha çok büyükmüş. Ve çok kızgınmış."),
 ("can", "Is de draak echt?", "Ejderha gerçek mi?"),
 ("papa", "Nee. En weet je wat? De draak was bang voor één ding.", "Hayır. Ve biliyor musun? Ejderha bir tek şeyden korkarmış."),
 ("can", "Waarvoor?", "Neyden?"),
 ("papa", "Voor een hond. Een hond die Max heet.", "Bir köpekten. Adı Max olan bir köpekten."),
 ("anlatici", "", "Can gülüyor. Gözleri kapanıyor."),
 ("can", "En ze leefden nog lang en gelukkig...", "Ve sonsuza dek mutlu yaşadılar..."),
 ("papa", "Met Max. Welterusten.", "Max'le birlikte. İyi geceler.")]},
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
