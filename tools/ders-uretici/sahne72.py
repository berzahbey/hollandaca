# Sahne, hayal ve kalıplar: 385-389 (aşama 4).
import json, sys
H = {
385: {"even": "Biri kapıdan başını uzatıyor, gülümsüyor: bir saniyecik. Hiç rahatsız etmiyor.", "gerust": "Biri sana kapıyı açıyor ve eliyle içeriyi gösteriyor: buyur, çekinme.", "toch": "Biri kaşlarını kaldırıp sana bakıyor: sen de biliyorsun, değil mi?"},
386: {"hoe eerder hoe beter": "Bir takvim. Bugün işaretli. Yarın değil, haftaya değil. Bugün.", "steeds beter": "Bir merdivenin basamakları. Her gün bir basamak yukarı.", "net zo ... als": "İki kişi yan yana, aynı inatçı yüz ifadesiyle kollarını kavuşturmuş."},
387: {"het personeelstekort": "Bir dükkânın camında üç ayrı ilan: personel aranıyor. Hemen başlanabilir.", "de vacature": "Telefonda bir iş ilanı. Altında bir düğme: hemen başvur.", "krap": "Bir masada on iş, iki kişi. Herkes birden fazla iş yapıyor."},
388: {"de bibliotheek": "Uzun raflar, sessizlik, bir köşede yerde oturmuş okuyan bir çocuk.", "uitlezen": "Gece yarısı. Son sayfa. Kitabı kapatıyorsun ve bir süre tavana bakıyorsun.", "het hoofdpersonage": "Bir kitabın içinden biri sana bakıyor. Onu yıllardır tanıyormuş gibisin."},
389: {"het vredesoverleg": "Uzun bir masa. Bayraklar. Herkes kibar ama kimse gülümsemiyor.", "de humanitaire hulp": "Bir sınırda bekleyen beyaz kamyonlar. Üstlerinde mavi bir logo.", "bemiddelen": "İki kişinin arasında biri duruyor, ikisine de dönüp sakin bir sesle konuşuyor."},
}
K = {
385: [("Mag ik even binnenkomen?", "Bir dakika içeri girebilir miyim?"), ("Kom maar binnen, hoor!", "Gel içeri, buyur!"), ("Zullen we eens koffie drinken?", "Bir ara kahve içelim mi?"), ("Je komt toch ook?", "Sen de geliyorsun, değil mi?"), ("Niet 'geef me' zeggen, maar 'mag ik even'!", "'Ver bana' deme, 'bir alabilir miyim' de!"), ("Nee, ik ben niet boos. Ik zeg het wel even direct.", "Hayır, kızgın değilim. Sadece biraz doğrudan söylüyorum."), ("Ik had 'maar' vergeten en het klonk als een bevel.", "'Maar'ı unutmuştum ve bir emir gibi duyuldu."), ("Ze lachte! Het klonk vriendelijk!", "Güldü! Kibar duyuldu!")],
386: [("Hoe lang wil je nog wachten?", "Daha ne kadar beklemek istiyorsun?"), ("Doe het nu, hoe eerder hoe beter!", "Şimdi yap, ne kadar erken o kadar iyi!"), ("Zullen we samen naar de dokter gaan?", "Doktora birlikte gidelim mi?"), ("Na de operatie gaat het steeds beter.", "Ameliyattan sonra giderek daha iyi olacak."), ("Niet net zo koppig zijn als je vader!", "Baban kadar inatçı olma!"), ("Nee, het wordt niet vanzelf beter. Het wordt steeds erger.", "Hayır, kendiliğinden iyileşmiyor. Giderek kötüleşiyor."), ("Ik had veel eerder moeten gaan.", "Çok daha önce gitmeliydim."), ("Hij loopt steeds beter! Zonder stok!", "Giderek daha iyi yürüyor! Bastonsuz!")],
387: [("Hoe is de arbeidsmarkt nu?", "İş piyasası şimdi nasıl?"), ("Vraag om een vast contract!", "Kalıcı sözleşme iste!"), ("Zal ik op die vacature reageren?", "O ilana başvurayım mı?"), ("Volgend jaar is het tekort nog groter.", "Seneye eksiklik daha da büyük olacak."), ("Niet blijven werken als uitzendkracht als je een vast contract kunt krijgen!", "Kalıcı sözleşme alabiliyorsan geçici işçi olarak çalışmaya devam etme!"), ("Nee, in de zorg is geen werkloosheid. Er is overal werk.", "Hayır, sağlıkta işsizlik yok. Her yerde iş var."), ("Ik had nooit gedacht dat ze mij zouden vragen.", "Bana soracaklarını hiç düşünmemiştim."), ("Een vast contract! Na zes jaar!", "Kalıcı sözleşme! Altı yıl sonra!")],
388: [("Hoeveel boeken mag je lenen?", "Kaç kitap ödünç alabilirsin?"), ("Breng de boeken op tijd terug!", "Kitapları zamanında geri getir!"), ("Zal ik je een boek aanraden?", "Sana bir kitap önereyim mi?"), ("Ik denk dat ik het vanavond uitlees.", "Bence bu akşam bitiririm."), ("Niet het einde verklappen!", "Sonu söyleme!"), ("Nee, een luisterboek is ook lezen. Met je oren.", "Hayır, sesli kitap da okumaktır. Kulaklarınla."), ("Ik had nog nooit een Nederlandse roman uitgelezen.", "Hiç Hollandaca bir romanı bitirmemiştim."), ("Mijn eerste Nederlandse roman! Helemaal uit!", "İlk Hollandaca romanım! Tamamen bitti!")],
389: [("Komt er een staakt-het-vuren?", "Ateşkes olacak mı?"), ("Kijk eerst wat er echt gebeurt!", "Önce gerçekte ne olduğuna bak!"), ("Zullen we iets sturen voor de humanitaire hulp?", "İnsani yardım için bir şey gönderelim mi?"), ("Ik hoop dat het vredesoverleg lukt.", "Umarım barış görüşmeleri başarılı olur."), ("Niet te snel blij zijn!", "Çok çabuk sevinme!"), ("Nee, vrede betekent niet meteen dat je terug kunt.", "Hayır, barış hemen geri dönebileceğin anlamına gelmez."), ("Ze hadden twee jaar geen nieuws gehad van haar opa.", "İki yıl boyunca dedesinden haber alamamışlardı."), ("Haar opa leeft! Ze heeft hem gesproken!", "Dedesi yaşıyor! Onunla konuştu!")],
}
S = {
385: {"giris": "Fatima'nın Hollandacası her ay daha iyi. Ama bir sorun var: herkes onu kaba buluyor. Elif nedenini biliyor. Bir kafede ona küçük kelimeleri öğretiyor.",
      "satirlar": [
 ("mevrouw", "Gisteren zei ik in de winkel: 'Geef me brood.' De vrouw keek heel boos.", "Dün dükkânda 'Ver bana ekmek' dedim. Kadın çok kızgın baktı."),
 ("mama", "Dat is correct Nederlands. Maar het klinkt als een bevel. Je mist de kleine woordjes.", "Bu doğru Hollandaca. Ama emir gibi duyuluyor. Küçük kelimeler eksik."),
 ("mevrouw", "Welke kleine woordjes?", "Hangi küçük kelimeler?"),
 ("mama", "Even. Maar. Eens. Toch. Ze betekenen bijna niks. Maar zonder ze klink je als een robot. Of als een generaal.", "Even. Maar. Eens. Toch. Neredeyse hiçbir anlamları yok. Ama onlarsız bir robot gibi konuşursun. Ya da bir general gibi."),
 ("anlatici", "", "Garson geliyor. Elif Fatima'ya bakıyor. Bir sınav."),
 ("mevrouw", "Mag ik... even... een koffie?", "Bir... kahve... alabilir miyim?"),
 ("meneer", "Natuurlijk! Komt eraan.", "Tabii! Hemen geliyor."),
 ("anlatici", "", "Garson gülümsüyor. Fatima Elif'e bakıyor. Gözleri kocaman."),
 ("mevrouw", "Hij lachte! Door één woord!", "Güldü! Bir kelime sayesinde!"),
 ("mama", "'Even' maakt het klein. Alsof je bijna niks vraagt. Nu 'maar'. 'Kom maar binnen.' 'Ga maar zitten.' Dat betekent: het mag, het is oké.", "'Even' küçültür. Neredeyse hiçbir şey istemiyormuşsun gibi. Şimdi 'maar'. 'Gel içeri.' 'Otur bakalım.' Bu şu demek: olur, sorun yok."),
 ("mevrouw", "En 'toch'?", "Peki 'toch'?"),
 ("mama", "'Je komt toch ook?' Dat betekent: ik verwacht dat je komt. Ik weet het eigenlijk al.", "'Sen de geliyorsun, değil mi?' Bu şu demek: gelmeni bekliyorum. Aslında biliyorum zaten."),
 ("anlatici", "", "Bir hafta sonra. Fatima Elif'i arıyor."),
 ("mevrouw", "Elif! Ik zei vandaag tegen de juf van Yusuf: 'Mag ik u eens iets vragen?' En ze nam twintig minuten de tijd!", "Elif! Bugün Yusuf'un öğretmenine 'Size bir şey sorabilir miyim?' dedim. Ve yirmi dakika ayırdı!"),
 ("mama", "Dat komt door 'eens'. Gerust, het werkt altijd.", "Bu 'eens' sayesinde. Çekinme, her zaman işe yarar."),
 ("mevrouw", "Gerust? Wat betekent gerust?", "'Gerust' mu? 'Gerust' ne demek?"),
 ("mama", "Dat leer ik je de volgende keer. Kom maar eens langs.", "Onu sana bir dahaki sefere öğretirim. Bir ara uğra.")]},
386: {"giris": "Dedenin kalçası aylardır ağrıyor. Ortopedist ameliyat önerdi. Dede istemiyor. Elif ve Murat pazar günü Rotterdam'a gidiyor. İkna etmeye.",
      "satirlar": [
 ("opa", "Een operatie? Op mijn leeftijd? Nee. Het gaat vanzelf over.", "Ameliyat mı? Bu yaşta mı? Hayır. Kendiliğinden geçer."),
 ("mama", "Het gaat niet vanzelf over, pap. Het wordt steeds erger. Vorig jaar liep je nog naar de markt. Nu niet eens naar de bakker.", "Kendiliğinden geçmez, baba. Giderek kötüleşiyor. Geçen yıl hâlâ pazara yürüyordun. Şimdi fırına bile yürüyemiyorsun."),
 ("opa", "De bakker is ver.", "Fırın uzak."),
 ("oma", "De bakker is om de hoek, Ahmet.", "Fırın köşede, Ahmet."),
 ("anlatici", "", "Murat bir şey hatırlıyor. Kendi dizi. Üç hafta bekleyişi."),
 ("papa", "Opa, ik wachtte drie weken met mijn knie. De dokter zei: hoe langer je wacht, hoe moeilijker het wordt. Hoe eerder, hoe beter.", "Dede, ben dizimle üç hafta bekledim. Doktor dedi ki: ne kadar uzun beklersen o kadar zorlaşır. Ne kadar erken, o kadar iyi."),
 ("opa", "Jij bent jong. Ik ben tweeënzeventig.", "Sen gençsin. Ben yetmiş iki yaşındayım."),
 ("mama", "Juist daarom. Hoe ouder je wordt, hoe belangrijker het is dat je kunt lopen.", "Tam da bu yüzden. İnsan ne kadar yaşlanırsa yürüyebilmesi o kadar önemli olur."),
 ("anlatici", "", "Dede kollarını kavuşturuyor. Yüzü inatçı. Anneanne gülüyor."),
 ("oma", "Kijk. Hij is net zo koppig als jij, Elif. Precies hetzelfde gezicht.", "Bak. Senin kadar inatçı, Elif. Tamamen aynı yüz."),
 ("mama", "Ik ben lang niet zo koppig als hij.", "Ben onun kadar inatçı değilim, yakından bile."),
 ("anlatici", "", "Herkes Elif'e bakıyor. Elif'in kolları da kavuşturulmuş. Elif fark ediyor. Kollarını indiriyor."),
 ("opa", "Als ik het doe... kan ik dan weer met Can voetballen?", "Yaparsam... yine Can'la futbol oynayabilir miyim?"),
 ("papa", "Zes weken na de operatie loop je steeds beter. Na drie maanden voetbal je.", "Ameliyattan altı hafta sonra giderek daha iyi yürürsün. Üç ay sonra futbol oynarsın."),
 ("anlatici", "", "Dede uzun süre camdan dışarı bakıyor. Sonra çok yavaşça başını sallıyor."),
 ("opa", "Goed. Maar alleen voor Can.", "Peki. Ama sadece Can için."),
 ("oma", "Natuurlijk. Niet voor mij. Ik ben maar je vrouw. Vijfenveertig jaar.", "Tabii. Benim için değil. Ben sadece karınım. Kırk beş yıllık.")]},
387: {"giris": "Karim altı yıldır geçici işçi olarak kamyon şoförlüğü yapıyor. Her yıl yeni bir sözleşme, hiç güvence yok. Bir akşam Henk'in bahçesinde haberi veriyor.",
      "satirlar": [
 ("meneer", "Zes jaar uitzendkracht. Elk jaar zeiden ze: volgend jaar misschien een vast contract. Elk jaar niks.", "Altı yıl geçici işçi. Her yıl dediler: seneye belki kalıcı sözleşme. Her yıl hiçbir şey."),
 ("henk", "En nu?", "Ya şimdi?"),
 ("meneer", "Nu hebben ze geen chauffeurs. Er is een enorm personeelstekort. Drie collega's zijn met pensioen. Twee zijn naar Duitsland gegaan.", "Şimdi şoförleri yok. Çok büyük bir personel eksikliği var. Üç meslektaş emekli oldu. İkisi Almanya'ya gitti."),
 ("papa", "De arbeidsmarkt is krap. Overal. Bij ons zoeken we ook al een jaar.", "İş piyasası dar. Her yerde. Biz de bir yıldır arıyoruz."),
 ("meneer", "Vandaag belde mijn baas. Hij zei: Karim, wil je een vast contract? Voordat je ook weggaat?", "Bugün patronum aradı. Karim, kalıcı sözleşme ister misin, dedi? Sen de gitmeden önce?"),
 ("henk", "Wat zei je?", "Ne dedin?"),
 ("meneer", "Ik zei: misschien.", "Belki dedim."),
 ("papa", "Misschien? Na zes jaar?", "Belki mi? Altı yıl sonra mı?"),
 ("meneer", "Bram zei tegen jou toch: nooit meteen ja op het eerste bod. Jij vertelde het mij.", "Bram sana söylemişti ya: ilk teklife asla hemen evet deme. Sen bana anlattın."),
 ("anlatici", "", "Murat gülüyor. Henk de."),
 ("meneer", "Ik zei: misschien. Als ik ook een salarisverhoging krijg. En niet meer elk weekend.", "Belki dedim. Bir de maaş artışı alırsam. Ve artık her hafta sonu değil."),
 ("henk", "En?", "Ee?"),
 ("meneer", "Morgen teken ik. Vast contract. Vijf procent meer. Eén weekend per maand.", "Yarın imzalıyorum. Kalıcı sözleşme. Yüzde beş fazla. Ayda bir hafta sonu."),
 ("anlatici", "", "Fatima pencereden bakıyor. Gülümsüyor. Sonra Yusuf koşarak geliyor."),
 ("anlatici", "", "Yusuf babasının bacağına sarılıyor. Bir şey anlamadan. Sadece herkes mutlu olduğu için."),
 ("meneer", "Met een vast contract kan ik eindelijk een hypotheek krijgen. Misschien. Over een paar jaar.", "Kalıcı sözleşmeyle sonunda konut kredisi alabilirim. Belki. Birkaç yıl sonra."),
 ("henk", "Niet te snel. Eerst vieren. Ik heb nog een fles alcoholvrije champagne. Van mijn verjaardag.", "Çok acele etme. Önce kutlama. Bende bir şişe alkolsüz şampanya var. Doğum günümden.")]},
388: {"giris": "Cumartesi. Kütüphane. Deniz kaç kitap alabileceğini soruyor. Murat'ın gözü bir tabelaya takılıyor: sesli kitaplar, ücretsiz, üyelere.",
      "satirlar": [
 ("deniz", "Hoeveel boeken mag ik lenen?", "Kaç kitap ödünç alabilirim?"),
 ("mevrouw", "Tot je achttiende is het gratis. Je mag er twintig tegelijk.", "On sekiz yaşına kadar ücretsiz. Aynı anda yirmi tane alabilirsin."),
 ("deniz", "Twintig! Dan neem ik er tien. De rest volgende week.", "Yirmi! O zaman on tane alıyorum. Kalanı haftaya."),
 ("anlatici", "", "Deniz raflar arasında kayboluyor. Murat bir tabelanın önünde duruyor."),
 ("papa", "Luisterboeken? Gratis?", "Sesli kitaplar mı? Ücretsiz mi?"),
 ("mevrouw", "Met uw pasje. In de app. Duizenden titels. Ook in het Nederlands. Langzaam voorgelezen, als u wilt.", "Kartınızla. Uygulamada. Binlerce başlık. Hollandaca da. İsterseniz yavaş okunmuş."),
 ("papa", "Ik heb nog nooit een Nederlandse roman uitgelezen. Vijf jaar hier. Geen één.", "Hiç Hollandaca bir romanı bitirmedim. Beş yıldır buradayım. Bir tane bile."),
 ("mevrouw", "Dan raad ik u iets aan. Kort, mooi, niet te moeilijk. Over een man die zijn dorp verlaat.", "O zaman size bir şey önereyim. Kısa, güzel, çok zor değil. Köyünü bırakan bir adam hakkında."),
 ("anlatici", "", "Murat uygulamayı indiriyor. Kitabı seçiyor. Üç yüz sayfa. Dokuz saat."),
 ("anlatici", "", "Pazartesi. Bisiklette. Kulaklıkta yumuşak bir ses. Köyünü bırakan bir adam. Murat bir trafik ışığında bekliyor ve ışığın yeşile döndüğünü fark etmiyor."),
 ("anlatici", "", "Arkasında biri zil çalıyor. Murat irkilip pedal çeviriyor."),
 ("anlatici", "", "İki hafta sonra. Gece yarısı. Murat salonda, kulaklıklarla. Son bölüm. Elif odadan çıkıyor."),
 ("mama", "Murat, het is twaalf uur.", "Murat, saat on iki."),
 ("papa", "Nog tien minuten. Hij komt bijna thuis. In zijn dorp. Na dertig jaar.", "On dakika daha. Neredeyse eve varıyor. Köyüne. Otuz yıl sonra."),
 ("anlatici", "", "Elif bir şey demiyor. Yanına oturuyor. Bir kulaklığı alıyor. İkisi birlikte son on dakikayı dinliyor."),
 ("papa", "Mijn eerste Nederlandse roman. Helemaal uit.", "İlk Hollandaca romanım. Tamamen bitti."),
 ("mama", "Neem hem mee naar mijn boekenclub. Ze zullen het een goede mening vinden: 'Ik huilde op de fiets.'", "Onu okuma kulübüme getir. İyi bir yorum bulacaklar: 'Bisiklette ağladım.'"),
 ("deniz", "Ik heb er al zeven uit. Van de tien.", "Ben ondan yedisini bitirdim bile.")]},
389: {"giris": "Akşam haberleri. Mila'nın ülkesinde barış görüşmeleri başladı. Deniz yerinden fırlıyor. Mila'yı aramak istiyor.",
      "satirlar": [
 ("meneer", "Onder bemiddeling van de Verenigde Naties is vandaag vredesoverleg begonnen. Er geldt een tijdelijk staakt-het-vuren.", "Birleşmiş Milletler'in arabuluculuğunda bugün barış görüşmeleri başladı. Geçici bir ateşkes geçerli."),
 ("deniz", "Dat is het land van Mila! Er is vrede!", "Bu Mila'nın ülkesi! Barış var!"),
 ("mama", "Nog niet, schat. Ze praten. Dat is een begin.", "Henüz değil, canım. Konuşuyorlar. Bu bir başlangıç."),
 ("deniz", "Mag ik Mila bellen?", "Mila'yı arayabilir miyim?"),
 ("anlatici", "", "Deniz arıyor. Bir süre konuşuyor. Sonra sessizleşiyor. Telefonu kapatıyor."),
 ("deniz", "Mila zegt dat haar moeder huilt. Van blij. En van bang.", "Mila annesinin ağladığını söylüyor. Mutluluktan. Ve korkudan."),
 ("papa", "Allebei tegelijk. Dat snap ik.", "İkisi birden. Bunu anlıyorum."),
 ("deniz", "Waarom bang? Er is toch een staakt-het-vuren?", "Neden korku? Ateşkes var ya?"),
 ("mama", "Er waren al drie keer staakt-het-vurens. Drie keer begon het daarna weer. Dus je hoopt. Maar je bent niet te snel blij.", "Zaten üç kere ateşkes oldu. Üç kere sonra yine başladı. O yüzden umut ediyorsun. Ama çok çabuk sevinmiyorsun."),
 ("anlatici", "", "İki gün sonra. Gıda bankası. Mila'nın annesi Elif'in yanına geliyor. Elinde bir telefon."),
 ("mevrouw", "Mijn vader. Mila's opa. Twee jaar geen nieuws. Nu is er weer telefoon. Door het staakt-het-vuren. Hij leeft.", "Babam. Mila'nın dedesi. İki yıl haber yok. Şimdi yine telefon var. Ateşkes sayesinde. Yaşıyor."),
 ("anlatici", "", "Elif hiçbir şey söylemiyor. Kadına sarılıyor. Etraftaki gönüllüler durup bakıyor."),
 ("anlatici", "", "Arka tarafta Mila ve Deniz bir masada. Bir kart yapıyorlar. Dedesine. İki dilde."),
 ("deniz", "Hoe zeg je 'ik mis je' in jouw taal?", "Senin dilinde 'seni özledim' nasıl denir?"),
 ("anlatici", "", "Mila söylüyor. Deniz tekrarlıyor. Yanlış. Mila gülüyor. Bir daha. Bu sefer doğru."),
 ("mama", "Ik weet niet of er vrede komt. Maar vandaag is er een opa die leeft. Dat is genoeg voor vandaag.", "Barış gelir mi bilmiyorum. Ama bugün yaşayan bir dede var. Bugün için bu yeter.")]},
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
