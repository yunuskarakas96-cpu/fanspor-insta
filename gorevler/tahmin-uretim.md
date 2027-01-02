# Futbolcuyu Tahmin Et: günlük üretim ve yayın

Kullanıcı (24 Aralık 2026): seri her gün yapılsın, bitince **sormadan paylaşılsın**. Oyuncu fotoğraflarını kullanıcı gönderir; gelmeyen oyuncu formayla çıkar.
Plan: `gorevler/tahmin-plani.json` (tarih, 1. oyuncu, 2. oyuncu, 3. gizli oyuncu, tema, saat). Kurallar: `video/KURALLAR.md` "Futbolcuyu Tahmin Et serisi".

**Görsel kuralı:** İnternetten oyuncu fotoğrafı İNDİRİLMEZ, yapay zekâyla oyuncu yüzü üretilmez. Cevap, arkadan forma ile verilir (isim + numara; arma ve marka yok). Kullanıcı fotoğraf gönderirse `tahmin_katman.py` içindeki `oyuncu()` kullanılır.

**Kullanıcı fotoğrafı:** Kullanıcı bazı günler fotoğraf gönderir. Bugünkü bölümün `video/projeler/tahmin-et-N/foto/` klasörü varsa bölüm başlamış demektir, aynı numarayı kullan. `tahmin_katman.py` içindeki `FOTO` listesinde olan oyuncu fotoğrafla, olmayan forma ile yapılır. Kesimi olmayan yeni fotoğrafta rembg (isnet-general-use) kullan; arka plandaki başka kişileri maskeyle ayır. Oyuncunun gövdesi (omuzdan omuza) 500 pikselden darsa fotoğrafı kullanma, forma yap.
25 Aralık (tahmin-et-3): Icardi fotoğrafı hazır (FOTO listesinde, kulüpler: Sampdoria 2011, Inter 2013, PSG 2019, Galatasaray 2022). Mertens'in fotoğrafı çok küçük (gövde yaklaşık 130 piksel): foto klasöründe `mertens_buyuk` varsa onu kullan, yoksa forma yap (MERTENS 10).

