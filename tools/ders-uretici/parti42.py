import json, sys, re; sys.path.insert(0, "/home/user/gen")
from common import S, W, BAG
B = []
B.append(("Toplamak ve yardım: {ruim op}, {help je mee}", W("""
opruimen = toplamak, ortalığı düzeltmek
ruim op = topla
helpen = yardım etmek
help je mee? = yardım eder misin?
de doos = kutu
het speelgoed = oyuncaklar
leggen = (yatay) koymak
zetten = (dik) koymak
netjes = düzgün, derli toplu
"""), [
S(("Ruim je speelgoed op.", "Oyuncaklarını topla.", "Wat moet Can doen?", "Can ne yapmalı?"),
  ("Ik heb alles opgeruimd.", "Her şeyi topladım.", "Wat heb jij gedaan?", "Ne yaptın?"),
  ("Ik ruim straks mijn kamer op.", "Birazdan odamı toplayacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Help je mee?", "Yardım eder misin?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Deniz hielp papa in de tuin.", "Deniz bahçede babasına yardım etti.", "Wie hielp papa?", "Babasına kim yardım etti?"),
  ("Morgen help ik oma.", "Yarın anneanneme yardım edeceğim.", "Wie help jij morgen?", "Yarın kime yardım edeceksin?")),
S(("De blokken gaan in de doos.", "Bloklar kutuya giriyor.", "Waar gaan de blokken in?", "Bloklar nereye giriyor?"),
  ("Ik legde de auto's in de bak.", "Arabaları sepete koydum.", "Waar legde jij de auto's?", "Arabaları nereye koydun?"),
  ("Ik zet de doos straks in de kast.", "Kutuyu birazdan dolaba koyacağım.", "Waar zet jij de doos?", "Kutuyu nereye koyacaksın?")),
S(("Zet je schoenen bij de deur.", "Ayakkabılarını kapının yanına koy.", "Waar moeten de schoenen?", "Ayakkabılar nereye konmalı?"),
  ("Ik zette ze netjes neer.", "Onları düzgünce koydum.", "Hoe zette jij ze neer?", "Onları nasıl koydun?"),
  ("Morgen doe ik het weer.", "Yarın yine yapacağım.", "Wat doe jij morgen?", "Yarın ne yapacaksın?")),
S(("Leg je jas op de stoel.", "Montunu sandalyenin üstüne koy.", "Waar moet de jas?", "Mont nereye konmalı?"),
  ("Ik legde mijn jas op de grond.", "Montumu yere koydum.", "Waar legde jij je jas?", "Montunu nereye koydun?"),
  ("Ik hang hem straks aan de kapstok.", "Birazdan onu askıya asacağım.", "Waar hang jij hem straks?", "Birazdan onu nereye asacaksın?")),
S(("Wat is het hier netjes!", "Burası ne kadar derli toplu!", "Hoe is de kamer?", "Oda nasıl?"),
  ("Gisteren was het een rommel.", "Dün ortalık darmadağındı.", "Hoe was het gisteren?", "Dün nasıldı?"),
  ("Ik houd het nu netjes.", "Artık düzenli tutacağım.", "Wat ga jij doen?", "Ne yapacaksın?")),
]))
B.append(("Ne kadar? {veel}, {weinig}, {alle}, {een paar}", W("""
veel = çok
weinig = az
meer = daha çok
minder = daha az
alle = bütün
allemaal = hepsi
een paar = birkaç
genoeg = yeterli
niks / niets = hiçbir şey
"""), [
S(("Ik heb veel snoepjes!", "Çok şekerim var!", "Hoeveel snoepjes heb jij?", "Kaç şekerin var?"),
  ("Can had maar een paar snoepjes.", "Can'ın sadece birkaç şekeri vardı.", "Hoeveel had Can?", "Can'ın kaç tane vardı?"),
  ("Ik geef hem er straks een paar.", "Birazdan ona birkaç tane vereceğim.", "Wat geef jij hem straks?", "Birazdan ona ne vereceksin?")),
S(("Er is weinig melk.", "Az süt var.", "Hoeveel melk is er?", "Ne kadar süt var?"),
  ("De melk was op.", "Süt bitmişti.", "Was er nog melk?", "Hâlâ süt var mıydı?"),
  ("Papa koopt straks nieuwe melk.", "Babam birazdan yeni süt alacak.", "Wat koopt papa straks?", "Babası birazdan ne alacak?")),
S(("Mag ik meer?", "Daha alabilir miyim?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Ik kreeg minder dan Deniz.", "Deniz'den daha az aldım.", "Wie kreeg meer?", "Kim daha çok aldı?"),
  ("Morgen krijg jij meer.", "Yarın sen daha çok alacaksın.", "Wie krijgt morgen meer?", "Yarın kim daha çok alacak?")),
S(("Alle kinderen zijn buiten.", "Bütün çocuklar dışarıda.", "Waar zijn de kinderen?", "Çocuklar nerede?"),
  ("Ze gingen allemaal naar de speeltuin.", "Hepsi oyun parkına gitti.", "Waar gingen ze heen?", "Nereye gittiler?"),
  ("Straks komen ze allemaal terug.", "Birazdan hepsi geri gelecek.", "Wanneer komen ze terug?", "Ne zaman geri gelecekler?")),
S(("Is dit genoeg?", "Bu yeterli mi?", "Wat vraagt mama?", "Annesi ne soruyor?"),
  ("Het was niet genoeg.", "Yetmedi.", "Was het genoeg?", "Yetti mi?"),
  ("We maken straks meer.", "Birazdan daha çok yapacağız.", "Wat doen jullie straks?", "Birazdan ne yapacaksınız?")),
S(("Ik zie niks.", "Hiçbir şey görmüyorum.", "Wat zie jij?", "Ne görüyorsun?"),
  ("Ik hoorde niets.", "Hiçbir şey duymadım.", "Wat hoorde jij?", "Ne duydun?"),
  ("Ik zeg niks tegen mama!", "Anneme hiçbir şey söylemeyeceğim!", "Wat zeg jij tegen mama?", "Annene ne söyleyeceksin?")),
]))
B.append(("Paylaşmak: {mijn beurt}, {jouw beurt}, {sorry}", W("""
delen = paylaşmak
de beurt = sıra
mijn beurt = benim sıram
jouw beurt = senin sıran
om de beurt = sırayla
lenen = ödünç almak / vermek
ruzie = kavga
sorry = özür dilerim
het geeft niet = önemli değil
"""), [
S(("Nu is het mijn beurt!", "Şimdi sıra bende!", "Wiens beurt is het?", "Sıra kimde?"),
  ("Jij had net al een beurt.", "Sen az önce oynadın zaten.", "Wie had net een beurt?", "Az önce kim oynadı?"),
  ("Straks is het weer jouw beurt.", "Birazdan yine sıra sende olacak.", "Wanneer is het weer jouw beurt?", "Ne zaman yine sıra sende olacak?")),
S(("We doen het om de beurt.", "Sırayla yapıyoruz.", "Hoe doen ze het?", "Nasıl yapıyorlar?"),
  ("We speelden om de beurt.", "Sırayla oynadık.", "Hoe speelden jullie?", "Nasıl oynadınız?"),
  ("Morgen doen we het weer zo.", "Yarın yine böyle yapacağız.", "Hoe doen jullie het morgen?", "Yarın nasıl yapacaksınız?")),
S(("Je moet delen.", "Paylaşmalısın.", "Wat moet Can doen?", "Can ne yapmalı?"),
  ("Deniz deelde haar koekje met Can.", "Deniz bisküvisini Can ile paylaştı.", "Met wie deelde Deniz?", "Deniz kiminle paylaştı?"),
  ("Ik deel straks mijn chips.", "Birazdan cipsimi paylaşacağım.", "Wat deel jij straks?", "Birazdan neyi paylaşacaksın?")),
S(("Mag ik jouw stift lenen?", "Kalemini ödünç alabilir miyim?", "Wat wil Sanne lenen?", "Sanne ne ödünç almak istiyor?"),
  ("Ik leende zijn fiets.", "Onun bisikletini ödünç aldım.", "Wat leende jij?", "Ne ödünç aldın?"),
  ("Ik geef hem morgen terug.", "Yarın geri vereceğim.", "Wanneer geef jij hem terug?", "Ne zaman geri vereceksin?")),
S(("Ze hebben ruzie.", "Kavga ediyorlar.", "Wat hebben ze?", "Neleri var?"),
  ("Ze hadden ruzie om een bal.", "Bir top yüzünden kavga ettiler.", "Waarom hadden ze ruzie?", "Neden kavga ettiler?"),
  ("Straks maken ze het weer goed.", "Birazdan yine barışacaklar.", "Wat doen ze straks?", "Birazdan ne yapacaklar?")),
S(("Sorry, dat wilde ik niet.", "Özür dilerim, istemeden oldu.", "Wat zegt Can?", "Can ne diyor?"),
  ("Hij zei sorry tegen Deniz.", "Deniz'e özür diledi.", "Tegen wie zei hij sorry?", "Kime özür diledi?"),
  ("Het geeft niet.", "Önemli değil.", "Wat zegt Deniz?", "Deniz ne diyor?")),
]))
B.append(("Zaman: {nu}, {straks}, {al}, {nog niet}", W("""
nu = şimdi
straks = birazdan
later = sonra, ileride
vandaag = bugün
gisteren = dün
morgen = yarın
al = artık, çoktan, zaten
nog niet = henüz değil
nog even = biraz daha
"""), [
S(("Ik wil het nu!", "Şimdi istiyorum!", "Wanneer wil Can het?", "Can onu ne zaman istiyor?"),
  ("Gisteren mocht ik het ook niet.", "Dün de izin yoktu.", "Mocht hij het gisteren?", "Dün izin var mıydı?"),
  ("Straks mag het.", "Birazdan olabilir.", "Wanneer mag het?", "Ne zaman olabilir?")),
S(("Ben je al klaar?", "Bitirdin mi?", "Wat vraagt papa?", "Babası ne soruyor?"),
  ("Ik was al klaar.", "Ben çoktan bitirmiştim.", "Was hij al klaar?", "Bitirmiş miydi?"),
  ("Ik ben zo klaar.", "Birazdan bitireceğim.", "Wanneer is hij klaar?", "Ne zaman bitirecek?")),
S(("Nee, nog niet!", "Hayır, henüz değil!", "Is hij klaar?", "Bitirdi mi?"),
  ("Ik had nog niet gegeten.", "Henüz yemek yememiştim.", "Had hij al gegeten?", "Yemek yemiş miydi?"),
  ("Ik eet later wel.", "Sonra yerim.", "Wanneer eet hij?", "Ne zaman yiyecek?")),
S(("Nog even spelen!", "Biraz daha oynayayım!", "Wat wil Deniz?", "Deniz ne istiyor?"),
  ("We speelden nog even.", "Biraz daha oynadık.", "Wat deden jullie?", "Ne yaptınız?"),
  ("Over vijf minuten gaan we naar huis.", "Beş dakika sonra eve gideceğiz.", "Wanneer gaan jullie naar huis?", "Ne zaman eve gideceksiniz?")),
S(("Vandaag is het zondag.", "Bugün pazar.", "Welke dag is het vandaag?", "Bugün hangi gün?"),
  ("Gisteren gingen we naar oma.", "Dün anneanneme gittik.", "Waar gingen jullie gisteren heen?", "Dün nereye gittiniz?"),
  ("Morgen moet ik naar school.", "Yarın okula gitmem lazım.", "Waar moet jij morgen heen?", "Yarın nereye gitmen lazım?")),
S(("Kan ik al zwemmen?", "Artık yüzebiliyor muyum?", "Wat vraagt Can?", "Can ne soruyor?"),
  ("Vorig jaar kon ik het nog niet.", "Geçen yıl henüz yapamıyordum.", "Kon hij het vorig jaar?", "Geçen yıl yapabiliyor muydu?"),
  ("Later kan ik het heel goed.", "İleride çok iyi yapabileceğim.", "Wanneer kan hij het goed?", "Ne zaman iyi yapabilecek?")),
]))
B.append(("Sokakta: {oversteken}, {wachten}, {opletten}", W("""
oversteken = karşıya geçmek
het stoplicht = trafik lambası
rood = kırmızı
groen = yeşil
wachten = beklemek
opletten = dikkat etmek
pas op! = dikkat!
de stoep = kaldırım
het zebrapad = yaya geçidi
geef me je hand = elini ver
"""), [
S(("Wacht! Het licht is rood.", "Dur! Işık kırmızı.", "Welke kleur is het licht?", "Işık ne renk?"),
  ("We wachtten bij het stoplicht.", "Trafik lambasında bekledik.", "Waar wachtten jullie?", "Nerede beklediniz?"),
  ("Straks wordt het groen.", "Birazdan yeşil olacak.", "Wat wordt het straks?", "Birazdan ne olacak?")),
S(("Geef me je hand.", "Elini ver.", "Wat zegt papa?", "Babası ne diyor?"),
  ("Ik hield papa's hand vast.", "Babamın elini tuttum.", "Wiens hand hield jij vast?", "Kimin elini tuttun?"),
  ("Ik houd straks ook je hand vast.", "Birazdan da elini tutacağım.", "Wat doe jij straks?", "Birazdan ne yapacaksın?")),
S(("Pas op, een fiets!", "Dikkat, bisiklet!", "Wat komt eraan?", "Ne geliyor?"),
  ("Er reed een fiets heel hard.", "Bir bisiklet çok hızlı gitti.", "Wat reed er hard?", "Ne hızlı gitti?"),
  ("Ik ga beter opletten.", "Daha iyi dikkat edeceğim.", "Wat ga jij doen?", "Ne yapacaksın?")),
S(("Blijf op de stoep.", "Kaldırımda kal.", "Waar moet Can blijven?", "Can nerede kalmalı?"),
  ("Can rende naar de straat.", "Can sokağa koştu.", "Waar rende Can naartoe?", "Can nereye koştu?"),
  ("Hij doet het nooit meer.", "Bir daha asla yapmayacak.", "Doet hij het nog eens?", "Bir daha yapacak mı?")),
S(("We steken over bij het zebrapad.", "Yaya geçidinden karşıya geçiyoruz.", "Waar steken jullie over?", "Nereden karşıya geçiyorsunuz?"),
  ("We staken samen over.", "Birlikte karşıya geçtik.", "Hoe staken jullie over?", "Nasıl karşıya geçtiniz?"),
  ("Morgen steek ik zelf over.", "Yarın kendim karşıya geçeceğim.", "Wie steekt morgen over?", "Yarın kim karşıya geçecek?")),
S(("Kijk eerst links en rechts.", "Önce sola ve sağa bak.", "Waar moet je kijken?", "Nereye bakmalısın?"),
  ("Ik keek goed.", "İyice baktım.", "Hoe keek jij?", "Nasıl baktın?"),
  ("Ik kijk altijd goed.", "Hep iyice bakacağım.", "Hoe kijk jij altijd?", "Hep nasıl bakacaksın?")),
]))
src, dst = sys.argv[1], sys.argv[2]
L = json.load(open(src, encoding="utf-8"))
assert len(L) == 219
BAG2 = dict(BAG, zodat="-sın diye, ki", zodra="-ir -mez", dat="ki, -dığını", hoewel="-e rağmen, gerçi",
            tenzij="-medikçe, olmazsa", totdat="-e kadar", doordat="-dığı için (sebep)", behalve="hariç, dışında")
for n, (title, words, sents) in enumerate(B, start=220):
    have = {w["nl"] for w in words}
    text = " ".join(c[t]["nl"].lower() for c in sents for t in c)
    for b, tr in BAG2.items():
        if b not in have and re.search(r"\b%s\b" % b, text):
            words.append({"nl": b, "tr": tr})
    for c in sents:
        assert set(c) == {"simdi", "gecmis", "gelecek"}
    L.append({"bolum": n, "baslik": title, "kelimeler": words, "cumleler": sents})
json.dump(L, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for l in L[219:]:
    print(l["bolum"], l["baslik"], len(l["kelimeler"]), "kelime,", len(l["cumleler"]), "cümle")
print("toplam bölüm:", len(L), "cümle:", sum(len(l["cumleler"]) for l in L))
