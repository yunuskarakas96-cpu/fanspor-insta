# Fan Spor anlatım standardı (24 Aralık 2026, kullanıcı kararı: "kalıcı kılalım")

Dış sesli BÜTÜN Fan Spor videolarında geçerlidir (Shorts ve uzun video). Kısa cümle isteyen eski kurallarla çelişirse bu dosya geçerlidir. Shorts'un süre ve kelime sınırı değişmez, o sınırın içinde uygulanır.

## Metin nasıl yazılır
- Olay kuru haber cümlesiyle verilmez. İzleyici olayın içine konur, yorum ve betimleme katılır.
  - YANLIŞ: "Kulüp hâlâ kararsızdı. Rexach masadaki peçeteyi aldı. Ve sözünü ona yazdı."
  - DOĞRU: "Düşünsenize, on üç yaşındasınız, okyanusu aşıp gelmişsiniz ama kulüp sizi alıp almayacağına bir türlü karar veremiyor. Sonunda yönetici Rexach masadaki peçeteyi çekiyor ve sözünü oracıkta ona yazıyor."
- Anlatan bir insan gibi şaşırır, soru sorar, yorum yapar. Aynı kalıp ("düşünsenize") bir videoda bir kereden fazla kullanılmaz.
- Üst üste kesik kısa cümle yazılmaz ("Kafa. Gol."). Uzun ve kısa cümle karışır, cümleler birbirine bağlanır.
- Bölüm sonunda süslü söz yok ("Bu bir maç değildi. Bir konuşmaydı.").
- Yorum ve betimleme serbest, uydurma bilgi yasak. Rakam, tarih, söz ve olay iki kaynaktan doğrulanır. Tartışmalıysa tartışmalı olduğu söylenir.
- Metin bitince yüksek sesle okunur gibi kontrol edilir: bunu bir arkadaşına böyle söyler miydin?

## Üretim sırası (atlanmaz)
1. Konu ve videonun tek ana fikri
2. Konuşma metni
3. Uzun videoda kullanıcı metni okur, "ben böyle demem" dediği yerler düzeltilir
4. Cümle cümle fotoğraf listesi
5. Seslendirme
6. Kurgu

