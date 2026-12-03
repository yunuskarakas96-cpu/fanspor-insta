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
