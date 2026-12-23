# Uzun video tarzı (22 Aralık 2026, taslak)

Shorts kuralları (KURALLAR.md) uzun videoda GEÇERLİ DEĞİL. Ortak kalanlar: skor okunuşu, logo, rakamların iki kaynakla doğrulanması, kullanıcı onayı olmadan yayın yok.
Kullanıcı seçimleri: ağırbaşlı belgesel anlatım; fotoğraf + maç klibi + ücretsiz stok video. Görsel tarz "karanlık stadyum" bizim varsayımımız, kullanıcı henüz onaylamadı.

## Skill'ler
- cinematic-video: perde yapısı, tempo, yazı taşma kontrolü. Remotion ana motor.
- cinematic-film: kelimeye kilitli görüntü, tek kesintisiz kamera. Sadece yöntemi alınır, Skia motoru kullanılmaz.
- video-shotcraft: yalnızca bölüm başına bir özel çekim.

## Görüntü
- 1920x1080, 24 fps. Gece, projektör, sis, film greni. Ronaldo soğuk mavi, Messi sıcak bordo; ikisi aynı karedeyse nötr.
- Sahne 4-8 sn. Kamera yavaş ve hep bir amaca gider. Sarsıntı ve hızlı zoom yok; bölüm başına en fazla bir sert an.
- Geçişler: düz kesme, karanlığa iniş, şekil eşleme. Shorts'taki nesne geçişi yalnız dönüm noktalarında.
- Sürekli altyazı yok (YouTube altyazı dosyası verilir). Ekranda yalnız tarih, yer ve tek rakam; rakam 2-3 sn tek başına kalır.
- Rakam sahnesi nesneyle anlatılır, halka ve çubuk yok.

## Ses
- Metin dili `video/ANLATIM.md` kurallarına uyar (24 Aralık 2026; eski "kısa cümleler" kuralı kalktı). Önemli andan önce ve sonra 1-2 sn sessizlik. Ortam sesi (tribün, yağmur, ayak sesi) müzikten önce gelir.
- Müzik bölüme göre değişir, her cümlenin altında çalmaz.

## Klipler
- Maç klibi 2-4 sn, dönüştürülerek ve üstünde anlatımla kullanılır. Bu telif riskini azaltır, sıfırlamaz. Klip olmadan da çalışan sahne yedeği hazırlanır.

## Yazım
- Stat adı her yerde "Nou Camp" (kullanıcı tercihi), okunuşu "Nu Kamp".
- Fotoğraf, anlatılan anın kendisi olmalı; aynı maç olması yetmez.

## Seslendirme kuralları (kullanıcı düzeltmeleri, 23 Aralık 2026)
- Cümle kesimi sadece `araclar/kes.py` ile, gerçek sessizlikten. Kelime zamanına güvenme: komşu cümlenin ilk harfi sızıyor ya da son hece ("at-tı") kesiliyor. Bitince `anlatim_kontrol` ile geri dinleyip metinle karşılaştır.
- Nefes efekti kullanma, duraklardaki nefesi kıs.
- Okunuş: Messi düz "Messi" yazılır, arkasına virgül konmaz ("Mes-si" yazınca ses "s"yi uzatıp vurguluyor, "Mesi" yazınca eksik çıkıyor); en doğal kayıt `araclar/messi.py` ile seçilir, Nou Camp -> "Nou Kamp" (o duyulacak), Manchester United -> "Mençıstır Yunaytıd", Barcelona -> "Barselona" okunur ama ekranda her zaman BARCELONA yazılır.
- "Altın Top" deme: Ballon d'Or ("Balon dor").
- Gol anlarını bağırarak değil, normal tonla söyle.
- Klip kırparken konu (oyuncu, top) her zaman kadrajın ortasında ve başı görünür olacak.

## Kullanıcı kararları (23 Aralık 2026, akşam)
- Anlatım: bitmiş filmdeki (v3) ElevenLabs sesi, satir/ klasöründe. Kullanıcı kendi ham kaydını (yunus-kayit.m4a) beğenmedi, KULLANMA; yeni ses de üretme, o istemedikçe.
- Yapay zekâ görüntüden kaçın: önce kullanıcının gönderdiği gerçek fotoğraf/klip. Yapay çekim yalnız elde gerçek karşılığı olmayan an için (ör. kaçan penaltı). Stat, tribün, kalabalık için ASLA.
- Kaçan penaltı: gerçek görüntü (klip/03-ronaldo-penalti-2008.mp4, araclar/film_penalti2008.py). İlk 4 dakikada hiç yapay görüntü yok, böyle kalacak.
- Yöntem: sahne sahne ilerliyoruz, kullanıcı söylüyor, ben değiştiriyorum.
- Görüntü daha parlak, gren az; ses sessizlikle patlama arasında gerçekten oynasın (Ilk.tsx + ilk_ses.py örnek).
- Sahne sahne yenileme durumu: ilk 6 dakika hazır (Ilk, Ilk2, Ilk3, Ilk5.tsx; ilk_6_dakika.mp4, 6:24). 4:15 öncesi görüldü; Rakamlar, Cevap ve Forma (4:15-6:24) onay bekliyor. Sıradaki: Boş koltuk (Film.tsx B7), Son karşılaşma (B8), Aynı duvar (B9), Son söz (B10). Yer anlatırken gerçek uydu haritası (harita/), belge anlatırken gerçek belge kullan.
- "Sakin olun" (Ilk3.tsx): gerçek 2012 golü eklendi (klip/13b-ronaldo-calma-gol-2012.mp4). Seyirci 99 bin (Catalan News); 85 bin yanlış. birlestir.py yeniden çalışırsa ardından araclar/calma_zaman.py çalıştır.
