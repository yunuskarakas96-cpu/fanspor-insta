# Fan Spor video kuralları (her senaryoda uygulanır)

- Skor seslendirmesi: önce yüksek sayı söylenir. 1-2 biten maç "iki-bir" okunur, "bir-iki" değil. Takım adıyla söylenirse ("Atletico beş, Betis altı") sıra serbesttir.
- Uzatma dakikaları: 90+2 "doksan artı ikinci dakika" okunur, "doksan ikinci" değil. Ekranda "90+2'" yazılır. (İlk yarı uzatması da aynı: "kırk beş artı birinci dakika".)
- Logo: video/marka/logo.png her videoda sol üst köşede küçük (120 px) durur, eski "FAN SPOR" yazısının yerinde.
- Görüntü karışımı: Her video fotoğraf ve kısa video kliplerinin (2-4 sn) karışımıdır. Hareketli anlar klip, durağan anlar fotoğraf olarak kullanılır. Klipler kullanıcıdan istenir; gelmezse yalnızca fotoğraf kullanılır.
- Beyaz flaş geçiş YOK: iPhone/YouTube flaşta ekranı karartıyor. Geçiş = zoom vuruşu + hareket bulanıklığı (parlaklık sabit).
- Shorts telefonda kenarları ~100 px kırpar: yazılar en fazla 840 px genişlikte, logo x=120.
- YouTube yönetim izni var (başlık/açıklama düzenleme, gizleme, oynatma listesi). VİDEO SİLMEDEN ÖNCE KULLANICIYA MUTLAKA SORULUR; otomatik silme yok, gerekirse önce gizliye alınır.

## İstatistik sahneleri (14 Aralık 2026, kullanıcı onayladı)
- Rakam/istatistik anlatılan her sahnede fotoğraf + düz sayaç KULLANILMAZ; `grafik` sahnesi kullanılır (video/grafik.py).
- `{"tip": "halka"}`: koyu dokulu zemin, neon turuncu-sarı dolan halka, ortada parlayan sayı, üstte kicker + başlık (oyuncu) + alt başlık (GOL/ASİST), altta sarı bilgi etiketi (ör. "112 MAÇ", "TOPLAM 43 KATKI"). Kıyaslanan oyuncularda aynı `max` kullanılır ki halkalar adil ölçeklensin.
- `{"tip": "kiyas"}`: iki oyuncu yan yana yarışan çubuklar, kazanan turuncu parlak, sonunda sarı rozet (ör. "+13 ARDA").
- Sayaç dönerken tık sesi, dolunca vuruş sesi + parlama otomatik.
- Fotoğraflar giriş, hikâye ve kapanış sahnelerinde kalır. Referans tarz: pip.simule (Okan Buruk reels).

## Kapak (15 Aralık 2026)
- Her videoya `kapak` tanımı yazılır; video/kapak.py 1080x1920 kapak.jpg üretir (render sonrası otomatik).
- Kural: tek büyük yüz (temiz portre kesimi, grafik/yazılı fotoğraf değil), en fazla 3-4 kelime dev yazı (üst beyaz + büyük turuncu), tek sarı rakam rozeti + kısa alt yazı. Yazılar ortada.
- YouTube: video işlendikten sonra thumbnails.set ile konur (saatlik iş tekrar dener). Instagram: Reels cover_url olarak gider.

## Ses ayarı (16 Aralık 2026)
- Seslendirme "Doğal" ayarla işlenir: yumuşak EQ, hafif sıkıştırma, çok hafif oda havası. Eski sert ayar (yüksek tiz ve netlik, ağır sıkıştırma) "mikrofonun dibinde" gibi duyuluyordu, kullanılmaz.
- Taraftar/müzik altında sesin her kelimede en az 14 dB önde olma kontrolü aynen geçerli.

## Yapay zekâ görselleri (16 Aralık 2026)
- Videoların üstüne "görsel yapay zekâ ile üretildi" yazısı KONMAZ (kullanıcı kalıcı olarak kaldırttı).
- AI görselli videolarda YouTube'un resmi "değiştirilmiş/sentetik içerik" bayrağı (containsSyntheticMedia) otomatik açılır; görseller gerçek kişileri canlandırmaz (yüzsüz, arkadan, nesne/mekân).

## Grafik renkleri (16 Aralık 2026)
- İstatistik grafikleri (halka, kıyas çubukları) turuncu değil "yayın paleti": koyu lacivert zemin, kobalt→buz mavisi gradyan, beyaz rakam, buz mavisi etiket kutusu. Kaybeden çubuk gri-mavi.

## Remotion kurgu stili (16 Aralık 2026, kullanıcı onayladı: "bu videodaki ayarları kayıtlı kıl")
Referans: video/remotion/src/V2.tsx (deneme 3, YouTube 6hM-h9w9JRM). Yeni videolar bu stille üretilir.
- Hızlı kurgu: ~2 sn'de bir sahne değişir (28 sn'lik video ≈ 14 sahne). Kesimler kelime zamanlarına oturur.
- Her sahne girişi: 6 karede 1.12→1 ölçek + bulanıktan netleşme. Beyaz flaş yok.
- Kamera: vuruş anlarında %7.5 zoom darbesi + hafif sarsıntı, hızla söner.
- Oyuncu fotoğrafları rembg ile kesilir, bulanık stadyum önüne konur, mavi parlama gölgesi; sağdan/soldan/alttan yaylanarak girer. Eleştiri/olumsuz sahnede gri ton.
- Sahne türleri: dev yazı çakma (büyükten oturur), sayaç, halka, transfer/piyasa kartı (eski değerin üstü çizilir), damga ("BAŞARAMADI"), dev soru işareti, oyuncu kartı, kıyas çubukları, kapanışta kameraya işaret eden oyuncu + "YORUMLARA YAZ" rozeti.
- Altyazı: Anton 84 px, 3 kelimelik sayfalar, söylenen kelime buz mavisi kutuda (#40D6FF), alttan 300 px.
- Renkler: zemin #080C16, kobalt #2896FF, buz mavisi #40D6FF, gri #6B778F. Logo sol üst 120 px, altta mavi ilerleme çubuğu.
- Ses karışımı: seslendirme Doğal zincirden geçer (loudnorm -16). Müzik 0.07, whoosh 0.07 (her kesimden 4 kare önce), vuruş 0.05 (kelimeden 0.12 sn önce, 0.6 sn, sönümlü), tribün girişte 0.06. Konuşmada ses yataktan ortalama ~19 dB önde.

## Yeni kurgu düzeni (22 Aralık 2026)
Kullanıcı eski videolarda geçişleri ve grafik animasyonlarını beğenmedi. Araçlar: Remotion + video-shotcraft + FFmpeg + OpenCV. Örnek: video/remotion/src/Ucl.tsx (kullanıcı onayladı: "çok daha iyi"), katman/ses/render betikleri video/remotion/araclar.
- Eski `tarz: foto` şablonu, halka, sayaç ve yarışan çubuk grafik yeni videolarda KULLANILMAZ.
- Geçiş efektle değil görüntüdeki nesneyle yapılır: oyuncu kameranın önünden geçer, topun içine girilip diğer toptan çıkılır, kupa sabit kalıp dünya değişir. Aynı geçiş tekrarlanmaz.
- Rakam nesneyle anlatılır: her top bir ödül, her bilye bir gol. Oran gerçek olur.
- Tüm ekranı sarsan vuruş videoda en fazla 3 kez.
- Kullanıcı izleyip onaylamadan video yayınlanmaz (senaryo durumu "taslak" kalır).
