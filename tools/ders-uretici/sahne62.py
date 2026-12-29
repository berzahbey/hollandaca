# Sahne, hayal ve kalıplar: 335-339 (aşama 4, haberler).
import json, sys
H = {
335: {"de trekker": "Otoyolda yüzlerce yeşil traktör, ters asılmış bayraklar. Korna sesleri.", "de stikstof": "Bir tarlada kuşlar yok. Bir hendekte yeşil bir yosun tabakası.", "het boerenbedrijf": "Bir ahırın önünde yaşlı bir adam ve genç bir adam. Biri anahtarı ötekine uzatıyor."},
336: {"de column": "Cumartesi gazetesi. Kahve. Bir köşe yazısı, yanında yazarın gülümseyen küçük fotoğrafı.", "enerzijds": "Bir elinde bir şey, öbür elinde başka bir şey. İkisini de tartıyorsun.", "kortom": "Uzun bir konuşmanın sonunda biri ellerini masaya koyuyor: özetle."},
337: {"voorlopig": "Bir peron. Ekranda tek bir kelime: gecikme. Ne kadar? Belli değil.", "inmiddels": "Az önce duman vardı. Şimdi sadece ıslak, kararmış bir duvar.", "destijds": "Siyah beyaz bir fotoğraf. Su basmış bir köy. Bir çatıda bir aile."},
338: {"de moskee": "Cuma öğlen. Ayakkabılar kapının önünde sıra sıra. İçeriden alçak bir ses.", "de kerk": "Pazar sabahı bir çan sesi. Mahallenin üstünde yayılıyor.", "respecteren": "Biri dua ederken öbürü sessizce bekliyor. Sonra ikisi birlikte çay içiyor."},
339: {"het museum": "Loş bir salon. Camekânların içinde eski kilimler, bakır cezveler, bir saz.", "de recensie": "Gazetede dört yıldız. Altında tek bir cümle: kaçırmayın.", "uitverkocht": "Gişede bir tabela: bütün biletler satıldı. Arkanda iç çeken bir kuyruk."},
}
K = {
335: [("Waarom protesteren de boeren?", "Çiftçiler neden protesto ediyor?"), ("Lees eerst wat de regels zijn!", "Önce kuralların ne olduğunu oku!"), ("Zal ik je helpen met het bedrijf?", "Çiftlikte sana yardım edeyim mi?"), ("Ik denk dat er minder boeren komen.", "Bence daha az çiftçi olacak."), ("Niet zeggen dat boeren de natuur kapotmaken!", "Çiftçiler doğayı mahvediyor deme!"), ("Nee, de regering wil de boeren niet weg. Ze wil minder stikstof.", "Hayır, hükümet çiftçilerin gitmesini istemiyor. Daha az azot istiyor."), ("Mijn vader had het bedrijf al aan mijn broer gegeven.", "Babam çiftliği zaten kardeşime vermişti."), ("Mijn broer heeft zijn eerste oogst binnen!", "Kardeşim ilk hasadını kaldırdı!")],
336: [("Wat is jouw standpunt?", "Senin görüşün ne?"), ("Geef eerst je argumenten!", "Önce argümanlarını ver!"), ("Zullen we het enerzijds-anderzijds bekijken?", "Bir yandan öbür yandan bakalım mı?"), ("Volgens de schrijver is thuiswerken beter.", "Yazara göre evden çalışmak daha iyi."), ("Niet alleen je eigen kant zien!", "Sadece kendi tarafını görme!"), ("Nee, dat is geen argument. Dat is een gevoel.", "Hayır, bu bir argüman değil. Bu bir duygu."), ("Ik had alleen de kop gelezen, niet de column.", "Sadece başlığı okumuştum, köşe yazısını değil."), ("Kortom: een negen voor je betoog!", "Özetle: tartışma yazına dokuz!")],
337: [("Hoe lang duurt het voorlopig?", "Şimdilik ne kadar sürüyor?"), ("Blijf voorlopig binnen!", "Şimdilik içeride kal!"), ("Zal ik intussen eten maken?", "Bu arada yemek yapayım mı?"), ("Binnenkort rijden de treinen weer.", "Yakında trenler yeniden çalışacak."), ("Niet zeggen dat het klaar is, het is nog niet uiteindelijk!", "Bitti deme, daha sonuç belli değil!"), ("Nee, tot nu toe is er niemand gewond.", "Hayır, şimdiye kadar yaralanan yok."), ("Destijds hadden ze geen waarschuwing gekregen.", "O zamanlar hiç uyarı almamışlardı."), ("Uiteindelijk ben ik om negen uur thuis!", "Sonunda saat dokuzda evdeyim!")],
338: [("Ben jij gelovig?", "Sen inançlı mısın?"), ("Doe je schoenen uit in de moskee!", "Camide ayakkabılarını çıkar!"), ("Zullen we samen naar de kerstmarkt gaan?", "Birlikte Noel pazarına gidelim mi?"), ("Ik denk dat iedereen mag geloven wat hij wil.", "Bence herkes istediğine inanabilir."), ("Niet lachen om het geloof van een ander!", "Başkasının inancıyla dalga geçme!"), ("Nee, Henk gelooft niet. Maar hij respecteert het.", "Hayır, Henk inanmıyor. Ama saygı duyuyor."), ("Ik had gedacht dat Emma geen feestdagen had.", "Emma'nın bayramı olmadığını sanmıştım."), ("Ze komen allebei op ons Suikerfeest!", "İkisi de bizim Şeker Bayramımıza geliyor!")],
339: [("Hoeveel sterren geeft de krant?", "Gazete kaç yıldız veriyor?"), ("Koop de kaartjes nu, voor het uitverkocht is!", "Biletler tükenmeden şimdi al!"), ("Zullen we naar de tentoonstelling gaan?", "Sergiye gidelim mi?"), ("Ik denk dat het een goede recensie krijgt.", "Bence iyi bir eleştiri alacak."), ("Niet de kunst aanraken!", "Sanat eserine dokunma!"), ("Nee, dat is geen Turks tapijt. Dat is een Perzisch tapijt.", "Hayır, bu Türk halısı değil. Bu bir İran halısı."), ("Ze hadden het bordje verkeerd geschreven.", "Tabelayı yanlış yazmışlardı."), ("Ze hebben het bordje veranderd! Dankzij papa!", "Tabelayı değiştirdiler! Babam sayesinde!")],
}
S = {
335: {"giris": "Haberlerde çiftçi protestoları. Aynı hafta Türkiye'den bir görüntülü arama: Murat'ın babası köydeki çiftliği Murat'ın kardeşine devrediyor.",
      "satirlar": [
 ("anlatici", "", "Ekranda Türkiye. Bir ahırın önünde Murat'ın kardeşi. Arkada tavuklar. Babası bir taburede oturuyor."),
 ("papa", "Mijn broer zegt dat vader hem het bedrijf geeft. Vanaf deze zomer.", "Kardeşim babamın çiftliği ona verdiğini söylüyor. Bu yazdan itibaren."),
 ("mama", "Wat leuk! Wil hij het?", "Ne güzel! O istiyor mu?"),
 ("papa", "Hij is bang. Er zijn bijna geen jonge boeren meer in het dorp. Iedereen gaat naar de stad.", "Korkuyor. Köyde neredeyse hiç genç çiftçi kalmadı. Herkes şehre gidiyor."),
 ("anlatici", "", "Aynı akşam haberlerde: Hollanda'da yüzlerce traktör Lahey'e doğru."),
 ("meneer", "Duizenden boeren protesteren tegen de nieuwe stikstofregels. Sommige bedrijven worden misschien uitgekocht.", "Binlerce çiftçi yeni azot kurallarına karşı protesto ediyor. Bazı çiftliklerin belki satın alınıp kapatılacak."),
 ("papa", "Hier willen ze minder boeren. Daar zijn er te weinig.", "Burada daha az çiftçi istiyorlar. Orada çok az var."),
 ("anlatici", "", "Ertesi gün Henk bahçe çitinin üstünden konuşuyor."),
 ("henk", "Mijn opa was boer. In Friesland. Destijds had iedereen tien koeien en een paard. Nu heeft één boer vierhonderd koeien.", "Dedem çiftçiydi. Friesland'da. O zamanlar herkesin on ineği ve bir atı vardı. Şimdi bir çiftçinin dört yüz ineği var."),
 ("papa", "En de natuur?", "Peki doğa?"),
 ("henk", "Enerzijds hebben ze gelijk. Er is te veel stikstof. Anderzijds: wie maakt ons eten?", "Bir yandan haklılar. Çok fazla azot var. Öte yandan: yemeğimizi kim yapacak?"),
 ("anlatici", "", "Murat o akşam kardeşini arıyor. Uzun bir konuşma. Bu sefer Türkçe, ama Hollanda'dan bir fikirle."),
 ("papa", "Ik zei tegen mijn broer: maak het klein en goed. Biologisch. Mensen in de stad betalen daar meer voor.", "Kardeşime dedim ki: küçük ve iyi yap. Organik. Şehirdeki insanlar buna daha fazla para veriyor."),
 ("anlatici", "", "Altı ay sonra. Bir fotoğraf geliyor. Kardeşi bir tarlada, elinde bir kasa domates. Yanında el yazısıyla bir tabela: organik, köyden."),
 ("mama", "Zijn eerste oogst!", "İlk hasadı!"),
 ("papa", "Volgend jaar wil hij online verkopen. Hij vraagt of ik een website maak.", "Seneye internetten satmak istiyor. Bir web sitesi yapıp yapamayacağımı soruyor."),
 ("deniz", "Papa, jij kunt geen website maken. Jij kunt niet eens je wachtwoord onthouden.", "Baba, sen web sitesi yapamazsın. Şifreni bile hatırlayamıyorsun.")]},
336: {"giris": "Deniz'in okulunda bir ödev: bir tartışma yazısı. Konu: okulda telefon yasağı olmalı mı? Deniz yasağa karşı. Ama öğretmen iki tarafı da istiyor.",
      "satirlar": [
 ("deniz", "Een telefoonverbod is stom. Klaar. Dat is mijn betoog.", "Telefon yasağı aptalca. Bitti. Bu benim yazım."),
 ("mama", "Dat is geen betoog. Dat is een gevoel.", "Bu bir yazı değil. Bu bir duygu."),
 ("papa", "Een goede column heeft argumenten. Voor én tegen. Enerzijds, anderzijds.", "İyi bir köşe yazısının argümanları vardır. Lehte ve aleyhte. Bir yandan, öte yandan."),
 ("deniz", "Maar ik ben niet anderzijds. Ik ben alleen enerzijds.", "Ama ben öte yanda değilim. Ben sadece bir yandayım."),
 ("anlatici", "", "Murat cumartesi gazetesini alıyor. Bir köşe yazısı açıyor. Yüksek sesle okuyor."),
 ("papa", "'Enerzijds is de telefoon handig: kinderen kunnen hun ouders bellen. Anderzijds kijken ze in de pauze niet meer naar elkaar.'", "'Bir yandan telefon kullanışlı: çocuklar velilerini arayabiliyor. Öte yandan teneffüste artık birbirlerine bakmıyorlar.'"),
 ("deniz", "Dat is niet waar! Wij kijken wel naar elkaar.", "Bu doğru değil! Biz birbirimize bakıyoruz."),
 ("mama", "Echt? Wanneer heb je voor het laatst in de pauze getikt?", "Gerçekten mi? Teneffüste en son ne zaman ebelemece oynadın?"),
 ("anlatici", "", "Deniz bir an düşünüyor. Cevap vermiyor."),
 ("anlatici", "", "Bir saat sonra. Deniz yeni bir yazı okuyor."),
 ("deniz", "'Enerzijds wil ik mijn telefoon. Mijn vrienden zitten in de groepsapp. Bovendien kan ik mama bellen.'", "'Bir yandan telefonumu istiyorum. Arkadaşlarım grup sohbetinde. Üstelik annemi arayabiliyorum.'"),
 ("deniz", "'Anderzijds heb ik in de pauze al drie weken niet meer gevoetbald. Daarentegen speelden we vorig jaar elke dag.'", "'Öte yandan üç haftadır teneffüste futbol oynamadım. Buna karşılık geçen yıl her gün oynuyorduk.'"),
 ("deniz", "'Kortom: telefoon in de tas. Maar wel aan, voor als mama belt.'", "'Özetle: telefon çantada. Ama açık, annem ararsa diye.'"),
 ("papa", "Dat is een compromis. Een echte columnist.", "Bu bir uzlaşma. Gerçek bir köşe yazarı."),
 ("anlatici", "", "Bir hafta sonra. Kâğıdın üstünde kırmızı kalemle: 9. Altında öğretmenin notu."),
 ("deniz", "'Sterk betoog. Maar wie heeft je geholpen met anderzijds?'", "'Güçlü yazı. Ama öte yan konusunda sana kim yardım etti?'")]},
337: {"giris": "Akşam altı. Utrecht Merkez istasyonunun yakınında büyük bir yangın. Bütün trenler durdu. Murat trende. Elif radyodan dinliyor.",
      "satirlar": [
 ("meneer", "Bij Utrecht Centraal is een grote brand uitgebroken. Het treinverkeer ligt voorlopig stil.", "Utrecht Merkez yakınında büyük bir yangın çıktı. Tren trafiği şimdilik durdu."),
 ("anlatici", "", "Elif'in telefonu titriyor. Murat'tan mesaj: trende sıkıştım, iyiyim, bekliyoruz."),
 ("meneer", "Tot nu toe zijn er geen gewonden gemeld. De brandweer is met groot materieel ter plaatse.", "Şimdiye kadar yaralı bildirilmedi. İtfaiye büyük ekipmanla olay yerinde."),
 ("mama", "Tot nu toe. Gelukkig.", "Şimdiye kadar. Çok şükür."),
 ("anlatici", "", "Bir saat sonra. Henk geliyor. Elinde bir termos çay."),
 ("henk", "Intussen kunnen we wel iets eten. Voorlopig komt hij niet.", "Bu arada bir şeyler yiyebiliriz. Şimdilik gelmeyecek."),
 ("meneer", "Inmiddels is de brand onder controle. Er wordt nog onderzocht hoe hij is ontstaan.", "Yangın şu an kontrol altında. Nasıl çıktığı hâlâ araştırılıyor."),
 ("anlatici", "", "Can Henk'e bakıyor."),
 ("can", "Henk, heb jij ooit een grote ramp gezien?", "Henk, sen hiç büyük bir felaket gördün mü?"),
 ("henk", "Toen ik zeven was. Negentienvijftig drie. De watersnoodramp. In Zeeland.", "Yedi yaşındayken. Bin dokuz yüz elli üç. Büyük sel felaketi. Zeeland'da."),
 ("henk", "Destijds was er geen radio die waarschuwde. 's Nachts brak de dijk. Mijn tante zat twee dagen op het dak.", "O zamanlar uyaran bir radyo yoktu. Gece set yıkıldı. Teyzem iki gün çatıda oturdu."),
 ("can", "En toen?", "Sonra?"),
 ("henk", "Uiteindelijk kwam er een boot. Ze leefde. Maar bijna tweeduizend mensen niet.", "Sonunda bir tekne geldi. Hayattaydı. Ama neredeyse iki bin kişi değildi."),
 ("henk", "Sindsdien bouwt Nederland de beste dijken van de wereld. Daarom werkt jouw vader hier.", "O zamandan beri Hollanda dünyanın en iyi setlerini yapıyor. Baban o yüzden burada çalışıyor."),
 ("anlatici", "", "Saat dokuz. Kapı açılıyor. Murat. Yorgun, biraz duman kokulu."),
 ("papa", "Drie uur in de trein. Uiteindelijk zijn we gaan lopen. Langs het spoor, met de conducteur.", "Trende üç saat. Sonunda yürümeye başladık. Raylar boyunca, kondüktörle."),
 ("can", "Papa, wist jij van de watersnoodramp?", "Baba, büyük sel felaketini biliyor muydun?"),
 ("papa", "Natuurlijk. Elke Nederlandse ingenieur leert dat in het eerste jaar.", "Tabii ki. Her Hollandalı mühendis bunu birinci yılda öğrenir.")]},
338: {"giris": "Aralık. Can'ın sınıfında herkes Noel'den bahsediyor. Can eve bir soruyla geliyor. Henk de oradayken.",
      "satirlar": [
 ("can", "Emma's familie viert kerst. Wij niet. Waarom niet?", "Emma'nın ailesi Noel kutluyor. Biz kutlamıyoruz. Neden?"),
 ("mama", "Omdat Emma's familie christelijk is. Wij zijn moslim. Wij vieren het Suikerfeest en het Offerfeest.", "Çünkü Emma'nın ailesi Hristiyan. Biz Müslümanız. Biz Şeker Bayramı ve Kurban Bayramı kutluyoruz."),
 ("can", "En Henk? Welk feest viert Henk?", "Peki Henk? Henk hangi bayramı kutluyor?"),
 ("anlatici", "", "Herkes Henk'e bakıyor. Henk kahvesini masaya bırakıyor."),
 ("henk", "Ik ben niet gelovig, jongen. Ik geloof niet in God.", "Ben inançlı değilim, evlat. Tanrı'ya inanmıyorum."),
 ("can", "Mag dat?", "Buna izin var mı?"),
 ("henk", "In Nederland mag iedereen geloven wat hij wil. Of niets. Dat heet vrijheid van godsdienst.", "Hollanda'da herkes istediğine inanabilir. Ya da hiçbir şeye. Buna din özgürlüğü denir."),
 ("can", "Maar je viert wel kerst?", "Ama Noel'i kutluyor musun?"),
 ("henk", "Ik eet wel kerstdiner. Met mijn kleinkinderen. Is dat vieren? Misschien.", "Noel yemeği yiyorum. Torunlarımla. Bu kutlamak mı? Belki."),
 ("anlatici", "", "Murat bir şey hatırlıyor."),
 ("papa", "Henk, toen mijn oom vorig jaar overleed, wie stond er toen voor de deur met soep?", "Henk, amcam geçen yıl vefat ettiğinde, kapıda çorbayla kim duruyordu?"),
 ("henk", "Dat was mijn vrouw. Zij is wel gelovig. Ze gaat elke zondag naar de kerk.", "O karımdı. O inançlı. Her pazar kiliseye gider."),
 ("mama", "Zie je, Can? Henk gelooft niet. Zijn vrouw wel. Wij anders. En ze zijn onze beste buren.", "Gördün mü, Can? Henk inanmıyor. Karısı inanıyor. Biz farklı. Ve onlar en iyi komşularımız."),
 ("anlatici", "", "Can bir süre düşünüyor. Sonra çok ciddi bir yüzle."),
 ("can", "Dan wil ik dat Emma op het Suikerfeest komt. En dat ik op kerst bij Emma mag komen. Gewoon voor het eten.", "O zaman Emma'nın Şeker Bayramı'na gelmesini istiyorum. Ve benim de Noel'de Emma'ya gitmemi. Sadece yemek için."),
 ("henk", "Kijk. Die jongen begrijpt het beter dan de hele politiek.", "Bak. Bu çocuk bütün siyasetten daha iyi anlıyor."),
 ("anlatici", "", "Dört ay sonra. Şeker Bayramı. Masada baklava. Emma ve annesi geliyor, ellerinde çiçek. Henk ve karısı da. Henk'in karısı Can'a küçük bir hediye veriyor."),
 ("can", "Fijn Suikerfeest, Henk!", "İyi bayramlar, Henk!"),
 ("henk", "Ook voor jou, jongen. Ook al geloof ik er niks van. De baklava geloof ik wel.", "Sana da, evlat. Hiçbirine inanmasam da. Baklavaya inanıyorum ama.")]},
339: {"giris": "Rijksmuseum'da Türkiye üzerine yeni bir sergi. Gazete dört yıldız verdi. Murat Henk'i götürüyor. Henk hiç Türkiye'ye gitmedi.",
      "satirlar": [
 ("henk", "Vier sterren in de krant. 'Een prachtige tentoonstelling. Niet te missen.'", "Gazetede dört yıldız. 'Muhteşem bir sergi. Kaçırılmamalı.'"),
 ("papa", "Dan gaan we. Ik betaal. Jij hebt mij de dijken laten zien. Ik laat jou Turkije zien.", "O zaman gidiyoruz. Ben ödüyorum. Sen bana setleri gösterdin. Ben de sana Türkiye'yi göstereyim."),
 ("anlatici", "", "Amsterdam. Müze. Kalabalık. Loş bir salon. Camekânlarda kilimler, cezveler, eski bir saz, Osmanlı haritaları."),
 ("henk", "Dit lijkt op jouw saz!", "Bu senin sazına benziyor!"),
 ("papa", "Die van mij is goedkoper. En hij heeft een gebroken snaar.", "Benimki daha ucuz. Bir de teli kopuk."),
 ("anlatici", "", "Bir camekânın önünde Murat duruyor. Bir halı. Altında küçük bir tabela. Murat kaşlarını çatıyor."),
 ("papa", "Hier staat 'Turks tapijt, zeventiende eeuw'. Maar dit is geen Turks tapijt. Dit patroon is Perzisch.", "Burada 'Türk halısı, on yedinci yüzyıl' yazıyor. Ama bu Türk halısı değil. Bu desen İran deseni."),
 ("henk", "Weet je dat zeker?", "Emin misin?"),
 ("papa", "Mijn oma maakte tapijten. Veertig jaar. Ik heb onder haar weefgetouw leren lopen.", "Babaannem halı dokurdu. Kırk yıl. Onun tezgâhının altında yürümeyi öğrendim."),
 ("anlatici", "", "Henk bir bekçiyi çağırıyor. Bekçi bir küratörü çağırıyor. Genç bir kadın geliyor, şüpheli."),
 ("mevrouw", "Waarom denkt u dat het Perzisch is?", "Neden İran halısı olduğunu düşünüyorsunuz?"),
 ("papa", "De knoop. Turkse tapijten hebben een dubbele knoop. Dit is een enkele. En de bloemen in de rand. Die zie je in Isfahan.", "Düğüm. Türk halılarında çift düğüm olur. Bu tek düğüm. Bir de kenardaki çiçekler. Onları İsfahan'da görürsün."),
 ("anlatici", "", "Küratör eğiliyor. Uzun süre bakıyor. Sonra bir şey not ediyor."),
 ("mevrouw", "Ik ga het laten onderzoeken. Mag ik u bellen?", "Bunu araştırtacağım. Sizi arayabilir miyim?"),
 ("anlatici", "", "Üç hafta sonra. Bir e-posta. Müzeden. Henk'e de iletilmiş."),
 ("papa", "'U had gelijk. Het bordje wordt aangepast. Hartelijk dank. Als bedankje: twee kaartjes voor de première van onze volgende tentoonstelling.'", "'Haklıydınız. Tabela düzeltiliyor. Çok teşekkürler. Teşekkür olarak: bir sonraki sergimizin açılışına iki bilet.'"),
 ("henk", "De première! Die is altijd uitverkocht!", "Açılış! O hep tükenir!"),
 ("papa", "Dan gaan we samen. Jij draagt je Prinsjesdag-hoed.", "O zaman birlikte gideriz. Sen de Prinsjesdag şapkanı takarsın.")]},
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
