# Dedplay Hollandaca

Çocuk gibi, **sadece dinleyerek** Hollandaca öğrenme. Ekranda ders yazısı yok, tek bir Oynat düğmesi var.

## Nasıl çalışır

- Dersler **bölüm bölüm**. Her bölümde 10-15 kelime ve bu kelimelerle kurulmuş cümleler var.
- Her cümlenin üç hali var: **şimdi** (nu), **geçmiş** (gisteren), **gelecek** (morgen).
  Örnek: *Ik eet nu brood. / Ik heb gisteren brood gegeten. / Ik ga morgen brood eten.*
- Her öğe: Hollandaca → Türkçe anlamı → Hollandaca.
- **1. tur** sıralıdır: önce kelimeler, sonra cümleler; Hollandaca üç kez (normal, yavaş, normal).
- **Sonraki turlar** karışıktır: kelimeler, cümleler ve zamanlar karışık sırayla gelir.
  Siz durdurana kadar aynı bölüm döner.
- Bölümü öğrendiğinizde **"Öğrendim, sonraki bölüm"** düğmesine basarsınız.
- Uygulamayı kapatıp açınca **kaldığınız yerden** devam eder (sunucuda saklanır).

Dersler `data/lessen/lessen.json` dosyasındadır; yeni bölüm eklenebilir. Çalma sırası `data/lessen/yol.json` (çocuk dil edinimine göre aşamalar); bölüm numaraları değişmez, "Öğrendim" yoldaki ilk öğrenilmemiş bölüme geçer. Yeni bölümü yol.json içinde doğru aşamaya da ekle.

### Dilbilgisi açıklamaları

Bazı bölümlerin başında kısa, sesli bir Türkçe açıklama var (ör. gelecek zamanda "gaan" ile "zullen" farkı,
geçmiş zamanda "heb" ile "ben" farkı, bağlaçlardan sonra kelime sırası). Açıklama, örnek Hollandaca cümlelerle
birlikte 1. turun başında çalar. Dersler ekranındaki "💡 Bu bölümün açıklamasını dinle" düğmesiyle istediğin
zaman yeniden dinlenebilir; dersin kaldığı yer bozulmaz.

### Aralıklı tekrar

Karışık turların (2. turdan itibaren) sonunda iki kısa ek bölüm gelir:
- **Konuşmada zorlandığın cümleler:** Konuş'ta yanlış söylediğin cümleler (en fazla 4) yavaş haliyle birlikte
  tekrar dinletilir. Konuş'ta doğru söyleyince listeden düşer.
- **Önceki bölümlerden tekrar:** 1, 2, 4, 8, 16, 32 bölüm gerideki derslerden her turda başka 3 bölüm seçilir,
  her birinden bir kelime ve bir cümle gelir. Böylece eski bölümler unutulmaz.

## Bugünün haberleri

Üstteki **"Bugünün haberleri"** düğmesi NOS Jeugdjournaal'ın (çocuklar için kolay haberler) ve
NOS'un o günkü haberlerini dinletir. 1. tur cümle cümle: Hollandaca → Türkçe → yavaş Hollandaca.
Sonraki turlarda önce haberin tamamı akıcı Hollandaca okunur (gerçek haber gibi), sonra cümle cümle.
Haberler her sabah kendiliğinden hazırlanır. Çeviri için `OLLAMA_URL` verilirse sunucudaki yerel
yapay zekâ kullanılır, verilmezse Google'ın ücretsiz çevirisi.

Ayrıca **Türkçe haberler** seçeneği var: BBC Türkçe ve DW Türkçe'nin günlük haberleri
Hollandacaya çevrilip aynı şekilde dinletilir (konusu tanıdık olduğu için takip etmesi kolaydır).
Haberler ekranındaki listeden seçilir.

### Haberdeki yeni kelimeler

Her haberden önce (1. ve 2. turda), o haberde geçen ama derslerde henüz duymadığın en sık 5 kelime
Hollandaca, yavaş Hollandaca, Türkçe, Hollandaca olarak öğretilir; sonra haber dinletilir. Kelime çevirileri
bir kere yapılıp saklanır.

### Kolaylık etiketi

Haber ve kitap listelerinde her birinin yanında "kolay / orta / zor %…" yazar. Yüzde, metindeki kelimelerin
ne kadarını derslerde (bulunduğun bölüme kadar) duyduğunu gösterir. %85 ve üstü kolay, %70–85 orta, altı zor.
Derslerde ilerledikçe yüzdeler kendiliğinden artar. Türkçe kitaplarda yüzde, dinlenip çevrilmiş parçalara göre hesaplanır.

