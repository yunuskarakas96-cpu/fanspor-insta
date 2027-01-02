# Fan Spor video kuralları (her senaryoda uygulanır)

## GEÇERLİ: anlatımlı Shorts ekran yazısı, "Örnek 2 / Sade" (kullanıcı seçti, 2 Ocak 2027)
Kullanıcı: "sonradan eklediğin yazılar çok fazla ve ebat olarak büyük". Bu bölüm, aşağıdaki ve eski kompozisyonlardaki (Baris, Rojas, Prens) büyük başlık ve altyazı ölçülerinin YERİNE geçer. Kapaklar ve "Futbolcuyu tahmin et" serisi değişmez.
- Büyük başlık (Satir), üst etiket (Et), kutu ve kart yığını YOK. Söylenen söz ekranda iki kez yazılmaz.
- Altyazı: Archivo genis ("Genis") 58 px, satır 1.28, cümle düzeni (BÜYÜK HARF değil), en çok 2 satır, ortalı, üst kenarı y=1392; söylenen kelime #C8FF00, diğerleri beyaz, yumuşak gölge.
- Bilgi satırı: yalnız yeni isim, skor ya da yıl geçtiğinde, 2-3 sn. Genis 34 px beyaz, solunda 6x52 px yeşil çizgi, x=60 y=1236. Örn. "Şeyh Fahad · Federasyon başkanı". Aynı anda tek satır; altyazıdaki sözü tekrar etmez.
- Görüntü daha büyük: panel 1080x1760, alt kenar zemine erir. Logo 88 px, x=56 y=96. İlerleme çizgisi 6 px.
- Grafik (ok, ölçü çizgisi, damga) yalnız hikâyenin kilit anında ve küçük.
- Yazı dosyalarında "ı" için latin aralığına U+0131 eklenir, yoksa başka yazı tipine düşer.
- Örnek çizim: projeler/kuveyt-prens/yazi_ornegi.py

**Dış sesli her videoda önce `video/ANLATIM.md` okunur ve uygulanır (metin dili, üretim sırası, fotoğraf listesi, seslendirme).**

## SHORTS STANDARDI (23 Aralık 2026, kullanıcı kesin talimatı: "bu saniyeden itibaren her shorts bu profesyonellikte")
Referans video: Ronaldo 140 / Messi 129 (video/projeler/ronaldo-messi-ucl). Kaynak: video/remotion/src/Ucl.tsx, katman: video/remotion/araclar/ucl_katman.py, ses: ucl_ses.py, render: ucl_render.mjs. Sonraki videolar (eski `tarz: foto` / kurgu.py ile üretilenler) kullanıcıya göre "son derece kötü ve amatör" oldu. Bu yüzden:
- Her yeni Shorts `tarz: "remotion"` olur. video.yml/isle.sh bu tarzda yalnız ses (tts.py) ve müzik (muzik.py) üretir; kurgu.py ile otomatik video ÜRETİLMEZ. `tarz: foto` yeni videoda kullanılmaz.
- Her video için Ucl.tsx örnek alınarak ayrı bir Remotion kompozisyonu yazılır (src/<Ad>.tsx + araclar/<ad>_katman.py + <ad>_ses.py). Şablon değil, o hikâyeye özel sahne tasarımı.
- Süre 25-32 sn, 60 fps, 1080x1920. Metin kısa: ~60-70 kelime.
- Fotoğraflar: oyuncu kesilir (alfa), kenar renk sızıntısı temizlenir, gerekirse süper çözünürlükle büyütülür, keskinleştirilir, renk derecelendirilir (kontrast, soğuk gölgeler) ve sahnenin rengiyle kenar ışığı (rim light) verilir. Arka plan: aynı fotoğraftan/stadyumdan bulanık, tonlanmış, grenli fon. Kesilen kişi fondan ayrı katmanda hareket eder (parallax).
- Geçişler görüntüdeki nesneyle yapılır: oyuncu kameranın önünden geçip ekranı kapatır, topun içine girilip başka toptan çıkılır, kupa sabit kalıp dünya değişir, ekran çapraz çizgiyle ikiye bölünüp ayrılır. Aynı geçiş iki kez kullanılmaz. Flaş/kayma efekti geçişi yok.
- Rakamlar nesneyle anlatılır ve gerçek oranlıdır: her top bir ödül, her bilye bir gol, boş yuvalar eksik olanı gösterir; toplar fizikle düşüp yığılır, sayaç nesneyle birlikte artar. Halka/çubuk grafik yok.
- Yazı: Anton (dev rakam/başlık) + Barlow Condensed ExtraBold Italic (etiket). Kelimeler maskeden yükselerek girer, dev rakamlar yaylı oturur. Renk paleti hikâyeye göre 2 vurgu rengi + koyu zemin #05070D.
- Atmosfer: kayan duman katmanları, uçuşan toz/ışık parçacıkları, vinyet, film greni (overlay ~0.2), yavaş sürekli kamera itmesi.
- Tüm videoda en fazla 3 kamera vuruşu (sarsıntı + %1-2 zoom), en önemli rakamlarda.
- Altyazı: Anton 70 px, 3 kelimelik sayfalar, söylenen kelime vurgu renginde, y=1600. Logo sol üst 110 px.
- Kapanış: soru dev yazıyla + beyaz "Yorum yaz" kutusu (logo, yazılan metin animasyonu, mavi gönder tuşu).
- Ses: seslendirme Doğal zinciri + kelime bazlı seviye eşitleme; müzik bölümleri kesilip vurgu anına hizalanır (ana patlama en önemli rakama), karanlık anda müzik susar; her geçişe sentezlenmiş whoosh, her nesneye ses (top: metal tını, bilye: tık, vuruş: boom), tribün sesi; konuşma altında sidechain kısma; -14 LUFS civarı, limiter.
- Kullanıcının verdiği klipler dikey kırpılır (oyuncuyu takip eder), sesi kullanılmaz, 2-4 sn.
- Render öncesi kareler tek tek kontrol edilir (kadraj, kesik yazı, kenar). Kullanıcı izleyip onaylamadan yayınlanmaz.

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