## Fotoğraf listesi
- Her cümlenin karşısına maç, tarih, oyuncu ve anın ne olduğu yazılır. Fotoğraf anlatılan şeyin kendisini gösterir (ör. bir maçın ilk 11'i anlatılıyorsa o maçın kadro fotoğrafı).
- Küçük, bulanık, üstü yazılı fotoğraf baştan elenir. Aynı fotoğraf gerekmedikçe tekrar kullanılmaz.
- Basın fotoğraflarının çoğu telifli; kaynak not edilir. Fotoğrafları kullanıcı gönderir kuralı aynen geçerli.

## Seslendirme
- Metin cümle cümle değil, paragraf halinde tek seferde seslendirilir; parçalar paragraf arasından birleştirilir.

## Yunus'un anlatış tarzı (24 Aralık 2026, kendi ses kaydından çıkarıldı)
Metinler bu ağızla yazılır. Kullanıcı bu kaydı kendisi "iyi oldu" diye onayladı.
- Bilgiyi verdikten sonra kendi yorumuyla bir kez daha söyler: "Yani adamı daha maçta gören yok. Adamı bir maçta izlemeden almışlar." / "Adam Premier Lig'de sahaya çıkmış yani."
- İsmi hemen söylemez, önce merak ettirir: "Takımın bir tane yıldızı var. Le Tissier. Sakatlanıyor."
- Kişiyi izleyiciye hatırlatır: "Hani şu ... adam var ya, bu."
- "bildiğin", "yani", "var ya", "bir tane" gibi günlük sözler doğal yerinde kullanılır, her cümleye konmaz.
- "Yok diyecek haliniz yok" gibi izleyiciye dönük kısa cümleler kurar.
- Doğal hızı duraklarla birlikte dakikada yaklaşık 155 kelime.
- Kayıtta eklenen ama kaynağı olmayan bilgi metne alınmaz.

## Yunus'un ses kaydını keserken (24 Aralık 2026, kesik kelime hatasından sonra)

- Cümle yalnızca gerçek sessizlikten kesilir. Kelime içinde de 0,06 sn'lik boşluk olur ("çık-ıyor"); 0,09 sn'den kısa boşluk kesim yeri değildir. Yazıya dökme zamanına bakılarak kesilmez.
- Cümle sonunda en az 0,1 sn pay kalır; ilk ve son hece kırpılmaz.
- Göndermeden önce BİTMİŞ videodaki her cümle tek tek yazıya dökülür; son kelimesi tam değilse video gönderilmez. Her cümlede ses olduğu da ölçülür.
- Ses hızlandırılmaz, yankı ve sert sıkıştırma eklenmez. Telefon kaydı önce onarılır (remotion/araclar/dia_onar.py), sonra kalınlar kısılır, inceler açılır (dia_ton.sh). Hedef: yumuşak, anlaşılır, mikrofonun dibinde gibi olmayan ses.

## ElevenLabs sesi yapay durmasın (26 Aralık 2026; ton ve konuşma şekli beğenildi, robotlaşma düzeltmesi onay bekliyor)
- Kullanıcının teşhisi: okuma fazla düzgün. Netleştirme ve yumuşatma iyi, biraz daha yumuşak olabilir.
- Metin seslendirmeye konuşma ağzıyla verilir ("bi gol", "diyo ki", "var ya"); altyazı normal yazılır.
- Yunus'un gerçek ölçüsü: saniyede ~18 harf, cümle içi tonlama ~8 yarım ton. eleven_v4 15-16 harf ve 11-12 yarım ton okuyor, "speed" ayarı etki etmiyor. klon_agiz.py ikisini de gerçeğe yaklaştırır, klon_ton.py onarır, klon_yumusak.sh tonu verir.
- Hızlandırma cümle başına en çok %18; fazlası kelime yutuyor. Vurucu cümleler yavaş kalır.
- Kullanıcı 2. sürümün tonunu ve konuşma şeklini beğendi, bazı yerlerde robotlaşma duydu. Perde/süre PSOLA ile YENİDEN ÜRETİLMEZ (kaliteyi en çok düşüren adım buydu). klon_agiz.py: perde yavaş kaydırma, süre WSOLA.
- Netleştirme modeli (Sidon) yapay sese gerekmeyebilir, bazı kısa cümleleri bozuyor; ton klon_esle.py ile EQ'dan verilir. Kullanılırsa parçalara 3 sn bağlam eklenir.

## ONAYLI STANDART SES (27 Aralık 2026, kullanıcı: "bu ses iyi, beğendim, ayarlarını kaydet")
Dış sesli her videoda bu kullanılır; eski ton ve robotlaşma notlarının yerine geçer.
- Model eleven_v4, ses "fanspor yunus", **stability 1.0**, similarity_boost 0.75, clone_strength 0, **etiket YOK** (kullanıcının seçtiği "B").
- Eski ayar (stability 0.6 + `[calm, ... soft even voice]`) her paragraf başını yas tutar gibi okuyordu ("sanki ölmüş gibi"); kullanılmaz. Nedeni: kısa giriş cümlesi + paragraf boşluğu.
- Bu yüzden seslendirme metninde paragraf boşluğu bırakılmaz (tek akış) ve paragraf başındaki kısa cümle bir sonrakine virgülle/bağlaçla bağlanır ("Kenarda ise Neymar ağlıyordu, bunlar ..."). Boşluklar kurguda eklenir.
- Tek cümle düzeltmek için parça baştan okutulmaz: yalnız o cümle okutulup sessizlikten değiştirilir (örnek: projeler/uc-kral/anlatim_birlestir.py).
- Duygu etiketi KULLANILMAZ ([sad], [surprised], [exhales] denendi: "psikopat gibi, duygu çok sert" bulundu).
- Son işlem yalnız `video/ses_ton.sh` (yumuşak podcast tonu). Perde/hız değiştirme (WSOLA, PSOLA), Sidon ve tiz artırma YOK.
- Örnek kayıt: video/projeler/uc-kral/anlatim_sakin/s60_1.mp3

## Ek ve yumuşama (27 Aralık 2026)
- `video/okunus.py` metni seslendirmeden önce otomatik düzeltir: New York'un -> "New Yorkun" (ek kelimeye bağlanır), Aralık'ında -> "Aralığında" (k yumuşar). Yeni bir hata duyulursa oraya eklenir.
- Metin yazarken de doğru yaz: "2011 yılının aralığında", "aralık ayında". "2011 Aralık'ında" yazma.
- Sayılar seslendirme metninde yazıyla.
