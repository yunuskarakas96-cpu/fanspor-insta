# Instagram Otomatik İçerik Botu

Claude içerik üretir (haber/ilginç bilgi + görsel/reels + açıklama), bu sistem paylaşır.

## Akış
1. **Claude** her çalışmada `posts/<id>.json` yazar (metin, slaytlar, caption, hashtag, kaynak).
2. `python3 generate.py posts/<id>.json` → `output/<id>/` içinde görsel(ler), reels videosu, caption.
3. `python3 publish.py --queue` → sıradaki yayınlanmamış postu Instagram'a gönderir.

## Post türleri (`type`)
- `image` → tek görsel (1080×1350)
- `carousel` → 2–10 slayt
- `reel` → slaytlardan zoom + geçişli dikey video (1080×1920), isteğe bağlı `"music": "dosya.mp3"`

Slayt alanları: `label` (ör. SON DAKİKA), `title`, `body`, `source`, `photo` (arka plan fotoğrafı, opsiyonel).

## Kurulum (tek seferlik)
1. Instagram hesabını **Profesyonel (İçerik Üreticisi)** yap. Facebook Sayfası GEREKMEZ.
2. developers.facebook.com → Uygulama oluştur → "Instagram" ürünü → **API setup with Instagram login**.
3. Instagram hesabını uygulamaya test kullanıcısı olarak ekle, izinler: `instagram_business_basic`, `instagram_business_content_publish`.
4. Panelden token oluştur → `.env` içine `IG_ACCESS_TOKEN` ve `IG_USER_ID` yaz.
5. Görseller için herkese açık bir GitHub reposu + token (`GITHUB_TOKEN`). Reels için gerekmez.
6. `pip install -r requirements.txt` (ffmpeg de kurulu olmalı).

## Otomatik çalıştırma (bilgisayar/sunucu)
```
# Her gün 10:00 ve 19:00'da sıradaki postu paylaş
0 10,19 * * * cd /yol/igbot && python3 publish.py --queue
# Ayda bir token yenile
# Token suresiz (system-user), yenileme gerekmez
```

## Notlar
- Instagram API günde en fazla 50 paylaşıma izin verir.
- Haber içeriklerinde kaynak alanı her zaman doldurulur; başkasına ait fotoğraf telif sorunu doğurabilir, `photo` için kendi/telifsiz görsel kullan.