Fotoğrafı hazır bölümler (FOTO listesinde, kullanıcı 24 Aralık'ta gönderdi), `g` adları: 30 Aralık `debruyne`, `gundogan` (kesimler tahmin-et-6 klasöründe); 31 Aralık `haaland`, `nurisahin` (kesimler tahmin-et-7 klasöründe). foto/kesim klasörünün olması bölümün yapıldığı anlamına gelmez; yapıldıysa youtube.json vardır. Bu bölümlerde forma yapma, bu fotoğrafları kullan.

## Eksik malzeme kontrolü (26 Aralık 2026, HER GÜN zorunlu)
Kullanıcı logoları ve fotoğrafları göndermişti ama depoya kaydedilmedi; eksikler de önceden söylenmedi. Tekrarlanmayacak:
- Kullanıcının herhangi bir sohbette gönderdiği logo aynı anda `logolar/kulup-adi.png` olarak, fotoğraf `video/projeler/tahmin-et-N/foto/` içine kaydedilip ana dala gönderilir.
- Her gün bölüm bitince sonraki 3 günün oyuncularının kulüpleri doğrulanır ve `logolar/` ile karşılaştırılır. Eksik logo ve fotoğraflar kullanıcıya son mesajda ve bildirimde tek listede, gün gün yazılır.
- Kullanıcı fotoğrafını gönderdiği oyuncu, logo eksikse sessizce değiştirilmez: önce eksik logo istenir. Yayın saatine kadar cevap gelmezse değiştirilir ve bu ilk cümlede söylenir.
- Bir logoyu istemeden önce depoda (bütün dallarda) VE kullanıcının bilgisayarındaki arşivde aranır: Belgeler/Fanspor-arşiv/logolar (cihaz bağlıysa mcp__remote-devices ile, salt okunur). 26 Aralık'ta "eksik" denen dört logonun hepsi oradaydı; oradaki logolar artık `logolar/` içinde.
- Fotoğrafı gelmiş oyuncu ASLA başka oyuncuyla değiştirilmez.

**29 Aralık: VİDEO HAZIR** (`video/projeler/tahmin-et-8/`, Ibrahimović, Dani Alves, gizli Luis Suárez; 28 Aralık'ta üretildi ve kontrol edildi). Yeniden üretme; yalnızca 10. adımı (19:30'da yayın), plan ve tablo güncellemesini ve 11. adımı yap.

**Genel kural:** Bugünün satırında durum "Video hazır" ise üretim adımlarını atla, sadece yayınla.

30 Aralık (De Bruyne, Gündoğan, Clichy) için Cannes, 31 Aralık için Aimar'ın kulüpleri kontrol edilecek (football-logos.cc + logo_kes.py ile kendin al).

**31 Aralık durumu:** tahmin-et-7 yayınlandı (Aimar yerine Mats Hummels; Aimar'ın River Plate, Zaragoza, Johor logoları yok). football-logos.cc günlük görevin ortamından kapalı.
Doğrulanan kulüpler ve `logolar/` içinde eksik olanlar (31 Aralık):
- 1 Ocak: Klose yerine Antonio Rüdiger yapıldı (kaiserslautern, homburg logosu yoktu). tahmin-et-9.
- 2 Ocak: tahmin-et-10 (Kaká, Hagi yerine Dennis Bergkamp, gizli Batistuta yerine Lilian Thuram; Hagi ve Batistuta'nın logoları yoktu: farul, sportul-studentesc, steaua, brescia, newells-old-boys, river-plate, al-arabi). Bu iki yeni isim bir daha kullanılmaz.
- 3 Ocak: Ronaldo tam; Shevchenko için dinamo-kiev; Nedvěd için dukla-prag, sparta-prag eksik.
- 4 Ocak: Arda Turan için manisaspor; Hamit Altıntop için wattenscheid, darmstadt eksik. Nihat tam.
- 5 Ocak: Mbappé tam; Škriniar için zilina, zlate-moravce; Makélélé için nantes, celta-vigo eksik (kulüpler 2 Ocak'ta iki kaynaktan doğrulandı).
- npm `football-badges` paketinden cruzeiro ve corinthians logoları alındı (npm bu ortamdan açık; pakette Libertadores kulüpleri var).
- Fotoğrafsız bölümde kapak: tahmin-et-9/kesim/siluet.png (çizim siluet) tekrar kullanılabilir.

## Adımlar
1. Depoyu `/home/claude/fanspor-insta` yoluna klonla (betikler bu yolu kullanır). `cd video/remotion && npm ci`. Python: opencv, pillow, scipy, playwright. Tarayıcı yolları farklıysa `tahmin_katman.py`, `tahmin_forma.py`, `tahmin_render.mjs` içinde düzelt.
2. Bugünün satırını bul. Bugünkü bölüm `video/projeler/` altında zaten varsa ve `youtube.json` oluşmuşsa DUR (ikinci kez yayınlama).
3. **Doğrula:** üç oyuncunun A takım kulüplerini ve geçiş yıllarını en az 2 kaynaktan kontrol et (güncel kulüp dahil). Kiralık dahil, sıra doğru. 10 kulübü geçen (10 kulüp ekrana sığar) ya da bilgisi çelişen oyuncuyu benzer biriyle değiştir (plandaki 90 isimle ve Messi, Ronaldo, João Félix, Salah, Osimhen, Sneijder ile tekrar etmesin). Forma numarasını da doğrula: oyuncunun en tanındığı ya da Türkiye'deki kulübü.
4. **Logolar:** `logolar/` içinde yoksa football-logos.cc kulüp sayfasındaki 700x700 PNG adresini WebFetch ile bul, tarayıcıda aç (pencere 1040x992), ekran görüntüsünü `python3 araclar/logo_kes.py ekran.jpg kulup-adi` ile kes, gözle kontrol et. Tarayıcı yoksa logosu eksik oyuncuyu, bütün logoları olan biriyle değiştir.
5. `src/tahmin_zaman.json` yaz (örnek: `video/projeler/tahmin-et-2/zaman.json`). `g` = küçük harf ad; `yanSil` = 2. oyuncunun `<ad>_sil.png` dosyası. Tempo: ara 0,7-0,85 sn; `say` = son takım + yaklaşık 1,15 sn; `sayim` 5; `son` = say + 7,5; sonraki `bas` = önceki `son` - 0,3 (3. tur: - 0,2); `ilk` = bas + 0,7; `sure` = son say + 9,2. Toplam 38-43 sn.
6. `python3 araclar/tahmin_katman.py`, sonra her iki oyuncu için `python3 araclar/tahmin_forma.py ad İSİM NO tür renk1 renk2 yazı kenar` (tür: yarim, duz, cubuk). Örnek: `icardi ICARDI 9 yarim '#F9B000' '#A3121F' '#FFFFFF' '#A3121F'`. İsim ve numara formada okunaklı olmalı.
7. `python3 araclar/tahmin_ses.py`. Kareleri kontrol et: `OLC=0.35 node araclar/tahmin_render.mjs kare 1.2,6.5,...` (açılış, her turun KİM BU, sayaç, cevap ve son kutu). Yıllar, logolar, Türkçe harfler ve taşma temiz olmadan devam etme. **Gizli oyuncunun adı videoda, başlıkta, açıklamada, etikette geçmez.**
8. Arka planda render: `nohup node araclar/tahmin_render.mjs video > /tmp/w/render.log &` (yaklaşık 12 dk). `ffmpeg -i /tmp/w/goruntu.mp4 -i /tmp/w/miks.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart video.mp4`. Kapak: senaryo.json içine `"kapak": {"kesim": "tahmin-et-N/kesim/OYUNCU.png", "siluet": true, "ust": "FUTBOLCUYU", "buyuk": "TAHMİN ET"}` yaz (gizli oyuncu olmaz), `python3 video/kapak.py video/projeler/tahmin-et-N` ile üret ve bak. Videodan kare alma; bütün kapaklar ortak kalıpta.
9. `video/projeler/tahmin-et-N/` (29 Aralık = 8, 30 Aralık = 6, 31 Aralık = 7, 1 Ocak = 9, sonra sırayla artar): video.mp4, kapak.jpg, zaman.json, senaryo.json (örnek: tahmin-et-2; durum "hazır", `yayin.youtube` = bugün ve plandaki saat, gizli oyuncu yalnızca `not` alanında). Ana dala `[skip ci]` ile gönder.
10. **Yayın:** GitHub zamanlayıcısı güvenilmez. Plandaki saatte (bekle ya da o saate send_later kur) `git pull`; `youtube.json` yoksa `gh workflow run youtube.yml --ref main`. Bitince `kuyruk/` içinde Reels dosyası varsa `gh workflow run yayinla.yml --ref main`. `youtube.json` ve `yayinlandi/` ile ikisini de doğrula. Hata olursa çift yayın yapmadan düzelt.
11. Kullanıcıya kısa Türkçe mesaj: yayınlandı, YouTube bağlantısı, gizli oyuncunun adı. Değiştirilen oyuncu varsa söyle.

7. bölümden sonra (30 Aralık) izlenme ve yorumları (`youtube.yml` test=1 kaydı) kanal ortalamasıyla karşılaştır, sonucu 3-4 satırda yaz. Plan 25 Ocak 2027'de biter: sonrasında üretme, kullanıcıya bittiğini söyle.
