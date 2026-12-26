# Sahne, hayal ve kalıplar: 280-284 (aşama 3).
import json, sys
H = {
280: {"de groepsapp": "Telefon titriyor. Bir daha. Bir daha. Otuz yeni mesaj, hepsi aynı gruptan.", "verwijderen": "Bir mesaja basılı tutuyorsun. Çöp kutusu. Ama herkes çoktan okudu.", "negeren": "Ekranda adın geçiyor. Kimse cevap vermiyor. Sessizlik."},
281: {"het dorp": "Toprak bir yol, bir cami minaresi, kahvenin önünde oturan yaşlılar. Horoz sesi.", "de geur": "Uçağın kapısı açılıyor. Sıcak hava, deniz ve kekik kokusu yüzüne çarpıyor.", "het vliegveld": "Çıkış kapısında kalabalık bir aile. Balonlar, çiçekler, gözyaşları."},
282: {"de stem": "Bir çocuk konuşuyor. Sesi birden kalınlaşıyor, sonra yine inceliyor. Herkes gülüyor.", "het puistje": "Aynada burnunun ucunda kırmızı bir nokta. Bugün de okul var.", "groeien": "Geçen yaz aldığın pantolon bileklerinde kalmış."},
283: {"de bioscoop": "Karanlık bir salon, kocaman bir perde, patlamış mısır kokusu. Işıklar yavaşça sönüyor.", "het kaartje": "Elinde bir bilet. Sıra yedi, koltuk on iki.", "de achtbaan": "Vagon yavaşça tepeye tırmanıyor. Tık, tık, tık. Sonra bir an sessizlik."},
284: {"vragen of": "Biri kapıdan başını uzatıyor ve soruyor. Sonra sen soruyu bir başkasına taşıyorsun.", "zeggen dat": "Kulağına bir şey fısıldanıyor. Sen de yanındakine fısıldıyorsun.", "willen weten": "Gözleri merakla parlıyor. Her şeyi bilmek istiyor."},
}
K = {
280: [("Heb je mijn berichtje gezien?", "Mesajımı gördün mü?"), ("Reageer even!", "Bir cevap ver!"), ("Zal ik je toevoegen aan de groep?", "Seni gruba ekleyeyim mi?"), ("Straks stuur ik je een berichtje.", "Birazdan sana mesaj atarım."), ("Niet iedereen negeren!", "Herkesi görmezden gelme!"), ("Nee, ik heb je niet verwijderd. Mijn telefoon was leeg.", "Hayır, seni silmedim. Telefonumun şarjı bitmişti."), ("Ik had het naar de verkeerde groep gestuurd.", "Yanlış gruba göndermiştim."), ("Iedereen reageert met een hartje!", "Herkes kalple cevap veriyor!")],
281: [("Wanneer gaan we naar Turkije?", "Türkiye'ye ne zaman gidiyoruz?"), ("Geef je oma een kus!", "Babaannene bir öpücük ver!"), ("Zullen we naar het strand gaan?", "Plaja gidelim mi?"), ("Deze zomer zien we de hele familie.", "Bu yaz bütün aileyi göreceğiz."), ("Niet te lang in de zon!", "Güneşte çok kalma!"), ("Nee, hij is geen oom. Hij is een neef van papa.", "Hayır, o amca değil. Babamın kuzeni."), ("Ik had mijn paspoort bijna vergeten.", "Pasaportumu neredeyse unutuyordum."), ("We zijn er! Het ruikt naar zee!", "Geldik! Deniz kokuyor!")],
282: [("Is dit normaal?", "Bu normal mi?"), ("Maak je geen zorgen!", "Endişelenme!"), ("Zullen we er even over praten?", "Biraz bunun hakkında konuşalım mı?"), ("Volgend jaar ben je vast groter dan ik.", "Seneye kesin benden uzun olursun."), ("Niet aan je puistje krabben!", "Sivilceni kaşıma!"), ("Nee, je bent niet raar. Je groeit.", "Hayır, tuhaf değilsin. Büyüyorsun."), ("Mijn stem sloeg over tijdens de spreekbeurt.", "Sunum sırasında sesim çatladı."), ("Ik ben vijf centimeter gegroeid!", "Beş santim uzadım!")],
283: [("Hoe laat begint de film?", "Film kaçta başlıyor?"), ("Koop de kaartjes online!", "Biletleri internetten al!"), ("Zullen we in de stad afspreken?", "Şehirde buluşalım mı?"), ("Zaterdag ga ik met Lotte naar de bioscoop.", "Cumartesi Lotte ile sinemaya gideceğim."), ("Niet na tien uur thuiskomen!", "Saat ondan sonra eve gelme!"), ("Nee, de film draait niet vandaag. Morgen.", "Hayır, film bugün oynamıyor. Yarın."), ("We waren naar de verkeerde zaal gegaan.", "Yanlış salona girmiştik."), ("Wat een goede film!", "Ne güzel bir filmdi!")],
284: [("Wat vroeg hij?", "Ne sordu?"), ("Vraag maar of ze mee wil!", "Gelmek isteyip istemediğini sor!"), ("Zal ik vragen wanneer het begint?", "Ne zaman başladığını sorayım mı?"), ("Ik zal zeggen dat je later komt.", "Geç geleceğini söylerim."), ("Zeg niet dat ik het verteld heb!", "Benim söylediğimi söyleme!"), ("Nee, ze zei niet dat ze boos was. Ze zei dat ze moe was.", "Hayır, kızgın olduğunu söylemedi. Yorgun olduğunu söyledi."), ("Ik had verkeerd begrepen wat hij vroeg.", "Ne sorduğunu yanlış anlamıştım."), ("Hij zei dat het goed was!", "İyi olduğunu söyledi!")],
}
S = {
280: {"giris": "Murat veli grubuna eklendi. Otuz veli, günde yüz mesaj. Murat mesajlaşmada pek iyi değil.",
      "satirlar": [
 ("papa", "Elif, wat betekent dit duimpje?", "Elif, bu başparmak ne demek?"),
 ("mama", "Dat je het gelezen hebt. Of dat je het goed vindt.", "Okuduğun anlamına geliyor. Ya da onayladığın."),
 ("anlatici", "", "Telefon titriyor. Okulun duyurusu: yarın okul gezisi, çocuklar saat sekizde okulda olsun."),
 ("papa", "Ik stuur een berichtje naar Elif. Dat ik Can morgen breng.", "Elif'e bir mesaj atıyorum. Yarın Can'ı ben götürürüm diye."),
 ("anlatici", "", "Murat yazıyor: Schat, ik breng Can morgen. Kus. Gönder. Sonra ekrana bakıyor. Yüzü bembeyaz."),
 ("papa", "O nee. Dat ging naar de groepsapp. Naar alle ouders.", "Olamaz. Bu veli grubuna gitti. Bütün velilere."),
 ("mama", "Verwijder het! Snel!", "Sil! Çabuk!"),
 ("papa", "Hoe?", "Nasıl?"),
 ("anlatici", "", "Çok geç. İlk cevap geliyor. Bir kalp. Sonra bir tane daha. Sonra bir mesaj."),
 ("deniz", "De moeder van Daan schrijft: Kus terug!", "Daan'ın annesi yazmış: Sana da öpücük!"),
 ("papa", "Wat moet ik doen?", "Ne yapmalıyım?"),
 ("mama", "Niets. Negeren. Morgen is het vergeten.", "Hiçbir şey. Görmezden gel. Yarın unutulur."),
 ("anlatici", "", "Ertesi sabah. Okul kapısı. Beş veli Murat'a el sallıyor ve gülümsüyor."),
 ("henk", "Murat! Ik zit ook in die groep. Als opa van niemand. Ik weet niet hoe.", "Murat! Ben de o gruptayım. Kimsenin dedesi olarak. Nasıl bilmiyorum."),
 ("papa", "Henk, help me. Hoe ga je uit een groep?", "Henk, yardım et. Bir gruptan nasıl çıkılır?"),
 ("henk", "Dat wil ik ook al drie maanden weten.", "Ben de üç aydır bunu öğrenmek istiyorum.")]},
281: {"giris": "Yaz tatili. Aile beş yıl sonra ilk kez Türkiye'ye gidiyor. Murat'ın anne babası köyde yaşıyor. Can köyü hiç hatırlamıyor.",
      "satirlar": [
 ("anlatici", "", "Uçağın kapısı açılıyor. Sıcak hava. Murat derin bir nefes alıyor."),
 ("papa", "Ruik je dat? De zee. En de bergen.", "Kokluyor musun? Deniz. Ve dağlar."),
 ("can", "Ik ruik alleen het vliegtuig.", "Ben sadece uçağı kokluyorum."),
 ("anlatici", "", "Havalimanının çıkışında koca bir kalabalık. Amcalar, halalar, kuzenler. Hepsi aynı anda konuşuyor."),
 ("deniz", "Wie zijn al die mensen?", "Bütün bu insanlar kim?"),
 ("papa", "Familie. Dat is mijn broer. Dat zijn je neven. En dat is de nicht van mijn moeder.", "Aile. Bu benim kardeşim. Bunlar kuzenlerin. Bu da annemin kuzeni."),
 ("can", "Hoeveel neven heb ik?", "Kaç kuzenim var?"),
 ("papa", "Ongeveer veertig.", "Aşağı yukarı kırk."),
 ("anlatici", "", "Köy. Toprak bir yol. Bir kapı açılıyor. Babaanne koşarak çıkıyor, Can'ı kucaklıyor, öpüyor, bir daha öpüyor."),
 ("can", "Papa, wat zegt ze?", "Baba, ne diyor?"),
 ("papa", "Ze zegt dat je veel te mager bent. En dat ze gaat koken.", "Çok zayıf olduğunu söylüyor. Ve yemek yapacağını."),
 ("anlatici", "", "Akşam. Bahçede uzun bir masa. Otuz kişi. Dede Murat'ın omzuna elini koyuyor, bir şey söylüyor. Murat'ın gözleri doluyor."),
 ("deniz", "Wat zei opa?", "Dede ne dedi?"),
 ("papa", "Hij zei dat hij trots is. En dat de kippen nog steeds wegrennen als ik de deur opendoe.", "Gurur duyduğunu söyledi. Ve ben kapıyı açınca tavukların hâlâ kaçtığını."),
 ("anlatici", "", "İki hafta sonra. Dönüş. Uçakta Can pencereden bakıyor."),
 ("can", "Ik heb heimwee.", "Özledim."),
 ("mama", "Naar Nederland?", "Hollanda'yı mı?"),
 ("can", "Nee. Naar het dorp. En naar de kippen.", "Hayır. Köyü. Ve tavukları.")]},
282: {"giris": "Deniz son zamanlarda çok değişti. Sesi, boyu, ruh hali. Bir akşam babasına bir şey sormak istiyor ama nasıl soracağını bilmiyor.",
      "satirlar": [
 ("deniz", "Papa... is het normaal dat ik soms zo boos ben? Zonder reden?", "Baba... bazen sebepsiz yere bu kadar kızgın olmam normal mi?"),
 ("papa", "Eh... dat moet je aan mama vragen.", "Iı... bunu annene sormalısın."),
 ("deniz", "Ik vraag het aan jou.", "Sana soruyorum."),
 ("anlatici", "", "Murat telefonunu bırakıyor. Kızına bakıyor. Gerçekten bakıyor."),
 ("papa", "Ja. Het is normaal. Je groeit. Je lichaam verandert. Je hoofd ook.", "Evet. Normal. Büyüyorsun. Vücudun değişiyor. Kafan da."),
 ("deniz", "En dit puistje? Iedereen kijkt ernaar.", "Peki bu sivilce? Herkes ona bakıyor."),
 ("papa", "Niemand kijkt ernaar. Iedereen denkt alleen aan zijn eigen puistje.", "Kimse ona bakmıyor. Herkes sadece kendi sivilcesini düşünüyor."),
 ("deniz", "Had jij dat ook?", "Sende de var mıydı?"),
 ("papa", "Ik had er twintig. Tegelijk. En mijn stem sloeg over toen ik voor de klas moest zingen.", "Yirmi taneydi. Aynı anda. Ve sınıfın önünde şarkı söylerken sesim çatladı."),
 ("anlatici", "", "Deniz gülüyor. Uzun zamandır ilk kez."),
 ("deniz", "Wat zong je?", "Ne söyledin?"),
 ("papa", "Het volkslied. Iedereen lachte. Zelfs de juf.", "İstiklal Marşı. Herkes güldü. Öğretmen bile."),
 ("deniz", "Dat is erger dan een puistje.", "Bu bir sivilceden daha kötü."),
 ("papa", "Veel erger. Dus maak je geen zorgen.", "Çok daha kötü. O yüzden endişelenme."),
 ("anlatici", "", "Elif kapıda duruyor. Dinlemiş. Gülümsüyor."),
 ("mama", "Zie je? Je kunt het wel.", "Gördün mü? Yapabiliyorsun."),
 ("papa", "Wat?", "Neyi?"),
 ("mama", "Praten. Over belangrijke dingen.", "Konuşmayı. Önemli şeyler hakkında.")]},
283: {"giris": "Deniz ve Lotte ilk kez yetişkin olmadan sinemaya gidecek. Elif izin verdi. Murat izin verdi. Ama Murat çok endişeli.",
      "satirlar": [
 ("deniz", "Papa, we gaan om zeven uur. De film duurt twee uur. Om half tien zijn we thuis.", "Baba, yedide gidiyoruz. Film iki saat. Dokuz buçukta evdeyiz."),
 ("papa", "Heb je je telefoon? Opgeladen?", "Telefonun yanında mı? Şarjlı mı?"),
 ("deniz", "Ja.", "Evet."),
 ("papa", "Kaartjes?", "Biletler?"),
 ("deniz", "Online gekocht. Rij zeven.", "İnternetten aldık. Yedinci sıra."),
 ("anlatici", "", "Kızlar gidiyor. On dakika sonra Murat montunu giyiyor."),
 ("mama", "Waar ga jij heen?", "Sen nereye gidiyorsun?"),
 ("papa", "Naar de bioscoop. Toevallig. Dezelfde film.", "Sinemaya. Tesadüfen. Aynı film."),
 ("mama", "Murat.", "Murat."),
 ("papa", "Ik ga achteraan zitten. Ze zien me niet.", "En arkaya otururum. Beni görmezler."),
 ("anlatici", "", "Sinema. Karanlık. Murat en arka sırada. Önünde iki baş, yedinci sırada. Sonra film başlıyor. Korku filmi."),
 ("anlatici", "", "Bir sahne. Bir çığlık. Salon zıplıyor. En yüksek çığlık en arka sıradan geliyor."),
 ("deniz", "Lotte. Dat was... mijn vader.", "Lotte. O... babamdı."),
 ("anlatici", "", "Işıklar yanıyor. Herkes arkaya dönüp bakıyor. Murat elindeki patlamış mısırı yere düşürmüş."),
 ("sanne", "Hoi meneer.", "Merhaba amca."),
 ("papa", "Hoi meiden. Wat een toeval.", "Merhaba kızlar. Ne tesadüf."),
 ("deniz", "Volgende keer gaan we naar een film voor kinderen. Dan mag jij mee.", "Bir dahaki sefere çocuk filmine gideriz. O zaman sen de gelebilirsin."),
 ("papa", "Goed idee. Die was veel te eng.", "İyi fikir. Bu çok korkunçtu.")]},
284: {"giris": "Pazar öğleden sonra. Anneanne telefonda. Herkes başka bir odada. Haberler kulaktan kulağa yayılıyor ve her seferinde biraz değişiyor.",
      "satirlar": [
 ("mama", "Can! Oma vraagt of jullie zondag komen eten.", "Can! Anneanne pazar yemeğe gelip gelmeyeceğimizi soruyor."),
 ("can", "Deniz! Mama zegt dat oma vraagt of we zondag komen.", "Deniz! Annem anneannenin pazar gelip gelmeyeceğimizi sorduğunu söylüyor."),
 ("deniz", "Papa! Can zegt dat oma wil weten of we komen. Wanneer weet ik niet.", "Baba! Can anneannenin gelip gelmeyeceğimizi bilmek istediğini söylüyor. Ne zaman bilmiyorum."),
 ("papa", "Elif! Deniz zegt dat oma vraagt wanneer we komen.", "Elif! Deniz anneannenin ne zaman geleceğimizi sorduğunu söylüyor."),
 ("mama", "Nee! Ze vroeg óf we komen. Zondag.", "Hayır! Gelip gelmeyeceğimizi sordu. Pazar."),
 ("anlatici", "", "Murat bahçede Henk'e rastlıyor."),
 ("henk", "Wat is er aan de hand? Ik hoorde jullie roepen.", "Ne oluyor? Bağırdığınızı duydum."),
 ("papa", "Mijn schoonmoeder vraagt of we zondag komen.", "Kayınvalidem pazar gelip gelmeyeceğimizi soruyor."),
 ("henk", "Zeg maar dat jullie komen. En vraag of ik mee mag. Ik heb gehoord dat ze heel goed kookt.", "Geldiğinizi söyle. Ve benim de gelip gelemeyeceğimi sor. Çok iyi yemek yaptığını duydum."),
 ("anlatici", "", "Murat içeri dönüyor."),
 ("papa", "Elif, Henk vraagt of hij zondag mee mag.", "Elif, Henk pazar gelip gelemeyeceğini soruyor."),
 ("mama", "Oma, Murat zegt dat Henk vraagt of hij mee mag.", "Anne, Murat Henk'in de gelip gelemeyeceğini sorduğunu söylüyor."),
 ("anlatici", "", "Telefondan kısa bir sessizlik. Sonra anneannenin sesi."),
 ("oma", "Zeg maar dat hij welkom is. En vraag wat hij niet lust.", "Hoş geldiğini söyle. Ve neyi sevmediğini sor."),
 ("mama", "Murat, vraag Henk wat hij niet lust.", "Murat, Henk'e neyi sevmediğini sor."),
 ("papa", "Henk! Oma wil weten wat je niet lust!", "Henk! Anneanne neyi sevmediğini bilmek istiyor!"),
 ("henk", "Zeg maar dat ik alles lust. Behalve een leeg bord.", "Her şeyi sevdiğimi söyle. Boş tabak hariç.")]},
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