## Kapak (26 Aralık 2026, tek ortak kalıp)
- Kullanıcı bütün Shorts kapaklarının AYNI tema ve görünüşte olmasını istedi. Tek kalıp video/kapak.py: koyu zemin + turuncu-kırmızı ışık, sol üstte logo, iki satır yazı (üst beyaz, alt #FF541E), altında tek büyük oyuncu. Rozet, sarı kutu, başka renk, kareden kapak YOK.
- Her senaryoya yazılır: `"kapak": {"foto": "x.jpg", "ust": "HER GOLÜ", "buyuk": "2,5 MİLYON €"}` (toplam 2-4 kelime). İki kişilik kıyasta `foto2`. Ayrıntılı seçenekler dosyanın başında. Üret: `python3 video/kapak.py video/projeler/AD`, sonra kapağı açıp bak (yüz ortada mı, yazı saça değiyor mu).
- Fotoğraf: kullanıcının gönderdiği gerçek, temiz yüz. Yoksa bir gün önceden istenir.
- "Futbolcuyu tahmin et": `"siluet": true`, `ust` FUTBOLCUYU, `buyuk` TAHMİN ET, `kesim` ilk ya da ikinci oyuncunun kesimi (gizli oyuncu asla).
- YouTube Shorts sayfası API ile konan kapağı GÖSTERMEZ, videodan kare seçer. Shorts sayfasındaki kapak yalnız bilgisayardan YouTube Studio > İçerik > Shorts > video > Küçük resim > Dosya yükle ile değişir. API kapağı sadece arama sonuçlarında görünür. Instagram: Reels cover_url olarak gider.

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

## Futbolcuyu Tahmin Et serisi (23 Aralık 2026, kullanıcı onayladı ve yayınlattı)
Referans: video/projeler/tahmin-et-1, kurgu video/remotion/src/Tahmin.tsx. Yeni bölümde src/tahmin_zaman.json (oyuncular, takımlar, yıllar) ve tahmin_katman.py (fotoğraflar) değişir.
- Gece Stadı teması (mavi), başlık "FUTBOLCUYU TAHMİN ET". 3 futbolcu; sonuncunun cevabı videoda ve açıklamada verilmez, "Cevabı yoruma yaz" kutusuyla biter.
- Dış ses YOK. Her hareketin kendi efekti olur (tahmin_ses.py): takım gelince vuruş, geri sayımda tık tak saat, süre bitince patlama/tribün, son oyuncuda korna. Müzik çok kısık.
- **Tempo (24 Aralık, kullanıcı 1. bölümü çok hızlı buldu, yeni örneği onayladı):** takımlar 0,7-0,85 sn arayla gelir; takımlar bitince yaklaşık 1 sn durulur ve "KİM BU?" yazar; sayaç ancak ondan sonra başlar ve 5 saniyedir (saat gerçek hızında tıklar). Toplam yaklaşık 40 sn. Oyuncu başına en fazla 7 takım; ilk oyuncu kolay.
- Logo eksikse football-logos.cc sayfasındaki 700x700 görsel kullanılır, logolar/ klasörüne eklenir.
- Açılış: "BU 3 FUTBOLCUDAN KAÇINI BİLİRSİN?" (24 Aralık). Paylaşım saati 19:00-20:00.
- **Cevap görseli (24 Aralık):** kullanıcı fotoğraf gönderemiyor; cevap arkadan formayla verilir (tahmin_forma.py). Üretim adımları: gorevler/tahmin-uretim.md. Seri videoları sormadan yayınlanır.

## Anlatım dili eki (kullanıcı, 2 Ocak 2027)
- "Fransızlar durur mu" gibi fıkra/masal ağzı kalıplar yok. Samimi dil kalır ama cümle olanı düz anlatır: "Ama Fransızlar oyuna devam edip pozisyonu golle bitiriyor."
- Bozuk para / para şıngırtısı efekti kullanılmaz (kullanıcı, 2 Ocak 2027).
