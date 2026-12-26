# Sahne, hayal ve kalıplar: 290-293 (aşama 3).
import json, sys
H = {
290: {"knikken": "Biri hiçbir şey söylemeden başını yavaşça sallıyor. Evet.", "de schouders ophalen": "Omuzlar kalkıyor, eller iki yana açılıyor. Bilmem.", "knipogen": "Masanın öbür ucundan biri sana göz kırpıyor. Aranızda bir sır."},
291: {"vergeven": "İki el birbirini tutuyor. Bir omuz gevşiyor. Geçti.", "per ongeluk": "Bir kâğıt yırtılıyor. Senin elinde. Hiç istemeden.", "het spijt me": "Biri gözlerini yere indiriyor ve sessizce söylüyor: özür dilerim."},
292: {"privé": "Kilitli bir defter. Anahtarı sadece sende.", "de volger": "Ekranda bir sayı: kırk iki. Kim bunlar? Hepsini tanıyor musun?", "toestemming vragen": "Biri telefonunu kaldırmadan önce soruyor: fotoğrafını paylaşabilir miyim?"},
293: {"de stress": "Masada kitap yığınları. Saat gece yarısı. Kalbin hızlı atıyor.", "overhoren": "Biri kitabı tutuyor, soru soruyor. Sen gözlerini kapatıp hatırlamaya çalışıyorsun.", "samenvatten": "Koca bir bölüm. Sen onu on satıra sığdırıyorsun. Fosforlu kalemle."},
}
K = {
290: [("Wat betekent dit gebaar?", "Bu hareket ne demek?"), ("Steek je duim op als het goed is!", "İyiyse başparmağını kaldır!"), ("Zal ik het je voordoen?", "Sana göstereyim mi?"), ("Ik denk dat hij ja bedoelt.", "Bence evet demek istiyor."), ("Niet met je vinger wijzen!", "Parmağınla işaret etme!"), ("Nee, hier betekent je hoofd omhoog geen nee.", "Hayır, burada başını kaldırmak hayır demek değil."), ("Ik had zijn knipoog niet gezien.", "Göz kırpmasını görmemiştim."), ("Hij knikt! Het is goed!", "Başını sallıyor! Tamam!")],
291: [("Deed je het expres?", "Bilerek mi yaptın?"), ("Bied je excuses aan!", "Özür dile!"), ("Zullen we het goedmaken?", "Barışalım mı?"), ("Morgen spelen we weer samen.", "Yarın yine birlikte oynayacağız."), ("Niet zo lang boos blijven!", "Bu kadar uzun kızgın kalma!"), ("Nee, het was niet expres. Het was per ongeluk.", "Hayır, bilerek değildi. Kazaydı."), ("Het spijt me dat ik zo boos werd.", "Bu kadar kızdığım için üzgünüm."), ("Ik vergeef je.", "Seni affediyorum.")],
292: [("Is je account privé?", "Hesabın gizli mi?"), ("Vraag eerst toestemming!", "Önce izin iste!"), ("Zal ik die foto weghalen?", "O fotoğrafı kaldırayım mı?"), ("Op mijn twaalfde krijg ik een account.", "On iki yaşımda hesabım olacak."), ("Deel je wachtwoord met niemand!", "Şifreni kimseyle paylaşma!"), ("Nee, een vreemde is geen vriend.", "Hayır, bir yabancı arkadaş değildir."), ("Ik had een foto gedeeld zonder te vragen.", "Sormadan bir fotoğraf paylaşmıştım."), ("Goed gedaan! Je hebt het meteen verteld!", "Aferin! Hemen söyledin!")],
293: [("Hoeveel proefwerken heb je?", "Kaç sınavın var?"), ("Begin op tijd!", "Zamanında başla!"), ("Zal ik je overhoren?", "Seni sınayayım mı?"), ("Morgen leer ik hoofdstuk drie.", "Yarın üçüncü bölümü çalışacağım."), ("Niet alles uitstellen!", "Her şeyi erteleme!"), ("Nee, één nacht leren is niet genoeg.", "Hayır, bir gece çalışmak yetmez."), ("Ik had alles tot het laatste moment uitgesteld.", "Her şeyi son ana kadar ertelemiştim."), ("Voor alles een voldoende!", "Hepsinden geçer not!")],
}
S = {
290: {"giris": "Yusuf'un babası Karim Henk'e bir şey soruyor. Henk başını sallıyor. Karim yanlış anlıyor. Deniz arada çevirmen.",
      "satirlar": [
 ("meneer", "Henk, mag ik je ladder lenen?", "Henk, merdiveni ödünç alabilir miyim?"),
 ("anlatici", "", "Henk başını sallıyor. Evet. Karim omuzlarını düşürüyor ve gitmeye dönüyor."),
 ("henk", "Karim? Waar ga je heen? Ik zei ja.", "Karim? Nereye gidiyorsun? Evet dedim."),
 ("meneer", "Je knikte. Bij ons in Marokko betekent dat ook ja. Maar je keek zo streng.", "Başını salladın. Bizde Fas'ta da evet demek. Ama çok sert baktın."),
 ("henk", "Zo kijk ik altijd.", "Ben hep böyle bakarım."),
 ("anlatici", "", "Deniz bahçeden geliyor. Gülüyor."),
 ("deniz", "Bij ons is het nog moeilijker. Papa doet zijn hoofd omhoog en zegt 'tsk'. Dat betekent nee.", "Bizde daha da zor. Babam başını kaldırıp cık diyor. Bu hayır demek."),
 ("henk", "Omhoog is nee? Dan heb ik Murat al vijf jaar verkeerd begrepen.", "Yukarı hayır mı? O zaman beş yıldır Murat'ı yanlış anlıyorum."),
 ("anlatici", "", "Murat bahçe kapısında beliriyor."),
 ("henk", "Murat, wil je een biertje?", "Murat, bira ister misin?"),
 ("anlatici", "", "Murat başını kaldırıp cık diyor."),
 ("henk", "Zie je? Ik dacht altijd dat hij ja zei. Ik heb vijf jaar lang bier voor hem gekocht.", "Gördün mü? Hep evet dediğini sanıyordum. Beş yıl boyunca ona bira aldım."),
 ("papa", "Dus dáárom staat er altijd bier in je koelkast.", "Demek o yüzden buzdolabında hep bira var."),
 ("anlatici", "", "Herkes gülüyor. Henk başparmağını kaldırıyor."),
 ("henk", "Duim omhoog. Dat begrijpt iedereen.", "Başparmak yukarı. Bunu herkes anlar."),
 ("meneer", "Bij ons ook. En de ladder?", "Bizde de. Ya merdiven?"),
 ("henk", "Ja. Met woorden. Ja.", "Evet. Kelimelerle. Evet.")]},
291: {"giris": "Can ve Yusuf birlikte resim yapıyor. Can yanlışlıkla Yusuf'un resmini yırtıyor. Yusuf ağlayarak eve koşuyor.",
      "satirlar": [
 ("can", "Het was per ongeluk! Echt!", "Kazaydı! Gerçekten!"),
 ("mama", "Dat weet ik. Maar Yusuf is verdrietig. Wat ga je doen?", "Biliyorum. Ama Yusuf üzgün. Ne yapacaksın?"),
 ("can", "Niks. Het was niet mijn schuld. Hij trok ook.", "Hiçbir şey. Benim suçum değildi. O da çekti."),
 ("mama", "Misschien was het niet alleen jouw schuld. Maar zijn tekening is kapot.", "Belki sadece senin suçun değildi. Ama onun resmi yırtıldı."),
 ("anlatici", "", "Can bir süre düşünüyor. Sonra boş bir kâğıt alıyor. Bir saat boyunca çiziyor."),
 ("anlatici", "", "Akşam. Can Yusuf'un kapısını çalıyor. Elinde bir resim. Bir futbol sahası, iki çocuk, bir top."),
 ("can", "Het spijt me. Ik heb een nieuwe tekening gemaakt. Voor jou.", "Özür dilerim. Yeni bir resim yaptım. Senin için."),
 ("anlatici", "", "Yusuf resme bakıyor. İki çocuğun formalarında isimler yazıyor: Can ve Yusuf."),
 ("can", "Dat zijn wij. In hetzelfde team.", "Bunlar biziz. Aynı takımda."),
 ("anlatici", "", "Yusuf bir şey söylemiyor. Sonra elini uzatıyor."),
 ("can", "Vergeef je me?", "Beni affediyor musun?"),
 ("anlatici", "", "Yusuf başını sallıyor. Sonra kısa bir Hollandaca cümle, çok dikkatle söylüyor."),
 ("can", "Hij zei: morgen voetballen. Dat is goed, toch?", "Dedi ki: yarın futbol. Bu iyi, değil mi?"),
 ("mama", "Dat is heel goed.", "Bu çok iyi."),
 ("can", "Mama, ik heb het goedgemaakt. Krijg ik nu een ijsje?", "Anne, barıştım. Şimdi dondurma alabilir miyim?"),
 ("mama", "Je krijgt een knuffel.", "Sarılma alırsın.")]},
292: {"giris": "Lotte'nin ablası Noor ilk sosyal medya hesabını açtı. Bir gün yabancı biri ona mesaj atıyor. Deniz o sırada Lotte'lerde.",
      "satirlar": [
 ("mevrouw", "Kijk. Iemand stuurt me een berichtje. Ik ken hem niet.", "Bak. Biri bana mesaj atıyor. Onu tanımıyorum."),
 ("sanne", "Wat schrijft hij?", "Ne yazıyor?"),
 ("mevrouw", "Hij zegt dat ik mooi ben. En hij vraagt waar ik woon.", "Güzel olduğumu söylüyor. Ve nerede oturduğumu soruyor."),
 ("deniz", "Niet antwoorden! Dat zei de juf. Nooit je adres geven.", "Cevap verme! Öğretmen söyledi. Asla adresini verme."),
 ("anlatici", "", "Noor telefonu bırakıyor. Biraz korkmuş."),
 ("mevrouw", "Wat moet ik doen?", "Ne yapmalıyım?"),
 ("sanne", "Het aan mama vertellen. Meteen.", "Anneme söyle. Hemen."),
 ("anlatici", "", "Lotte'nin annesi mesajı okuyor. Yüzü ciddileşiyor. Kişiyi engelliyor ve bildiriyor."),
 ("mevrouw", "Ben je boos?", "Kızgın mısın?"),
 ("anlatici", "", "Anne Noor'a sarılıyor."),
 ("deniz", "Ze zegt dat ze trots is. Omdat Noor het meteen verteld heeft.", "Gurur duyduğunu söylüyor. Çünkü Noor hemen söyledi."),
 ("anlatici", "", "Sonra birlikte Noor'un hesabını gizliye alıyorlar. Sadece tanıdıklar görebilir."),
 ("sanne", "Deniz, wanneer krijg jij een account?", "Deniz, senin ne zaman hesabın olacak?"),
 ("deniz", "Op mijn twaalfde. Dat zei mama.", "On iki yaşımda. Annem öyle dedi."),
 ("sanne", "Dat is nog drie jaar.", "Daha üç yıl var."),
 ("deniz", "Na vandaag vind ik dat niet erg.", "Bugünden sonra bunu dert etmiyorum.")]},
293: {"giris": "Noor'un bir haftada üç sınavı var. Her şeyi son ana bıraktı. Lotte ve Deniz yardım etmeye karar veriyor.",
      "satirlar": [
 ("mevrouw", "Ik heb drie proefwerken. Morgen geschiedenis. En ik heb niks geleerd.", "Üç sınavım var. Yarın tarih. Ve hiçbir şey çalışmadım."),
 ("sanne", "Waarom niet?", "Neden?"),
 ("mevrouw", "Ik dacht: ik heb nog tijd. En toen was het donderdag.", "Daha vaktim var sandım. Sonra perşembe oldu."),
 ("deniz", "Wij helpen je. Wij overhoren je.", "Biz sana yardım ederiz. Seni sınarız."),
 ("anlatici", "", "Noor her bölümü on satıra özetliyor. Deniz soru soruyor. Lotte saati tutuyor."),
 ("deniz", "Wanneer leefden de Romeinen in Nederland?", "Romalılar Hollanda'da ne zaman yaşadı?"),
 ("mevrouw", "Eh... in de middeleeuwen?", "Iı... Orta Çağ'da mı?"),
 ("deniz", "Nee. Tweeduizend jaar geleden. Mijn broertje weet dat.", "Hayır. İki bin yıl önce. Küçük kardeşim bile biliyor."),
 ("anlatici", "", "Bir saat. İki saat. Noor'un yanıtları giderek doğru oluyor."),
 ("sanne", "Laatste vraag. Wat is een ridder?", "Son soru. Şövalye nedir?"),
 ("mevrouw", "Een man in een harnas van dertig kilo. Die niet kon lopen.", "Otuz kiloluk zırhlı bir adam. Yürüyemeyen."),
 ("deniz", "Goed genoeg.", "Yeterince iyi."),
 ("anlatici", "", "Bir hafta sonra. Noor eve geliyor. Üç kâğıt sallıyor."),
 ("mevrouw", "Drie voldoendes! Een zeven voor geschiedenis!", "Üçü de geçer! Tarihten yedi!"),
 ("sanne", "Dankzij ons.", "Bizim sayemizde."),
 ("mevrouw", "Dankzij jullie. En volgende keer begin ik eerder. Echt.", "Sizin sayenizde. Ve bir dahaki sefere daha erken başlayacağım. Gerçekten."),
 ("deniz", "Dat zeg je nu.", "Şimdi öyle diyorsun.")]},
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
