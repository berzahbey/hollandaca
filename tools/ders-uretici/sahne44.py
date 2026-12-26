# Sahne, hayal ve kalıplar: 250-254 (aşama 3).
import json, sys
H = {
250: {"sinds": "Takvimde bir gün işaretli. O günden beri her şey değişti.", "geleden": "Eski bir fotoğraf. Herkes daha genç. Ne kadar zaman geçmiş.", "hoe lang al?": "Biri saatine bakıyor, ayağını yere vuruyor. Ne zamandır bekliyor?"},
251: {"deze": "Parmağın yanındaki şeyi gösteriyor. Hemen burada, elinin altında.", "die": "Parmağın uzaktaki bir şeyi gösteriyor. Orada, ötede.", "het huis": "Küçük, tuğladan bir ev. Pencerede bir saksı, kapıda bir bisiklet."},
252: {"u": "Yaşlı bir beyefendi. Şapkası, bastonu. Ona eğilip kibarca konuşuyorsun.", "alstublieft": "Tezgâhın üstüne bozuk paraları koyuyorsun ve gülümsüyorsun.", "pardon": "Kalabalıkta biraz eğilerek yol istiyorsun."},
253: {"logeren": "Yerde bir şişme yatak. İki uyku tulumu. Fener ışığında fısıltılar.", "de uitnodiging": "Renkli bir zarf. İçinde balonlu bir kart: partime gelir misin?", "het weer goedmaken": "İki çocuk birbirine bakıyor. Biri elini uzatıyor. Öbürü tutuyor."},
254: {"volgens mij": "Biri parmağını kaldırıyor: bence durum şöyle.", "gelijk hebben": "Biri haklı çıkıyor. Yüzünde küçük, kibirli bir gülümseme.", "oneerlijk": "Pasta bölünüyor. Bir dilim kocaman, bir dilim minicik."},
}
K = {
250: [("Hoe lang woon je hier al?", "Ne zamandır burada oturuyorsun?"), ("Wacht nog even, het duurt niet lang meer!", "Biraz daha bekle, uzun sürmeyecek!"), ("Zullen we vragen hoe lang het nog duurt?", "Daha ne kadar süreceğini soralım mı?"), ("Volgend jaar woon ik hier al tien jaar.", "Seneye burada on yıldır oturuyor olacağım."), ("Niet zo lang wachten!", "Bu kadar uzun bekleme!"), ("Nee, ik woon hier niet sinds vorig jaar. Al vijf jaar.", "Hayır, geçen yıldan beri değil. Beş yıldır oturuyorum."), ("Ik had al een uur gewacht.", "Zaten bir saattir bekliyordum."), ("Eindelijk! Na tien jaar!", "Sonunda! On yıl sonra!")],
251: [("Welke wil je? Deze of die?", "Hangisini istiyorsun? Bunu mu, şunu mu?"), ("Geef me dat boek!", "O kitabı ver!"), ("Zal ik deze nemen?", "Bunu mu alayım?"), ("Dit huis wordt van ons.", "Bu ev bizim olacak."), ("Niet die! Deze!", "O değil! Bu!"), ("Nee, het is niet de huis. Het is het huis.", "Hayır, {de huis} değil. {Het huis}."), ("Ik had de verkeerde gepakt.", "Yanlış olanı almıştım."), ("Ja! Dat is hem!", "Evet! İşte o!")],
252: [("Mag ik iets vragen?", "Bir şey sorabilir miyim?"), ("Zegt u het maar.", "Buyurun, söyleyin."), ("Zou u mij kunnen helpen?", "Bana yardım edebilir misiniz?"), ("Ik wil graag een kopje koffie.", "Bir fincan kahve rica ediyorum."), ("Niet jij zeggen tegen de directeur!", "Müdüre sen deme!"), ("Nee, tegen oma zeg je je. Tegen de dokter zeg je u.", "Hayır, anneanneye sen dersin. Doktora siz dersin."), ("Pardon, ik zei per ongeluk jij.", "Pardon, yanlışlıkla sen dedim."), ("Dank u wel! Heel vriendelijk!", "Çok teşekkür ederim! Çok naziksiniz!")],
253: [("Zullen we morgen afspreken?", "Yarın buluşalım mı?"), ("Nodig haar maar uit!", "Onu davet et!"), ("Mag Lotte bij ons logeren?", "Lotte bizde kalabilir mi?"), ("Zaterdag kom ik bij jou spelen.", "Cumartesi sana oynamaya geleceğim."), ("Niet de hele nacht praten!", "Bütün gece konuşmayın!"), ("Nee, we hebben geen ruzie meer.", "Hayır, artık kavgalı değiliz."), ("We hadden ruzie gemaakt over een spelletje.", "Bir oyun yüzünden kavga etmiştik."), ("We hebben het weer goedgemaakt!", "Barıştık!")],
254: [("Wat is jouw mening?", "Senin fikrin ne?"), ("Zeg eerlijk wat je denkt!", "Ne düşündüğünü dürüstçe söyle!"), ("Zullen we stemmen?", "Oylayalım mı?"), ("Volgens mij gaat het morgen regenen.", "Bence yarın yağmur yağacak."), ("Niet zo oneerlijk!", "Bu kadar haksızlık yapma!"), ("Nee, ik ben het niet met je eens.", "Hayır, sana katılmıyorum."), ("Ik had ongelijk. Sorry.", "Haksızdım. Özür dilerim."), ("Je hebt gelijk!", "Haklısın!")],
}
S = {
250: {"giris": "Aile beş yıl önce bugün Hollanda'ya geldi. Kimse hatırlamıyor sanıyor. Ama Elif bir sürpriz hazırlıyor.",
      "satirlar": [
 ("papa", "Weet je wat vandaag is?", "Bugün ne olduğunu biliyor musun?"),
 ("mama", "Dinsdag.", "Salı."),
 ("papa", "Ja. Dinsdag.", "Evet. Salı."),
 ("anlatici", "", "Murat biraz kırgın işe gidiyor. Akşam eve dönüyor. Kapıda Henk, Bayan Jansen, anneanne ve dede."),
 ("mama", "Gefeliciteerd! We wonen hier al vijf jaar!", "Tebrikler! Beş yıldır buradayız!"),
 ("papa", "Jullie wisten het!", "Biliyordunuz!"),
 ("juf", "Ik ken je al vijf jaar, Murat. Sinds je eerste les.", "Seni beş yıldır tanıyorum, Murat. İlk dersinden beri."),
 ("juf", "Toen kon je alleen 'hallo' zeggen. En 'ik begrijp het niet'.", "O zaman sadece merhaba diyebiliyordun. Bir de anlamıyorum."),
 ("papa", "Dat zeg ik nog steeds. Maar nu in mooie zinnen.", "Hâlâ söylüyorum. Ama artık güzel cümlelerle."),
 ("henk", "Ik woon al vijftig jaar in deze straat. Jij bent de beste buurman.", "Elli yıldır bu sokaktayım. Sen en iyi komşusun."),
 ("papa", "Hoe lang ben ik al je buurman?", "Ne zamandır komşunum?"),
 ("henk", "Vijf jaar. En al vijf jaar zoek je je sleutels.", "Beş yıl. Ve beş yıldır anahtarlarını arıyorsun."),
 ("anlatici", "", "Herkes gülüyor. Elif bir fotoğraf gösteriyor. Havalimanında genç bir çift, küçük bir kız ve kucakta bir bebek. Birkaç bavul."),
 ("deniz", "Ben ik dat? Vijf jaar geleden?", "Bu ben miyim? Beş yıl önce?"),
 ("papa", "Ja. Toen hadden we vier koffers. Nu hebben we een heel huis vol.", "Evet. O zaman dört bavulumuz vardı. Şimdi koca bir ev dolusu.")]},
251: {"giris": "Murat beş yıldır Hollandaca konuşuyor ama de ve het hâlâ kafasını karıştırıyor. Bugün Deniz öğretmen.",
      "satirlar": [
 ("deniz", "Papa, het is niet 'de huis'. Het is 'het huis'.", "Baba, {de huis} değil. {Het huis}."),
 ("papa", "Waarom? Een huis is toch groot? Grote dingen zijn 'de'.", "Neden? Ev büyük değil mi? Büyük şeyler {de} olur."),
 ("deniz", "Nee. Dat is geen regel. Je moet het gewoon leren.", "Hayır. Öyle bir kural yok. Sadece öğrenmen lazım."),
 ("papa", "En de tafel?", "Peki masa?"),
 ("deniz", "De tafel. Goed.", "{De tafel}. Doğru."),
 ("papa", "Het stoel?", "{Het stoel}?"),
 ("deniz", "De stoel.", "{De stoel}."),
 ("anlatici", "", "Murat iç çekiyor. Deniz bir sır veriyor."),
 ("deniz", "Eén trucje. Alles met -je is altijd 'het'. Het huisje. Het stoeltje. Het tafeltje.", "Bir hile. Sonu {je} olan her şey hep {het}. {Het huisje}. {Het stoeltje}. {Het tafeltje}."),
 ("papa", "Dus ik zeg gewoon overal -je?", "Yani her yere {je} mi ekleyeyim?"),
 ("deniz", "Nee papa!", "Hayır baba!"),
 ("anlatici", "", "Akşam. Murat Henk'e bir şey anlatıyor."),
 ("papa", "Henk, ik heb een nieuw autootje gezien. Met een mooi motortje. Voor een klein prijsje.", "Henk, yeni bir arabacık gördüm. Güzel bir motorcuğu var. Küçük bir fiyatçığa."),
 ("henk", "Waarom praat je zo raar?", "Neden böyle tuhaf konuşuyorsun?"),
 ("papa", "Dan kan ik geen fouten maken.", "O zaman hata yapamam."),
 ("deniz", "Dit trucje werkt niet, papa.", "Bu hilecik işe yaramıyor, baba.")]},
252: {"giris": "Can'ın okulunda yeni bir müdür var. Can ona sen diyor. Murat kibar konuşmayı öğretmeye çalışıyor. Ama kendisi de bazen karıştırıyor.",
      "satirlar": [
 ("can", "De nieuwe directeur is aardig. Ik zei: hoi, hoe heet jij?", "Yeni müdür çok iyi. Ona dedim ki: selam, adın ne?"),
 ("papa", "Can. Tegen een directeur zeg je 'u'. Niet 'jij'.", "Can. Müdüre siz dersin. Sen değil."),
 ("can", "Waarom?", "Neden?"),
 ("papa", "Omdat hij ouder is. En de baas van de school.", "Çünkü o daha yaşlı. Ve okulun patronu."),
 ("can", "Zeg jij 'u' tegen Willem?", "Sen Willem'e siz diyor musun?"),
 ("papa", "Eh... nee. Hij wil 'jij'.", "Iı... hayır. O sen denmesini istiyor."),
 ("can", "En tegen Henk?", "Ya Henk'e?"),
 ("papa", "Henk is een vriend. Jij.", "Henk bir arkadaş. Sen."),
 ("can", "Het is moeilijk.", "Zor."),
 ("anlatici", "", "Ertesi gün. Murat okulda veli toplantısında. Bir adam kapıyı tutuyor."),
 ("papa", "Dank je wel, joh. Ben jij ook een vader?", "Sağ ol, dostum. Sen de mi babasın?"),
 ("meneer", "Nee. Ik ben de nieuwe directeur.", "Hayır. Ben yeni müdürüm."),
 ("anlatici", "", "Murat kızarıyor. Arkasında Can duruyor, kollarını kavuşturmuş."),
 ("can", "Papa. U.", "Baba. Siz."),
 ("papa", "Pardon, meneer. Zou u mij de weg naar het lokaal kunnen wijzen?", "Pardon, beyefendi. Bana sınıfın yolunu gösterebilir misiniz?"),
 ("meneer", "Graag. En zeg maar 'jij'. Dat vind ik prima.", "Memnuniyetle. Ve sen deyin. Bana uyar."),
 ("can", "Zie je, papa? Het is moeilijk.", "Gördün mü, baba? Zor.")]},
253: {"giris": "Deniz, arkadaşı Lotte'yi yatıya çağırmak istiyor. Ama geçen hafta kavga ettiler. Önce barışmaları lazım.",
      "satirlar": [
 ("deniz", "Mama, mag Lotte zaterdag bij ons logeren?", "Anne, Lotte cumartesi bizde yatıya kalabilir mi?"),
 ("mama", "Ik dacht dat jullie ruzie hadden.", "Kavgalı olduğunuzu sanıyordum."),
 ("deniz", "Dat is ook zo. Maar ik wil het weer goedmaken.", "Öyle. Ama barışmak istiyorum."),
 ("mama", "Hoe ga je dat doen?", "Bunu nasıl yapacaksın?"),
 ("deniz", "Ik maak een uitnodiging. Met haar lievelingskleur.", "Bir davetiye yapacağım. En sevdiği renkle."),
 ("anlatici", "", "Deniz mor bir kart yapıyor. İçine yazıyor: Sorry. Kom je logeren? Er is pizza."),
 ("anlatici", "", "Ertesi gün okulda. Deniz kartı Lotte'nin çantasına koyuyor."),
 ("anlatici", "", "Akşam telefon çalıyor."),
 ("sanne", "Deniz? Ik heb je kaart gelezen. Ik wil graag komen.", "Deniz? Kartını okudum. Gelmeyi çok isterim."),
 ("deniz", "Echt? Ben je niet meer boos?", "Gerçekten mi? Artık kızgın değil misin?"),
 ("sanne", "Een beetje. Maar pizza helpt.", "Biraz. Ama pizza yardımcı oluyor."),
 ("anlatici", "", "Cumartesi gecesi. İki kız uyku tulumlarında. El feneri. Kıkırdamalar. Saat on iki."),
 ("papa", "Meiden! Slapen!", "Kızlar! Uyuyun!"),
 ("anlatici", "", "Sessizlik. Sonra yine kıkırdama."),
 ("sanne", "Deniz, jij bent mijn beste vriendin.", "Deniz, sen benim en iyi arkadaşımsın."),
 ("deniz", "Jij ook. Zullen we nooit meer ruzie maken?", "Sen de. Bir daha hiç kavga etmeyelim mi?"),
 ("sanne", "Nooit meer. Behalve over pizza.", "Bir daha asla. Pizza hariç.")]},
254: {"giris": "Aile tatil için oylama yapıyor. Deniz denize gitmek istiyor. Can dağlara. Murat ve Elif her şeyi adil yapmak istiyor.",
      "satirlar": [
 ("papa", "Waar gaan we deze zomer naartoe? Wat is jullie mening?", "Bu yaz nereye gidiyoruz? Fikriniz ne?"),
 ("deniz", "Volgens mij is de zee het beste. Zwemmen, zon, ijsjes.", "Bence en iyisi deniz. Yüzmek, güneş, dondurma."),
 ("can", "Ik ben het niet met je eens. De bergen zijn beter.", "Sana katılmıyorum. Dağlar daha iyi."),
 ("deniz", "Waarom?", "Neden?"),
 ("can", "Omdat papa de bergen mist.", "Çünkü babam dağları özlüyor."),
 ("papa", "Daar heeft hij gelijk in.", "Bunda haklı."),
 ("deniz", "Dat is oneerlijk! Jullie zijn met z'n tweeën.", "Bu haksızlık! Siz iki kişisiniz."),
 ("mama", "En ik dan? Ik heb ook een mening.", "Peki ya ben? Benim de bir fikrim var."),
 ("anlatici", "", "Herkes Elif'e bakıyor."),
 ("mama", "Volgens mij kan het allebei. Een meer in de bergen. Je kunt er zwemmen.", "Bence ikisi de olur. Dağlarda bir göl. Orada yüzebilirsin."),
 ("deniz", "Met ijsjes?", "Dondurmayla mı?"),
 ("mama", "Met ijsjes.", "Dondurmayla."),
 ("can", "En met bergen?", "Ve dağlarla mı?"),
 ("mama", "Met heel veel bergen.", "Bir sürü dağla."),
 ("papa", "Wie is het eens met mama?", "Kim anneye katılıyor?"),
 ("anlatici", "", "Dört el havaya kalkıyor."),
 ("deniz", "Mama heeft altijd gelijk. Behalve als het over pizza gaat.", "Annem hep haklı. Pizza konusu hariç.")]},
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
