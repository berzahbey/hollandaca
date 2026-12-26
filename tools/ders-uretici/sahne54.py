# Sahne, hayal ve kalıplar: 295-299 (aşama 4 başı).
import json, sys
H = {
295: {"de belastingaangifte": "Mutfak masasında bir dizüstü bilgisayar, bir yığın fiş, soğumuş bir çay. Pazar akşamı.", "DigiD": "Telefonunda altı haneli bir kod beliriyor. Otuz saniye içinde yazmalısın.", "terugkrijgen": "Ekranın sonunda yeşil bir rakam: geri alacağınız tutar. Bir nefes veriyorsun."},
296: {"de meterstand": "Bodrumda el feneriyle bir sayaca bakıyorsun. Dönen küçük rakamlar.", "het voorschot": "Her ay hesabından aynı tutar çekiliyor. Yıl sonunda bir sürpriz bekliyor.", "overstappen": "Ekranda üç şirket yan yana. Rakamları karşılaştırıyorsun. Bir tıklama."},
297: {"de schade": "Banyonun zemininde bir göl. Aşağıdaki tavanda kahverengi bir leke büyüyor.", "het eigen risico": "Bir fatura geliyor. İlk dört yüz avro senden. Sonrası sigortadan.", "schade melden": "Telefonla ıslak duvarın fotoğrafını çekiyorsun. Bir form, bir numara, bir bekleyiş."},
298: {"het sollicitatiegesprek": "Uzun bir masa, karşında üç kişi. Ellerini kucağında birleştiriyorsun.", "de motivatiebrief": "Bir sayfa. Yirmi kez yeniden yazılmış. Her kelime tartılmış.", "aangenomen worden": "Telefon çalıyor. Bir ses: sizi almak istiyoruz. Mutfakta tek başına zıplıyorsun."},
299: {"de kinderbijslag": "Hesabına her üç ayda bir küçük bir tutar yatıyor. Açıklamada çocukların isimleri.", "aanvragen": "Bir ekran, uzun bir form, sorular sorular. Gelirin, kiran, çocukların.", "de toeslag": "Bir mektup: hakkınız var. Ayda yüz yirmi avro. Bir an inanamıyorsun."},
}
K = {
295: [("Heb je al aangifte gedaan?", "Beyannameni verdin mi?"), ("Log in met je DigiD!", "{DigiD} ile giriş yap!"), ("Zal ik je helpen met het formulier?", "Formda sana yardım edeyim mi?"), ("We krijgen waarschijnlijk geld terug.", "Muhtemelen para geri alacağız."), ("Niet de deadline missen!", "Son tarihi kaçırma!"), ("Nee, we hoeven niet bij te betalen. We krijgen terug.", "Hayır, ek ödeme yapmamız gerekmiyor. Geri alıyoruz."), ("Ik had de verkeerde bedragen ingevuld.", "Yanlış tutarları yazmıştım."), ("Verstuurd! Op tijd!", "Gönderildi! Zamanında!")],
296: [("Hoe hoog is de rekening?", "Fatura ne kadar?"), ("Geef de meterstand door!", "Sayaç değerini bildir!"), ("Zullen we overstappen naar een goedkopere?", "Daha ucuz birine geçelim mi?"), ("Volgende maand loopt ons contract af.", "Gelecek ay sözleşmemiz bitiyor."), ("Niet de verwarming de hele dag aan laten!", "Kaloriferi bütün gün açık bırakma!"), ("Nee, het voorschot is niet de echte rekening. Die komt aan het eind van het jaar.", "Hayır, avans gerçek fatura değil. O yıl sonunda gelir."), ("We hadden te weinig voorschot betaald.", "Çok az avans ödemiştik."), ("Geld terug bij de jaarafrekening!", "Yıllık hesapta para iadesi!")],
297: [("Zijn we daarvoor verzekerd?", "Bunun için sigortamız var mı?"), ("Meld de schade meteen!", "Hasarı hemen bildir!"), ("Zal ik de verzekering bellen?", "Sigortayı arayayım mı?"), ("Ik denk dat de verzekering het vergoedt.", "Bence sigorta karşılar."), ("Niet de natte vloer opruimen voordat je foto's maakt!", "Fotoğraf çekmeden ıslak zemini temizleme!"), ("Nee, de huisarts valt niet onder het eigen risico.", "Hayır, aile hekimi kendi payına dahil değil."), ("We hadden de slang niet goed vastgemaakt.", "Hortumu iyi bağlamamıştık."), ("Alles wordt vergoed!", "Her şey karşılanıyor!")],
298: [("Waarom solliciteert u bij ons?", "Neden bize başvuruyorsunuz?"), ("Vertel eens iets over uzelf!", "Biraz kendinizden bahsedin!"), ("Zal ik je motivatiebrief nalezen?", "Motivasyon mektubunu okuyayım mı?"), ("Ik hoop dat ze me uitnodigen.", "Umarım beni görüşmeye çağırırlar."), ("Niet te veel praten over je zwakke kanten!", "Zayıf yönlerin hakkında çok konuşma!"), ("Nee, ik heb geen Nederlands diploma. Maar wel twaalf jaar ervaring.", "Hayır, Hollanda diplomam yok. Ama on iki yıllık deneyimim var."), ("Ik had mijn cv vergeten mee te nemen.", "Özgeçmişimi getirmeyi unutmuştum."), ("Ik ben aangenomen!", "İşe alındım!")],
299: [("Heb je recht op toeslag?", "Destek hakkın var mı?"), ("Geef de wijziging op tijd door!", "Değişikliği zamanında bildir!"), ("Zal ik je helpen met de aanvraag?", "Başvuruda sana yardım edeyim mi?"), ("Volgende maand krijgen jullie het eerste bedrag.", "Gelecek ay ilk tutarı alacaksınız."), ("Niet te laat aanvragen!", "Çok geç başvurma!"), ("Nee, kinderbijslag hangt niet af van je inkomen.", "Hayır, çocuk parası gelire bağlı değil."), ("Ze hadden te veel toeslag gekregen en moesten het terugbetalen.", "Çok fazla destek almışlardı ve geri ödemeleri gerekti."), ("Goedgekeurd! Huurtoeslag!", "Onaylandı! Kira yardımı!")],
}
S = {
295: {"giris": "Nisan sonu. Mavi zarf geldi. Murat bu yıl vergi beyannamesini ilk kez kendi yapmak istiyor. Elif şüpheli.",
      "satirlar": [
 ("papa", "Dit jaar doe ik de aangifte zelf. Geen hulp.", "Bu yıl beyannameyi kendim yapıyorum. Yardım yok."),
 ("mama", "Weet je je DigiD nog?", "{DigiD} bilgilerini hatırlıyor musun?"),
 ("papa", "Natuurlijk.", "Tabii ki."),
 ("anlatici", "", "Murat bir şifre deniyor. Yanlış. Bir tane daha. Yanlış. Üçüncü deneme. Hesap kilitleniyor."),
 ("papa", "Hij zegt: geblokkeerd. Twintig minuten wachten.", "Kilitlendi diyor. Yirmi dakika beklemek lazım."),
 ("mama", "Is het je wachtwoord met de verjaardag van Can?", "Şifren Can'ın doğum günüyle mi?"),
 ("papa", "... Misschien.", "... Belki."),
 ("anlatici", "", "Yirmi dakika sonra. Giriş. Murat formu açıyor. Neredeyse her şey zaten doldurulmuş."),
 ("papa", "Alles staat er al. Salaris, rente, huis. Wat moet ik dan doen?", "Her şey zaten yazıyor. Maaş, faiz, ev. O zaman ben ne yapacağım?"),
 ("mama", "Controleren. En op versturen drukken.", "Kontrol etmek. Ve gönder'e basmak."),
 ("anlatici", "", "Murat her satırı okuyor. Yavaşça. Sonra bir şey fark ediyor."),
 ("papa", "Hier staat niets over de kosten van mijn opleiding. Die cursus van vorig jaar.", "Burada eğitim masrafımla ilgili hiçbir şey yok. Geçen yılki o kurs."),
 ("mama", "Die mag je aftrekken?", "Onu düşebiliyor musun?"),
 ("papa", "Bram zegt van wel. Hij weet alles van belasting.", "Bram öyle diyor. Vergi hakkında her şeyi biliyor."),
 ("anlatici", "", "Murat kurs ücretini ekliyor. Ekrandaki rakam değişiyor. Kırmızıdan yeşile."),
 ("papa", "We krijgen driehonderd euro terug! Ik ben een genie!", "Üç yüz avro geri alıyoruz! Ben bir dâhiyim!"),
 ("mama", "Bram is een genie. Jij bent de man die zijn wachtwoord vergat.", "Bram dâhi. Sen şifresini unutan adamsın.")]},
296: {"giris": "Enerji şirketinden yıllık hesap geldi. Murat ve Elif avans ödemeyi çok düşük tutmuştu. Şimdi ek ödeme var.",
      "satirlar": [
 ("mama", "We moeten vierhonderd euro bijbetalen.", "Dört yüz avro ek ödememiz lazım."),
 ("papa", "Vierhonderd? We betalen toch elke maand een voorschot?", "Dört yüz mü? Her ay avans ödemiyor muyuz?"),
 ("mama", "Een te laag voorschot. En de winter was koud.", "Çok düşük bir avans. Ve kış soğuktu."),
 ("anlatici", "", "Murat bodruma iniyor. El feneriyle sayaca bakıyor. Yukarı çıkıyor."),
 ("papa", "Wie heeft de verwarming in de badkamer altijd op vijfentwintig?", "Banyodaki kaloriferi hep yirmi beşte kim tutuyor?"),
 ("anlatici", "", "Sessizlik. Deniz tavana bakıyor."),
 ("deniz", "Het is daar koud als ik douche.", "Duş alırken orası soğuk."),
 ("papa", "Een uur lang?", "Bir saat boyunca mı?"),
 ("anlatici", "", "Henk uğruyor. Faturaya bakıyor."),
 ("henk", "Ons contract loopt bijna af, toch? Stap over. Ik doe het elk jaar. Dan krijg je een welkomstbonus.", "Sözleşmeniz bitmek üzere, değil mi? Değiştirin. Ben her yıl yapıyorum. O zaman hoş geldin bonusu alırsınız."),
 ("papa", "Elk jaar een ander bedrijf?", "Her yıl başka bir şirket mi?"),
 ("henk", "Loyaliteit kost geld, Murat. Dat leer je in Nederland.", "Sadakat para eder, Murat. Bunu Hollanda'da öğrenirsin."),
 ("anlatici", "", "Henk ile Murat bilgisayarın başına oturuyor. Üç şirket. Karşılaştırma. Bir tıklama."),
 ("papa", "Klaar. Honderdvijftig euro per jaar goedkoper. En een bonus.", "Bitti. Yılda yüz elli avro daha ucuz. Ve bir bonus."),
 ("mama", "En het voorschot?", "Peki avans?"),
 ("papa", "Dit keer zet ik het hoger. En de badkamer op twintig graden.", "Bu sefer daha yüksek koyuyorum. Ve banyoyu yirmi dereceye."),
 ("deniz", "Achttien voor jou. Twintig voor mij.", "Senin için on sekiz. Benim için yirmi.")]},
297: {"giris": "Cumartesi sabahı. Çamaşır makinesinin hortumu yerinden çıktı. Banyo su içinde. Alt kattaki komşunun tavanında bir leke.",
      "satirlar": [
 ("mama", "Murat! Water! Overal!", "Murat! Su! Her yerde!"),
 ("anlatici", "", "Murat koşuyor. Musluğu kapatıyor. Banyo bir göl. Havlular yüzüyor."),
 ("papa", "De slang van de wasmachine. Die zat los.", "Çamaşır makinesinin hortumu. Gevşemiş."),
 ("anlatici", "", "Kapı çalıyor. Alttaki komşu. Elinde bir fotoğraf: tavanında kahverengi bir leke."),
 ("mevrouw", "Er komt water door mijn plafond.", "Tavanımdan su geliyor."),
 ("papa", "Het spijt me heel erg. Zijn we daarvoor verzekerd, Elif?", "Çok özür dilerim. Bunun için sigortamız var mı, Elif?"),
 ("mama", "Ik denk het. We hebben een inboedelverzekering. En een aansprakelijkheidsverzekering.", "Sanırım. Ev eşyası sigortamız var. Bir de sorumluluk sigortamız."),
 ("henk", "Eerst foto's maken. Voordat je iets opruimt. Anders geloven ze je niet.", "Önce fotoğraf çekin. Bir şeyi temizlemeden önce. Yoksa size inanmazlar."),
 ("anlatici", "", "Murat her yeri fotoğraflıyor. Sonra sigortayı arıyor. Yirmi dakika müzik. Sonra bir ses."),
 ("meneer", "Schade melden? Welke polis heeft u?", "Hasar bildirimi mi? Hangi poliçeniz var?"),
 ("papa", "Eh... de blauwe.", "Iı... mavi olan."),
 ("anlatici", "", "Elif telefonu alıyor. Poliçe numarasını ezbere söylüyor."),
 ("meneer", "Goed. De schade bij de buren valt onder uw aansprakelijkheidsverzekering. Die wordt vergoed.", "Tamam. Komşunuzdaki hasar sorumluluk sigortanıza giriyor. O karşılanacak."),
 ("papa", "En onze badkamer?", "Peki bizim banyo?"),
 ("meneer", "Daar is een eigen risico van honderd euro.", "Onun için yüz avro kendi payınız var."),
 ("anlatici", "", "Akşam. Banyo kuru. Komşu bir kutu kurabiye getiriyor."),
 ("mevrouw", "Bedankt dat jullie zo snel waren. Mijn vorige buren deden niets.", "Bu kadar hızlı davrandığınız için teşekkürler. Önceki komşularım hiçbir şey yapmazdı."),
 ("papa", "Wij zijn de buren met de natte vloer. Maar wel snel.", "Biz ıslak zeminli komşularız. Ama hızlıyız.")]},
298: {"giris": "Elif bir ilkokulda öğretmen yardımcılığına başvurdu. Görüşmeye çağrıldı. Gece önce bütün aile ona prova yaptırıyor.",
      "satirlar": [
 ("deniz", "Ik ben de directeur. Mevrouw, vertel eens iets over uzelf.", "Ben müdürüm. Hanımefendi, biraz kendinizden bahsedin."),
 ("mama", "Ik heb twaalf jaar lesgegeven in Turkije. Op een basisschool.", "Türkiye'de on iki yıl ders verdim. Bir ilkokulda."),
 ("can", "Wat zijn uw sterke kanten?", "Güçlü yönleriniz neler?"),
 ("mama", "Ik ben geduldig. En ik spreek twee talen. Dat helpt kinderen die nog geen Nederlands spreken.", "Sabırlıyım. Ve iki dil konuşuyorum. Bu, henüz Hollandaca konuşmayan çocuklara yardımcı olur."),
 ("papa", "En uw zwakke kanten?", "Peki zayıf yönleriniz?"),
 ("mama", "Mijn man.", "Kocam."),
 ("anlatici", "", "Herkes gülüyor. Murat bile."),
 ("anlatici", "", "Ertesi gün. Okul. Uzun bir masa. Karşısında üç kişi. Elif'in elleri titriyor."),
 ("mevrouw", "Waarom wilt u hier werken?", "Neden burada çalışmak istiyorsunuz?"),
 ("anlatici", "", "Elif bir an duruyor. Sonra Yusuf'u düşünüyor. Okul bahçesinde yalnız duran Yusuf'u."),
 ("mama", "Omdat ik weet hoe het voelt als je de taal niet spreekt. Mijn man wist het ook. Mijn dochter ook. Ik wil die kinderen helpen.", "Çünkü dili konuşamamanın nasıl bir his olduğunu biliyorum. Kocam da biliyordu. Kızım da. O çocuklara yardım etmek istiyorum."),
 ("anlatici", "", "Masada bir sessizlik. Müdür not alıyor. Sonra gülümsüyor."),
 ("anlatici", "", "Üç gün sonra. Elif mutfakta. Telefon çalıyor. Dinliyor. Sonra telefonu kapatıp mutfakta tek başına zıplıyor."),
 ("can", "Mama? Waarom spring je?", "Anne? Neden zıplıyorsun?"),
 ("mama", "Ik ben aangenomen! Na de zomer begin ik!", "İşe alındım! Yazdan sonra başlıyorum!"),
 ("papa", "Gefeliciteerd! Mijn vrouw, de onderwijsassistent.", "Tebrikler! Karım, öğretmen yardımcısı."),
 ("mama", "Voor nu. Over vier jaar ben ik weer lerares.", "Şimdilik. Dört yıl sonra yine öğretmen olacağım.")]},
299: {"giris": "Fatima'nın elinde bir mektup var. Belediyeden. Hollandacası henüz yeterli değil. Elif'e getiriyor. Kira yardımı başvurusu.",
      "satirlar": [
 ("mevrouw", "Elif, kun je me helpen? Ik begrijp deze brief niet.", "Elif, bana yardım edebilir misin? Bu mektubu anlamıyorum."),
 ("mama", "Natuurlijk. Laat eens zien.", "Tabii. Göster bakayım."),
 ("anlatici", "", "Elif mektubu okuyor. Fatima endişeyle bekliyor."),
 ("mama", "Je hebt misschien recht op huurtoeslag. Dat is geld van de overheid. Voor mensen met een laag inkomen.", "Belki kira yardımı hakkın var. Bu devletten gelen para. Düşük gelirli insanlar için."),
 ("mevrouw", "Gratis geld? Moet ik het later terugbetalen?", "Bedava para mı? Sonra geri ödemem gerekiyor mu?"),
 ("mama", "Alleen als je inkomen verandert en je het niet doorgeeft. Daarom moet je alles goed invullen.", "Sadece gelirin değişir ve bildirmezsen. O yüzden her şeyi doğru doldurman lazım."),
 ("anlatici", "", "İki kadın bilgisayarın başına oturuyor. Uzun bir form. Gelir. Kira. Çocuklar."),
 ("mevrouw", "Wat is 'toetsingsinkomen'?", "Değerlendirme geliri ne demek?"),
 ("mama", "Geen idee. Ik zoek het op.", "Hiçbir fikrim yok. Arayıp bakayım."),
 ("anlatici", "", "Bir saat sonra. Form tamam. Gönder."),
 ("mama", "Toen wij hier kwamen, hielp de buurvrouw ons met alles. Nu help ik jou.", "Biz buraya geldiğimizde komşu kadın bize her şeyde yardım etmişti. Şimdi ben sana yardım ediyorum."),
 ("mevrouw", "En later help ik iemand anders.", "Ben de sonra başka birine yardım edeceğim."),
 ("anlatici", "", "Altı hafta sonra. Fatima kapıda, elinde bir mektup ve bir tabak dolusu kurabiye."),
 ("mevrouw", "Goedgekeurd! Honderdtwintig euro per maand!", "Onaylandı! Ayda yüz yirmi avro!"),
 ("mama", "Zie je? Gelukt.", "Gördün mü? Oldu."),
 ("mevrouw", "Deze koekjes zijn voor jou. Zelfgemaakt. Recept van mijn moeder.", "Bu kurabiyeler senin için. Ev yapımı. Annemin tarifi."),
 ("can", "Mag ik er ook een? Ik heb ook geholpen. Ik was stil.", "Ben de bir tane alabilir miyim? Ben de yardım ettim. Sessiz durdum.")]},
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
