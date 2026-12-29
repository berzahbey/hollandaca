# Sahne, hayal ve kalıplar: 315-319 (aşama 4, haber ve konuşma dili).
import json, sys
H = {
315: {"ter plaatse": "Sokağın başında mavi ışıklar. Bir itfaiye arabası, bir polis arabası. Yerden su fışkırıyor.", "de woordvoerder": "Bir mikrofonun önünde ciddi yüzlü bir adam. Arkasında bir logo. Her kelimesini tartıyor.", "bevestigen": "Biri başını yavaşça sallıyor: evet, doğru. Söylenti artık haber."},
316: {"de sancties": "Bir limanda bekleyen gemiler. Konteynerler kapalı. Kimse yük indirmiyor.", "het staakt-het-vuren": "Uzun bir masa. İki taraf, iki bayrak. Bir imza. Sonra uzaklarda sessizlik.", "de vluchtelingen": "Bir tren istasyonu. Elinde tek bir çantayla bir anne ve çocuğu. Etrafa bakıyorlar."},
317: {"zich laten vaccineren": "Kolunu sıyırıyorsun. Küçük bir iğne. Bir pamuk ve bir yara bandı.", "de besmetting": "Biri hapşırıyor. Bütün otobüs bir an nefesini tutuyor.", "de wachtlijst": "Bir mektup: sırada yüz yirminci sizsiniz. Dört ay sonra."},
318: {"hè": "Pazarda tezgâhın başında biri gökyüzüne bakıp gülümsüyor ve sana dönüyor, onay bekliyor.", "hoor": "Yaşlı bir kadın omzuna dokunuyor: dert etme. Sesi yumuşak.", "nou": "Biri bir an duraklıyor, kaşlarını kaldırıyor. Cevap evet değil."},
319: {"zeg maar": "Bir genç ellerini sallayarak bir şey anlatıyor. Doğru kelimeyi bulamıyor, yine de anlatıyor.", "ofzo": "Biri omuz silkiyor. Tam bilmiyor. Yaklaşık bir şey.", "gewoon": "Biri bütün tartışmanın ortasında kalkıyor ve işi yapıyor. Hiçbir şey demeden."},
}
K = {
315: [("Wat is er aan de hand?", "Ne oluyor?"), ("Blijf uit de buurt van het water!", "Sudan uzak dur!"), ("Zullen we het nieuws aanzetten?", "Haberleri açalım mı?"), ("Men verwacht dat het water vanavond weer werkt.", "Suyun bu akşam yeniden geleceği bekleniyor."), ("Niet alles geloven wat op sociale media staat!", "Sosyal medyadaki her şeye inanma!"), ("Nee, de gemeente ontkent dat er gevaar is.", "Hayır, belediye tehlike olduğunu yalanlıyor."), ("Ik had gedacht dat het een dijk was. Het was gewoon een buis.", "Bir set sanmıştım. Sadece bir boruymuş."), ("Henk was op het nieuws!", "Henk haberlerdeydi!")],
316: [("Waarom zijn er sancties?", "Neden yaptırımlar var?"), ("Leg het eens simpel uit!", "Basitçe anlat bakalım!"), ("Zullen we iets geven aan de voedselbank?", "Gıda bankasına bir şey verelim mi?"), ("Ik hoop dat het staakt-het-vuren houdt.", "Umarım ateşkes sürer."), ("Niet zeggen dat het ons niets aangaat!", "Bizi ilgilendirmez deme!"), ("Nee, de NAVO is geen land. Het is een groep landen.", "Hayır, NATO bir ülke değil. Bir ülkeler grubu."), ("Ik had niet begrepen dat het zo dichtbij was.", "Bu kadar yakın olduğunu anlamamıştım."), ("Ze hebben getekend. Eindelijk!", "İmzaladılar. Sonunda!")],
317: [("Heb je je al laten vaccineren?", "Aşını oldun mu?"), ("Hoest in je elleboog!", "Dirseğine öksür!"), ("Zal ik opa naar de prikpost brengen?", "Dedeyi aşı noktasına ben götüreyim mi?"), ("Volgende week krijg je de uitslag.", "Gelecek hafta sonucu alırsın."), ("Niet naar je werk gaan als je koorts hebt!", "Ateşin varsa işe gitme!"), ("Nee, opa, die prik heb je vorig jaar gehad. Niet vandaag.", "Hayır dede, o iğneyi geçen yıl oldun. Bugün değil."), ("Ik had de afspraak in de verkeerde week gezet.", "Randevuyu yanlış haftaya koymuştum."), ("Emre is aangenomen op de opleiding!", "Emre okula kabul edildi!")],
318: [("Lekker weertje, hè?", "Güzel hava, değil mi?"), ("Kom even hier!", "Bir dakika buraya gel!"), ("Zullen we maar gaan?", "Artık gidelim mi?"), ("Je komt toch ook zaterdag?", "Cumartesi sen de geliyorsun, değil mi?"), ("Niet zo moeilijk doen, joh!", "Bu kadar zorlaştırma, ya!"), ("Nou, dat weet ik niet hoor.", "Valla, onu bilmiyorum."), ("Ik had 'hoor' verkeerd gebruikt. Het klonk boos.", "'Hoor'u yanlış kullanmıştım. Kızgın gibi duyuldu."), ("Ze lachte! Ze snapte mijn grap!", "Güldü! Şakamı anladı!")],
319: [("Snap je wat ik bedoel?", "Ne demek istediğimi anlıyor musun?"), ("Doe gewoon normaal!", "Normal davran işte!"), ("Zullen we gewoon thuis blijven?", "Evde kalsak mı işte?"), ("Het wordt best druk, denk ik.", "Bence epey kalabalık olacak."), ("Niet 'ofzo' zeggen in een vergadering!", "Toplantıda 'ofzo' deme!"), ("Nee, het is niet echt een feest. Meer een etentje, zeg maar.", "Hayır, tam bir parti değil. Daha çok bir yemek, yani."), ("Ik had 'nogal' gezegd, maar ik bedoelde 'heel'.", "'Nogal' demiştim ama 'çok' demek istemiştim."), ("Noor zei dat ik best chill ben. Dat is goed, toch?", "Noor benim epey rahat olduğumu söyledi. Bu iyi bir şey, değil mi?")],
}
S = {
315: {"giris": "Salı sabahı. Sokağın başında bir su borusu patladı. Murat penceredeyken telefonu durmadan titriyor: mahalle grubu deli olmuş.",
      "satirlar": [
 ("papa", "In de groepsapp staat dat de dijk is doorgebroken!", "Grup sohbetinde setin yıkıldığı yazıyor!"),
 ("mama", "Murat. We wonen niet bij een dijk.", "Murat. Bir setin yanında oturmuyoruz."),
 ("anlatici", "", "Sokağın köşesinde yerden yükselen bir su sütunu. Mavi ışıklar. Bir itfaiye arabası."),
 ("anlatici", "", "Murat haberleri açıyor. Yerel kanal. Bir muhabir, tam onların sokağında."),
 ("meneer", "In de wijk Lombok is sprake van een groot lek in een waterleiding. De brandweer is ter plaatse.", "Lombok semtinde bir su borusunda büyük bir sızıntıdan söz ediliyor. İtfaiye olay yerinde."),
 ("papa", "Dat is onze straat! Op televisie!", "Bu bizim sokak! Televizyonda!"),
 ("meneer", "Een woordvoerder van het waterbedrijf bevestigt dat ongeveer tweehonderd huizen geen water hebben.", "Su şirketinin bir sözcüsü yaklaşık iki yüz evin susuz olduğunu doğruluyor."),
 ("mama", "Bevestigt. Dus het is waar.", "Doğruluyor. Yani gerçek."),
 ("meneer", "Berichten dat er gevaar is voor de huizen, worden door de gemeente ontkend.", "Evler için tehlike olduğuna dair haberler belediye tarafından yalanlanıyor."),
 ("papa", "Ontkend. Dus die van de dijk is nepnieuws.", "Yalanlanıyor. Yani set haberi sahte."),
 ("anlatici", "", "Ekranda bir yüz beliriyor. Bir köpekle. Yeşil bir yağmurlukla."),
 ("mama", "Is dat... Henk?", "Bu... Henk mi?"),
 ("henk", "Ik woon hier sinds negentienzeventig. Dit is de derde keer. Ze moeten die buizen gewoon vervangen.", "Ben burada bin dokuz yüz yetmişten beri oturuyorum. Bu üçüncü sefer. O boruları değiştirmeleri lazım işte."),
 ("meneer", "Aldus een buurtbewoner. Men verwacht dat het water vanavond weer werkt.", "Mahalle sakinlerinden biri böyle diyor. Suyun bu akşam yeniden gelmesi bekleniyor."),
 ("anlatici", "", "Akşam. Su geliyor. Henk'in kapısı çalınıyor. Bakker, Karim, Murat. Herkesin elinde telefon, aynı video."),
 ("papa", "Henk, je bent beroemd.", "Henk, ünlü oldun."),
 ("henk", "Ze hebben mijn beste zin eruit geknipt. Over de gemeente.", "En iyi cümlemi kesmişler. Belediye hakkındakini.")]},
316: {"giris": "Akşam yemeği. Televizyonda dünya haberleri. Deniz artık her şeyi anlamak istiyor. Murat'ın cevapları her zaman yeterli değil.",
      "satirlar": [
 ("deniz", "Papa, wat zijn sancties?", "Baba, yaptırım ne demek?"),
 ("papa", "Als een land iets heel slechts doet, stoppen andere landen met handel. Geen spullen meer kopen of verkopen.", "Bir ülke çok kötü bir şey yaparsa, diğer ülkeler ticareti keser. Artık mal alıp satmazlar."),
 ("deniz", "Zoals toen ik geen tablet mocht omdat ik Can had geslagen?", "Can'a vurduğum için tablet alamadığım zaman gibi mi?"),
 ("papa", "... Ja. Zo ongeveer.", "... Evet. Aşağı yukarı öyle."),
 ("can", "Sancties!", "Yaptırım!"),
 ("anlatici", "", "Haberlerde bir harita. Bir sınır. Bir masa ve iki heyet."),
 ("deniz", "En wat is een staakt-het-vuren?", "Peki ateşkes ne?"),
 ("mama", "Dat ze stoppen met schieten. Zodat ze kunnen praten.", "Ateş etmeyi bırakmaları. Konuşabilsinler diye."),
 ("deniz", "Waarom praten ze niet eerst?", "Neden önce konuşmuyorlar?"),
 ("anlatici", "", "Masada bir sessizlik. Kimsenin iyi bir cevabı yok."),
 ("mama", "Dat is de beste vraag van vandaag.", "Bugünün en iyi sorusu bu."),
 ("anlatici", "", "Haberde bir tren istasyonu. Elinde tek çantayla bir kadın ve küçük bir kız."),
 ("mama", "Bij de voedselbank komen nu ook vluchtelingen. Vorige week een moeder met twee kinderen. Ze sprak alleen Engels.", "Gıda bankasına artık mülteciler de geliyor. Geçen hafta iki çocuklu bir anne. Sadece İngilizce konuşuyordu."),
 ("papa", "Toen wij kwamen, spraken wij ook geen Nederlands.", "Biz geldiğimizde biz de Hollandaca konuşmuyorduk."),
 ("mama", "Maar wij hadden een keuze. Zij niet.", "Ama bizim bir seçimimiz vardı. Onların yok."),
 ("anlatici", "", "Ertesi sabah Deniz okul çantasına iki paket makarna ve bir kavanoz fıstık ezmesi koyuyor."),
 ("deniz", "Voor de voedselbank. Van mijn zakgeld. Dat zijn mijn sancties tegen oorlog.", "Gıda bankası için. Harçlığımdan. Bunlar benim savaşa karşı yaptırımlarım.")]},
317: {"giris": "Grip mevsimi. Haberler hastanelerin dolu olduğunu söylüyor. Elif dedeyi aşıya götürüyor. Dede gitmek istemiyor.",
      "satirlar": [
 ("opa", "Ik heb nooit griep. Veertig jaar niet.", "Ben hiç grip olmam. Kırk yıldır olmadım."),
 ("mama", "Vorig jaar lag je twee weken in bed, pap.", "Geçen yıl iki hafta yatakta yattın, baba."),
 ("opa", "Dat was geen griep. Dat was... iets anders.", "O grip değildi. O... başka bir şeydi."),
 ("anlatici", "", "Aşı noktası. Uzun bir kuyruk. Herkes altmışın üstünde. Bir hemşire isimleri okuyor."),
 ("mevrouw", "Meneer Ahmet? Arm alstublieft. Links of rechts?", "Ahmet Bey? Kolunuz lütfen. Sol mu sağ mı?"),
 ("opa", "Links. Rechts heb ik nodig voor het tavla.", "Sol. Sağı tavla için lazım."),
 ("anlatici", "", "Bir iğne. Bir pamuk. Dede yüzünü bile buruşturmuyor."),
 ("mevrouw", "Klaar. U was heel dapper.", "Bitti. Çok cesurdunuz."),
 ("opa", "Ik ben tweeënzeventig. Ik ben altijd dapper.", "Yetmiş iki yaşındayım. Ben hep cesurum."),
 ("anlatici", "", "Hemşire Elif'e dönüyor. Sesini alçaltıyor."),
 ("mevrouw", "Er is een groot tekort aan verpleegkundigen. Wij werken nu met de helft. Kent u niemand die dit wil doen?", "Büyük bir hemşire eksikliği var. Şimdi yarı kadroyla çalışıyoruz. Bunu yapmak isteyen birini tanımıyor musunuz?"),
 ("mama", "Eigenlijk wel. Emre, familie van mijn man. Hij wil verpleegkundige worden. Maar de opleiding heeft een wachtlijst.", "Aslında tanıyorum. Emre, kocamın akrabası. Hemşire olmak istiyor. Ama okulun bekleme listesi var."),
 ("mevrouw", "Laat hem bij ons stage lopen. Dan schrijf ik een brief.", "Bizde staj yapsın. O zaman ben bir mektup yazarım."),
 ("anlatici", "", "Dönüşte arabada dede uyuyakalıyor. Elif Emre'ye mesaj atıyor."),
 ("anlatici", "", "Üç hafta sonra. Haberlerde: grip vakaları artıyor. Hastaneler dolu. Ama dede bahçede, tavla tahtasının başında."),
 ("opa", "Zie je? Geen griep. Ik zei het toch.", "Gördün mü? Grip yok. Söylemiştim."),
 ("mama", "Dat komt door de prik, pap.", "Bu iğne sayesinde, baba."),
 ("opa", "Dat komt door het tavla.", "Bu tavla sayesinde.")]},
318: {"giris": "Murat beş yıldır Hollandaca konuşuyor. Dilbilgisi iyi. Ama Henk diyor ki: sen hâlâ bir kitap gibi konuşuyorsun. Cumartesi pazarda ders başlıyor.",
      "satirlar": [
 ("henk", "Jij zegt: 'Het is mooi weer.' Een Nederlander zegt: 'Lekker weertje, hè?'", "Sen 'Hava güzel' diyorsun. Bir Hollandalı 'Güzel havacık, değil mi?' der."),
 ("papa", "Wat betekent 'hè'?", "'Hè' ne demek?"),
 ("henk", "Niks. Het betekent: jij bent het toch met me eens.", "Hiçbir şey. Şu demek: sen de bana katılıyorsun, değil mi."),
 ("anlatici", "", "Peynirci. Arkasında yaşlı bir kadın. Murat derin bir nefes alıyor."),
 ("papa", "Lekker weertje, hè?", "Güzel havacık, değil mi?"),
 ("mevrouw", "Nou! Eindelijk, hè? Na al die regen.", "Hem de nasıl! Sonunda, değil mi? Bunca yağmurdan sonra."),
 ("anlatici", "", "Kadın gülümsüyor. Murat da. Henk arkadan başparmağını kaldırıyor."),
 ("henk", "Nu 'hoor'. Dat maakt alles zachter. 'Dat geeft niet, hoor.'", "Şimdi 'hoor'. O her şeyi yumuşatır. 'Önemli değil, canım.'"),
 ("anlatici", "", "Balıkçı. Satıcı para üstünü yere düşürüyor."),
 ("mevrouw", "Oei, sorry!", "Ayy, pardon!"),
 ("papa", "Dat geeft niet, HOOR!", "Önemli değil, CANIM!"),
 ("anlatici", "", "Murat çok yüksek söyledi. Kadın bir adım geri çekiliyor."),
 ("henk", "Zachter, joh. 'Hoor' is een aai, geen klap.", "Daha yumuşak, ya. 'Hoor' bir okşamadır, tokat değil."),
 ("anlatici", "", "Eve dönüş. Elif kapıda, elinde çöp torbası."),
 ("papa", "Doe maar even rustig aan, joh. Ik doe het wel, hoor.", "Sen biraz dinlen, ya. Ben yaparım, canım."),
 ("mama", "Wie ben jij en wat heb je met mijn man gedaan?", "Sen kimsin ve kocama ne yaptın?"),
 ("henk", "Nou, nou. Hij leert snel, hè?", "Hadi bakalım. Çabuk öğreniyor, değil mi?")]},
319: {"giris": "Lotte'nin ablası Noor on üç yaşında. Bir akşam Deniz'le birlikte bebek bakıcılığı yapıyor. Murat konuşmalarından tek kelime anlamıyor.",
      "satirlar": [
 ("sanne", "Het was echt zó awkward, snap je? Hij keek me gewoon aan ofzo.", "Gerçekten çok garipti, anlıyor musun? Bana öylece bakıyordu falan."),
 ("deniz", "Echt? En toen?", "Gerçekten mi? Sonra?"),
 ("sanne", "Niks. Hij is best leuk, maar nogal raar, zeg maar.", "Hiçbir şey. Epey tatlı ama biraz tuhaf, yani."),
 ("anlatici", "", "Murat mutfakta. Elinde kelime defteri. Yazıyor: ofzo, zeg maar, nogal, best."),
 ("papa", "Elif, 'best leuk'. Is dat goed of slecht?", "Elif, 'best leuk'. İyi mi kötü mü?"),
 ("mama", "Een beetje goed. Niet heel goed.", "Biraz iyi. Çok iyi değil."),
 ("papa", "En 'nogal raar'?", "Peki 'nogal raar'?"),
 ("mama", "Behoorlijk raar. Meer raar dan je denkt.", "Epey tuhaf. Sandığından daha tuhaf."),
 ("anlatici", "", "Ertesi gün. İş toplantısı. Willem bir proje hakkında soruyor."),
 ("baas", "Murat, hoe staat het met de planning?", "Murat, planlama ne durumda?"),
 ("papa", "Het gaat best goed. We zijn eigenlijk bijna klaar, zeg maar. Nog twee weken ofzo.", "Epey iyi gidiyor. Aslında neredeyse bitti, yani. İki hafta daha falan."),
 ("anlatici", "", "Toplantı odasında bir sessizlik. Bram öksürüyor. Sophie gülmemek için dudağını ısırıyor."),
 ("baas", "Twee weken... ofzo?", "İki hafta... falan mı?"),
 ("papa", "Twee weken. Precies twee weken. Geen ofzo.", "İki hafta. Tam iki hafta. Falan yok."),
 ("anlatici", "", "Akşam Murat Noor'a anlatıyor. Noor kahkahayla gülüyor."),
 ("sanne", "Je moet 'ofzo' niet zeggen tegen je baas, joh! Dat is voor vrienden.", "Patronuna 'ofzo' denmez, ya! O arkadaşlar için."),
 ("papa", "Dus het is, zeg maar, een vriendenwoord?", "Yani o, şey, bir arkadaş kelimesi mi?"),
 ("sanne", "Precies. Je bent best chill, Murat. Voor een vader.", "Aynen. Epey rahatsın, Murat. Bir baba için.")]},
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
