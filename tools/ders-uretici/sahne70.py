# Sahne, hayal ve kalıplar: 375-379 (aşama 4).
import json, sys
H = {
375: {"de brugdag": "Perşembe tatil, pazartesi tatil. Ortadaki cuma bir köprü gibi duruyor. Herkes izin alıyor.", "Pasen": "Bir bahçede çimenlerin arasında renkli yumurtalar. Çocukların çığlıkları.", "de vrije dag": "Bir sabah alarm çalmıyor. Güneş perdeden içeri giriyor. Bir kahve, hiç acele yok."},
376: {"de promotie": "Bir kapıda yeni bir isim levhası. Altında yeni bir unvan. Biri parmağıyla dokunuyor.", "het bruto salaris": "Bordroda büyük bir rakam. Altında bir sürü kesinti. En altta daha küçük bir rakam.", "de verantwoordelijkheid": "Masanda bir dosya yığını. Her birinin üstünde senin adın."},
377: {"de ruzie bijleggen": "Mutfakta iki kişi. Biri bir fincan çay uzatıyor. Öbürü bir an tereddüt edip alıyor.", "afkoelen": "Bisiklet, akşam rüzgârı, kanallar boyunca pedal çeviriyorsun. Kafandaki ses yavaş yavaş sakinleşiyor.", "het goedmaken": "Masada bir tabak baklava. Yanında el yazısıyla küçük bir not."},
378: {"de bui": "Gökyüzünün bir köşesi simsiyah. Rüzgâr dönüyor. Ve sonra her şey birden ıslak.", "de windstoot": "Şemsiyen bir anda tersine dönüyor. Bisiklet bir metre yana kayıyor.", "het vriest": "Sabah araba camında buz çiçekleri. Nefesin bir bulut."},
379: {"de file": "Otoyolda kilometrelerce kırmızı fren lambası. Hiçbir şey kıpırdamıyor. Radyo trafik haberi okuyor.", "de omleiding": "Sarı bir tabela, bir ok. Hiç bilmediğin bir köyden geçen dar bir yol.", "de flitspaal": "Yol kenarında gri bir kutu. Bir an beyaz bir flaş. Ayağın çok geç kalkıyor."},
}
K = {
375: [("Heb je vrij met Hemelvaart?", "Hemelvaart'ta izinli misin?"), ("Neem de brugdag ook vrij!", "Köprü gününü de izin al!"), ("Zal ik een vrije dag vragen voor het Suikerfeest?", "Şeker Bayramı için bir gün izin isteyeyim mi?"), ("Met Pinksteren gaan we naar de zee.", "Pentekost'ta denize gideceğiz."), ("Niet vergeten dat de winkels op Eerste Paasdag dicht zijn!", "Paskalya'nın ilk günü dükkânların kapalı olduğunu unutma!"), ("Nee, het Suikerfeest is geen officiële feestdag hier.", "Hayır, Şeker Bayramı burada resmi tatil değil."), ("Ik had niet geweten dat er twee Kerstdagen zijn.", "İki Noel günü olduğunu bilmiyordum."), ("Vier dagen vrij! Een lang weekend!", "Dört gün izin! Uzun bir hafta sonu!")],
376: [("Wat is je netto salaris?", "Net maaşın ne kadar?"), ("Gefeliciteerd met je promotie!", "Terfin kutlu olsun!"), ("Zal ik je helpen met je nieuwe taken?", "Yeni görevlerinde sana yardım edeyim mi?"), ("Volgend jaar krijg je meer verantwoordelijkheid.", "Seneye daha fazla sorumluluk alacaksın."), ("Niet alleen naar het bruto bedrag kijken!", "Sadece brüt tutara bakma!"), ("Nee, een bonus is geen salarisverhoging.", "Hayır, prim maaş artışı değil."), ("Ik had gedacht dat netto en bruto hetzelfde waren.", "Net ile brütün aynı olduğunu sanmıştım."), ("Ze heeft promotie gemaakt! Senior!", "Terfi etti! Kıdemli!")],
377: [("Ben je nog boos op me?", "Bana hâlâ kızgın mısın?"), ("Luister eerst naar elkaar!", "Önce birbirinizi dinleyin!"), ("Zullen we het goedmaken?", "Barışalım mı?"), ("Ik denk dat we allebei een beetje gelijk hebben.", "Bence ikimiz de biraz haklıyız."), ("Niet de schuld geven, gewoon zeggen wat je voelt!", "Suçlama, sadece ne hissettiğini söyle!"), ("Nee, het is niet jouw schuld. En ook niet de mijne.", "Hayır, senin suçun değil. Benim de değil."), ("Ik had eerst moeten afkoelen voordat ik iets zei.", "Bir şey söylemeden önce sakinleşmeliydim."), ("We hebben het bijgelegd. Alles is goed.", "Barıştık. Her şey yolunda.")],
378: [("Hoeveel graden wordt het morgen?", "Yarın kaç derece olacak?"), ("Kijk eerst op de buienradar!", "Önce yağmur radarına bak!"), ("Zullen we wachten tot de bui over is?", "Sağanak geçene kadar bekleyelim mi?"), ("Vannacht gaat het vriezen.", "Bu gece don olacak."), ("Niet fietsen bij windkracht acht!", "Sekiz kuvvetinde rüzgârda bisiklete binme!"), ("Nee, het wordt niet droog. Alleen af en toe een opklaring.", "Hayır, kuru olmayacak. Sadece ara sıra açıklık."), ("Destijds had het drie maanden gevroren.", "O zamanlar üç ay don olmuştu."), ("De zon! Eindelijk een opklaring!", "Güneş! Sonunda bir açıklık!")],
379: [("Hoe lang is de file?", "Trafik sıkışıklığı ne kadar uzun?"), ("Volg de omleiding!", "Sapma yolunu takip et!"), ("Zal ik een andere route nemen?", "Başka bir yol mu alayım?"), ("Volgend jaar wordt het overal dertig in de stad.", "Seneye şehrin her yerinde otuz olacak."), ("Niet met je telefoon in je hand fietsen!", "Elinde telefonla bisiklet sürme!"), ("Nee, je mag hier geen honderddertig. Overdag honderd.", "Hayır, burada yüz otuzla gidemezsin. Gündüz yüz."), ("Ik had het bord niet gezien door de wegwerkzaamheden.", "Yol çalışmaları yüzünden tabelayı görmemiştim."), ("Geen boete! Ik reed precies honderd!", "Ceza yok! Tam yüzle gidiyordum!")],
}
S = {
375: {"giris": "Nisan. Murat takvime bakıyor. Hollanda'nın tatil günleri hâlâ onu şaşırtıyor. Bu yıl Şeker Bayramı bir salıya denk geliyor. Resmi tatil değil.",
      "satirlar": [
 ("papa", "Hemelvaart is altijd op donderdag. Waarom donderdag?", "Hemelvaart hep perşembe. Neden perşembe?"),
 ("meneer", "Veertig dagen na Pasen. En dan neemt iedereen vrijdag vrij. Dat heet een brugdag.", "Paskalya'dan kırk gün sonra. Sonra herkes cumayı izin alır. Buna köprü günü denir."),
 ("papa", "Een brugdag? Dat is mijn vak.", "Köprü günü mü? Bu benim işim."),
 ("meneer", "Dan neem je hem zeker vrij.", "O zaman kesin izin alırsın."),
 ("anlatici", "", "Murat bir şey daha görüyor. Takvimde boş bir salı. Şeker Bayramı."),
 ("papa", "En het Suikerfeest? Op dinsdag. Dat staat er niet in.", "Peki Şeker Bayramı? Salı günü. Takvimde yazmıyor."),
 ("meneer", "Dat is geen officiële feestdag. Dan moet je een vrije dag aanvragen.", "Resmi tatil değil. O zaman izin günü istemen lazım."),
 ("anlatici", "", "Murat Willem'in kapısını çalıyor. Biraz tedirgin."),
 ("papa", "Willem, mag ik dinsdag de dertigste vrij? Het is het Suikerfeest. Het einde van de ramadan.", "Willem, ayın otuzu salı izin alabilir miyim? Şeker Bayramı. Ramazanın sonu."),
 ("baas", "Natuurlijk. Neem woensdag ook. De eerste dag eet je toch te veel.", "Tabii. Çarşambayı da al. İlk gün zaten fazla yersin."),
 ("papa", "Hoe weet jij dat?", "Sen nereden biliyorsun?"),
 ("baas", "Vorig jaar bracht je baklava mee. Drie dozen. Het hele kantoor was misselijk.", "Geçen yıl baklava getirdin. Üç kutu. Bütün ofisin midesi bulandı."),
 ("anlatici", "", "Akşam. Elif takvimi duvara asıyor. Hollanda bayramları kırmızıyla. Türk bayramları maviyle."),
 ("mama", "Twee kleuren. Twee landen. Eén huis.", "İki renk. İki ülke. Tek ev."),
 ("deniz", "Dan hebben wij de meeste vrije dagen van de hele klas.", "O zaman bütün sınıfta en çok tatil bizde."),
 ("can", "En de meeste taart.", "Ve en çok pasta.")]},
376: {"giris": "Sophie tükenmişlikten döndükten bir yıl sonra. Murat ekip lideri olarak onun terfisi için Willem'le konuştu. Bugün Sophie'ye söyleyecek.",
      "satirlar": [
 ("anlatici", "", "Küçük toplantı odası. Murat ve Sophie. Sophie biraz gergin. Kapı kapalı."),
 ("mevrouw", "Is er iets mis? Je zei dat je me wilde spreken.", "Bir sorun mu var? Benimle konuşmak istediğini söyledin."),
 ("papa", "Nee. Integendeel. Je maakt promotie. Senior ingenieur. Vanaf volgende maand.", "Hayır. Tam tersi. Terfi ediyorsun. Kıdemli mühendis. Gelecek aydan itibaren."),
 ("anlatici", "", "Sophie bir şey söylemiyor. Sonra gözleri doluyor."),
 ("mevrouw", "Een jaar geleden zat ik thuis. Ik dacht dat ik nooit meer kon werken.", "Bir yıl önce evde oturuyordum. Bir daha asla çalışamayacağımı düşünüyordum."),
 ("papa", "En nu ben je de beste van het team. Je werkt niet meer om tien uur 's avonds. En je werk is beter dan toen.", "Ve şimdi ekibin en iyisisin. Artık akşam onda çalışmıyorsun. Ve işin o zamandan daha iyi."),
 ("mevrouw", "Wat betekent het? Meer verantwoordelijkheid?", "Ne anlama geliyor? Daha fazla sorumluluk mu?"),
 ("papa", "Twee junior ingenieurs onder jou. De nieuwe mensen voor Denemarken. En een salarisverhoging.", "Altında iki genç mühendis. Danimarka için yeni insanlar. Ve bir maaş artışı."),
 ("anlatici", "", "Sophie bordrosuna bakıyor. Bir rakam. Kaşları kalkıyor."),
 ("mevrouw", "Vierhonderd euro meer? Bruto of netto?", "Dört yüz avro fazla mı? Brüt mü net mi?"),
 ("papa", "Bruto. Netto is het ongeveer tweehonderdveertig.", "Brüt. Net olarak aşağı yukarı iki yüz kırk."),
 ("mevrouw", "Nederland. Je verdient vierhonderd en je krijgt tweehonderdveertig.", "Hollanda. Dört yüz kazanıyorsun, iki yüz kırk alıyorsun."),
 ("papa", "Maar je krijgt ook dijken. En een AOW.", "Ama setler de alıyorsun. Ve bir AOW."),
 ("anlatici", "", "Sophie gülüyor. Sonra ciddileşiyor."),
 ("mevrouw", "Murat, waarom heb je dit voor mij gedaan?", "Murat, bunu benim için neden yaptın?"),
 ("papa", "Omdat ik het vorige keer niet zag. Toen je te hard werkte. Ik wilde het deze keer wel zien. Als het goed gaat.", "Çünkü geçen sefer görmedim. Çok çalışırken. Bu sefer görmek istedim. İşler iyi giderken."),
 ("anlatici", "", "Koridorda Bram bekliyor. Sophie'nin yüzünü görüyor ve anlıyor. Bir alkış. Sonra bütün ekip.")]},
377: {"giris": "Danimarka projesi bitmek üzere. Murat üç haftadır her akşam geç geliyor. Bu akşam Can'ın okul gösterisi vardı. Murat yine geç kaldı. Elif bekliyordu.",
      "satirlar": [
 ("mama", "Weer te laat. Weer. Je had het beloofd. Na Deniz' optreden zei je: nooit meer.", "Yine geç. Yine. Söz vermiştin. Deniz'in gösterisinden sonra 'bir daha asla' demiştin."),
 ("papa", "Het project eindigt over een week. Ik kan niet zomaar weg.", "Proje bir hafta sonra bitiyor. Öylece çıkamam."),
 ("mama", "Dat zei je vorige week ook. En de week daarvoor.", "Bunu geçen hafta da söyledin. Ve ondan önceki hafta."),
 ("papa", "Jij snapt niet hoeveel druk er is!", "Ne kadar baskı olduğunu anlamıyorsun!"),
 ("mama", "Ik snap het wel. Ik werk ook. Ik studeer ook. Ik ga ook naar Rotterdam. En ik was er vanavond wel.", "Anlıyorum. Ben de çalışıyorum. Ben de okuyorum. Ben de Rotterdam'a gidiyorum. Ve bu akşam oradaydım."),
 ("anlatici", "", "Sessizlik. Murat bir şey söylemek istiyor. Kötü bir şey. Ağzını açıyor. Sonra kapatıyor."),
 ("papa", "Ik ga even fietsen. Anders zeg ik iets wat ik niet meen.", "Biraz bisiklete bineceğim. Yoksa demek istemediğim bir şey söyleyeceğim."),
 ("anlatici", "", "Kapı kapanıyor. Merdivende küçük ayak sesleri. Deniz."),
 ("deniz", "Mama, is alles goed? Gaan jullie scheiden?", "Anne, her şey yolunda mı? Boşanıyor musunuz?"),
 ("mama", "Nee, schat. We hebben ruzie. Dat is iets anders. Papa koelt af. Dan praten we.", "Hayır, canım. Kavga ediyoruz. Bu başka bir şey. Baban sakinleşiyor. Sonra konuşacağız."),
 ("anlatici", "", "Bir saat sonra. Murat geri geliyor. Elinde bir kutu. Elif mutfakta."),
 ("papa", "Je had gelijk. Ik had het beloofd. Ik geef het toe.", "Haklıydın. Söz vermiştim. Kabul ediyorum."),
 ("mama", "Is dat baklava?", "O baklava mı?"),
 ("papa", "Vorige keer werkte het ook.", "Geçen sefer de işe yaramıştı."),
 ("mama", "Baklava maakt het niet goed. Een belofte maakt het goed. Een echte.", "Baklava işi düzeltmez. Bir söz düzeltir. Gerçek bir söz."),
 ("anlatici", "", "Murat telefonunu alıyor. Willem'e bir mesaj yazıyor. Elif'e gösteriyor: 'Vanaf morgen ga ik om vijf uur naar huis. Het team kan het. Ik vertrouw ze.'"),
 ("mama", "Verstuur hem.", "Gönder."),
 ("anlatici", "", "Mesaj gidiyor. Elif bir dilim baklava alıyor. Murat da. Merdivende Deniz'in gülümsemesi. Sonra yatağına dönen ayak sesleri.")]},
378: {"giris": "Ocak. KNMI fırtına uyarısı verdi. Henk yine de köpeği gezdirmek istiyor. Murat onunla geliyor. Rüzgârda Henk 1963'ü anlatıyor.",
      "satirlar": [
 ("papa", "Windkracht acht, Henk. Met windstoten van honderd kilometer per uur.", "Sekiz kuvvetinde rüzgâr, Henk. Saatte yüz kilometrelik ani rüzgârlarla."),
 ("henk", "Max moet plassen. Max kijkt niet naar het weerbericht.", "Max'in çişi var. Max hava durumunu izlemiyor."),
 ("anlatici", "", "Dışarıda. Ağaçlar eğiliyor. Bir çöp kutusu sokakta yuvarlanıyor. Max kulaklarını geri yatırmış."),
 ("henk", "Dit is niks. In drieënzestig, dat was een winter.", "Bu bir şey değil. Altmış üçte, işte o bir kıştı."),
 ("papa", "Hoe oud was je toen?", "O zaman kaç yaşındaydın?"),
 ("henk", "Zeventien. Drie maanden vroor het. Elke nacht min vijftien. De kanalen waren een snelweg. Ik schaatste naar de haven, naar mijn schip.", "On yedi. Üç ay don oldu. Her gece eksi on beş. Kanallar otoyol olmuştu. Limana, gemime patenle gidiyordum."),
 ("anlatici", "", "Bir rüzgâr. Murat'ın şemsiyesi tersine dönüyor. Henk gülüyor."),
 ("henk", "Paraplu bij windkracht acht. Dat is echt buitenlands.", "Sekiz kuvvetinde şemsiye. Bu gerçekten yabancı işi."),
 ("henk", "En in februari de Elfstedentocht. Tweehonderd kilometer op het ijs. Mijn vader reed mee. Bijna iedereen stopte. Het was zo koud dat de ogen van de rijders dichtvroren.", "Ve şubatta Elfstedentocht. Buzun üstünde iki yüz kilometre. Babam da katıldı. Neredeyse herkes bıraktı. O kadar soğuktu ki patencilerin gözleri donup kapanıyordu."),
 ("papa", "Haalde hij de finish?", "Bitiş çizgisine ulaştı mı?"),
 ("henk", "Nee. Na honderd kilometer viel hij. Hij was er de rest van zijn leven trots op. Honderd kilometer in drieënzestig. Dat telt dubbel.", "Hayır. Yüz kilometreden sonra düştü. Hayatının geri kalanında bununla gurur duydu. Altmış üçte yüz kilometre. Bu iki kat sayılır."),
 ("anlatici", "", "Gökyüzünün bir köşesi kararıyor. Sonra bir sağanak. Yatay. İkisi de bir otobüs durağına koşuyor. Max ortada, sırılsıklam."),
 ("papa", "Volgens de buienradar zou het pas om vier uur gaan regenen.", "Yağmur radarına göre ancak saat dörtte yağmur başlayacaktı."),
 ("henk", "De buienradar is een gok. Mijn knie is een wetenschap.", "Yağmur radarı bir tahmindir. Benim dizim bir bilimdir."),
 ("anlatici", "", "On dakika sonra. Bulutlar açılıyor. Bir güneş ışığı. Islak sokaklarda parlıyor."),
 ("henk", "Kijk. Een opklaring. Nu gaan we naar huis. Snel. Voor de volgende bui.", "Bak. Bir açıklık. Şimdi eve gidiyoruz. Hızlıca. Bir sonraki sağanaktan önce.")]},
379: {"giris": "Cuma akşamı. Murat Rotterdam'dan dönüyor. Otoyolda kaza var. Uzun bir trafik sıkışıklığı. Navigasyon bir sapma yolu gösteriyor.",
      "satirlar": [
 ("meneer", "Op de A twaalf richting Utrecht staat een file van vijftien kilometer door een ongeluk. Er is een omleiding.", "A12'de Utrecht yönünde bir kaza nedeniyle on beş kilometrelik bir sıkışıklık var. Bir sapma yolu var."),
 ("papa", "Vijftien kilometer. Dat is een uur.", "On beş kilometre. Bu bir saat."),
 ("anlatici", "", "Murat sapma yolunu takip ediyor. Sarı tabelalar. Dar bir yol. Bir köy. Bir köprü. Bir tarlada inekler."),
 ("papa", "Dit is mooi. Waarom rijd ik altijd over de snelweg?", "Bu güzel. Neden hep otoyoldan gidiyorum?"),
 ("anlatici", "", "Köyün çıkışında bir tabela: 60. Sonra yol çalışmaları, turuncu dubalar, bir tabela daha, gizlenmiş: 30. Murat hâlâ altmışta."),
 ("anlatici", "", "Yol kenarında gri bir kutu. Bir flaş."),
 ("papa", "Nee. Nee, nee, nee.", "Hayır. Hayır, hayır, hayır."),
 ("anlatici", "", "Eve varınca Murat bir şey söylemiyor. Ama Elif yüzünü görüyor."),
 ("mama", "Geflitst?", "Radara mı yakalandın?"),
 ("papa", "Door de wegwerkzaamheden. Het bord stond achter een pion.", "Yol çalışmaları yüzünden. Tabela bir dubanın arkasındaydı."),
 ("mama", "Dat zei je de vorige keer ook. Toen stond het achter een boom.", "Geçen sefer de bunu söyledin. O zaman bir ağacın arkasındaydı."),
 ("anlatici", "", "Pazartesi. Ofis. Bram da mutsuz."),
 ("meneer", "Ik heb een boete. Honderdvijftig euro. Op de fiets. Met mijn telefoon in mijn hand.", "Bir ceza aldım. Yüz elli avro. Bisiklette. Elimde telefonla."),
 ("papa", "Honderdvijftig? Op de fiets?", "Yüz elli mi? Bisiklette mi?"),
 ("meneer", "Duurder dan jouw flitspaal waarschijnlijk.", "Muhtemelen senin radarından daha pahalı."),
 ("anlatici", "", "İki hafta sonra. Bir zarf. Murat açıyor. Bekliyor. Okuyor. Gülüyor."),
 ("papa", "Achtendertig euro. Bram, ik win.", "Otuz sekiz avro. Bram, ben kazandım."),
 ("meneer", "Je wint een boete. Gefeliciteerd.", "Bir ceza kazanıyorsun. Tebrikler.")]},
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
