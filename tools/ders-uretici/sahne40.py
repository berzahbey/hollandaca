# Sahne, hayal ve kalıplar: 230-234 (aşama 2, kısa satırlar).
import json, sys
H = {
230: {"kwijt": "Cebine bakıyorsun. Boş. Öbür cebine. O da boş. Kalbin hızlanıyor.", "nergens": "Yatağın altı, dolabın içi, kanepenin arkası. Hiçbir yerde yok.", "gevonden": "Parmakların yumuşak bir şeye değiyor. Çekiyorsun. İşte orada!"},
231: {"de schoen zetten": "Şöminenin önünde küçük bir ayakkabı. İçinde bir havuç ve bir resim.", "de pepernoten": "Küçük, yuvarlak, baharatlı kurabiyeler. Avucunda tarçın kokusu.", "de stoomboot": "Limanda büyük bir buharlı gemi. Düdüğü ötüyor, kalabalık el sallıyor."},
232: {"plotseling": "Her şey sakin. Sonra birden bir patlama. Herkes zıplıyor.", "gelukkig": "Derin bir nefes veriyorsun. Omuzların gevşiyor. Neyse ki kimseye bir şey olmadı.", "vertellen": "Biri gözleri parlayarak anlatıyor. Elleriyle her şeyi gösteriyor."},
233: {"tellen": "Parmakların tek tek açılıyor. Sonra ayak parmakları da gerekiyor.", "twintig": "İki elin, iki ayağın. Bütün parmakların. Hepsi bu kadar.", "hoeveel?": "Biri avucunu açıyor. İçinde bilyeler. Kaç tane?"},
234: {"aaien": "Elin yumuşak bir tüyün üstünde kayıyor. Hayvan gözlerini kapatıyor.", "voeren": "Avucunda bir yaprak marul. Küçük bir burun kıpır kıpır yaklaşıyor.", "uitlaten": "Elinde bir tasma. Öbür ucunda seni çeken bir köpek. Sabah havası."},
}
K = {
230: [("Waar is mijn sleutel?", "Anahtarım nerede?"), ("Zoek eens onder de bank!", "Kanepenin altına bir bak!"), ("Zal ik je helpen zoeken?", "Aramana yardım edeyim mi?"), ("Hij ligt vast ergens.", "Kesin bir yerdedir."), ("Niet alles overhoop halen!", "Her şeyi altüst etme!"), ("Nee, hij is niet kwijt. Hij zit in je zak.", "Hayır, kayıp değil. Cebinde."), ("Ik heb hem overal gezocht.", "Her yerde aradım."), ("Gevonden!", "Buldum!")],
231: [("Wat krijg je van Sinterklaas?", "Sana {Sinterklaas} ne getirecek?"), ("Zet je schoen!", "Ayakkabını koy!"), ("Zullen we een liedje zingen?", "Bir şarkı söyleyelim mi?"), ("Vannacht komt het paard.", "Bu gece at gelecek."), ("Niet stiekem kijken!", "Gizlice bakma!"), ("Nee, de wortel is niet voor jou. Hij is voor het paard.", "Hayır, havuç senin için değil. At için."), ("Ik had vergeten mijn schoen te zetten.", "Ayakkabımı koymayı unutmuştum."), ("Er zit iets in mijn schoen!", "Ayakkabımda bir şey var!")],
232: [("Wat is er gebeurd?", "Ne oldu?"), ("Vertel eens!", "Anlat bakalım!"), ("Zal ik vertellen wat er gebeurde?", "Ne olduğunu anlatayım mı?"), ("Straks vertel ik het hele verhaal.", "Birazdan bütün hikâyeyi anlatacağım."), ("Niet alles tegelijk vertellen!", "Her şeyi aynı anda anlatma!"), ("Nee, eerst kwam de hond. Daarna de kat.", "Hayır, önce köpek geldi. Sonra kedi."), ("En toen viel ik in het water.", "Sonra da suya düştüm."), ("Gelukkig is het goed afgelopen!", "Neyse ki iyi bitti!")],
233: [("Hoeveel zijn het er?", "Kaç tane?"), ("Tel maar mee!", "Sen de say!"), ("Zullen we samen tot twintig tellen?", "Birlikte yirmiye kadar sayalım mı?"), ("Straks word ik zes.", "Birazdan altı yaşına gireceğim."), ("Niet zo snel tellen!", "Bu kadar hızlı sayma!"), ("Nee, na veertien komt vijftien. Niet zestien.", "Hayır, on dörtten sonra on beş gelir. On altı değil."), ("Ik had er één overgeslagen.", "Birini atlamıştım."), ("Twintig! Ik kan tot twintig tellen!", "Yirmi! Yirmiye kadar sayabiliyorum!")],
234: [("Mag ik het konijn aaien?", "Tavşanı sevebilir miyim?"), ("Aai hem zachtjes!", "Onu yavaşça sev!"), ("Zal ik de vissen voeren?", "Balıklara yem vereyim mi?"), ("Straks laten we Max uit.", "Birazdan Max'i gezdireceğiz."), ("Niet te veel voer!", "Çok fazla yem verme!"), ("Nee, konijnen eten geen chocola.", "Hayır, tavşanlar çikolata yemez."), ("Ik had het hok open gelaten.", "Kafesi açık bırakmıştım."), ("Kijk, hij eet uit mijn hand!", "Bak, elimden yiyor!")],
}
S = {
230: {"giris": "Sabah saat sekiz. Murat işe geç kalıyor. Anahtarları yine yok. Bu sefer Can dedektif.",
      "satirlar": [
 ("papa", "Mijn sleutels! Ik ben ze kwijt!", "Anahtarlarım! Kaybettim!"),
 ("mama", "Alweer?", "Yine mi?"),
 ("papa", "Ik heb overal gezocht. Ze zijn nergens.", "Her yere baktım. Hiçbir yerde yoklar."),
 ("can", "Ik help zoeken.", "Aramana yardım ederim."),
 ("anlatici", "", "Can kanepenin altına bakıyor. Bir araba buluyor. Bir çorap. Bir kurabiye."),
 ("can", "Geen sleutels. Wel een koekje.", "Anahtar yok. Ama bir kurabiye var."),
 ("anlatici", "", "Can mutfağa gidiyor. Buzdolabını açıyor. Rafta, peynirin yanında, anahtarlar."),
 ("can", "Gevonden! In de koelkast!", "Buldum! Buzdolabında!"),
 ("papa", "In de koelkast? Hoe kan dat?", "Buzdolabında mı? Bu nasıl olur?"),
 ("mama", "Je pakte de melk. Met de sleutels in je hand.", "Sütü aldın. Elinde anahtarlarla."),
 ("papa", "Koude sleutels. Dank je, Can.", "Soğuk anahtarlar. Teşekkürler, Can."),
 ("anlatici", "", "Murat kapıya koşuyor. Sonra duruyor."),
 ("papa", "Waar is mijn telefoon?", "Telefonum nerede?"),
 ("can", "Ik kijk eerst in de koelkast.", "Önce buzdolabına bakıyorum.")]},
231: {"giris": "Beş Aralık'tan önceki akşam. Can ilk kez ayakkabısını kendisi koyuyor. İçine at için bir havuç koyuyor.",
      "satirlar": [
 ("can", "Mag ik vanavond mijn schoen zetten?", "Bu akşam ayakkabımı koyabilir miyim?"),
 ("mama", "Ja. Bij de kachel.", "Evet. Sobanın yanına."),
 ("can", "En een wortel. Voor het paard.", "Bir de havuç. At için."),
 ("anlatici", "", "Can ayakkabıya bir havuç koyuyor. Yanına bir resim. Bir at, kocaman bir at."),
 ("can", "Zullen we een liedje zingen?", "Bir şarkı söyleyelim mi?"),
 ("anlatici", "", "Bütün aile şarkı söylüyor. Murat sözleri bilmiyor. Sadece mırıldanıyor."),
 ("anlatici", "", "Gece. Herkes uyuyor. Max bahçe kapısından içeri sızıyor. Havucu kokluyor."),
 ("anlatici", "", "Sabah. Can koşarak geliyor. Ayakkabıda kurabiyeler ve küçük bir paket. Havuç yok."),
 ("can", "De wortel is weg! Het paard heeft hem opgegeten!", "Havuç yok! At yemiş!"),
 ("deniz", "Kijk. Er zitten pootjes op de vloer.", "Bak. Yerde pati izleri var."),
 ("can", "Het paard heeft kleine voeten.", "Atın ayakları küçükmüş."),
 ("anlatici", "", "Pencerenin dışında Max oturuyor. Ağzında havucun yeşil yaprakları."),
 ("papa", "Dat paard heet Max.", "O atın adı Max."),
 ("can", "Max! Dat was voor Sinterklaas!", "Max! O {Sinterklaas} içindi!"),
 ("mama", "Max krijgt geen cadeautje dit jaar.", "Max bu yıl hediye almıyor.")]},
232: {"giris": "Can yuvadan geliyor. Bugün büyük bir şey olmuş. Anlatmak istiyor ama her şey birbirine karışıyor.",
      "satirlar": [
 ("mama", "Vertel eens. Wat is er gebeurd?", "Anlat bakalım. Ne oldu?"),
 ("can", "Er was een eend. En toen was er water. En de juf schreeuwde.", "Bir ördek vardı. Sonra su vardı. Öğretmen de bağırdı."),
 ("mama", "Rustig. Wat gebeurde er eerst?", "Yavaş. Önce ne oldu?"),
 ("can", "Eerst gingen we naar het park.", "Önce parka gittik."),
 ("mama", "Goed. En toen?", "Güzel. Sonra?"),
 ("can", "En toen zag Sem een eend. Bij de vijver.", "Sonra Sem bir ördek gördü. Gölün yanında."),
 ("mama", "En daarna?", "Ya sonra?"),
 ("can", "Plotseling rende Sem naar de eend. En hij viel in het water!", "Birden Sem ördeğe koştu. Ve suya düştü!"),
 ("mama", "Oh nee!", "Olamaz!"),
 ("can", "Gelukkig was het niet diep. Tot zijn knieën.", "Neyse ki derin değildi. Dizine kadar."),
 ("mama", "En op het eind?", "Peki sonunda?"),
 ("can", "Op het eind kreeg Sem een droge broek. Van de juf. Een roze broek.", "Sonunda Sem kuru bir pantolon aldı. Öğretmenden. Pembe bir pantolon."),
 ("anlatici", "", "Can gülmekten yere yuvarlanıyor."),
 ("mama", "Dat is een goed verhaal, Can.", "Bu güzel bir hikâye, Can."),
 ("can", "Morgen vertel ik het aan papa. Nog een keer.", "Yarın babama anlatacağım. Bir kez daha.")]},
233: {"giris": "Can yirmiye kadar saymayı öğreniyor. Deniz yardım ediyor. Ama Can sayıları bazen atlıyor.",
      "satirlar": [
 ("deniz", "Tel maar. Vanaf tien.", "Say bakalım. Ondan başla."),
 ("can", "Tien, elf, twaalf, dertien, vijftien!", "On, on bir, on iki, on üç, on beş!"),
 ("deniz", "Wacht. Na dertien komt veertien.", "Dur. On üçten sonra on dört gelir."),
 ("can", "Veertien vind ik niet leuk.", "On dördü sevmiyorum."),
 ("deniz", "Maar hij hoort erbij.", "Ama o da sayının içinde."),
 ("anlatici", "", "Can tekrar başlıyor. Yavaşça. Parmaklarıyla."),
 ("can", "Veertien, vijftien, zestien, zeventien, achttien...", "On dört, on beş, on altı, on yedi, on sekiz..."),
 ("anlatici", "", "Parmaklar bitiyor. Can ayakkabılarını çıkarıyor."),
 ("can", "Negentien, twintig! Met mijn tenen!", "On dokuz, yirmi! Ayak parmaklarımla!"),
 ("deniz", "Goed zo! Hoeveel tenen heb je?", "Aferin! Kaç ayak parmağın var?"),
 ("can", "Tien. En papa?", "On. Ya babamın?"),
 ("papa", "Ook tien. Gelukkig.", "Onun da on. Neyse ki."),
 ("can", "Dan hebben wij samen twintig tenen!", "O zaman birlikte yirmi ayak parmağımız var!"),
 ("deniz", "Hij kan al rekenen.", "Hesap bile yapıyor."),
 ("papa", "Dan doet hij straks mijn belasting.", "O zaman yakında vergimi o yapar.")]},
234: {"giris": "Henk birkaç gün hastanede. Max ve Henk'in tavşanı Snuffie artık Can'a emanet. Can çok ciddi.",
      "satirlar": [
 ("henk", "Kun jij goed voor Max zorgen?", "Max'e iyi bakabilir misin?"),
 ("can", "Ja. Ik voer hem. Ik aai hem. En ik laat hem uit.", "Evet. Yemeğini veririm. Onu severim. Ve gezdiririm."),
 ("henk", "En het konijn? Snuffie?", "Ya tavşan? Snuffie?"),
 ("can", "Die ook. Wat eet een konijn?", "Onu da. Tavşan ne yer?"),
 ("henk", "Groente. Geen snoep.", "Sebze. Şeker değil."),
 ("anlatici", "", "Ertesi sabah. Can tavşana bir havuç veriyor. Snuffie kemiriyor. Can yavaşça sırtını okşuyor."),
 ("can", "Zo zacht. Net een knuffel.", "Çok yumuşak. Tıpkı bir oyuncak ayı gibi."),
 ("anlatici", "", "Sonra Max. Murat tasmayı tutuyor. Can da tutuyor. Max ikisini birden çekiyor."),
 ("papa", "Langzaam, Max!", "Yavaş, Max!"),
 ("can", "Max is sterk. Maar lief.", "Max güçlü. Ama tatlı."),
 ("anlatici", "", "Eve dönüyorlar. Tavşanın kafesi açık. Kafes boş."),
 ("can", "Snuffie is weg! Ik had het hok open gelaten!", "Snuffie yok! Kafesi açık bırakmıştım!"),
 ("anlatici", "", "Herkes arıyor. Bahçe. Çalılar. Sonra Max havlıyor. Kanepenin altına bakıyor."),
 ("anlatici", "", "Kanepenin altında Snuffie. Murat'ın terliğini kemiriyor."),
 ("can", "Gevonden! Max heeft hem gevonden!", "Bulundu! Max buldu!"),
 ("papa", "En mijn slof is kwijt.", "Benim terliğim de gitti."),
 ("can", "Die is nu van Snuffie.", "O artık Snuffie'nin.")]},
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