## Kitaplar

**"Kitaplar"** bölümünden telefonla EPUB, PDF ya da TXT kitap yükleyin (en temizi EPUB).
Kitaplar `/DATA/AppData/hollandaca/boeken` klasörüne de doğrudan konabilir.
Türkçe kitaplar cümle cümle Hollandacaya çevrilir; Hollandaca kitaplar Türkçeye. Kitap 20 cümlelik
parçalara bölünür. 1. tur cümle cümle: Hollandaca → Türkçe → yavaş Hollandaca; sonraki turlarda
önce parçanın tamamı Hollandaca, sonra cümle cümle. "Sonraki parça" ile ilerlersiniz, kaldığı yer saklanır.

Uygulamayla birlikte gelen **çocuk hikâyeleri** (`data/hikayeler/hikayeler.json`) Kitaplar listesinde
hazır durur; bunlarda makine çevirisi değil, elle yazılmış Türkçe karşılıklar kullanılır.

## Konuşma pratiği (Konuş)

"Konuş" sekmesine dokunmak yeter, gerisi tamamen eller serbest yürür (durmadan döner): uygulama bir cümlenin
Türkçesini söyler (bazen önce Hollandaca soruyu, sonra cevabın Türkçesini), bip sesinden sonra sen
Hollandacasını söylersin. Susunca kayıt kendiliğinden biter. Konuşman sunucuda yazıya dökülür
(faster-whisper, ücretsiz, çevrimdışı) ve doğru cümleyle karşılaştırılır. Doğruysa "Doğru!" der,
değilse doğrusunu yavaş ve normal hızda söyler, sonra sen bir daha denersin. Cümleler bulunduğun
bölümden ve önceki bölümlerden gelir.

- Sessiz kalırsan "bilmiyorum" sayılır: doğrusunu söyler, bir kere daha dener, yine sessizsen sonraki cümleye geçer.
- Kolaydan zora 5 seviye: 1 kelimeler, 2 kısa cümleler, 3 geçmiş ve gelecek zaman, 4 soru cevap, 5 bağlaçlı
  cümleler. Bir seviyede son 8 denemenin 6'sı doğruysa kendiliğinden üst seviyeye geçer. Bağlaçlı cümlede önce
  iki kısa cümle ayrı ayrı söylenir, sonra birleştirilir. "kolay" / "zor" diyerek seviyeyi elle değiştirebilirsin.
- Sesli komutlar (Türkçe ya da Hollandaca): **tekrar** / opnieuw, **yavaş** / langzaam, **sonraki** / volgende,
  **bilmiyorum** / weet ik niet, **dur** / stop (mikrofon açık bekler), **devam** / verder.
- İlk açılışta konuşma tanıma modeli (small, yaklaşık 500 MB) /DATA/AppData/hollandaca/models
  klasörüne iner. Birkaç dakika sürebilir.
- Kulaklıkla kullan. Ekran açık kalır; telefon kilitlenirse mikrofon durur.
- **iPhone mikrofonu yalnızca https:// adreste açar.** http://ZIMA-IP:8055 ile Konuş sekmesi
  "Mikrofon açılamıyor" der. En kolay yol Tailscale (ücretsiz):
  1. ZimaOS App Store'dan Tailscale'i kur, iPhone'a da Tailscale uygulamasını kur, ikisinde aynı
     hesapla giriş yap.
  2. login.tailscale.com > DNS sayfasında MagicDNS ve HTTPS Certificates açık olsun.
  3. ZimaOS terminalinde: `tailscale serve --bg --https=443 http://127.0.0.1:8055`
     (Tailscale bir uygulama/container olarak kuruluysa başına `docker exec <tailscale-container-adı>` ekle.)
  4. iPhone'da `https://<zima-adı>.<tailnet>.ts.net` adresini aç. Bu adres evin dışından da çalışır.

### Yapay zekâ ile düzeltme (isteğe bağlı, Ollama)

Ollama kuruluysa, kelime karşılaştırması "yarı doğru" dediğinde yapay zekâ cevabın da doğru olup
olamayacağına bakar (aynı anlamda başka doğru söyleyiş kabul edilir) ve hatayı tek kısa Türkçe cümleyle
açıklar ("geçmiş zamanda yardımcı fiil öznenin hemen arkasına gelir" gibi). Haber çevirisi de Ollama'yla yapılır.
Ollama yoksa uygulama yine çalışır; açıklama basit olur ("bir kelime eksik", "sırası farklı").

