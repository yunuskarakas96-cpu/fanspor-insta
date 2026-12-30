# Fan Spor - Gorsel tasarim rehberi (oyuncu kesimli sablonlar)

Fotografi olan her gonderide ONCE bu sablonlari kullan; duz "breaking" karti son care.
Slide: {"template": "cutout", "layout": "...", ...}. Fotograf adi fotograflar/ icinde aranir (photo_keywords).
Kesim otomatik: kesim/<ad>.png varsa kullanilir, yoksa rembg ile uretilir. Fotograf yoksa FileNotFoundError ->
"fallback" slaytina duser (fallback ekle) ya da foto_istek.py ile kullanicidan iste.

| layout | ne zaman | alanlar |
|---|---|---|
| baslik_arka | tek vurucu kelime/duygu ("Sus.", "Itiraz.") | photo_keywords, title (kisa, <=8 harf ideal), name |
| isim_arka | transfer/imza/oyuncu haberi, dev isim arkada | photo_keywords, name, title (opsiyonel; bos ise soyadi), club ("Galatasaray · Forvet") |
| portre | resmi aciklama/transfer, buyuk yuz | photo_keywords, title ["Vedat Muriqi", "Fenerbahce."], accent [r,g,b] |
| sahne | gercek mac/sahne fotografi (penalti, itiraz) | photo_keywords, title ("11 metre."), name |
| derbi | iki takim/iki oyuncu, skor | photo_a, photo_b (anahtar listeleri), home_logo, away_logo (logolar/<ad>), score, label, title |

Kurallar: baslik KISA ve vurucu; bir slaytta tek fikir. Gercek oyuncu yuzu uretme; sadece gercek fotograf kesimi.
Hikaye (type story) icin ayni slayt otomatik 9:16'ya yerlestirilir. Ornek:
{"template":"cutout","layout":"isim_arka","photo_keywords":["osimhen","coskulu"],"name":"Victor Osimhen","club":"Galatasaray · Forvet","fallback":{"template":"breaking","kicker":"Son dakika","headline":["..",".."]}}

Yeni yerlesimler (premium):
| skor_dikey | mac sonu skor karti: solda ince serif dikey skor, sagda iki oyuncu | photo_a, photo_b, home_logo, away_logo, score, label, title |
| dev_baslik | ekran boyu dev serif baslik + tam boy oyuncu (tam boy kesim sec) | photo_keywords, title (<=11 harf), name |
| portre_halka | lacivert atmosfer, iki satir baslik, vurgu halkasi | photo_keywords, title ["Satir1","satir2."], accent |
| tribun | oyuncusuz taraftar/tribun/stadyum haberi; foto varsa o, yoksa bg_prompt (kalabalik serbest) | photo_keywords veya bg_prompt, kicker, title ("15 yıl."), name, colors [[r,g,b],[r,g,b]], bg_x/bg_y (kadraj 0-1), bg_zoom |
| mac_poster | dikey (1080x1920) mac gunu hikaye afisi; post'a "story_native": true ekle. Dev rakam + iki arma + saat + CTA; oyuncu kesimi varsa rakamin icine yerlesir (B/R tarzi) | big, big_sub, top, home_logo, away_logo, time, venue, colors, cta, photo_keywords (ops.) |

## Kullanici karari (2026-12-04): taraftar odakli gonderiler
Taraftar/tribun/deplasman/stadyum odakli gonderilerde futbolcu fotografi ISTENMEZ; stadyum veya tribun fotografi yeter.
foto_istek ile futbolcu yerine "<takim> taraftari / tribun" fotografi iste, "tribun" yerlesimini kullan
(foto yoksa bg_prompt ile tribun zemini; takim renkleri "colors" ile).
| mac_sonu | MAC SONU posteri (B/R tarzi): dev kalin Anton baslik oyuncunun arkasinda, altta logolu skor bandi + goller. Foto yoksa ayni sablon tipografik calisir (bg_prompt ile zemin) | big ["SERİ","43"], label, home_logo, away_logo, score, goals {"home":[["Ad","10'"]],"away":[...]}, accent, tint, photo_keywords |

## Kullanici karari (2026-12-05): kalite cizgisi
- Kullanici ince serif/zarif (Playfair) tasarimlari ve duz yazili kartlari begenmiyor. Hedef: profesyonel spor sayfasi
  (B/R Football, 433) seviyesi: tek guclu odak, dev KALIN baslik (Anton), gercek oyuncu kesimi, logolu skor bandi, cok az yazi.
- Mac sonu icin once "mac_sonu" yerlesimini kullan.
- Aciklamalar samimi ve KISA: 1 vurucu satir + en fazla 1 kisa satir + soru. Bulten dili yok.
- mac_poster icin "bold": true kullan (dev rakam, saat, ust/alt yazilar Anton). Ince serif varsayilan eski gorunumdur.


## Kapaklar: NEON GECE (30 Aralık 2026, kullanıcının seçimi)
Bütün Shorts/Reels kapakları `video/kapak_neon.py` ile yapılır; ayarlar `video/kapaklar.json`. Koyu yeşil bulanık stat, bulanık büyük kulüp logosu, kareyi dolduran tek oyuncu, altta etiket + beyaz ad + neon (#C8FF00) vurgu. Eski kırmızı parıltılı kalıp kullanılmaz.

## Video dili: Neon Gece (kullanıcı onayı 30.12.2026, kalıcı)
Yeşil neon stadyum zemini, #C8FF00 vurgu, sola yaslı dar kalın yazı (ana satırlar y 1290 / 1510), neon çizgili etiket, arkada bulanık kulüp logosu, sahne geçişi çapraz silme. Turuncu kullanılmaz. Şablon: video/remotion/src/Ornek.tsx ve araclar/s_ornek.py; son örnek Baris.tsx / s_baris.py. Etiket ile üst satır arasında en az 40 px boşluk; İ/Ü noktalı kelimede satır boyu m≈190-210.
