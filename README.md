# Hollandaca dinle

Çocuk gibi, **sadece dinleyerek** Hollandaca öğrenme uygulaması. Ekranda yazı yok.
Her kelime: Hollandaca ses → düşünme arası → Türkçe anlamı → Hollandaca tekrar →
(kelime ikinci kez geldiğinde) örnek cümle → Türkçesi → cümle yavaşça.

Seviyeler: Bebek (tek kelime) → Çocuk (kısa cümle) → Okul → Yetişkin.

## Neler kullanılıyor (hepsi ücretsiz, açık kaynak)

| Parça | Ne işe yarar |
|---|---|
| [edge-tts](https://github.com/rany2/edge-tts) | Varsayılan ses: Microsoft'un ücretsiz, çok doğal sesleri (Fenna, Colette, Maarten / Emel, Ahmet). İnternet ister. |
| [Chatterbox Multilingual](https://github.com/resemble-ai/chatterbox) | İsteğe bağlı: NVIDIA ekran kartında çalışan açık kaynak doğal ses (MIT). `docker-compose.gpu.yml` |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Çevrimdışı yedek ses. İnternet yoksa otomatik devreye girer. |
| [Tatoeba](https://tatoeba.org/downloads) | Hollandaca örnek cümleler, Türkçe/İngilizce çevirileri, gerçek insan sesleri (CC BY 2.0 FR) |
| [FSRS](https://github.com/open-spaced-repetition/py-fsrs) | Anki'nin tekrar algoritması: unutacağınız anda tekrar çalar |
| `data/kelimeler.tsv` | Sizin 1000 kelimelik listeniz |

## Kullanım

- **Öğren:** Kulaklığı takın, Başla'ya basın. Kelimeyi biliyorsanız ekranın alt yarısına
  (**Bildim**), bilmiyorsanız üst yarısına (**Bilmedim**) dokunun. Kulaklıkta ileri tuşu = Bildim,
  geri tuşu = Bilmedim. Bilmediğiniz kelime birkaç kelime sonra tekrar gelir.
- **Cümle kur:** Türkçe cümleyi duyarsınız, birkaç saniye içinizden Hollandacasını kurarsınız,
  sonra doğrusunu üç kez duyarsınız (normal, yavaş, normal). 12 seviye: ben/var → şimdiki zaman →
  soru → niet/geen → fiil ikinci sırada → willen/kunnen/moeten → gelecek (gaan) →
  geçmiş zaman (hebben/zijn + ge-fiil) → dün/geçen hafta → hikâye (was/had/ging) → omdat/dat.
  Her seviyenin başında kural Türkçe sesle anlatılır. Bir seviyenin %80'ini bilince sonraki açılır.
  Cümleler `data/zinnen/zinnen.tsv` dosyasında; yeni satır ekleyebilirsiniz.
- **Radyo:** Hiç dokunmadan dinleme. Telefon kilitliyken de çalar.
- **Ayarlar:** Günlük yeni kelime sayısı, sesler, hız, düşünme arası.

İpucu: Telefonda tarayıcı menüsünden "Ana ekrana ekle" deyin, uygulama gibi açılır.

## Yeni kelime listesi eklemek

`data/` klasörüne `hollandaca<TAB>turkce` biçiminde yeni bir `.tsv` dosyası koyup GitHub'a gönderin.
Uygulama yeniden başlarken yeni kelimeleri ekler; eski ilerlemeniz silinmez.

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