Kurulum (ZimaOS, 8 GB+ RAM önerilir):
1. App Store'da Ollama'yı kur (ya da `docker run -d --name ollama --restart unless-stopped
   -p 11434:11434 -v /DATA/AppData/ollama:/root/.ollama ollama/ollama`).
2. Modeli indir: `docker exec ollama ollama pull qwen2.5:7b` (yaklaşık 4,7 GB). Sunucu zayıfsa
   `qwen2.5:3b` kullan ve aşağıdaki OLLAMA_MODEL'i ona göre yaz.
3. Hollandaca uygulamasının YAML'ında iki satırın başındaki `#`'i kaldır:
   `OLLAMA_URL: http://ZIMA-IP:11434` ve `OLLAMA_MODEL: qwen2.5:7b`, sonra uygulamayı yeniden başlat.

## Neler kullanılıyor (hepsi ücretsiz, açık kaynak)

| Parça | Ne işe yarar |
|---|---|
| [edge-tts](https://github.com/rany2/edge-tts) | Varsayılan ses: Microsoft'un ücretsiz, çok doğal sesleri (Fenna, Colette, Maarten / Emel, Ahmet). İnternet ister. |
| [Chatterbox Multilingual](https://github.com/resemble-ai/chatterbox) | İsteğe bağlı: NVIDIA ekran kartında çalışan açık kaynak doğal ses (MIT). `docker-compose.gpu.yml` |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Çevrimdışı yedek ses. İnternet yoksa otomatik devreye girer. |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Konuşma pratiğinde söylediğini yazıya döker (çevrimdışı, MIT). |
| `data/kelimeler.tsv` | Sizin 1000 kelimelik listeniz (yeni bölümler için kaynak) |

## İlk kurulum (ZimaOS, elle)

1. **Docker Hub:** hub.docker.com > Account settings > Personal access tokens > Generate
   (izin: Read & Write). Token'ı kopyalayın.
2. **GitHub:** repo > Settings > Secrets and variables > Actions > New repository secret:
   - `DOCKERHUB_USERNAME` = Docker Hub kullanıcı adınız
   - `DOCKERHUB_TOKEN` = az önce kopyaladığınız token
3. Kodu GitHub'a gönderin. **Actions** sekmesinde "docker" işi yeşil olunca imaj
   Docker Hub'da `KULLANICI/hollandaca:latest` olarak hazırdır (~5 dk).
4. `docker-compose.yml` imajı: `berzahbey/hollandaca:latest`.
5. ZimaOS > **App Store** > sağ üstte **+** > **Install a customized app** > **Import** >
   compose içeriğini yapıştırın > **Install**.
6. Tarayıcıda `http://ZIMAOS-IP:8055` adresini açın.

İlk açılışta sunucu sesleri (~60 MB) ve Tatoeba cümlelerini indirir. Durumu **Ayarlar** sayfasının
altında görürsünüz. Verileriniz `/DATA/AppData/hollandaca` klasöründe durur.

## Ekran kartıyla doğal ses (isteğe bağlı)

Önce GitHub > Actions > **gpu** > **Run workflow** ile GPU imajını bir kez kurun (~15 dk).
`docker-compose.gpu.yml` uygulamaya ikinci bir servis ekler: Chatterbox, NVIDIA kartta çalışır.
İlk açılışta modeli (~3 GB) indirir. Sonra Ayarlar'da "Chatterbox" sesini seçin.
Belirli bir sesin tınısını isterseniz `/DATA/AppData/hollandaca/gpu/ref_nl.wav` (5-10 sn temiz
Hollandaca konuşma) koyun.

## Güncelleme

Kodu GitHub'a gönderin, Actions bitince yeni imaj Docker Hub'a gelir. ZimaOS'ta (SSH ile):

```sh
cd /var/lib/casaos/apps/hollandaca && docker compose pull && docker compose up -d
```

(Klasör adı farklıysa `ls /var/lib/casaos/apps` ile bakın.)

## Geliştirici notu

```sh
python3 tools/rtf_to_tsv.py "1000 Kelime.rtf" data/kelimeler.tsv   # listeyi yeniden üret
docker build -t hollandaca . && docker run -p 8090:8090 -v $PWD/veri:/data hollandaca
```
