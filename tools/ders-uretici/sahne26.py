# Sahne, hayal ve kalıplar: 208-214 (içerik thread'inin yeni dersleri; aşama 2, kısa cümleler).
import json, sys
H = {
208: {"ik kan": "Tek ayak üstünde duruyorsun. Kollar açık. Sallanmıyorsun.", "fluiten": "Dudaklarını büzüyorsun. Fiuuu. İnce bir ses.", "veters strikken": "İki ip, bir ilmek, bir tavşan kulağı. Bağlandı!"},
209: {"de koe": "Çayırda siyah beyaz bir inek. Möö.", "de haan": "Sabahın köründe bir horoz: üürüüüü!", "het schaap": "Yumuşak, beyaz, kıvırcık yün. Me-e-e."},
210: {"naast": "İki kedi yan yana, aynı minderde.", "tussen": "Annenle baban arasında, ortada oturuyorsun.", "onder": "Yatağın altına bakıyorsun. Toz ve bir çorap."},
211: {"lekker": "Sıcak bir çikolatalı kek. Mmm.", "vies": "Yüzünü buruşturuyorsun. Iyy.", "zuur": "Limona bir ısırık. Gözlerin kısılıyor."},
212: {"van wie is dit?": "Yerde bir şapka. Herkes birbirine bakıyor.", "mijn": "Topu göğsüne bastırıyorsun. Benim!", "ons / onze": "Hep birlikte evin önünde duruyorsunuz. Bizim evimiz."},
213: {"waarom": "Küçük bir çocuk gökyüzünü gösteriyor ve kaşlarını kaldırıyor.", "de maan": "Gece. Yuvarlak, beyaz, sessiz bir ay.", "omdat": "Bir sebep. Ve küçük bir baş sallama."},
214: {"de taart": "Krema, çilekler ve tepede yanan mumlar.", "uitblazen": "Derin bir nefes, yanaklar şişkin. Fuuu! Mumlar söndü.", "uitpakken": "Renkli kâğıdı yırtıyorsun. İçinde ne var?"},
}
K = {
208: [("Kun jij zwemmen?", "Yüzebiliyor musun?"), ("Probeer het eens!", "Bir dene!"), ("Zal ik je helpen?", "Yardım edeyim mi?"), ("Ik kan het niet.", "Yapamıyorum."), ("Nee, ik kan het zelf!", "Hayır, kendim yapabilirim!"), ("Ik kan het! Kijk!", "Yapabiliyorum! Bak!")],
209: [("Wat zegt de koe?", "İnek ne der?"), ("Aai het schaap!", "Koyunu sev!"), ("Zullen we de eendjes voeren?", "Ördekleri besleyelim mi?"), ("Niet aan de haan komen!", "Horoza dokunma!"), ("Nee, de kat zegt geen boe.", "Hayır, kedi möö demez."), ("De hond blaft! Waf!", "Köpek havlıyor! Hav!")],
210: [("Waar is mijn knuffel?", "Oyuncak ayım nerede?"), ("Kijk onder het bed!", "Yatağın altına bak!"), ("Zit hij achter de bank?", "Kanepenin arkasında mı?"), ("Kom naast mij zitten.", "Gel yanıma otur."), ("Nee, niet boven. Onder!", "Hayır, üstte değil. Altta!"), ("Gevonden! Achter de stoel!", "Buldum! Sandalyenin arkasında!")],
211: [("Is het lekker?", "Lezzetli mi?"), ("Proef eens!", "Bir tat!"), ("Lust je dit?", "Bunu sever misin?"), ("Pas op, heet!", "Dikkat, sıcak!"), ("Nee, ik lust het niet.", "Hayır, sevmiyorum."), ("Mmm! Ik lust het wel!", "Mmm! Severmişim!")],
212: [("Van wie is dit?", "Bu kimin?"), ("Dat is van mij!", "O benim!"), ("Is dit jouw jas?", "Bu senin montun mu?"), ("Niet pakken!", "Alma!"), ("Nee, dat is haar fiets.", "Hayır, o onun bisikleti."), ("Dit is ons huis!", "Bu bizim evimiz!")],
213: [("Waarom?", "Neden?"), ("Waarom huil je?", "Neden ağlıyorsun?"), ("Waarom niet?", "Neden olmasın?"), ("Omdat het nacht is.", "Çünkü gece."), ("Ik ben moe, daarom slaap ik.", "Yorgunum, o yüzden uyuyorum."), ("Nu snap ik het!", "Şimdi anladım!")],
214: [("Wie is er jarig?", "Kimin doğum günü?"), ("Blaas de kaarsjes uit!", "Mumları üfle!"), ("Zullen we zingen?", "Şarkı söyleyelim mi?"), ("Pak je cadeautje uit!", "Hediyeni aç!"), ("Nee, niet de taart aanraken!", "Hayır, pastaya dokunma!"), ("Gefeliciteerd!", "İyi ki doğdun!")],
}
S = {
208: {"giris": "Sabah. Okula gitme vakti. Can ilk kez ayakkabı bağcıklarını kendisi bağlamak istiyor. Herkes kapıda bekliyor.",
      "satirlar": [
 ("can", "Ik kan het zelf!", "Kendim yapabilirim!"),
 ("mama", "We zijn laat, Can.", "Geç kaldık Can."),
 ("can", "Ik kan het!", "Yapabiliyorum!"),
 ("anlatici", "", "Can iki ipi tutuyor. Bir ilmek. Düğüm. Çözülüyor."),
 ("can", "Ik kan het niet.", "Yapamıyorum."),
 ("papa", "Zal ik je helpen?", "Yardım edeyim mi?"),
 ("can", "Nee! Zelf!", "Hayır! Kendim!"),
 ("deniz", "Kijk. Eerst een lus. Dan eromheen.", "Bak. Önce bir halka. Sonra etrafından."),
 ("anlatici", "", "Can deniyor. Bir daha. Bir daha. Ve... bağlandı."),
 ("can", "Ik kan het! Kijk!", "Yapabiliyorum! Bak!"),
 ("papa", "Goed zo! En de andere schoen?", "Aferin! Ya öbür ayakkabı?"),
 ("can", "Morgen.", "Yarın.")]},
209: {"giris": "Çocuk çiftliği. Can ilk kez bir ineği yakından görüyor. Murat da.",
      "satirlar": [
 ("can", "Papa, wat zegt de koe?", "Baba, inek ne der?"),
 ("papa", "Boe!", "Möö!"),
 ("anlatici", "", "İnek bakıyor. Hiçbir şey demiyor."),
 ("can", "Ze zegt niks.", "Hiçbir şey demiyor."),
 ("papa", "Ze is moe.", "Yorgun."),
 ("anlatici", "", "Bir horoz bağırıyor: üürüüüü! Murat sıçrıyor."),
 ("can", "Papa is bang voor de haan!", "Babam horozdan korkuyor!"),
 ("papa", "Nee. Ik schrok.", "Hayır. İrkildim."),
 ("can", "Mag ik het schaap aaien?", "Koyunu sevebilir miyim?"),
 ("papa", "Ja. Zacht.", "Evet. Yavaşça."),
 ("anlatici", "", "Can koyunu okşuyor. Koyun yaklaşıyor ve Can'ın montunu yemeye başlıyor."),
 ("can", "Nee! Dat is mijn jas!", "Hayır! O benim montum!"),
 ("papa", "Het schaap heeft honger.", "Koyun aç.")]},
210: {"giris": "Yatma vakti. Can'ın oyuncak ayısı kayıp. O olmadan uyumuyor. Bütün ev arıyor.",
      "satirlar": [
 ("can", "Waar is Beer? Ik kan niet slapen.", "Ayı nerede? Uyuyamıyorum."),
 ("mama", "Onder het bed?", "Yatağın altında mı?"),
 ("can", "Nee.", "Hayır."),
 ("deniz", "Achter de bank?", "Kanepenin arkasında mı?"),
 ("can", "Nee.", "Hayır."),
 ("papa", "Naast de deur?", "Kapının yanında mı?"),
 ("can", "Nee!", "Hayır!"),
 ("anlatici", "", "Herkes duruyor. Düşünüyor. Murat'ın ceplerine bakıyorlar. Hayır, bu sefer değil."),
 ("mama", "Bij oma?", "Anneannede mi?"),
 ("anlatici", "", "Dışarıdan bir ses. Hav! Pencereden bakıyorlar. Max bahçede. Ağzında bir ayı."),
 ("can", "Beer! Hij zit tussen de tanden van Max!", "Ayı! Max'in dişlerinin arasında!"),
 ("papa", "Ik haal hem.", "Ben alırım."),
 ("can", "Beer is nat.", "Ayı ıslak."),
 ("mama", "Beer gaat in de was. En jij gaat naar bed.", "Ayı yıkanacak. Sen de yatağa.")]},
211: {"giris": "Akşam yemeği. Masada brüksel lahanası var. Can tabağına bakıyor. Yüzü buruşuyor.",
      "satirlar": [
 ("can", "Wat is dat?", "O ne?"),
 ("mama", "Spruitjes. Proef eens.", "Brüksel lahanası. Bir tat."),
 ("can", "Ik lust geen spruitjes.", "Brüksel lahanası sevmem."),
 ("mama", "Je hebt ze nog nooit geproefd.", "Hiç tatmadın ki."),
 ("can", "Ze zijn vies. Ik zie het.", "İğrençler. Görüyorum."),
 ("papa", "Kijk. Ik eet er een.", "Bak. Ben bir tane yiyorum."),
 ("anlatici", "", "Murat bir tane yiyor. Yüzü bir an donuyor. Sonra gülümsüyor."),
 ("papa", "Mmm. Lekker.", "Mmm. Lezzetli."),
 ("deniz", "Papa, je liegt.", "Baba, yalan söylüyorsun."),
 ("papa", "Een beetje.", "Biraz."),
 ("anlatici", "", "Elif bir tabak daha getiriyor. Brüksel lahanası, tereyağı ve peynirle."),
 ("mama", "Proef deze.", "Bunu tat."),
 ("anlatici", "", "Can minicik bir parça alıyor."),
 ("can", "Hm. Met kaas lust ik het wel.", "Hmm. Peynirliyse severim.")]},
212: {"giris": "Okul kapısı. Her yer mont, şapka, çanta. Herkes kendi eşyasını arıyor.",
      "satirlar": [
 ("juf", "Van wie is deze pet?", "Bu şapka kimin?"),
 ("can", "Van mij!", "Benim!"),
 ("juf", "Weet je het zeker? Hij is roze.", "Emin misin? Pembe."),
 ("can", "Nee. Dat is haar pet.", "Hayır. O onun şapkası."),
 ("anlatici", "", "Küçük bir kız koşarak geliyor ve şapkayı alıyor."),
 ("juf", "En waar is jouw jas?", "Ya senin montun nerede?"),
 ("can", "Daar. De blauwe.", "Orada. Mavi olan."),
 ("anlatici", "", "Murat mavi montu alıyor. Çok küçük. Kollar dirseğe kadar."),
 ("papa", "Can, is dit echt jouw jas?", "Can, bu gerçekten senin montun mu?"),
 ("can", "Nee. Dat is zijn jas.", "Hayır. O onun montu."),
 ("anlatici", "", "Can minik bir çocuğu gösteriyor. Çocuk ağlamak üzere."),
 ("papa", "Sorry! Alsjeblieft. Dit is van jou.", "Özür dilerim! Buyur. Bu senin."),
 ("can", "Mijn jas is thuis, papa. Het is zomer.", "Benim montum evde baba. Yaz mevsimi.")]},
213: {"giris": "Gece arabada. Can arka koltukta, pencereden bakıyor. Bir sürü sorusu var.",
      "satirlar": [
 ("can", "Papa, waarom is de maan rond?", "Baba, ay neden yuvarlak?"),
 ("papa", "Eh... omdat hij rond is.", "Şey... çünkü yuvarlak."),
 ("can", "Waarom?", "Neden?"),
 ("papa", "Vraag het aan mama.", "Annene sor."),
 ("can", "Mama, waarom rijdt de maan mee?", "Anne, ay neden bizimle geliyor?"),
 ("mama", "Hij rijdt niet mee. Hij is heel ver weg.", "Gelmiyor. Çok uzakta."),
 ("can", "Waarom?", "Neden?"),
 ("deniz", "Omdat hij in de lucht is, Can.", "Çünkü gökyüzünde Can."),
 ("can", "Waarom is de lucht zwart?", "Gökyüzü neden siyah?"),
 ("deniz", "Omdat het nacht is.", "Çünkü gece."),
 ("can", "Waarom is het nacht?", "Neden gece?"),
 ("papa", "Omdat jij moe bent. Daarom.", "Çünkü sen yorgunsun. O yüzden."),
 ("can", "Ik ben niet moe. Waarom...", "Yorgun değilim. Neden..."),
 ("anlatici", "", "Sessizlik. Can uyumuş.")]},
214: {"giris": "Can'ın beşinci doğum günü. Salonda balonlar, masada pasta. Arkadaşları ve Henk gelmiş.",
      "satirlar": [
 ("henk", "Gefeliciteerd, Can! Hoe oud ben je?", "İyi ki doğdun Can! Kaç yaşındasın?"),
 ("can", "Vijf!", "Beş!"),
 ("mama", "Wie wil taart?", "Kim pasta ister?"),
 ("anlatici", "", "Herkes bağırıyor: ben! Elif pastayı getiriyor. Beş küçük mum yanıyor."),
 ("papa", "Eerst zingen!", "Önce şarkı!"),
 ("anlatici", "", "Herkes şarkı söylüyor. Henk en yüksek sesle. Ve en yanlış."),
 ("deniz", "Blaas de kaarsjes uit, Can!", "Mumları üfle Can!"),
 ("anlatici", "", "Can derin bir nefes alıyor. Fuuu! Dört mum sönüyor. Biri yanıyor."),
 ("can", "Nog een keer!", "Bir daha!"),
 ("anlatici", "", "Fuuu! Hepsi söndü. Herkes alkışlıyor."),
 ("henk", "Hier. Een cadeautje voor jou.", "Al. Sana bir hediye."),
 ("anlatici", "", "Can kâğıdı yırtıyor. İçinde bir anahtarlık."),
 ("can", "Een sleutelhanger?", "Anahtarlık mı?"),
 ("henk", "Voor later. Dan raak je je sleutels niet kwijt. Niet zoals papa.", "İleride lazım olur. O zaman anahtarlarını kaybetmezsin. Baban gibi değil."),
 ("papa", "Henk!", "Henk!")]},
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
