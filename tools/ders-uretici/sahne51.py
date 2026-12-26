# Sahne, hayal ve kalıplar: 285-289 (aşama 3).
import json, sys
H = {
285: {"de stage": "Beyaz bir önlük, boynunda bir isim kartı. İlk gün, koridorda kaybolmuş gibisin.", "het diploma": "Bir sahne, bir el sıkışma, bir rulo kâğıt. Ailen en arka sırada ayağa kalkıyor.", "de droom": "Gözlerini kapatıyorsun. On yıl sonrasını görüyorsun. Gülümsüyorsun."},
286: {"de voedselbank": "Raflar dolusu konserve, makarna, süt kutuları. Bir kuyruk ve sıcak bir gülümseme.", "de vrijwilliger": "Turuncu bir yelek. Para almıyor. Ama gözleri parlıyor.", "het verzorgingshuis": "Uzun bir koridor, çiçekli perdeler, bir köşede piyano. Yaşlı biri el sallıyor."},
287: {"afval scheiden": "Mutfakta üç kova yan yana. Bir şişe elinde, bir an duraksıyorsun: hangisi?", "de glasbak": "Bir şişeyi deliğe atıyorsun. Bir an sessizlik. Sonra şangırtı.", "het gft": "Muz kabukları, elma çekirdekleri, kahve telvesi. Yeşil bir kutuda."},
288: {"juichen": "Top filelere giriyor. Bütün sokak aynı anda zıplıyor ve bağırıyor.", "de straat versieren": "Evden eve gerilmiş turuncu bayraklar. Turuncu balonlar. Turuncu bir sokak.", "de penalty": "Beyaz bir nokta. Bir oyuncu, bir kaleci. Bütün stadyum nefesini tutuyor."},
289: {"het compliment": "Biri omzuna dokunuyor ve gülümsüyor: bunu çok iyi yaptın. İçin ısınıyor.", "de kritiek": "Biri raporunu masaya koyuyor ve kırmızı kalemle çizilmiş satırları gösteriyor.", "gekwetst": "Bir söz. Küçük bir söz. Ama göğsünde bir şey sızlıyor."},
}
K = {
285: [("Wat wil je later worden?", "Büyüyünce ne olmak istiyorsun?"), ("Volg je droom!", "Hayalinin peşinden git!"), ("Zal ik je helpen met je stage zoeken?", "Staj aramana yardım edeyim mi?"), ("Na de zomer begint mijn opleiding.", "Yazdan sonra eğitimim başlıyor."), ("Niet te snel opgeven!", "Çok çabuk vazgeçme!"), ("Nee, een verpleger is geen dokter. Maar net zo belangrijk.", "Hayır, hemşire doktor değil. Ama aynı derecede önemli."), ("Ik had de verkeerde opleiding gekozen.", "Yanlış bölümü seçmiştim."), ("Geslaagd! Ik heb mijn diploma!", "Başardım! Diplomamı aldım!")],
286: [("Wat voor vrijwilligerswerk doe je?", "Ne tür gönüllü iş yapıyorsun?"), ("Doe mee met het inzamelen!", "Toplama kampanyasına katıl!"), ("Zullen we oma Jansen in het verzorgingshuis bezoeken?", "Huzurevindeki Jansen nineyi ziyaret edelim mi?"), ("Zaterdag help ik bij de voedselbank.", "Cumartesi gıda bankasında yardım edeceğim."), ("Niet alleen aan jezelf denken!", "Sadece kendini düşünme!"), ("Nee, vrijwilligers krijgen geen loon.", "Hayır, gönüllüler maaş almaz."), ("Ik had gedacht dat het saai zou zijn.", "Sıkıcı olacağını sanmıştım."), ("We hebben vijfhonderd euro ingezameld!", "Beş yüz avro topladık!")],
287: [("Waar gaat dit in?", "Bu nereye gidiyor?"), ("Scheid je afval!", "Çöplerini ayır!"), ("Zullen we de flessen naar de glasbak brengen?", "Şişeleri cam kumbarasına götürelim mi?"), ("Morgen komt de vuilniswagen.", "Yarın çöp kamyonu gelecek."), ("Geen plastic in de groene bak!", "Yeşil kutuya plastik atma!"), ("Nee, een pizzadoos is geen papier als hij vet is.", "Hayır, yağlıysa pizza kutusu kâğıt sayılmaz."), ("Ik had alles in één zak gegooid.", "Her şeyi tek bir torbaya atmıştım."), ("Goed gescheiden! Het milieu is blij!", "İyi ayrıldı! Çevre mutlu!")],
288: [("Voor wie ben jij?", "Sen kimi tutuyorsun?"), ("Kom op, Oranje!", "Hadi, {Oranje}!"), ("Zullen we de straat versieren?", "Sokağı süsleyelim mi?"), ("Vanavond speelt Nederland tegen Turkije.", "Bu akşam Hollanda Türkiye'ye karşı oynuyor."), ("Niet schreeuwen tegen de scheidsrechter!", "Hakeme bağırma!"), ("Nee, dat was geen penalty!", "Hayır, o penaltı değildi!"), ("Ik had het verkeerde shirt aangetrokken.", "Yanlış formayı giymiştim."), ("Goal! Iedereen juicht!", "Gol! Herkes sevinçten bağırıyor!")],
289: [("Mag ik je een tip geven?", "Sana bir tavsiye verebilir miyim?"), ("Zeg het eerlijk, maar beleefd!", "Dürüstçe söyle, ama kibarca!"), ("Zal ik je een compliment geven?", "Sana bir iltifat edeyim mi?"), ("Volgende keer doe ik het beter.", "Bir dahaki sefere daha iyi yapacağım."), ("Niet alles meteen persoonlijk nemen!", "Her şeyi hemen kişisel alma!"), ("Nee, het is geen kritiek. Het is een tip.", "Hayır, bu eleştiri değil. Bu bir tavsiye."), ("Ik was gekwetst door wat hij zei.", "Söylediği şeye kırılmıştım."), ("Wat een mooi compliment! Dank je!", "Ne güzel bir iltifat! Teşekkürler!")],
}
S = {
285: {"giris": "Ece'nin kuzeni Emre on üç yaşında. Hemşire olmak istiyor. Bir hafta hastanede staj yaptı. Akşam yemeğinde anlatıyor. Aile şaşkın.",
      "satirlar": [
 ("meneer", "Ik wil verpleger worden.", "Ben hemşire olmak istiyorum."),
 ("papa", "Verpleger? Waarom geen dokter?", "Hemşire mi? Neden doktor değil?"),
 ("meneer", "Omdat de verplegers bij de patiënten blijven. De dokter komt vijf minuten. De verpleger blijft de hele nacht.", "Çünkü hemşireler hastaların yanında kalıyor. Doktor beş dakika geliyor. Hemşire bütün gece kalıyor."),
 ("anlatici", "", "Masa susuyor. Elif başını sallıyor."),
 ("mama", "Dat is een mooie reden.", "Bu çok güzel bir sebep."),
 ("deniz", "Mama, wat was jij in Turkije?", "Anne, sen Türkiye'de neydin?"),
 ("mama", "Lerares. Basisschool. Twaalf jaar lang.", "Öğretmen. İlkokul. On iki yıl boyunca."),
 ("deniz", "En waarom ben je hier geen lerares?", "Peki neden burada öğretmen değilsin?"),
 ("mama", "Mijn diploma telt hier niet helemaal. Ik moet een opleiding doen. En mijn Nederlands moet beter.", "Diplomam burada tam geçerli değil. Bir eğitim almam lazım. Ve Hollandacamın daha iyi olması lazım."),
 ("can", "Je Nederlands is goed! Je zegt altijd: ruim je kamer op.", "Hollandacan iyi! Hep diyorsun ki: odanı topla."),
 ("anlatici", "", "Herkes gülüyor. Elif bir an düşünüyor."),
 ("mama", "Weet je wat? Ik ga het doen. Volgend jaar begin ik met de opleiding.", "Biliyor musunuz? Yapacağım. Seneye eğitime başlıyorum."),
 ("papa", "Echt?", "Gerçekten mi?"),
 ("mama", "Als Emre zijn droom volgt, kan ik het ook.", "Emre hayalinin peşinden gidiyorsa, ben de gidebilirim."),
 ("meneer", "Dan worden we allebei iets nieuws.", "O zaman ikimiz de yeni bir şey olacağız."),
 ("deniz", "En ik word wetenschapper. Dat weet iedereen al.", "Ben de bilim insanı olacağım. Bunu zaten herkes biliyor.")]},
286: {"giris": "Elif cumartesileri gıda bankasında gönüllü çalışıyor. Bu hafta Deniz ve Can da yardıma geliyor. Henk de oradaki gönüllülerden biri.",
      "satirlar": [
 ("mama", "Hier pakken we de tassen in. Voor gezinnen die niet genoeg geld hebben.", "Burada torbaları dolduruyoruz. Yeterince parası olmayan aileler için."),
 ("can", "Krijgen ze alles gratis?", "Her şeyi bedava mı alıyorlar?"),
 ("mama", "Ja. Supermarkten en mensen geven eten. Wij verdelen het.", "Evet. Marketler ve insanlar yiyecek veriyor. Biz dağıtıyoruz."),
 ("anlatici", "", "Bir köşede Henk. Turuncu bir yelek. Konserveleri raflara diziyor."),
 ("deniz", "Henk! Werk jij hier ook?", "Henk! Sen de mi burada çalışıyorsun?"),
 ("henk", "Al drie jaar. Elke zaterdag. Ik krijg geen geld. Maar wel koffie.", "Üç yıldır. Her cumartesi. Para almıyorum. Ama kahve var."),
 ("anlatici", "", "Kapı açılıyor. Bir kadın ve küçük bir kız içeri giriyor. Kız utangaç. Can'a bakıyor."),
 ("can", "Hoi. Ik ben Can. Wil je een appel?", "Merhaba. Ben Can. Elma ister misin?"),
 ("anlatici", "", "Kız elmayı alıyor. Küçük bir gülümseme."),
 ("anlatici", "", "Öğleden sonra. Son torba da dolduruldu. Deniz yorgun ama mutlu."),
 ("deniz", "Ik had gedacht dat het saai zou zijn.", "Sıkıcı olacağını sanmıştım."),
 ("mama", "En?", "Ee?"),
 ("deniz", "Het was het fijnste wat ik deze week heb gedaan. Mag ik volgende week weer?", "Bu hafta yaptığım en güzel şeydi. Gelecek hafta yine gelebilir miyim?"),
 ("can", "Ik ook. Ik wil die appels weer geven.", "Ben de. O elmaları yine vermek istiyorum."),
 ("henk", "Welkom bij het team. Koffie krijg je pas als je achttien bent.", "Takıma hoş geldiniz. Kahveyi ancak on sekiz yaşına gelince alırsınız.")]},
287: {"giris": "Belediye yeni çöp kuralları getirdi. Artık dört ayrı kutu var. Murat bir sabah çöpleri dışarı çıkarmak zorunda kalıyor.",
      "satirlar": [
 ("papa", "Elif, waar moet dit heen? Een pizzadoos.", "Elif, bu nereye gidiyor? Pizza kutusu."),
 ("mama", "Papier.", "Kâğıt."),
 ("deniz", "Nee! Niet als hij vet is. Dan restafval.", "Hayır! Yağlıysa olmaz. O zaman genel çöp."),
 ("papa", "En dit? Een yoghurtbeker.", "Peki bu? Yoğurt kabı."),
 ("deniz", "Plastic. Oranje container. Wel eerst omspoelen.", "Plastik. Turuncu konteyner. Ama önce çalkala."),
 ("papa", "Omspoelen? Afval wassen?", "Çalkalamak mı? Çöpü yıkamak mı?"),
 ("anlatici", "", "Murat elinde bir muz kabuğu, bir şişe ve bir pil. Üç kovaya bakıyor. Hiçbiri doğru görünmüyor."),
 ("can", "De schil gaat in de groene bak. De fles naar de glasbak. En de batterij...", "Kabuk yeşil kutuya. Şişe cam kumbarasına. Pil de..."),
 ("deniz", "Naar de supermarkt. Daar is een speciale doos.", "Markete. Orada özel bir kutu var."),
 ("papa", "Vroeger had ik één zak. Alles erin. Klaar.", "Eskiden tek bir torbam vardı. Her şey içine. Bitti."),
 ("deniz", "En daarom is de aarde ziek.", "Ve o yüzden dünya hasta."),
 ("anlatici", "", "Murat iç çekiyor. Her şeyi tek tek ayırıyor. Henk çitin üstünden bakıyor."),
 ("henk", "Goed bezig, Murat. Maar dat is mijn groene bak. Die van jou staat daar.", "Aferin, Murat. Ama o benim yeşil kutum. Seninki şurada."),
 ("papa", "Ik heb mijn afval in jouw bak gescheiden?", "Çöpümü senin kutunda mı ayırdım?"),
 ("henk", "Heel netjes. Dank je wel.", "Çok düzgün. Teşekkürler.")]},
288: {"giris": "Büyük turnuva. Bu akşam Hollanda Türkiye'ye karşı oynuyor. Maç Henk'in evinde izlenecek. Bütün sokak turuncu. Murat'ın evinde kırmızı bir bayrak.",
      "satirlar": [
 ("henk", "Murat. Voor wie ben jij vanavond?", "Murat. Bu akşam kimi tutuyorsun?"),
 ("papa", "Voor allebei.", "İkisini de."),
 ("henk", "Dat kan niet. Je moet kiezen.", "Olmaz. Seçmen lazım."),
 ("anlatici", "", "Murat bir forma çıkarıyor. Yarısı turuncu, yarısı kırmızı. Deniz yapmış, bir makas ve iki eski formayla."),
 ("papa", "Probleem opgelost.", "Sorun çözüldü."),
 ("anlatici", "", "Maç başlıyor. Henk'in oturma odası dolu. Bakker'ler, Karim ve Fatima, Yusuf, Can, Deniz."),
 ("anlatici", "", "Yirminci dakika. Türkiye gol atıyor. Murat'ın kırmızı yarısı zıplıyor. Turuncu yarısı oturuyor."),
 ("henk", "Ik zag dat, Murat.", "Gördüm onu, Murat."),
 ("anlatici", "", "Altmışıncı dakika. Penaltı Hollanda'ya. Herkes nefesini tutuyor. Gol."),
 ("can", "Goal! Oranje!", "Gol! {Oranje}!"),
 ("anlatici", "", "Murat da bağırıyor. Sonra kendini durduruyor. Sonra yine bağırıyor."),
 ("mama", "Je juicht voor allebei.", "İkisi için de bağırıyorsun."),
 ("papa", "Natuurlijk. Mijn kinderen spelen voor Oranje. Later.", "Tabii ki. Çocuklarım ileride {Oranje} için oynayacak."),
 ("anlatici", "", "Maç bitiyor. Bir bir. Berabere. Herkes birbirine sarılıyor."),
 ("henk", "Gelijkspel. Iedereen blij.", "Berabere. Herkes mutlu."),
 ("papa", "Dat had ik zo gepland.", "Ben bunu böyle planlamıştım.")]},
289: {"giris": "Murat ekibine bir rapor yazdı. Bram okuyor. Bram çok dolaysız konuşur. Murat bunu Türkiye'den bilmiyor.",
      "satirlar": [
 ("meneer", "Murat, ik heb je rapport gelezen. Het is te lang. En pagina drie klopt niet.", "Murat, raporunu okudum. Çok uzun. Ve üçüncü sayfa doğru değil."),
 ("anlatici", "", "Murat bir an donuyor. Türkiye'de kimse patronuna böyle konuşmaz."),
 ("papa", "O. Dank je.", "Ha. Teşekkürler."),
 ("anlatici", "", "Akşam. Murat sessiz. Elif soruyor."),
 ("mama", "Wat is er?", "Ne oldu?"),
 ("papa", "Bram zei dat mijn rapport slecht was. Waar iedereen bij was.", "Bram raporumun kötü olduğunu söyledi. Herkesin önünde."),
 ("mama", "Zei hij slecht? Of zei hij te lang?", "Kötü mü dedi? Yoksa çok uzun mu dedi?"),
 ("papa", "... Te lang.", "... Çok uzun."),
 ("mama", "Dat is een tip. Geen kritiek. Nederlanders zeggen het gewoon.", "Bu bir tavsiye. Eleştiri değil. Hollandalılar sadece söyler."),
 ("anlatici", "", "Ertesi gün. Murat raporu kısaltıyor. Üçüncü sayfayı düzeltiyor. Bram'a gönderiyor."),
 ("meneer", "Veel beter. Kort en duidelijk. Goed gedaan.", "Çok daha iyi. Kısa ve net. Aferin."),
 ("papa", "Bram, mag ik jou ook een tip geven?", "Bram, ben de sana bir tavsiye verebilir miyim?"),
 ("meneer", "Natuurlijk.", "Tabii."),
 ("papa", "Begin eerst met iets aardigs. Daarna de kritiek. Dat doen wij in Turkije.", "Önce güzel bir şeyle başla. Sonra eleştiri. Türkiye'de biz böyle yaparız."),
 ("meneer", "Goed. Murat, je hebt een mooie das. En je rapport was te lang.", "Tamam. Murat, kravatın çok güzel. Ve raporun çok uzundu."),
 ("papa", "Ik draag geen das.", "Kravat takmıyorum."),
 ("meneer", "Dat is het probleem met complimenten. Ik ben er niet goed in.", "İltifatlarla ilgili sorun bu. Ben bunda iyi değilim.")]},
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
