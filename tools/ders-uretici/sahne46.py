# Sahne, hayal ve kalıplar: 260-264 (aşama 3).
import json, sys
H = {
260: {"de spreekbeurt": "Sınıfın önünde duruyorsun. Yirmi yedi çift göz sana bakıyor. Elinde notlar.", "spannend": "Midende kelebekler. Ellerin terliyor. Sıranın gelmesini bekliyorsun.", "uitleggen": "Biri tahtaya bir resim çiziyor ve okla gösteriyor: işte böyle çalışıyor."},
261: {"de schermtijd": "Mutfakta bir kum saati. Kum akıyor. Bitince tablet kapanacak.", "de batterij": "Ekranın köşesinde kırmızı, minicik bir pil işareti. Yüzde üç.", "een filmpje kijken": "Kanepede iki çocuk, başları bir ekranın üstünde, kıkır kıkır gülüyor."},
262: {"de helm": "Başında sıkı bir kask. Kayışı çenenin altında tık diye kapanıyor.", "je hand uitsteken": "Sol kolunu yana uzatıyorsun. Arkandaki bisikletli yavaşlıyor.", "het fietspad": "Kırmızı asfalttan bir yol. Yüzlerce bisiklet, zil sesleri."},
263: {"pesten": "Okul bahçesinin köşesinde bir çocuk yalnız. Ötede bir grup gülüyor, onu gösteriyor.", "opkomen voor": "Biri öne çıkıyor. Yalnız çocuğun yanına geçiyor. Yeter, diyor.", "durven": "Kalbin küt küt atıyor. Yine de ağzını açıyorsun."},
264: {"drijven": "Bir mantar suyun üstünde dans ediyor. Hiç batmıyor.", "smelten": "Bir buz küpü avucunda. Parmaklarının arasından damlalar süzülüyor.", "het zaadje": "Pamuğun üstünde minicik bir fasulye. Bir sabah ondan yeşil bir filiz çıkıyor."},
}
K = {
260: [("Waarover gaat je spreekbeurt?", "Sunumun ne hakkında?"), ("Oefen het nog een keer!", "Bir kez daha prova et!"), ("Zal ik het aan je uitleggen?", "Sana açıklayayım mı?"), ("Morgen houd ik mijn spreekbeurt.", "Yarın sunumumu yapacağım."), ("Niet te snel praten!", "Çok hızlı konuşma!"), ("Nee, een walvis is geen vis.", "Hayır, balina balık değil."), ("Ik was mijn tekst kwijt.", "Metnimi kaybetmiştim."), ("Wat een goede spreekbeurt! Een negen!", "Ne güzel bir sunum! Dokuz!")],
261: [("Mag ik een filmpje kijken?", "Bir video izleyebilir miyim?"), ("Zet de tablet nu uit!", "Tableti şimdi kapat!"), ("Zullen we samen gamen?", "Birlikte oyun oynayalım mı?"), ("Over tien minuten is je schermtijd op.", "On dakika sonra ekran süren bitiyor."), ("Niet appen aan tafel!", "Masada mesajlaşma!"), ("Nee, de batterij is niet leeg. Hij staat uit.", "Hayır, pil bitmedi. Kapalı."), ("Ik was vergeten hem op te laden.", "Şarj etmeyi unutmuştum."), ("Level tien! Gehaald!", "Onuncu seviye! Geçtim!")],
262: [("Wie heeft hier voorrang?", "Burada geçiş üstünlüğü kimde?"), ("Steek je hand uit!", "Elini uzat!"), ("Zullen we samen naar school fietsen?", "Birlikte bisikletle okula gidelim mi?"), ("Volgend jaar doe ik verkeersexamen.", "Seneye trafik sınavına gireceğim."), ("Niet zonder licht fietsen!", "Işıksız bisiklete binme!"), ("Nee, je moet voorrang geven. Hij komt van rechts.", "Hayır, yol vermelisin. Sağdan geliyor."), ("Ik had mijn helm vergeten.", "Kaskımı unutmuştum."), ("Geslaagd voor het verkeersexamen!", "Trafik sınavını geçtim!")],
263: [("Word je gepest?", "Sana zorbalık yapılıyor mu?"), ("Vertel het aan de juf!", "Öğretmene söyle!"), ("Zullen we samen met hem spelen?", "Onunla birlikte oynayalım mı?"), ("Ik hoop dat het morgen beter gaat.", "Umarım yarın daha iyi gider."), ("Lach hem niet uit!", "Ona gülme!"), ("Nee, het is geen grapje. Het is gemeen.", "Hayır, bu şaka değil. Bu kötülük."), ("Ik had niets gezegd. Dat was fout.", "Hiçbir şey söylememiştim. Bu yanlıştı."), ("Jij bent dapper! Je kwam voor hem op!", "Çok cesursun! Ona sahip çıktın!")],
264: [("Drijft het of zinkt het?", "Yüzer mi, batar mı?"), ("Meet de plant elke dag!", "Bitkiyi her gün ölç!"), ("Zullen we een proefje doen?", "Bir deney yapalım mı?"), ("Ik denk dat het ijs straks smelt.", "Bence buz birazdan erir."), ("Niet aan de proef komen!", "Deneye dokunma!"), ("Nee, de appel zinkt niet. Hij drijft!", "Hayır, elma batmıyor. Yüzüyor!"), ("Ik had vergeten de plant water te geven.", "Bitkiyi sulamayı unutmuştum."), ("Kijk! Hij groeit!", "Bak! Büyüyor!")],
}
S = {
260: {"giris": "Deniz'in ilk sunumu. Konu: balinalar. Bütün hafta provasını aileye yapıyor. Bugün büyük gün.",
      "satirlar": [
 ("deniz", "Mijn spreekbeurt gaat over walvissen. Walvissen zijn geen vissen.", "Sunumum balinalar hakkında. Balinalar balık değil."),
 ("can", "Wel! Ze zwemmen!", "Balık! Yüzüyorlar!"),
 ("deniz", "Can. Geen vragen tijdens de spreekbeurt. Pas aan het eind.", "Can. Sunum sırasında soru yok. Sadece sonunda."),
 ("anlatici", "", "Deniz devam ediyor. Balinaların nasıl nefes aldığını anlatıyor. Murat esniyor. Bu altıncı prova."),
 ("deniz", "Papa! Je moet luisteren. Morgen zit de hele klas erbij.", "Baba! Dinlemen lazım. Yarın bütün sınıf orada olacak."),
 ("papa", "Ik luister. Een walvis ademt door... zijn neus?", "Dinliyorum. Balina... burnundan mı nefes alıyor?"),
 ("deniz", "Door een gat in zijn hoofd! Dat heb ik zes keer uitgelegd!", "Kafasındaki bir delikten! Bunu altı kez anlattım!"),
 ("anlatici", "", "Ertesi gün. Sınıf. Deniz notlarını açıyor. Elleri titriyor. İlk cümle çıkmıyor."),
 ("deniz", "Mijn spreekbeurt gaat over... over...", "Sunumum... şey... hakkında..."),
 ("anlatici", "", "Deniz pencereden dışarı bakıyor. Sonra Can'ın sesini hatırlıyor: balık! Yüzüyorlar!"),
 ("deniz", "Walvissen. En nee, het zijn geen vissen. Mijn broertje denkt van wel.", "Balinalar. Ve hayır, balık değiller. Kardeşim öyle sanıyor."),
 ("anlatici", "", "Sınıf gülüyor. Deniz rahatlıyor. Sonuna kadar anlatıyor."),
 ("juf", "Heeft iemand een vraag?", "Kimin sorusu var?"),
 ("sanne", "Hoe ademt een walvis?", "Balina nasıl nefes alır?"),
 ("anlatici", "", "Akşam. Deniz eve koşuyor."),
 ("deniz", "Een negen! En iemand vroeg hoe een walvis ademt.", "Dokuz! Ve biri balinanın nasıl nefes aldığını sordu."),
 ("papa", "Door een gat in zijn hoofd. Dat weet toch iedereen.", "Kafasındaki bir delikten. Bunu herkes bilir.")]},
261: {"giris": "Can ve Deniz'in tablet süresi var: günde yarım saat. Ama Murat'ın kendi ekran süresi yok.",
      "satirlar": [
 ("mama", "Can, je schermtijd is op. Zet de tablet uit.", "Can, ekran süren bitti. Tableti kapat."),
 ("can", "Nog één filmpje! Hij is bijna klaar!", "Bir video daha! Neredeyse bitti!"),
 ("mama", "Nee. Uit.", "Hayır. Kapat."),
 ("can", "Papa zit ook de hele tijd op zijn telefoon.", "Babam da sürekli telefonunda."),
 ("anlatici", "", "Herkes Murat'a bakıyor. Murat kanepede, telefonunda, bir şeyi kaydırıyor."),
 ("papa", "Dit is werk.", "Bu iş."),
 ("deniz", "Je kijkt naar filmpjes van katten.", "Kedi videolarına bakıyorsun."),
 ("papa", "... Werk met katten.", "... Kedilerle ilgili iş."),
 ("mama", "Goed. Nieuwe regel. Iedereen schermtijd. Ook papa.", "Tamam. Yeni kural. Herkesin ekran süresi var. Babanın da."),
 ("papa", "Wat? Hoeveel?", "Ne? Ne kadar?"),
 ("can", "Een half uur. Net als wij.", "Yarım saat. Tıpkı bizim gibi."),
 ("anlatici", "", "İki gün sonra. Murat telefonunu bir kutuya koymuş. Kum saatine bakıyor. Huzursuz."),
 ("papa", "Hoeveel tijd heb ik nog?", "Daha ne kadar zamanım var?"),
 ("can", "Vijf minuten. Daarna gaan we samen naar buiten.", "Beş dakika. Sonra birlikte dışarı çıkıyoruz."),
 ("anlatici", "", "Akşam. Bütün aile parkta. Kimse ekrana bakmıyor. Murat bir kedi görüyor."),
 ("papa", "Kijk, een echte kat. Veel beter dan een filmpje.", "Bak, gerçek bir kedi. Videodan çok daha iyi.")]},
262: {"giris": "Deniz trafik sınavına hazırlanıyor. Murat ona yardım etmek istiyor. Ama Murat Hollanda'da bisiklet kurallarını hiç öğrenmedi.",
      "satirlar": [
 ("deniz", "Papa, wie heeft voorrang? De fiets van rechts of de auto van links?", "Baba, geçiş üstünlüğü kimde? Sağdan gelen bisiklet mi, soldan gelen araba mı?"),
 ("papa", "De auto. Die is groter.", "Araba. O daha büyük."),
 ("deniz", "Fout. Van rechts heeft voorrang.", "Yanlış. Sağdan gelenin önceliği var."),
 ("anlatici", "", "Deniz bisikletine biniyor. Kaskını takıyor. Murat da kendi bisikletine biniyor. Kasksız."),
 ("deniz", "Papa, waar is je helm?", "Baba, kaskın nerede?"),
 ("papa", "Niemand in Nederland draagt een helm.", "Hollanda'da kimse kask takmıyor."),
 ("deniz", "Ik wel. En jij nu ook.", "Ben takıyorum. Sen de artık takacaksın."),
 ("anlatici", "", "Bir kavşak. Deniz sola dönüyor, kolunu uzatıyor. Murat arkasından geliyor, kolunu uzatmadan."),
 ("deniz", "Hand uitsteken, papa!", "Elini uzat, baba!"),
 ("anlatici", "", "Murat elini uzatıyor. Sağ elini. Sola dönerken."),
 ("deniz", "Links is links!", "Sol sol demek!"),
 ("anlatici", "", "Bir hafta sonra. Sınav günü. Deniz eve geliyor, elinde bir diploma."),
 ("deniz", "Geslaagd! Geen enkele fout!", "Geçtim! Tek hata yok!"),
 ("papa", "Goed zo! Dan kun jij mij nu lesgeven.", "Aferin! O zaman artık bana ders verebilirsin."),
 ("deniz", "Les één: koop een helm.", "Birinci ders: bir kask al.")]},
263: {"giris": "Okulda yeni bir çocuk var: Yusuf. Birkaç çocuk onunla dalga geçiyor çünkü Hollandaca'yı henüz iyi konuşamıyor. Deniz önce bir şey söylemiyor.",
      "satirlar": [
 ("deniz", "Mama, er is een nieuwe jongen in de klas. Yusuf.", "Anne, sınıfta yeni bir çocuk var. Yusuf."),
 ("mama", "Is hij aardig?", "İyi biri mi?"),
 ("deniz", "Ja. Maar hij spreekt nog niet goed Nederlands. En sommige kinderen lachen hem uit.", "Evet. Ama henüz iyi Hollandaca konuşamıyor. Ve bazı çocuklar ona gülüyor."),
 ("mama", "En wat doe jij dan?", "Peki sen o zaman ne yapıyorsun?"),
 ("anlatici", "", "Deniz önüne bakıyor. Uzun bir sessizlik."),
 ("deniz", "Niks. Ik durf het niet.", "Hiçbir şey. Cesaret edemiyorum."),
 ("papa", "Weet je, toen wij hier net waren, sprak ik ook geen Nederlands.", "Biliyor musun, buraya yeni geldiğimizde ben de Hollandaca konuşamıyordum."),
 ("papa", "Op mijn werk lachten twee mensen. Maar één collega kwam voor mij op. Dat vergeet ik nooit.", "İşte iki kişi gülüyordu. Ama bir iş arkadaşım bana sahip çıktı. Bunu asla unutmam."),
 ("deniz", "Wie was dat?", "Kimdi o?"),
 ("papa", "Bram.", "Bram."),
 ("anlatici", "", "Ertesi gün. Okul bahçesi. İki çocuk Yusuf'un konuşmasını taklit ediyor. Deniz derin bir nefes alıyor ve yanlarına gidiyor."),
 ("deniz", "Stop. Dat is gemeen. Hij leert Nederlands. Net als mijn vader.", "Durun. Bu kötülük. O Hollandaca öğreniyor. Tıpkı babam gibi."),
 ("anlatici", "", "Çocuklar şaşırıyor. Biri omuz silkip gidiyor. Deniz Yusuf'a dönüyor."),
 ("deniz", "Wil je met ons voetballen?", "Bizimle futbol oynamak ister misin?"),
 ("anlatici", "", "Yusuf gülümsüyor. Başını sallıyor. Akşam Deniz anlatıyor."),
 ("papa", "Ik ben trots op je. Je bent mijn Bram.", "Seninle gurur duyuyorum. Sen benim Bram'ımsın."),
 ("deniz", "Bram? Die met het spook en de stekker?", "Bram mı? Şu hayaletli ve fişli olan mı?"),
 ("papa", "Ja. Iedereen heeft goede kanten.", "Evet. Herkesin iyi yanları vardır.")]},
264: {"giris": "Can'ın sınıfında deney haftası. Ödev: evde bir şey yüzdür ya da batır. Can mutfağı laboratuvara çeviriyor.",
      "satirlar": [
 ("can", "Mama, mag ik een proefje doen? Met water?", "Anne, deney yapabilir miyim? Suyla?"),
 ("mama", "In de gootsteen. Niet op de vloer.", "Lavaboda. Yerde değil."),
 ("anlatici", "", "Can lavaboyu dolduruyor. Önce bir elma."),
 ("can", "Ik denk dat de appel zinkt. Hij is zwaar.", "Bence elma batar. Ağır."),
 ("anlatici", "", "Elma suyun üstünde yüzüyor."),
 ("can", "Hij drijft! Waarom?", "Yüzüyor! Neden?"),
 ("deniz", "Omdat er lucht in zit.", "Çünkü içinde hava var."),
 ("anlatici", "", "Sonra bir taş. Batıyor. Sonra bir kaşık. Batıyor. Sonra Murat'ın telefonu, masanın kenarında duruyor."),
 ("papa", "Nee! Niet mijn telefoon!", "Hayır! Telefonum değil!"),
 ("can", "Ik wilde alleen kijken of hij zou drijven.", "Sadece yüzecek mi diye bakmak istedim."),
 ("papa", "Hij zinkt. Dat weet ik zeker.", "Batar. Bundan eminim."),
 ("anlatici", "", "Sonra buz küpleri. Can bir tanesini avucuna alıyor. Eriyor. Su parmaklarından damlıyor."),
 ("can", "Het ijs smelt in mijn hand. Mijn hand is de zon.", "Buz elimde eriyor. Elim güneş."),
 ("anlatici", "", "Son deney. Pamuğun üstüne bir fasulye. Can her sabah bakıyor. Bir hafta sonra yeşil bir filiz."),
 ("can", "Hij groeit! Drie centimeter!", "Büyüyor! Üç santim!"),
 ("papa", "Net als jij.", "Tıpkı senin gibi."),
 ("can", "Nee. Ik groei langzamer. Maar ik ben groter.", "Hayır. Ben daha yavaş büyüyorum. Ama daha büyüğüm.")]},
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
