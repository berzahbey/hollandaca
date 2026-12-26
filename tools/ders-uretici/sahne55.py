# Sahne, hayal ve kalıplar: 300-304 (aşama 4).
import json, sys
H = {
300: {"de spijt": "Boş bir okul salonu. Sahnede sandalyeler toplanıyor. Geç kaldın.", "achteraf": "Geriye dönüp bakıyorsun. Şimdi her şey çok açık. O an değildi.", "de kans": "Bir kapı aralanıyor ve yavaşça kapanıyor. Sen hâlâ düşünüyorsun."},
301: {"het functioneringsgesprek": "Patronun odası. İki fincan kahve. Önünde bir kâğıt: geçen yılın hedefleri.", "de loonsverhoging": "Bir sonraki maaş bordrosunda rakam biraz daha büyük. Gülümsüyorsun.", "onderhandelen": "Masanın üstünde bir rakam. Sen biraz daha yükseğini söylüyorsun. Sessizlik."},
302: {"die": "Parmağınla birini gösteriyorsun: şu adam, hani hep anahtarını kaybeden.", "waar": "Bir binayı gösteriyorsun: işte orası, annemin çalıştığı yer.", "waarmee": "Elinde eski bir dolma kalem. Bütün mektuplarını bununla yazdın."},
303: {"de bezichtiging": "Yabancı bir evin koridoru. Ayakkabılarının üstünde mavi plastik galoşlar. Arkanda on kişi daha.", "een bod doen": "Telefonda bir rakam söylüyorsun. Kalbin hızlı atıyor.", "de sleutel krijgen": "Noterde bir masa. Bir tükenmez kalem. Sonra avucuna soğuk bir anahtar."},
304: {"grenzen stellen": "Kapının önünde bir sepet. Akşam dokuzda bütün telefonlar oraya giriyor.", "toegeven": "Çocuk üçüncü kez soruyor. Yorgunsun. Ağzından evet çıkıyor. Hemen pişmansın.", "het vertrouwen": "Kızın odasının kapısı kapalı. Kapıyı çalmıyorsun. Bekliyorsun."},
}
K = {
300: [("Had je me niet moeten bellen?", "Beni araman gerekmez miydi?"), ("Laat die kans niet lopen!", "O fırsatı kaçırma!"), ("Zullen we het de volgende keer anders doen?", "Bir dahaki sefere farklı yapalım mı?"), ("Volgend jaar ben ik er zeker bij.", "Seneye kesin orada olacağım."), ("Niet te lang twijfelen!", "Çok uzun tereddüt etme!"), ("Nee, ik had het niet kunnen weten.", "Hayır, bunu bilemezdim."), ("Ik had eerder weg moeten gaan.", "Daha erken çıkmalıydım."), ("Gelukkig heeft iemand het gefilmd!", "Neyse ki biri videoya çekmiş!")],
301: [("Welke doelen heb je voor volgend jaar?", "Gelecek yıl için hedeflerin neler?"), ("Vertel eens wat er goed ging!", "Neyin iyi gittiğini anlat!"), ("Zullen we een cursus voor je zoeken?", "Senin için bir kurs bulalım mı?"), ("Ik verwacht dat je meer verantwoordelijkheid neemt.", "Daha fazla sorumluluk almanı bekliyorum."), ("Niet meteen ja zeggen op het eerste bod!", "İlk teklife hemen evet deme!"), ("Nee, drie procent is te weinig voor mijn werk.", "Hayır, yüzde üç işim için çok az."), ("Ik had mijn argumenten niet goed voorbereid.", "Argümanlarımı iyi hazırlamamıştım."), ("Vijf procent en een cursus. Gelukt!", "Yüzde beş ve bir kurs. Oldu!")],
302: [("Wie is de man die naast Henk woont?", "Henk'in yanında oturan adam kim?"), ("Wijs het huis aan waar je vroeger woonde!", "Eskiden oturduğun evi göster!"), ("Zullen we naar het café gaan waar we elkaar ontmoetten?", "Tanıştığımız kafeye gidelim mi?"), ("Dat is het boek waarover ik je vertelde.", "Sana bahsettiğim kitap bu."), ("Niet de pen pakken waarmee papa altijd schrijft!", "Babanın hep yazdığı kalemi alma!"), ("Nee, dat is niet de vrouw met wie ik werk.", "Hayır, birlikte çalıştığım kadın o değil."), ("Ik was de naam vergeten van de juf die ik in groep drie had.", "Üçüncü sınıftaki öğretmenimin adını unutmuştum."), ("Degene die het eerst raadt, wint!", "İlk bilen kazanır!")],
303: [("Hoeveel is de vraagprijs?", "İstenen fiyat ne kadar?"), ("Bel de makelaar voor een bezichtiging!", "Bir gezme randevusu için emlakçıyı ara!"), ("Zullen we een bod doen?", "Teklif verelim mi?"), ("Er komen vast veel mensen kijken.", "Kesin çok insan bakmaya gelecek."), ("Niet meteen verliefd worden op het eerste huis!", "İlk eve hemen âşık olma!"), ("Nee, we kunnen niet zoveel overbieden.", "Hayır, o kadar fazla teklif veremeyiz."), ("We hadden eerst naar de bank moeten gaan.", "Önce bankaya gitmeliydik."), ("De bank zegt ja! We mogen lenen!", "Banka evet diyor! Kredi alabiliriz!")],
304: [("Hoeveel schermtijd krijgen jullie kinderen?", "Sizin çocuklar ne kadar ekran süresi alıyor?"), ("Leg je telefoon in de mand!", "Telefonunu sepete koy!"), ("Zullen we samen de regels maken?", "Kuralları birlikte koyalım mı?"), ("Ik verwacht dat je je aan de afspraak houdt.", "Anlaşmaya uymanı bekliyorum."), ("Niet toegeven als hij gaat huilen!", "Ağlamaya başlarsa pes etme!"), ("Nee, een regel is een regel. Ook in het weekend.", "Hayır, kural kuraldır. Hafta sonu da."), ("Ik had het gisteren al toegestaan. Dat was dom.", "Dün zaten izin vermiştim. Aptallıktı."), ("Ze heeft zich er een week aan gehouden. Knap!", "Bir hafta boyunca uydu. Aferin!")],
}
S = {
300: {"giris": "Deniz okulun yılsonu gösterisinde ilk kez tek başına şarkı söyleyecek. Murat söz verdi. Ama toplantı uzadı.",
      "satirlar": [
 ("anlatici", "", "Saat yedi buçuk. Okul salonu boşalıyor. Murat koşarak giriyor. Kravatı yamuk."),
 ("papa", "Is het al voorbij?", "Bitti mi?"),
 ("mama", "Tien minuten geleden.", "On dakika önce."),
 ("anlatici", "", "Deniz bir köşede duruyor. Babasına bakmıyor."),
 ("papa", "Deniz, het spijt me. De vergadering duurde te lang.", "Deniz, çok özür dilerim. Toplantı çok uzun sürdü."),
 ("deniz", "Je had het beloofd.", "Söz vermiştin."),
 ("papa", "Ik weet het. Ik had eerder weg moeten gaan.", "Biliyorum. Daha erken çıkmalıydım."),
 ("deniz", "Waarom deed je het dan niet?", "O zaman neden çıkmadın?"),
 ("anlatici", "", "Murat bir an susuyor. Gerçek cevap çirkin: patron oradaydı ve kalkmaya utandı."),
 ("papa", "Omdat ik dacht dat mijn werk belangrijker was. Dat was fout.", "Çünkü işimin daha önemli olduğunu düşündüm. Bu yanlıştı."),
 ("anlatici", "", "Eve dönüş yolu. Kimse konuşmuyor. Sonra Can telefonunu çıkarıyor."),
 ("can", "Ik heb het gefilmd. Wil je het zien?", "Ben videoya çektim. Görmek ister misin?"),
 ("anlatici", "", "Arka koltukta küçük bir ekran. Deniz'in sesi. İlk notada titrek, sonra güçlü."),
 ("papa", "Je zingt prachtig. Echt prachtig.", "Harika söylüyorsun. Gerçekten harika."),
 ("deniz", "Het tweede couplet ging fout.", "İkinci kıta yanlış gitti."),
 ("papa", "Dat hoorde ik niet. Ik hoorde alleen mijn dochter.", "Onu duymadım. Sadece kızımı duydum."),
 ("anlatici", "", "Ertesi sabah Murat'ın takviminde yeni bir kural var. Kırmızı harflerle: Perşembe akşamları toplantı yok."),
 ("papa", "Achteraf is alles makkelijk. Maar volgend jaar zit ik op de eerste rij.", "Geriye dönüp bakınca her şey kolay. Ama seneye ön sırada oturacağım.")]},
301: {"giris": "Murat'ın yıllık değerlendirme görüşmesi. Ekip lideri olalı bir yıl oldu. Bram ona bir şey söyledi: ilk teklife evet deme.",
      "satirlar": [
 ("baas", "Murat, ga zitten. Koffie?", "Murat, otur. Kahve?"),
 ("papa", "Graag.", "Memnuniyetle."),
 ("baas", "Je bent nu een jaar teamleider. Hoe vind je het zelf gaan?", "Bir yıldır ekip liderisin. Sence nasıl gidiyor?"),
 ("papa", "Goed. Het project bij de brug liep op tijd. Het team is tevreden. Maar ik moet beter leren delegeren.", "İyi. Köprü projesi zamanında bitti. Ekip memnun. Ama görev dağıtmayı daha iyi öğrenmem lazım."),
 ("baas", "Dat zie ik ook. Je doet nog te veel zelf.", "Ben de öyle görüyorum. Hâlâ çok şeyi kendin yapıyorsun."),
 ("anlatici", "", "Willem bir kâğıt çeviriyor. Bir rakam gösteriyor."),
 ("baas", "We willen je salaris met drie procent verhogen.", "Maaşını yüzde üç artırmak istiyoruz."),
 ("anlatici", "", "Murat'ın ağzı evet demek için açılıyor. Sonra Bram'ın sesi kafasında: ilk teklife asla."),
 ("papa", "Dank je. Maar ik had eigenlijk aan meer gedacht.", "Teşekkürler. Ama aslında daha fazlasını düşünüyordum."),
 ("baas", "O?", "Öyle mi?"),
 ("papa", "Ik heb er een team bij gekregen. En meer verantwoordelijkheid. Zes procent vind ik eerlijk.", "Bir ekip daha aldım. Ve daha fazla sorumluluk. Bence yüzde altı adil."),
 ("anlatici", "", "Uzun bir sessizlik. Willem kahvesini içiyor. Murat'ın avuçları terliyor."),
 ("baas", "Vijf. En we betalen een cursus leidinggeven voor je.", "Beş. Ve sana bir liderlik kursu ödüyoruz."),
 ("papa", "Afgesproken.", "Anlaştık."),
 ("anlatici", "", "Koridorda Bram bekliyor. Kaşlarını kaldırıyor."),
 ("meneer", "En?", "Ee?"),
 ("papa", "Vijf procent en een cursus. Ik bijna zei ja op drie.", "Yüzde beş ve bir kurs. Az kalsın üçe evet diyordum."),
 ("meneer", "'Ik zei bijna.' Werkwoord op de tweede plek, teamleider.", "'Az kalsın dedim', fiil ikinci sırada, ekip lideri.")]},
302: {"giris": "Yağmurlu bir pazar. Elektrik kesik. Aile mum ışığında bir oyun oynuyor: birini tarif et, kimse adını söyleme.",
      "satirlar": [
 ("can", "Ik begin! Het is iemand die altijd zijn sleutels kwijt is.", "Ben başlıyorum! Hep anahtarlarını kaybeden biri."),
 ("deniz", "Papa!", "Babam!"),
 ("papa", "Dat is niet eerlijk. Dat was één keer.", "Bu haksızlık. Bir kere oldu."),
 ("mama", "Elf keer. Ik heb geteld.", "On bir kere. Saydım."),
 ("deniz", "Mijn beurt. Het is iemand die een hond heeft die Max heet.", "Sıra bende. Max adında bir köpeği olan biri."),
 ("can", "Henk!", "Henk!"),
 ("mama", "Mijn beurt. Het is de vrouw met wie ik vorige week formulieren invulde.", "Sıra bende. Geçen hafta birlikte form doldurduğum kadın."),
 ("deniz", "Fatima.", "Fatima."),
 ("papa", "Nu ik. Het is de plek waar ik voor het eerst Nederlands hoorde.", "Şimdi ben. İlk kez Hollandaca duyduğum yer."),
 ("anlatici", "", "Herkes düşünüyor. Okul? Havaalanı? Belediye?"),
 ("papa", "Schiphol. Een man zei iets tegen mij en ik verstond er niets van.", "Schiphol. Bir adam bana bir şey söyledi ve hiçbir şey anlamadım."),
 ("mama", "Wat zei hij?", "Ne dedi?"),
 ("papa", "Dat weet ik nu pas. Hij zei: 'Meneer, u staat op mijn koffer.'", "Bunu ancak şimdi biliyorum. 'Beyefendi, valizimin üstünde duruyorsunuz' dedi."),
 ("anlatici", "", "Kahkahalar. Mum titriyor."),
 ("can", "Nog één! Het is iemand die ik het liefste heb, maar die ik niet mag zeggen.", "Bir tane daha! En çok sevdiğim ama adını söyleyemediğim biri."),
 ("deniz", "Dat is geen omschrijving, dat is een raadsel.", "Bu bir tarif değil, bilmece."),
 ("anlatici", "", "Can mama'nın kucağına tırmanıyor. Cevap belli."),
 ("anlatici", "", "Tam o an elektrik geliyor. Bütün ışıklar yanıyor. Herkes biraz hayal kırıklığında.")]},
303: {"giris": "Murat ve Elif ilk kez bir evi gezmeye gidiyor. Kiradaki evleri küçük, çocuklar büyüyor. Ama piyasa çılgın.",
      "satirlar": [
 ("anlatici", "", "Kapının önünde kuyruk. On iki çift. Herkesin elinde bir dosya."),
 ("papa", "Zijn al deze mensen voor hetzelfde huis?", "Bütün bu insanlar aynı ev için mi?"),
 ("meneer", "Welkom! Ik ben de makelaar. Schoenhoesjes aan, alstublieft. U heeft twintig minuten.", "Hoş geldiniz! Ben emlakçıyım. Lütfen galoşları giyin. Yirmi dakikanız var."),
 ("anlatici", "", "Mavi plastik galoşlar. Dar bir koridor. Elif hemen mutfağa gidiyor. Murat duvarlara vuruyor."),
 ("mama", "Murat, wat doe je?", "Murat, ne yapıyorsun?"),
 ("papa", "Ik ben ingenieur. Ik luister of de muur hol is.", "Ben mühendisim. Duvarın içi boş mu diye dinliyorum."),
 ("mama", "En?", "Ee?"),
 ("papa", "Hol. Maar de fundering is goed. Dat zie ik aan de scheuren. Er zijn geen scheuren.", "Boş. Ama temel sağlam. Çatlaklardan anlıyorum. Hiç çatlak yok."),
 ("anlatici", "", "Bahçe. Küçük ama güneşli. Bir elma ağacı. Elif bir süre ağaca bakıyor."),
 ("mama", "Hier kan Can voetballen. En ik kan tomaten planten.", "Burada Can futbol oynayabilir. Ben de domates ekebilirim."),
 ("papa", "Niet meteen verliefd worden. Henk zegt: nooit verliefd worden op het eerste huis.", "Hemen âşık olma. Henk diyor ki: ilk eve asla âşık olma."),
 ("mama", "Te laat.", "Çok geç."),
 ("anlatici", "", "Çıkışta emlakçı herkese bir kart veriyor."),
 ("meneer", "Biedingen tot vrijdag twaalf uur. De vraagprijs is een vanaf-prijs. Begrijpt u?", "Teklifler cuma öğlen on ikiye kadar. İstenen fiyat bir başlangıç fiyatı. Anlıyor musunuz?"),
 ("papa", "Een vanaf-prijs?", "Başlangıç fiyatı mı?"),
 ("meneer", "Iedereen biedt meer. Veel meer.", "Herkes daha fazla teklif veriyor. Çok daha fazla."),
 ("anlatici", "", "Arabada ikisi de sessiz. Sonra Elif hesap makinesini açıyor."),
 ("mama", "Morgen gaan we naar de bank. Eerst weten hoeveel we kunnen lenen. Daarna dromen.", "Yarın bankaya gidiyoruz. Önce ne kadar kredi alabileceğimizi bilelim. Sonra hayal kuralım.")]},
304: {"giris": "Deniz telefonunu gece odasında tutmak istiyor. Bütün arkadaşları tutuyormuş. Murat ve Elif bu konuda anlaşamıyor.",
      "satirlar": [
 ("deniz", "Iedereen in mijn klas mag zijn telefoon 's nachts houden. Iedereen!", "Sınıfımda herkes gece telefonunu tutabiliyor. Herkes!"),
 ("mama", "Iedereen? Ook Lotte?", "Herkes mi? Lotte de mi?"),
 ("deniz", "... Bijna iedereen.", "... Neredeyse herkes."),
 ("anlatici", "", "Deniz odasına gidiyor. Kapı biraz fazla sert kapanıyor."),
 ("papa", "Misschien kunnen we het één keer proberen.", "Belki bir kere deneyebiliriz."),
 ("mama", "Murat, gisteren heb je al toegegeven bij het ijsje. En eergisteren bij het gamen.", "Murat, dün zaten dondurmada pes ettin. Evvelsi gün de oyunda."),
 ("papa", "Ze keek zo verdrietig.", "O kadar üzgün bakıyordu ki."),
 ("mama", "Daarom doet ze het. Twaalf jaar heb ik voor de klas gestaan. Als je één keer toegeeft, vraagt het kind het elke dag.", "O yüzden yapıyor. On iki yıl sınıfın önünde durdum. Bir kere pes edersen, çocuk her gün ister."),
 ("anlatici", "", "Murat bir süre düşünüyor. Sonra bir fikir."),
 ("papa", "Wat als ze zelf mee mag denken over de regels?", "Peki kurallara kendisi de fikir verse?"),
 ("mama", "Dat is eigenlijk heel goed.", "Bu aslında çok iyi."),
 ("anlatici", "", "Akşam yemeği. Masada bir kâğıt ve bir kalem. Deniz şüpheli."),
 ("mama", "Jij mag de regels voor schermtijd mee maken. Maar daarna houden we ons er allemaal aan. Ook papa.", "Ekran süresi kurallarını sen de birlikte koyabilirsin. Ama sonra hepimiz uyacağız. Babam da."),
 ("deniz", "Ook papa? Dus papa mag niet meer om elf uur op zijn telefoon in bed?", "Babam da mı? Yani babam artık saat on birde yatakta telefona bakamaz mı?"),
 ("papa", "... Eh.", "... Iı."),
 ("anlatici", "", "Yeni kural kapının önündeki bir sepet. Akşam dokuzda bütün telefonlar oraya. Hepsi."),
 ("can", "En mijn tablet?", "Peki benim tabletim?"),
 ("mama", "Om zeven uur. Jij bent vijf.", "Saat yedide. Sen beş yaşındasın."),
 ("anlatici", "", "Bir hafta sonra. Saat dokuz. Sepette dört cihaz. Murat'ınki en son giriyor, iç çekerek.")]},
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
