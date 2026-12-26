# Sahne, hayal ve kalıplar: 294 (aşama 3 sonu).
import json, sys
H = {
294: {"de verhuisdoos": "Üst üste kartonlar. Üstlerinde kalın kalemle: mutfak, kitaplar, kırılacak.", "de verhuiswagen": "Kapının önünde büyük beyaz bir kamyon. Rampası açık, içi koltuklar ve kutularla dolu.", "missen": "Yeni odanın penceresinden bakıyorsun. Eski sokağını, eski arkadaşlarını düşünüyorsun."},
}
K = {
294: [("Wat is jullie nieuwe adres?", "Yeni adresiniz ne?"), ("Pak die doos even aan!", "Şu kutuyu bir tut!"), ("Zullen we helpen met uitpakken?", "Eşyaları açmaya yardım edelim mi?"), ("Volgende week woont iedereen hier.", "Gelecek hafta herkes burada oturuyor olacak."), ("Niet de doos met glas laten vallen!", "Camlı kutuyu düşürme!"), ("Nee, die kast gaat niet naar boven. Hij past niet.", "Hayır, o dolap yukarı çıkmıyor. Sığmıyor."), ("We hadden de doos met de borden verkeerd beschreven.", "Tabak kutusunun üstüne yanlış yazmıştık."), ("Welkom in de straat, nieuwe buren!", "Sokağa hoş geldiniz, yeni komşular!")],
}
S = {
294: {"giris": "Karim, Fatima ve Yusuf birkaç aydır şehrin öbür ucunda geçici küçük bir dairede kalıyordu. Bugün Henk'in yanındaki eve taşınıyorlar. Bütün sokak yardıma geliyor.",
      "satirlar": [
 ("anlatici", "", "Sabah sekiz. Kapının önünde taşınma kamyonu. Murat ve Kees en ağır dolabı taşıyor."),
 ("papa", "Kees, langzaam. De trap is smal.", "Kees, yavaş. Merdiven dar."),
 ("oom", "Ik weet het.", "Biliyorum."),
 ("anlatici", "", "Dolap merdivende sıkışıyor. Ne yukarı ne aşağı. Henk bir tepsiyle geliyor."),
 ("henk", "Koffie voor iedereen. En een tip: draai hem om.", "Herkese kahve. Bir de tavsiye: ters çevirin."),
 ("anlatici", "", "Dolabı çeviriyorlar. Kayarak geçiyor. Kees başparmağını kaldırıyor."),
 ("oom", "Henk. Jij had verhuizer moeten worden.", "Henk. Sen taşımacı olmalıydın."),
 ("henk", "Ik was schipper. Op een boot moet alles passen.", "Kaptandım. Teknede her şeyin sığması lazım."),
 ("anlatici", "", "Mutfakta Fatima kutuları açıyor. Kutunun üstünde tabaklar yazıyor. İçinde ayakkabılar."),
 ("meneer", "Fatima, waar zijn de borden?", "Fatima, tabaklar nerede?"),
 ("anlatici", "", "Fatima gülerek başka bir kutuyu gösteriyor. Üstünde ayakkabılar yazıyor."),
 ("anlatici", "", "Öğlen. Elif bir tencere çorbayla geliyor. Deniz Yusuf'un yanına oturuyor. Yusuf pencereden dışarı bakıyor."),
 ("deniz", "Mis je je oude huis?", "Eski evini özlüyor musun?"),
 ("anlatici", "", "Yusuf başını sallıyor. Yavaşça, dikkatle konuşuyor."),
 ("deniz", "Ik ook, toen we uit Turkije kwamen. Vijf jaar geleden. Het gaat over. Echt.", "Ben de öyleydim, Türkiye'den geldiğimizde. Beş yıl önce. Geçiyor. Gerçekten."),
 ("anlatici", "", "Kapı açılıyor. Can, koltuğunun altında bir top."),
 ("can", "Yusuf! Voetballen? Je woont nu naast mij. Bijna.", "Yusuf! Futbol? Artık benim yanımda oturuyorsun. Neredeyse."),
 ("henk", "Naast mij. Jij woont naast mij. Hij ook. Ik zit in het midden.", "Benim yanımda. Sen benim yanımda oturuyorsun. O da. Ben ortadayım."),
 ("papa", "Arme Henk. Nu heb je aan twee kanten lawaai.", "Zavallı Henk. Artık iki tarafından da gürültü var."),
 ("henk", "Eindelijk. Het was hier veel te stil.", "Sonunda. Burası çok sessizdi.")]},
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
