# Sahne, hayal ve kalıplar: 30, 31, 32, 33, 34, 40 (aşama 4, grup 1).
import json, sys
H = {
30: {"de kraan": "Musluktan tık... tık... tık. Gece boyunca damlıyor.", "lekken": "Lavabonun altında küçük bir su birikintisi büyüyor.", "het gereedschap": "Bir kutu: çekiç, pense, İngiliz anahtarı, bant."},
31: {"de hoest": "Gece boyu öksürüyorsun. Göğsün ağrıyor.", "duizelig": "Ayağa kalkıyorsun. Oda bir an dönüyor.", "de apotheek": "Beyaz raflar, ilaç kutuları, tezgâhta reçeteni bekleyen biri."},
32: {"het loket": "Cam bir pencere. Arkasında bir memur. Önünde sıra.", "de handtekening": "Kalemi kâğıda koyuyorsun. Adının kıvrımlı izi.", "het paspoort": "Bordo bir kapak, içinde senin fotoğrafın ve damgalar."},
33: {"het sollicitatiegesprek": "Bir masa. Karşında iki kişi. Sen ellerini dizlerine koymuşsun.", "het salaris": "Ayın sonu. Telefonuna bir bildirim: maaş yattı.", "het rooster": "Duvarda bir çizelge: kim, hangi gün, hangi saat."},
34: {"twijfelen": "İki elinde iki seçenek. Bir sağa bakıyorsun, bir sola.", "beslissen": "Derin bir nefes. Tamam. Bu.", "gelijk hebben": "Tartışmanın sonunda karşındaki başını sallıyor: haklısın."},
40: {"aanbellen": "Bir kapı zili. Parmağın düğmenin üstünde, bir an duraksıyorsun.", "het geluid": "Tavandan gelen sesler. Tak, tak, tak.", "kennismaken": "El sıkışma, bir gülümseme, bir isim."},
}
K = {
30: [("Lekt de kraan?", "Musluk mu damlatıyor?"), ("Bel de monteur!", "Tamirciyi ara!"), ("Zal ik het zelf repareren?", "Kendim tamir edeyim mi?"), ("Ik verwacht dat het niet lang duurt.", "Uzun sürmeyeceğini düşünüyorum."), ("Niet aan de kraan draaien!", "Musluğu çevirme!"), ("Nee, het is niet kapot. Het zit los.", "Hayır, bozuk değil. Gevşek."), ("Ik heb het erger gemaakt.", "Daha kötü yaptım."), ("Gerepareerd! Alles is weer droog.", "Tamir edildi! Her şey yine kuru.")],
31: [("Wat is uw klacht?", "Şikâyetiniz ne?"), ("Neem twee keer per dag een pil.", "Günde iki kez bir hap alın."), ("Zullen we een afspraak maken?", "Randevu alalım mı?"), ("Ik hoop dat ik snel beter word.", "Umarım çabuk iyileşirim."), ("Niet te veel paracetamol!", "Çok fazla parasetamol alma!"), ("Nee, u hoeft geen antibiotica.", "Hayır, antibiyotiğe gerek yok."), ("Ik had te lang gewacht.", "Çok uzun beklemiştim."), ("Ik ben weer beter!", "Yine iyiyim!")],
32: [("Heeft u een afspraak?", "Randevunuz var mı?"), ("Vul dit formulier in.", "Bu formu doldurun."), ("Zal ik mijn paspoort laten verlengen?", "Pasaportumu uzatayım mı?"), ("Ik verwacht een brief van de gemeente.", "Belediyeden bir mektup bekliyorum."), ("Niet lachen op de foto!", "Fotoğrafta gülme!"), ("Nee, dit is het verkeerde loket.", "Hayır, bu yanlış gişe."), ("Ik was mijn identiteitsbewijs vergeten.", "Kimliğimi unutmuştum."), ("Klaar! Over een week is het er.", "Tamam! Bir hafta sonra hazır.")],
33: [("Waarom solliciteert u bij ons?", "Neden bize başvuruyorsunuz?"), ("Vertel iets over uzelf.", "Biraz kendinizden bahsedin."), ("Zullen we het oefenen?", "Prova yapalım mı?"), ("Ik hoop dat ik de baan krijg.", "Umarım işi alırım."), ("Niet over het salaris beginnen!", "Maaş konusunu açma!"), ("Nee, dat is geen zwakte. Dat is een kracht.", "Hayır, bu bir zayıflık değil. Bu bir güç."), ("Ik was te nerveus.", "Çok gergindim."), ("Ik heb de baan!", "İşi aldım!")],
34: [("Wat vind jij?", "Sen ne düşünüyorsun?"), ("Zeg eerlijk wat je denkt.", "Ne düşündüğünü dürüstçe söyle."), ("Zullen we stemmen?", "Oylayalım mı?"), ("Ik twijfel nog.", "Hâlâ kararsızım."), ("Niet zo snel beslissen!", "Bu kadar hızlı karar verme!"), ("Nee, daar ben ik het niet mee eens.", "Hayır, buna katılmıyorum."), ("Ik had het mis.", "Yanılmışım."), ("Je hebt gelijk!", "Haklısın!")],
40: [("Woont u hier?", "Burada mı oturuyorsunuz?"), ("Kom gerust langs!", "Çekinmeden uğrayın!"), ("Zullen we kennismaken?", "Tanışalım mı?"), ("Ik heb last van het geluid.", "Gürültüden rahatsızım."), ("Niet zo hard!", "Bu kadar yüksek değil!"), ("Nee, ik kom niet klagen. Ik kom kennismaken.", "Hayır, şikâyet etmeye gelmedim. Tanışmaya geldim."), ("Ik had het verkeerd begrepen.", "Yanlış anlamıştım."), ("Wat een aardige buurvrouw!", "Ne hoş bir komşu!")],
}
S = {
30: {"giris": "Mutfak musluğu bir haftadır damlıyor. Elif tamirci çağırmak istiyor. Murat kendisi halledeceğini söylüyor.",
     "satirlar": [
 ("mama", "Zal ik de monteur bellen?", "Tamirciyi arayayım mı?"),
 ("papa", "Niet nodig. Ik heb gereedschap.", "Gerek yok. Aletlerim var."),
 ("mama", "Je hebt een hamer.", "Bir çekicin var."),
 ("papa", "En een schroevendraaier. En YouTube.", "Ve bir tornavida. Ve YouTube."),
 ("anlatici", "", "Murat lavabonun altına giriyor. Bir şey çeviriyor. Bir şey daha. Sonra bir fışkırma sesi."),
 ("deniz", "Papa! Er spuit water uit de kraan!", "Baba! Musluktan su fışkırıyor!"),
 ("papa", "Dat is normaal! Dat hoort zo!", "Bu normal! Böyle olmalı!"),
 ("mama", "Het hoort zo? De vloer is een zwembad!", "Böyle mi olmalı? Yer yüzme havuzu oldu!"),
 ("anlatici", "", "Elif ana vanayı kapatıyor. Sessizlik. Murat sırılsıklam."),
 ("mama", "Ik bel nu de monteur.", "Şimdi tamirciyi arıyorum."),
 ("anlatici", "", "Bir saat sonra tamirci geliyor. Beş dakika bakıyor."),
 ("meneer", "U heeft het rubbertje eruit gehaald. En de kraan de verkeerde kant op gedraaid.", "Contayı çıkarmışsınız. Ve musluğu ters tarafa çevirmişsiniz."),
 ("papa", "Dus het was mijn schuld?", "Yani benim suçum mu?"),
 ("meneer", "Het was een klein lekje. Nu is het een groot lek. Maar ik repareer het.", "Küçük bir sızıntıydı. Şimdi büyük bir sızıntı. Ama tamir ediyorum."),
 ("mama", "Murat, volgende keer eerst de monteur. Daarna YouTube.", "Murat, bir dahaki sefere önce tamirci. Sonra YouTube.")]},
31: {"giris": "Murat bir haftadır öksürüyor. Sonunda aile doktorunu arıyor. Önce asistan telefonu açıyor. Sorular soruyor.",
     "satirlar": [
 ("mevrouw", "Huisartsenpraktijk, goedemorgen. Wat is uw klacht?", "Aile hekimliği, günaydın. Şikâyetiniz ne?"),
 ("papa", "Ik hoest al een week. Mijn keel doet pijn.", "Bir haftadır öksürüyorum. Boğazım ağrıyor."),
 ("mevrouw", "Heeft u koorts?", "Ateşiniz var mı?"),
 ("papa", "Een beetje. En ik ben soms duizelig.", "Biraz. Ve bazen başım dönüyor."),
 ("mevrouw", "Ik maak een afspraak voor vanmiddag.", "Bu öğleden sonraya randevu veriyorum."),
 ("anlatici", "", "Öğleden sonra. Doktor Murat'ı muayene ediyor. Boğazına, kulaklarına bakıyor, ciğerlerini dinliyor."),
 ("meneer", "Het is een virus. Rust, veel drinken, en neem een paracetamol.", "Bir virüs. Dinlenin, bol su için, ve bir parasetamol alın."),
 ("papa", "Paracetamol? Geen antibiotica?", "Parasetamol mü? Antibiyotik yok mu?"),
 ("meneer", "Antibiotica helpen niet tegen een virus.", "Antibiyotik virüse karşı işe yaramaz."),
 ("papa", "In Turkije krijg je altijd antibiotica.", "Türkiye'de hep antibiyotik verilir."),
 ("meneer", "Hier krijg je altijd paracetamol.", "Burada hep parasetamol verilir."),
 ("anlatici", "", "Akşam. Murat battaniyede. Elif bir bardak ıhlamur getiriyor."),
 ("mama", "Wat zei de dokter?", "Doktor ne dedi?"),
 ("papa", "Paracetamol. En jouw thee.", "Parasetamol. Ve senin çayın."),
 ("anlatici", "", "Üç gün sonra Murat iyileşiyor. Ihlamuru da doktora anlatmaya karar veriyor.")]},
32: {"giris": "Murat'ın pasaportunun süresi doluyor. Belediyeye gidiyor. Randevusu var. Bu sefer her şeyi düşündüğünü sanıyor.",
     "satirlar": [
 ("mevrouw", "Goedemorgen. Heeft u een afspraak?", "Günaydın. Randevunuz var mı?"),
 ("papa", "Ja. Om tien uur. Voor mijn paspoort.", "Evet. Saat onda. Pasaportum için."),
 ("mevrouw", "Mag ik uw oude paspoort en een pasfoto?", "Eski pasaportunuzu ve bir vesikalık fotoğraf alabilir miyim?"),
 ("anlatici", "", "Murat gururla bir fotoğraf uzatıyor. Kumsalda, güneş gözlüklü, kocaman gülümseyerek."),
 ("mevrouw", "Meneer, dit is een vakantiefoto.", "Beyefendi, bu bir tatil fotoğrafı."),
 ("papa", "Hij is mooi, toch?", "Güzel, değil mi?"),
 ("mevrouw", "Heel mooi. Maar u moet recht kijken. Zonder bril. En niet lachen.", "Çok güzel. Ama düz bakmalısınız. Gözlüksüz. Ve gülmeden."),
 ("papa", "Niet lachen? Waarom niet?", "Gülmeden mi? Neden?"),
 ("mevrouw", "Dat zijn de regels. Er is een fotograaf hiernaast.", "Kurallar böyle. Yan tarafta bir fotoğrafçı var."),
 ("anlatici", "", "On dakika sonra. Murat yeni fotoğrafla geri geliyor. Ciddi, düz, hiç gülmüyor."),
 ("mevrouw", "Perfect. Onderteken hier, alstublieft.", "Mükemmel. Lütfen buraya imzalayın."),
 ("anlatici", "", "Murat imzalıyor. Memur fotoğrafa bakıyor ve gülümsüyor."),
 ("mevrouw", "U kijkt heel boos op deze foto.", "Bu fotoğrafta çok kızgın bakıyorsunuz."),
 ("papa", "U zei: niet lachen.", "Siz gülme dediniz."),
 ("mevrouw", "Klopt. Over een week kunt u hem ophalen.", "Doğru. Bir hafta sonra alabilirsiniz.")]},
33: {"giris": "Elif bir okulda yeni bir işe başvurdu. Yarın iş görüşmesi var. Murat akşam ona prova yaptırıyor. Mülakatçıyı oynuyor.",
     "satirlar": [
 ("papa", "Goedemiddag, mevrouw. Waarom solliciteert u bij ons?", "İyi günler hanımefendi. Neden bize başvuruyorsunuz?"),
 ("mama", "Omdat ik graag met kinderen werk. En ik zoek een nieuwe uitdaging.", "Çünkü çocuklarla çalışmayı seviyorum. Ve yeni bir meydan okuma arıyorum."),
 ("papa", "Goed. Wat is uw grootste zwakte?", "İyi. En büyük zayıflığınız ne?"),
 ("mama", "Ik ben soms te precies.", "Bazen fazla titizim."),
 ("papa", "Dat is geen zwakte. Dat is een kracht. Ik ben nooit precies.", "Bu zayıflık değil. Bu bir güç. Ben hiç titiz değilim."),
 ("mama", "Murat, jij bent de baas nu. Niet jezelf.", "Murat, şimdi patron sensin. Kendin değil."),
 ("papa", "Sorry. Volgende vraag: hoeveel salaris wilt u?", "Pardon. Sonraki soru: ne kadar maaş istiyorsunuz?"),
 ("mama", "Daar begin ik niet over. Dat doen zij.", "O konuyu ben açmam. Onlar açar."),
 ("papa", "Slim. Laatste vraag: hoe vindt u mijn stropdas?", "Akıllıca. Son soru: kravatımı nasıl buluyorsunuz?"),
 ("mama", "Lelijk.", "Çirkin."),
 ("papa", "Eerlijk. U bent aangenomen.", "Dürüst. İşe alındınız."),
 ("anlatici", "", "Ertesi akşam. Elif eve geliyor. Yüzü ciddi. Sonra kocaman gülümsüyor."),
 ("mama", "Ik heb de baan!", "İşi aldım!"),
 ("papa", "Zie je? Dankzij mijn training.", "Gördün mü? Benim antrenmanım sayesinde."),
 ("mama", "Ze vroegen niks over je stropdas.", "Kravatın hakkında hiçbir şey sormadılar.")]},
34: {"giris": "Can bir köpek istiyor. Max gibi. Bu akşam aile toplantısı: herkes fikrini söyleyecek, sonra karar verilecek.",
     "satirlar": [
 ("papa", "Goed. Iedereen zegt eerlijk wat hij denkt. Can?", "Peki. Herkes dürüstçe ne düşündüğünü söylesin. Can?"),
 ("can", "Ik wil een hond! Ik zorg voor hem. Elke dag.", "Köpek istiyorum! Ona ben bakarım. Her gün."),
 ("deniz", "Dat zei je ook over de goudvis.", "Japon balığı için de öyle demiştin."),
 ("can", "De goudvis leeft nog!", "Japon balığı hâlâ yaşıyor!"),
 ("deniz", "Omdat ik hem eten geef.", "Çünkü ona ben yem veriyorum."),
 ("mama", "Ik twijfel. Een hond is veel werk. Elke dag wandelen, ook als het regent.", "Kararsızım. Köpek çok iş. Her gün yürüyüş, yağmur yağsa bile."),
 ("papa", "Ik denk dat het goed is voor de kinderen. Ze leren verantwoordelijkheid.", "Bence çocuklar için iyi. Sorumluluk öğrenirler."),
 ("mama", "En wie wandelt er om zeven uur 's ochtends?", "Peki sabah yedide kim yürüyüşe çıkacak?"),
 ("anlatici", "", "Sessizlik. Herkes birbirine bakıyor."),
 ("papa", "Eh... daar heb je gelijk in.", "Şey... bu konuda haklısın."),
 ("anlatici", "", "Kapı çalıyor. Henk. Yanında Max."),
 ("henk", "Ik ga een week op vakantie. Kunnen jullie op Max passen?", "Bir haftalığına tatile gidiyorum. Max'e bakabilir misiniz?"),
 ("mama", "Dat is een goed idee. Een week proberen. Daarna beslissen we.", "Bu iyi bir fikir. Bir hafta deneriz. Sonra karar veririz."),
 ("can", "Ja! Ik sta morgen om zeven uur op!", "Evet! Yarın saat yedide kalkarım!"),
 ("deniz", "Dat geloof ik pas als ik het zie.", "Görmeden inanmam.")]},
40: {"giris": "Murat ve Elif'in üst katına yeni bir komşu taşındı. Her akşam tavandan sesler geliyor: tak tak tak. Murat şikâyet etmeye karar veriyor.",
     "satirlar": [
 ("papa", "Elke avond hetzelfde geluid. Ik heb er last van.", "Her akşam aynı ses. Rahatsız oluyorum."),
 ("mama", "Ga even aanbellen. Maar wees aardig.", "Git bir zile bas. Ama kibar ol."),
 ("anlatici", "", "Murat merdivenleri çıkıyor. Zile basıyor. Yaşlı bir kadın açıyor. Arkasında üç küçük çocuk, ellerinde ayakkabılar."),
 ("mevrouw", "Goedenavond! U bent de buurman van beneden, toch?", "İyi akşamlar! Siz alt kattaki komşusunuz, değil mi?"),
 ("papa", "Ja. Ik kom... eh... kennismaken.", "Evet. Ben... şey... tanışmaya geldim."),
 ("mevrouw", "Wat aardig! Ik geef hier dansles. Tapdansen. Voor de kinderen uit de buurt.", "Ne hoş! Burada dans dersi veriyorum. Step dansı. Mahalledeki çocuklara."),
 ("papa", "Tapdansen. Dat verklaart het geluid.", "Step dansı. Bu sesi açıklıyor."),
 ("mevrouw", "O nee. Heeft u er last van?", "Eyvah. Rahatsız mı oluyorsunuz?"),
 ("papa", "Nee, nee. Een beetje. Om tien uur 's avonds.", "Hayır, hayır. Biraz. Gece saat onda."),
 ("mevrouw", "Om tien uur oefen ik zelf. Sorry. Ik stop voortaan om negen uur.", "Saat onda kendim çalışıyorum. Özür dilerim. Bundan sonra dokuzda bırakırım."),
 ("anlatici", "", "Murat aşağı iniyor. Elif bekliyor."),
 ("mama", "En? Heb je geklaagd?", "Eee? Şikâyet ettin mi?"),
 ("papa", "Een beetje. En Can en Deniz hebben op zaterdag dansles.", "Biraz. Bir de Can ile Deniz cumartesi dans dersine gidiyor."),
 ("mama", "Wat?", "Ne?"),
 ("papa", "Ze is zo aardig. Ik kon geen nee zeggen.", "O kadar tatlı ki. Hayır diyemedim.")]},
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
