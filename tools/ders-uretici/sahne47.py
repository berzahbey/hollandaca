# Sahne, hayal ve kalıplar: 265-269 (aşama 3).
import json, sys
H = {
265: {"de wens": "Pastanın üstünde dokuz mum. Gözlerini kapatıyorsun. Bir dilek tutuyorsun.", "wensen": "Gökyüzünde kayan bir yıldız. Herkes bir an susuyor.", "als ik ... was": "Bir an kendini bir sarayda hayal ediyorsun. Sonra gözlerini açıyorsun: mutfak."},
266: {"voordat": "Kapı kolunda elin. Bir an duruyorsun: ocak kapalı mı?", "nadat": "Son tabak da yıkandı. Şimdi kanepe ve çay.", "totdat": "Pencerenin önünde bekliyorsun. Araba köşeyi dönene kadar."},
267: {"de wedstrijd": "Islak çimen, beyaz çizgiler, bir düdük. Kenarda bağıran veliler.", "het team": "On bir çocuk el ele, aynı formayla. Birlikte bağırıyorlar.", "gelijkspel": "Skor tabelasında iki iki. İki taraf da hem üzgün hem mutlu."},
268: {"de dijk": "Bir yanda deniz, gri ve dalgalı. Öbür yanda, aşağıda, inekler ve tarlalar.", "onder de zeespiegel": "Setin üstünde duruyorsun. Deniz senden yüksek. Bir an tüylerin diken diken oluyor.", "de molen": "Dev kanatlar ağır ağır dönüyor. Gıcırtı. Rüzgârın sesi."},
269: {"het optreden": "Bir sahne, bir mikrofon, bir sandalye. Salonda yüz kişi. Işıklar sönüyor.", "het instrument": "Eski bir saz. Tahtası aşınmış. Telleri hâlâ parlıyor.", "de noten": "Kâğıtta küçük siyah noktalar ve çizgiler. Her biri bir ses."},
}
K = {
265: [("Wat zou je graag willen?", "Ne istersin?"), ("Doe een wens!", "Bir dilek tut!"), ("Zou je het raam dicht kunnen doen?", "Pencereyi kapatabilir misin?"), ("Het zou leuk zijn als oma kwam.", "Anneanne gelse güzel olurdu."), ("Ik zou dat niet doen!", "Ben olsam bunu yapmazdım!"), ("Nee, een hond zou te veel werk zijn.", "Hayır, köpek çok fazla iş olurdu."), ("Ik had beter niet kunnen wensen.", "Dilek tutmasam daha iyiydi."), ("Mijn wens is uitgekomen!", "Dileğim gerçek oldu!")],
266: [("Wat doe je nadat je gegeten hebt?", "Yemekten sonra ne yapıyorsun?"), ("Was je handen voordat je eet!", "Yemekten önce ellerini yıka!"), ("Zullen we wachten totdat papa thuis is?", "Baba eve gelene kadar bekleyelim mi?"), ("Zodra het klaar is, bel ik je.", "Biter bitmez seni ararım."), ("Niet beginnen voordat iedereen er is!", "Herkes gelmeden başlama!"), ("Nee, eerst de handleiding. Daarna de schroeven.", "Hayır, önce kılavuz. Sonra vidalar."), ("Ik was begonnen voordat ik alles had gelezen.", "Her şeyi okumadan başlamıştım."), ("Klaar! Nadat we drie uur gewerkt hebben!", "Bitti! Üç saat çalıştıktan sonra!")],
267: [("Wanneer heb je training?", "Antrenmanın ne zaman?"), ("Ren! Schiet!", "Koş! Şut çek!"), ("Zullen we lid worden van de club?", "Kulübe üye olalım mı?"), ("Zaterdag spelen we een wedstrijd.", "Cumartesi maç yapacağız."), ("Niet duwen, dat is een overtreding!", "İtme, bu faul!"), ("Nee, we hebben niet verloren. Het was gelijkspel.", "Hayır, kaybetmedik. Berabere bitti."), ("Ik had de bal in ons eigen doel geschoten.", "Topu kendi kalemize atmıştım."), ("Goal! We hebben gewonnen!", "Gol! Kazandık!")],
268: [("Wat is de hoofdstad van Nederland?", "Hollanda'nın başkenti neresi?"), ("Kijk eens hoe ver je kunt kijken!", "Bak bakalım ne kadar uzağı görebiliyorsun!"), ("Zullen we op de dijk fietsen?", "Setin üstünde bisiklete binelim mi?"), ("Volgende zomer gaan we naar Friesland.", "Gelecek yaz {Friesland} bölgesine gideceğiz."), ("Niet te dicht bij het water!", "Suya çok yaklaşma!"), ("Nee, Den Haag is niet de hoofdstad. Amsterdam is de hoofdstad.", "Hayır, {Den Haag} başkent değil. Başkent {Amsterdam}."), ("Ik dacht dat Nederland twaalf rivieren had.", "Hollanda'nın on iki nehri var sanmıştım."), ("Wat een uitzicht vanaf de dijk!", "Setten ne manzara!")],
269: [("Wat is jouw hobby?", "Hobin ne?"), ("Oefen elke dag een half uur!", "Her gün yarım saat çalış!"), ("Zullen we samen spelen?", "Birlikte çalalım mı?"), ("Volgende week is het optreden.", "Gelecek hafta gösteri var."), ("Niet zo hard! De buren slapen!", "Bu kadar yüksek değil! Komşular uyuyor!"), ("Nee, dat is geen gitaar. Dat is een saz.", "Hayır, o gitar değil. O saz."), ("Ik had een verkeerde noot gespeeld.", "Yanlış bir nota çalmıştım."), ("Wat een applaus! Het publiek vond het prachtig!", "Ne alkış! Seyirci bayıldı!")],
}
S = {
265: {"giris": "Deniz dokuz yaşına giriyor. Mumları üflemeden önce bir dilek tutuyor. Sonra herkes ne dilerdi diye konuşuyorlar.",
      "satirlar": [
 ("mama", "Doe een wens, Deniz.", "Bir dilek tut, Deniz."),
 ("anlatici", "", "Deniz gözlerini kapatıyor. Derin bir nefes. Dokuz mum birden sönüyor."),
 ("can", "Wat heb je gewenst?", "Ne diledin?"),
 ("deniz", "Dat mag ik niet zeggen. Anders komt hij niet uit.", "Söyleyemem. Yoksa gerçek olmaz."),
 ("can", "Ik zou graag een hond willen. Een eigen hond. Niet Max.", "Ben bir köpek isterdim. Kendi köpeğim. Max değil."),
 ("mama", "Een hond zou veel werk zijn.", "Köpek çok iş olurdu."),
 ("can", "Ik zou alles doen. Uitlaten, voeren, alles.", "Her şeyi yapardım. Gezdirmek, beslemek, her şeyi."),
 ("papa", "En als ik rijk was, kocht ik een huis in de bergen.", "Ben de zengin olsaydım dağlarda bir ev alırdım."),
 ("mama", "Als ik rijk was, zou ik een jaar lang slapen.", "Ben zengin olsaydım bir yıl boyunca uyurdum."),
 ("anlatici", "", "Herkes gülüyor. Sonra kapı çalıyor. Henk, elinde bir kutu."),
 ("henk", "Gefeliciteerd, Deniz. Dit is voor jou.", "Doğum günün kutlu olsun, Deniz. Bu senin için."),
 ("anlatici", "", "Deniz kutuyu açıyor. İçinde bir tasma ve bir kâğıt."),
 ("deniz", "Er staat: één keer per week mag Deniz Max uitlaten. Voor altijd.", "Yazıyor ki: Deniz haftada bir Max'i gezdirebilir. Sonsuza kadar."),
 ("deniz", "Dat was mijn wens!", "Benim dileğim buydu!"),
 ("can", "En ik dan?", "Peki ya ben?"),
 ("henk", "Jij mag mee. Als je de zakjes draagt.", "Sen de gelebilirsin. Poşetleri sen taşırsan.")]},
266: {"giris": "Murat yeni bir dolap aldı. Kutuda yüz parça var. Elif kılavuzu okumasını söylüyor. Murat kılavuz okumaz.",
      "satirlar": [
 ("mama", "Lees eerst de handleiding voordat je begint.", "Başlamadan önce kılavuzu oku."),
 ("papa", "Niet nodig. Ik ben ingenieur.", "Gerek yok. Ben mühendisim."),
 ("anlatici", "", "Murat başlıyor. Bir tahta. Bir vida. Bir tahta daha. Bir saat geçiyor."),
 ("can", "Papa, waarom staat de deur aan de binnenkant?", "Baba, kapı neden içeride?"),
 ("papa", "Dat hoort zo.", "Öyle olması lazım."),
 ("anlatici", "", "İki saat. Dolap ayakta. Yamuk. Masada altı vida kalmış."),
 ("deniz", "Papa, wat doen deze schroeven?", "Baba, bu vidalar ne işe yarıyor?"),
 ("papa", "Die zijn... extra.", "Onlar... yedek."),
 ("anlatici", "", "Murat dolaba yaslanıyor. Dolap yavaşça yana yatıyor. Kapı düşüyor."),
 ("mama", "Zodra je de handleiding leest, gaat het beter.", "Kılavuzu okur okumaz daha iyi gider."),
 ("anlatici", "", "Murat iç çekiyor. Hepsini söküyor. Bu sefer kılavuzu açıyor. Deniz okuyor, Murat yapıyor."),
 ("deniz", "Stap één. Eerst de zijkanten. Daarna de bodem.", "Birinci adım. Önce yan taraflar. Sonra taban."),
 ("anlatici", "", "Bir saat sonra. Dolap dimdik. Bütün vidalar yerinde."),
 ("papa", "Klaar. Nadat ik drie uur gewerkt heb.", "Bitti. Üç saat çalıştıktan sonra."),
 ("deniz", "Nee. Nadat ik één uur heb voorgelezen.", "Hayır. Ben bir saat okuduktan sonra."),
 ("mama", "Volgende keer: eerst lezen, dan bouwen.", "Bir dahaki sefere: önce oku, sonra kur.")]},
267: {"giris": "Can futbol kulübüne üye oldu. Yeşil forma, yedi numara. İlk maç. Bütün aile kenarda. Henk de.",
      "satirlar": [
 ("can", "Papa, kijk! Nummer zeven! Net als de beste speler!", "Baba, bak! Yedi numara! Tıpkı en iyi oyuncu gibi!"),
 ("meneer", "Jongens, bij elkaar. Vandaag gaat het niet om winnen. Het gaat om plezier.", "Çocuklar, toplanın. Bugün mesele kazanmak değil. Mesele eğlenmek."),
 ("anlatici", "", "Düdük. Can koşuyor. Topa doğru. Topu kaçırıyor. Yine koşuyor."),
 ("henk", "Kom op, Can! Ren!", "Hadi, Can! Koş!"),
 ("anlatici", "", "Karşı takım gol atıyor. Sonra bir gol daha. Sıfır iki."),
 ("mama", "Het geeft niet! Doorgaan!", "Önemli değil! Devam!"),
 ("anlatici", "", "İkinci yarı. Top Can'ın önüne düşüyor. Can bakıyor. Vuruyor. Top kaleye giriyor. Kendi kalelerine."),
 ("can", "O nee.", "Olamaz."),
 ("anlatici", "", "Can'ın gözleri doluyor. Antrenör yanına geliyor."),
 ("meneer", "Dat overkomt de beste spelers. Nu ga je er een in het goede doel schieten.", "Bu en iyi oyuncuların da başına gelir. Şimdi doğru kaleye bir tane atacaksın."),
 ("anlatici", "", "Son dakika. Can topu alıyor. Koşuyor. Bir oyuncuyu geçiyor. Vuruyor. Gol!"),
 ("can", "Goal! Goal! In het goede doel!", "Gol! Gol! Doğru kaleye!"),
 ("anlatici", "", "Düdük. Maç bitiyor. Bir üç."),
 ("papa", "Je hebt verloren. Maar je hebt gescoord.", "Kaybettiniz. Ama gol attın."),
 ("can", "Twee keer. Eén voor ons, één voor hen.", "İki kere. Biri bize, biri onlara."),
 ("henk", "Dat is eerlijk delen.", "Buna adil paylaşım denir.")]},
268: {"giris": "Okul gezisi için Deniz Hollanda'yı öğreniyor. Hafta sonu aile sete gidiyor. Murat ilk kez bir setin üstünde duruyor.",
      "satirlar": [
 ("deniz", "Wist je dat een groot deel van Nederland onder de zeespiegel ligt?", "Hollanda'nın büyük bir kısmının deniz seviyesinin altında olduğunu biliyor muydun?"),
 ("papa", "Onder de zee? Dat kan niet.", "Denizin altında mı? Olamaz."),
 ("deniz", "Kom mee naar de dijk. Dan zie je het.", "Sete gel. O zaman görürsün."),
 ("anlatici", "", "Setin üstündeler. Bir yanda deniz. Gri, büyük, dalgalı. Öbür yanda, aşağıda, inekler ve evler."),
 ("papa", "De zee is hoger dan de koeien.", "Deniz ineklerden yüksek."),
 ("deniz", "Precies. Zonder de dijk zwemmen de koeien.", "Aynen. Set olmasa inekler yüzerdi."),
 ("can", "Kunnen koeien zwemmen?", "İnekler yüzebilir mi?"),
 ("deniz", "Dat weet ik niet. Maar dat willen we niet weten.", "Onu bilmiyorum. Ama bunu öğrenmek istemiyoruz."),
 ("anlatici", "", "Uzakta bir değirmen. Kanatları dönüyor."),
 ("deniz", "Vroeger pompten de molens het water weg. Nu doen pompen het.", "Eskiden değirmenler suyu pompalardı. Şimdi pompalar yapıyor."),
 ("papa", "En als de pompen kapot gaan?", "Peki pompalar bozulursa?"),
 ("deniz", "Dan bellen we jou. Jij bent ingenieur.", "O zaman seni ararız. Sen mühendissin."),
 ("anlatici", "", "Murat bir süre denize bakıyor. Sonra arkasına, ineklere."),
 ("papa", "In Turkije bouwen we bruggen over het water. Hier bouwen ze muren tegen het water.", "Türkiye'de suyun üstüne köprü yaparız. Burada suya karşı duvar yapıyorlar."),
 ("mama", "En jij doet allebei.", "Sen de ikisini de yapıyorsun."),
 ("papa", "Daarom woon ik hier.", "O yüzden burada yaşıyorum.")]},
269: {"giris": "Deniz gitar dersi alıyor. Okulda bir gösteri var. Murat'ın gençliğinde saz çaldığını kimse bilmiyor. Saz yıllardır dolabın üstünde.",
      "satirlar": [
 ("deniz", "Volgende week is het optreden. Ik ben zo zenuwachtig.", "Gelecek hafta gösteri var. Çok heyecanlıyım."),
 ("papa", "Oefen elke dag. Dan gaat het vanzelf.", "Her gün çalış. O zaman kendiliğinden olur."),
 ("deniz", "Hoe weet jij dat? Jij speelt geen instrument.", "Sen nereden biliyorsun? Sen hiç enstrüman çalmıyorsun."),
 ("anlatici", "", "Murat bir şey söylemiyor. Dolabın üstünden tozlu bir kılıf indiriyor. İçinden eski bir saz çıkıyor."),
 ("deniz", "Wat is dat?", "Bu ne?"),
 ("papa", "Een saz. Van mijn vader. Ik speelde vroeger elke avond.", "Saz. Babamın. Eskiden her akşam çalardım."),
 ("anlatici", "", "Murat telleri akort ediyor. Sonra çalmaya başlıyor. Yavaş, eski bir türkü. Elif mutfaktan çıkıp kapıda duruyor."),
 ("mama", "Dat heb ik in jaren niet gehoord.", "Bunu yıllardır duymamıştım."),
 ("deniz", "Papa... zullen we samen spelen? Op het optreden?", "Baba... birlikte çalalım mı? Gösteride?"),
 ("papa", "Ik? Voor al die mensen?", "Ben mi? O kadar insanın önünde mi?"),
 ("deniz", "Jij zei: oefen elke dag, dan gaat het vanzelf.", "Sen dedin: her gün çalış, o zaman kendiliğinden olur."),
 ("anlatici", "", "Bir hafta boyunca her akşam baba kız birlikte çalışıyor. Gitar ve saz."),
 ("anlatici", "", "Gösteri günü. Sahne. Işıklar. Deniz gitarla başlıyor. Murat'ın eli titriyor. Sonra saz giriyor."),
 ("anlatici", "", "Son nota. Bir an sessizlik. Sonra salon ayağa kalkıyor."),
 ("henk", "Prachtig! Wat was dat voor instrument?", "Muhteşem! O ne enstrümanıydı?"),
 ("papa", "Een saz. Hij heeft twintig jaar op de kast gelegen.", "Saz. Yirmi yıl dolabın üstünde durdu."),
 ("deniz", "Vanaf nu niet meer.", "Bundan sonra artık durmayacak.")]},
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
