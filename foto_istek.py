#!/usr/bin/env python3
"""Fotoğraf istek listesi üretir: hangi gönderi için hangi oyuncunun hangi formayla, hangi ifadeyle fotoğrafı
gerektiği + arama linkleri + kaydedilecek dosya adı. Kullanım (Python):
    from foto_istek import istek, liste
    liste([istek("Wilfred Ndidi", "Beşiktaş", "ic saha", "2026-27", "uzgun", "derbi hatası gönderisi")])
"""
import os, unicodedata, urllib.parse

REPO = "yunuskarakas96-cpu/fanspor-insta"

KIT = {"ic saha": "home kit", "deplasman": "away kit", "alternatif": "third kit"}
YUZ = {"sevinc": "celebrates", "uzgun": "dejected", "sasirmis": "reacts", "sinirli": "frustrated",
       "odakli": "looks on", "alkis": "applauds"}


def slug(t):
    t = t.lower().replace("ı", "i")
    t = "".join(c for c in unicodedata.normalize("NFKD", t) if not unicodedata.combining(c))
    return "-".join("".join(c if c.isalnum() else " " for c in t).split())


def mevcut(ad, root=os.path.dirname(os.path.abspath(__file__))):
    d = os.path.join(root, "fotograflar")
    if not os.path.isdir(d):
        return False
    sub = os.path.join(d, ad)
    if os.path.isdir(sub) and any(f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) for f in os.listdir(sub)):
        return True
    return any(f.startswith(ad) for f in os.listdir(d))


def klasor_hazirla(istekler, root=os.path.dirname(os.path.abspath(__file__))):
    """Yükleme linkinin çalışması için her istek klasörünü depoda oluşturur (.gitkeep). Sonra commit + push et."""
    for r in istekler:
        k = os.path.join(root, r["klasor"]); os.makedirs(k, exist_ok=True)
        open(os.path.join(k, ".gitkeep"), "w").close()


def istek(oyuncu, takim, forma="ic saha", sezon="2026-27", ifade="odakli", gonderi=""):
    ad = slug(oyuncu.split()[-1]) + ("-" + slug(ifade) if ifade else "")
    en = f"{oyuncu} {takim} {YUZ.get(slug(ifade), '')}".strip()
    tr = f"{oyuncu} {takim} {sezon} {forma} forma {ifade}".strip()
    q = urllib.parse.quote
    return {
        "gonderi": gonderi, "oyuncu": oyuncu, "takim": takim, "forma": forma, "sezon": sezon, "ifade": ifade,
        "dosya": ad + ".jpg",
        "klasor": "fotograflar/" + ad,
        # Telefondan yükleme: bu klasöre fotoğraf seçip "Commit changes" demek yeterli, dosya adı önemsiz
        "yukle": f"https://github.com/{REPO}/upload/main/fotograflar/{ad}",
        "linkler": {
            "Wikimedia Commons (ücretsiz, açık lisans — fotoğrafçı adı yazılmalı)":
                "https://commons.wikimedia.org/w/index.php?title=Special:MediaSearch&type=image&search=" + q(f"{oyuncu} {takim}"),
            "Google Görseller (kullanım hakkı sende — lisansı kontrol et)":
                "https://www.google.com/search?tbm=isch&tbs=isz:l&q=" + q(tr),
        },
    }


def liste(istekler):
    """Telefon bildirimi / mesaj için kısa metin."""
    out = ["📸 FOTOĞRAF İSTEKLERİ", "🔎 linkten fotoğrafı bul, telefona kaydet → ⬆️ linkine dokun → fotoğrafı seç → Commit changes", ""]
    for i, r in enumerate(istekler, 1):
        if mevcut(r["dosya"].rsplit(".", 1)[0]):
            continue
        out.append(f"{i}) {r['oyuncu']} · {r['takim']} · {r['forma']} {r['sezon']} · ifade: {r['ifade']}")
        if r["gonderi"]:
            out.append(f"   Gönderi: {r['gonderi']}")
        for k, v in r["linkler"].items():
            out.append(f"   🔎 {k}: {v}")
        out.append(f"   ⬆️ Telefondan yükle: {r['yukle']}")
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    print(liste([istek("Wilfred Ndidi", "Beşiktaş", "ic saha", "2026-27", "uzgun", "örnek")]))
