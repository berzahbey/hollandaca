# Hollandaca dinle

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

Dersler `data/lessen/lessen.json` dosyasındadır; yeni bölüm eklenebilir.

## Bugünün haberleri

Üstteki **"Bugünün haberleri"** düğmesi NOS Jeugdjournaal'ın (çocuklar için kolay haberler) ve
NOS'un o günkü haberlerini dinletir. 1. tur cümle cümle: Hollandaca → Türkçe → yavaş Hollandaca.
Sonraki turlarda önce haberin tamamı akıcı Hollandaca okunur (gerçek haber gibi), sonra cümle cümle.
Haberler her sabah kendiliğinden hazırlanır. Çeviri için `OLLAMA_URL` verilirse sunucudaki yerel
yapay zekâ kullanılır, verilmezse Google'ın ücretsiz çevirisi.

Ayrıca **Türkçe haberler** seçeneği var: BBC Türkçe ve DW Türkçe'nin günlük haberleri
Hollandacaya çevrilip aynı şekilde dinletilir (konusu tanıdık olduğu için takip etmesi kolaydır).
Haberler ekranındaki listeden seçilir.

## Kitaplar

**"Kitaplar"** bölümünden telefonla EPUB, PDF ya da TXT kitap yükleyin (en temizi EPUB).
Kitaplar `/DATA/AppData/hollandaca/boeken` klasörüne de doğrudan konabilir.
Türkçe kitaplar cümle cümle Hollandacaya çevrilir; Hollandaca kitaplar Türkçeye. Kitap 20 cümlelik
parçalara bölünür. 1. tur cümle cümle: Hollandaca → Türkçe → yavaş Hollandaca; sonraki turlarda
önce parçanın tamamı Hollandaca, sonra cümle cümle. "Sonraki parça" ile ilerlersiniz, kaldığı yer saklanır.

Uygulamayla birlikte gelen **çocuk hikâyeleri** (`data/hikayeler/hikayeler.json`) Kitaplar listesinde
hazır durur; bunlarda makine çevirisi değil, elle yazılmış Türkçe karşılıklar kullanılır.

## Neler kullanılıyor (hepsi ücretsiz, açık kaynak)

| Parça | Ne işe yarar |
|---|---|
| [edge-tts](https://github.com/rany2/edge-tts) | Varsayılan ses: Microsoft'un ücretsiz, çok doğal sesleri (Fenna, Colette, Maarten / Emel, Ahmet). İnternet ister. |
| [Chatterbox Multilingual](https://github.com/resemble-ai/chatterbox) | İsteğe bağlı: NVIDIA ekran kartında çalışan açık kaynak doğal ses (MIT). `docker-compose.gpu.yml` |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Çevrimdışı yedek ses. İnternet yoksa otomatik devreye girer. |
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
