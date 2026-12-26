# Sahne, hayal ve kalıplar: 275-279 (aşama 3).
import json, sys
H = {
275: {"het schooladvies": "Bir zarf. İçinde tek bir kelime. Bütün aile masanın etrafında nefesini tutuyor.", "de open dag": "Koca bir okul binası. Koridorlarda balonlar, laboratuvarda köpüren deneyler.", "kiezen": "Önünde üç kapı. Her biri başka bir yola açılıyor."},
276: {"de krantenwijk": "Sabahın altısı. Karanlık. Bisiklette bir çanta dolusu gazete. Kapı kapı.", "oppassen": "Bir bebek arabası, bir biberon, bir ninni. Ebeveynler dışarıda, sen sorumlusun.", "verdienen": "Avucunda ilk kazandığın para. Kâğıt para hışırdıyor. Senin emeğin."},
277: {"gezond": "Bir tabakta rengârenk sebzeler. Bir bardak su. Pencereden sabah güneşi.", "suiker": "Bir kutu gazoz. İçinde on şeker küpü kadar şeker. Gözlerin büyüyor.", "bewegen": "Merdivenleri koşarak çıkıyorsun. Kalbin hızlanıyor, yanakların kızarıyor."},
278: {"wachten op": "Durakta ayağını yere vuruyorsun. Gözün köşede. Otobüs hâlâ yok.", "zin hebben in": "Aklında tek bir şey var: sıcak, peynirli bir pizza.", "trots zijn op": "Bir baba kızının arkasından bakıyor. Gözleri parlıyor."},
279: {"het rooster": "Bir ekranda renkli kutular: matematik, Fransızca, biyoloji. Her saat başka bir sınıf.", "het kluisje": "Uzun bir koridor, yüzlerce metal dolap. Seninkinin şifresi aklında mı?", "het tussenuur": "Ders yok. Kantinede arkadaşlarla bir saat. Kimse ne yapacağını bilmiyor."},
}
K = {
275: [("Welk schooladvies heb je gekregen?", "Hangi okul tavsiyesini aldın?"), ("Kies wat bij jou past!", "Sana uygun olanı seç!"), ("Zullen we naar de open dag gaan?", "Okul tanıtım gününe gidelim mi?"), ("Na de zomer ga ik naar de middelbare school.", "Yazdan sonra ortaokula gideceğim."), ("Niet zo zenuwachtig zijn voor de toets!", "Sınav için bu kadar heyecanlanma!"), ("Nee, vmbo is niet slecht. Het is gewoon anders.", "Hayır, {vmbo} kötü değil. Sadece farklı."), ("Ik had gedacht dat ik vwo zou krijgen.", "{vwo} alacağımı sanmıştım."), ("Havo-advies! Precies wat ik wilde!", "{Havo} tavsiyesi! Tam istediğim gibi!")],
276: [("Hoeveel verdien je per uur?", "Saatte ne kadar kazanıyorsun?"), ("Spaar een deel van je loon!", "Maaşının bir kısmını biriktir!"), ("Zal ik vragen of ik mag oppassen?", "Bebek bakıcılığı yapabilir miyim diye sorayım mı?"), ("Volgende week begin ik met mijn krantenwijk.", "Gelecek hafta gazete dağıtımına başlıyorum."), ("Niet de baby alleen laten!", "Bebeği yalnız bırakma!"), ("Nee, ik krijg niet tien euro per uur. Zes.", "Hayır, saatte on avro almıyorum. Altı."), ("Ik had de folders in de regen laten staan.", "Broşürleri yağmurda bırakmıştım."), ("Mijn eerste loon! Zelf verdiend!", "İlk maaşım! Kendim kazandım!")],
277: [("Heb je genoeg geslapen?", "Yeterince uyudun mu?"), ("Eet je groente!", "Sebzeni ye!"), ("Zullen we vaker gaan wandelen?", "Daha sık yürüyüşe çıkalım mı?"), ("Vanaf morgen drink ik minder frisdrank.", "Yarından itibaren daha az gazoz içeceğim."), ("Sla je ontbijt niet over!", "Kahvaltını atlama!"), ("Nee, chips is geen groente.", "Hayır, cips sebze değil."), ("Ik had de hele nacht gegamed.", "Bütün gece oyun oynamıştım."), ("Ik voel me zo fit!", "Kendimi çok zinde hissediyorum!")],
278: [("Waar wacht je op?", "Neyi bekliyorsun?"), ("Denk aan je jas!", "Montunu unutma!"), ("Zullen we praten over de vakantie?", "Tatil hakkında konuşalım mı?"), ("Ik heb zin in het weekend.", "Hafta sonunu dört gözle bekliyorum."), ("Wees niet bang voor de hond!", "Köpekten korkma!"), ("Nee, ik wacht niet op jou. Ik wacht op de bus.", "Hayır, seni beklemiyorum. Otobüsü bekliyorum."), ("Ik had niet aan haar verjaardag gedacht.", "Onun doğum gününü düşünmemiştim."), ("Ik ben zo trots op je!", "Seninle çok gurur duyuyorum!")],
279: [("Wat heb je het eerste uur?", "İlk saatte ne dersin var?"), ("Schrijf het in je agenda!", "Ajandana yaz!"), ("Zal ik je helpen plannen?", "Planlamana yardım edeyim mi?"), ("Volgende week heb ik drie proefwerken.", "Gelecek hafta üç sınavım var."), ("Niet je kluisjescode vergeten!", "Dolap şifreni unutma!"), ("Nee, dit is niet het lokaal van Frans. Dat is boven.", "Hayır, burası Fransızca sınıfı değil. O yukarıda."), ("Ik was in het verkeerde lokaal gaan zitten.", "Yanlış sınıfa oturmuştum."), ("Ik heb mijn eerste week overleefd!", "İlk haftamı atlattım!")],
}
S = {
275: {"giris": "Murat'ın kuzeninin kızı Ece sekizinci sınıfta. Bugün ortaokul tavsiyesi açıklandı. Ece hafta sonu ailesiyle ziyarete geliyor. Kees de orada.",
      "satirlar": [
 ("papa", "Ece, heb je je schooladvies al?", "Ece, okul tavsiyeni aldın mı?"),
 ("sanne", "Havo. Ik had op vwo gehoopt.", "{Havo}. {vwo} umuyordum."),
 ("deniz", "Wat is het verschil?", "Farkı ne?"),
 ("sanne", "Vwo is zes jaar. Dan kun je naar de universiteit. Havo is vijf jaar.", "{vwo} altı yıl. Sonra üniversiteye gidebilirsin. {Havo} beş yıl."),
 ("papa", "In Turkije had je maar één soort school. Hier zijn er drie. Ik snap het nog steeds niet.", "Türkiye'de tek tür okul vardı. Burada üç tane. Hâlâ anlamıyorum."),
 ("oom", "Ik heb vmbo gedaan.", "Ben {vmbo} okudum."),
 ("anlatici", "", "Herkes Kees'e dönüyor. Kees nadiren konuşur."),
 ("oom", "Ik ben elektricien geworden. Ik heb mijn eigen bedrijf. Acht mensen werken voor mij.", "Elektrikçi oldum. Kendi şirketim var. Benim için sekiz kişi çalışıyor."),
 ("sanne", "Echt? Dat wist ik niet.", "Gerçekten mi? Bilmiyordum."),
 ("oom", "Het advies is een begin. Geen einde. Je kunt altijd doorstromen.", "Tavsiye bir başlangıç. Son değil. Her zaman bir üst seviyeye geçebilirsin."),
 ("papa", "Hoeveel zinnen was dat, Kees? Vijf?", "Kaç cümleydi bu, Kees? Beş mi?"),
 ("oom", "Zes. Een record.", "Altı. Rekor."),
 ("anlatici", "", "Ece gülümsüyor. Sonra telefonunu açıyor."),
 ("sanne", "Zaterdag is de open dag van de havo bij ons in de buurt. Ga je mee, Deniz?", "Cumartesi bizim oradaki {havo} okulunun tanıtım günü var. Gelir misin, Deniz?"),
 ("deniz", "Ik zit pas in groep vijf.", "Ben daha beşinci sınıftayım."),
 ("sanne", "Dan kun je vast kiezen. Er is een lab met ontploffende proefjes.", "O zaman şimdiden seçersin. Patlayan deneylerin olduğu bir laboratuvar var."),
 ("deniz", "Ik ga mee.", "Geliyorum.")]},
276: {"giris": "Ece ilk işini arıyor. Henk'in torununa bakıcılık yapacak. Henk biraz endişeli.",
      "satirlar": [
 ("henk", "Heb je wel eens opgepast?", "Hiç bebek baktın mı?"),
 ("sanne", "Op mijn neefjes. Elke zaterdag.", "Kuzenlerime. Her cumartesi."),
 ("henk", "En als ze huilt?", "Peki ağlarsa?"),
 ("sanne", "Dan kijk ik eerst of ze honger heeft. Dan of ze een schone luier nodig heeft. Dan zing ik.", "O zaman önce acıkmış mı diye bakarım. Sonra bezi değişmeli mi diye. Sonra şarkı söylerim."),
 ("henk", "Dat doe ik ook. Behalve het zingen. Dan huilt ze harder.", "Ben de öyle yaparım. Şarkı hariç. O zaman daha çok ağlıyor."),
 ("anlatici", "", "Cumartesi akşamı. Henk'in kızı ve damadı sinemaya gidiyor. Ece bebekle yalnız. Henk yan odada. Her on dakikada bir kafasını uzatıyor."),
 ("henk", "Gaat het?", "İyi mi gidiyor?"),
 ("sanne", "Ze slaapt, Henk.", "Uyuyor, Henk."),
 ("anlatici", "", "On dakika sonra."),
 ("henk", "Gaat het nog?", "Hâlâ iyi mi?"),
 ("sanne", "Ze slaapt nog steeds. Maar als je zo blijft komen, wordt ze wakker.", "Hâlâ uyuyor. Ama böyle gelmeye devam edersen uyanacak."),
 ("anlatici", "", "Saat on bir. Ebeveynler dönüyor. Bebek uyuyor. Henk koltukta horluyor."),
 ("mevrouw", "Wie heeft er eigenlijk opgepast? Jij op de baby of op opa?", "Aslında kim kime baktı? Sen bebeğe mi, dedeye mi?"),
 ("sanne", "Allebei.", "İkisine de."),
 ("mevrouw", "Hier. Dertig euro. En tien extra voor opa.", "Al. Otuz avro. Ve dede için on avro fazladan."),
 ("anlatici", "", "Ece eve dönüyor. Elinde ilk kazandığı para."),
 ("sanne", "Mijn eerste loon. Zelf verdiend.", "İlk maaşım. Kendim kazandım.")]},
277: {"giris": "Okulda sağlık haftası. Can eve bir liste getiriyor. Bir hafta boyunca bütün aileyi denetleyecek. Deniz'in iklim projesinden beri herkes bu tür haftalardan korkuyor.",
      "satirlar": [
 ("can", "Regel één: elke dag groente en fruit.", "Kural bir: her gün sebze ve meyve."),
 ("papa", "Ik eet elke dag fruit. In mijn yoghurt.", "Ben her gün meyve yiyorum. Yoğurdumda."),
 ("can", "Dat is aardbeiensmaak. Dat telt niet.", "O çilek aromalı. Sayılmaz."),
 ("can", "Regel twee: niet je ontbijt overslaan.", "Kural iki: kahvaltını atlama."),
 ("anlatici", "", "Herkes Deniz'e bakıyor. Deniz her sabah sadece bir yudum süt içip okula koşuyor."),
 ("deniz", "Ik heb geen tijd.", "Vaktim yok."),
 ("can", "Dan moet je eerder opstaan.", "O zaman daha erken kalkmalısın."),
 ("can", "Regel drie: tien uur slapen.", "Kural üç: on saat uyku."),
 ("papa", "Tien uur? Dan moet ik om negen uur naar bed.", "On saat mi? O zaman saat dokuzda yatmam lazım."),
 ("can", "Voor kinderen. Jij hebt er zeven nodig. Maar je hebt er vijf.", "Çocuklar için. Sana yedi lazım. Ama sen beş uyuyorsun."),
 ("anlatici", "", "Bir hafta sonra. Can sonuçları okuyor."),
 ("can", "Mama: tien punten. Deniz: zes punten. Papa...", "Annem: on puan. Deniz: altı puan. Babam..."),
 ("papa", "Hoeveel?", "Kaç?"),
 ("can", "Twee. Eén voor de wandeling met Henk. En één omdat je geen drop meer eet.", "İki. Biri Henk'le yürüyüş için. Biri de artık meyankökü şekeri yemediğin için."),
 ("papa", "Hoe weet je dat?", "Nereden biliyorsun?"),
 ("can", "Ik heb het opgegeten. Ook ongezond. Maar lekker.", "Ben yedim. O da sağlıksız. Ama lezzetli.")]},
278: {"giris": "Cuma akşamı. Aile hafta sonunu konuşuyor. Herkesin aklında başka bir şey var.",
      "satirlar": [
 ("papa", "Waar hebben jullie zin in dit weekend?", "Bu hafta sonu canınız ne istiyor?"),
 ("can", "Ik heb zin in de wedstrijd. Ik denk de hele tijd aan het doel.", "Maçı istiyorum. Sürekli kaleyi düşünüyorum."),
 ("deniz", "Ik wacht op een bericht van Lotte. Ze zou bellen.", "Lotte'den bir mesaj bekliyorum. Arayacaktı."),
 ("mama", "Ik heb zin in rust. Gewoon niets.", "Ben huzur istiyorum. Sadece hiçbir şey."),
 ("papa", "En ik denk aan mijn moeder. Ze is morgen jarig. In Turkije.", "Ben de annemi düşünüyorum. Yarın doğum günü. Türkiye'de."),
 ("anlatici", "", "Masa bir an susuyor."),
 ("deniz", "Mis je haar?", "Onu özlüyor musun?"),
 ("papa", "Elke dag. Maar zij is trots op ons. Dat zegt ze altijd.", "Her gün. Ama o bizimle gurur duyuyor. Hep öyle söylüyor."),
 ("can", "Zullen we haar morgen bellen? Met video?", "Yarın onu arayalım mı? Görüntülü?"),
 ("papa", "Goed idee. Dan kan ze jullie zien.", "İyi fikir. O zaman sizi görebilir."),
 ("anlatici", "", "Ertesi sabah. Ekranda babaanne. Arkasında bir pasta. Can maç formasıyla."),
 ("can", "Gefeliciteerd! Ik speel vandaag een wedstrijd! Voor jou!", "İyi ki doğdun! Bugün maç oynuyorum! Senin için!"),
 ("anlatici", "", "Babaanne Hollandacayı anlamıyor. Ama gülümsüyor. Murat çeviriyor."),
 ("papa", "Ze zegt: ik ben trots op jullie. Op alle vier.", "Diyor ki: sizinle gurur duyuyorum. Dördünüzle de."),
 ("deniz", "Zeg dat wij ook aan haar denken.", "Biz de onu düşündüğümüzü söyle."),
 ("papa", "Dat weet ze al.", "Bunu zaten biliyor.")]},
279: {"giris": "Lotte'nin ablası Noor ortaokulun ilk yılında. Lotte ve Deniz ona sorular soruyor. Ortaokul onlara çok büyük ve korkunç görünüyor.",
      "satirlar": [
 ("deniz", "Noor, is de brugklas moeilijk?", "Noor, ortaokulun ilk yılı zor mu?"),
 ("anlatici", "", "Noor kanepede, ajandasında bir şeyler yazıyor."),
 ("mevrouw", "Moeilijk niet. Maar druk. Elk uur een ander vak. Een ander lokaal. Een andere leraar.", "Zor değil. Ama yoğun. Her saat başka bir ders. Başka bir sınıf. Başka bir öğretmen."),
 ("sanne", "En als je verdwaalt?", "Peki ya kaybolursan?"),
 ("mevrouw", "De eerste week zat ik bij Frans. Na tien minuten zei de leraar: dit is Duits.", "İlk hafta Fransızca dersindeydim. On dakika sonra öğretmen dedi ki: burası Almanca."),
 ("anlatici", "", "Deniz ve Lotte gülüyor."),
 ("deniz", "Wat deed je toen?", "O zaman ne yaptın?"),
 ("mevrouw", "Ik bleef zitten. Ik schaamde me te veel om weg te gaan.", "Oturmaya devam ettim. Kalkıp gitmeye çok utandım."),
 ("sanne", "Wat is een tussenuur?", "Boş saat ne?"),
 ("mevrouw", "Een uur zonder les. Dan zit je in de kantine. Het beste uur van de dag.", "Dersin olmadığı bir saat. O zaman kantinde oturursun. Günün en güzel saati."),
 ("deniz", "En de mentor?", "Peki danışman öğretmen?"),
 ("mevrouw", "Die helpt als je problemen hebt. Mijn mentor is aardig. Ze helpt me met plannen.", "Sorunun olduğunda yardım ediyor. Benim danışmanım çok iyi. Planlamama yardım ediyor."),
 ("anlatici", "", "Noor ajandasını gösteriyor. Her gün renkli kalemlerle doldurulmuş."),
 ("sanne", "Wauw. Moet dat?", "Vay. Şart mı bu?"),
 ("mevrouw", "Als je niet plant, vergeet je alles. Vraag maar aan mijn kluisje. Daar ligt nog een boterham van september.", "Plan yapmazsan her şeyi unutursun. Dolabıma sor. İçinde eylülden kalma bir sandviç var."),
 ("deniz", "Ik wil nog niet naar de brugklas.", "Ben daha ortaokula gitmek istemiyorum."),
 ("mevrouw", "Rustig. Je hebt nog drie jaar.", "Sakin ol. Daha üç yılın var.")]},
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
