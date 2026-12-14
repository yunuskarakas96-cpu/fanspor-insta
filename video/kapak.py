"""Fan Spor kapak (thumbnail) üretici: 1080x1920.

Senaryoda:
  "kapak": {"foto": "arda_portre.jpg", "ust": "ARDA", "buyuk": "GÜLERİNHO?", "rozet": "43 > 30",
            "rozet_alt": "VINICIUS'TAN İYİ", "odak_y": 0.45}
Kural: en fazla 3-4 kelime, dev yazı, tek yüz büyük, tek rakam rozeti. Yazılar ortadaki güvenli alanda
(Shorts ızgarası kenarları ve altı kırpar).
Çıktı: proje/kapak.jpg
"""
import json, os, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from render import W, H, ANTON, OSWALD, TURUNCU, BEYAZ, font, yazi, yazi_genislik
from kurgu import kesim_al, cover, logo
import grafik

SARI = (255, 196, 40)


def uret(proje):
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    k = sen["kapak"]
    foto = Image.open(os.path.join(proje, "foto", k["foto"])).convert("RGB")
    # zemin: koyu doku + fotoğrafın çok bulanık, turuncuya kaçan hali
    z = grafik._zemin().astype(np.float32)
    bul = cover(foto, W // 6, H // 6).filter(ImageFilter.GaussianBlur(4)).resize((W, H))
    b = np.asarray(bul).astype(np.float32) * np.array([1.0, 0.6, 0.35]) * 0.45
    z = np.clip(z * 0.7 + b, 0, 255)
    im = Image.fromarray(z.astype(np.uint8)).convert("RGBA")

    # oyuncu: büyük kesim, arkasında turuncu ışık
    c = kesim_al(proje, k["foto"])
    hedef_h = int(H * k.get("boy", 0.72))
    r = hedef_h / c.height
    if c.width * r > W * 1.15:
        r = W * 1.15 / c.width
    c = c.resize((int(c.width * r), int(c.height * r)), Image.LANCZOS)
    x, y = (W - c.width) // 2, H - c.height
    a = np.asarray(c.getchannel("A")).astype(np.float32)
    gl = cv2.GaussianBlur(cv2.resize(a, (c.width // 4, c.height // 4)), (0, 0), 10)
    gl = cv2.resize(gl, (c.width, c.height)) / 255.0
    isik = np.zeros((c.height, c.width, 4), np.uint8)
    isik[..., :3] = TURUNCU
    isik[..., 3] = np.clip(gl * 230, 0, 255).astype(np.uint8)
    isik_im = Image.fromarray(isik).resize((int(c.width * 1.08), int(c.height * 1.04)))
    im.alpha_composite(isik_im, (x - int(c.width * 0.04), y - int(c.height * 0.04) + 20))
    im.alpha_composite(c, (x, y))
    # alt karartma: rozet okunsun
    alt = np.zeros((H, W, 4), np.uint8)
    yy = np.linspace(0, 1, H)[:, None]
    alt[..., 3] = (np.clip((yy - 0.55) / 0.45, 0, 1) * 200).astype(np.uint8)
    im.alpha_composite(Image.fromarray(alt))

    dr = ImageDraw.Draw(im, "RGBA")
    # üst küçük + dev yazı
    y0 = 330
    if k.get("ust"):
        yazi(dr, (W / 2, y0), k["ust"], font(ANTON, 150), BEYAZ, kontur=8, kontur_renk=(0, 0, 0))
    f = font(ANTON, 230)
    gw = yazi_genislik(dr, k["buyuk"], f, 10)
    if gw > W - 140:
        f = font(ANTON, int(230 * (W - 140) / gw))
    yazi(dr, (W / 2, y0 + 190), k["buyuk"], f, TURUNCU, kontur=10, kontur_renk=(0, 0, 0))
    # rozet
    if k.get("rozet"):
        fr = font(ANTON, 170)
        w = yazi_genislik(dr, k["rozet"], fr)
        yr = 1420
        dr.rounded_rectangle((W / 2 - w / 2 - 50, yr - 115, W / 2 + w / 2 + 50, yr + 115), 26, fill=SARI)
        yazi(dr, (W / 2, yr), k["rozet"], fr, (15, 15, 15))
        if k.get("rozet_alt"):
            fa = font(ANTON, 72)
            wa = yazi_genislik(dr, k["rozet_alt"], fa)
            dr.rectangle((W / 2 - wa / 2 - 24, yr + 135, W / 2 + wa / 2 + 24, yr + 235), fill=(10, 10, 12, 235))
            yazi(dr, (W / 2, yr + 185), k["rozet_alt"], fa, BEYAZ)
    lg = logo()
    if lg:
        im.alpha_composite(lg, (120, 56))
    yol = os.path.join(proje, "kapak.jpg")
    im.convert("RGB").save(yol, quality=92)
    print("kapak:", yol)
    return yol


if __name__ == "__main__":
    uret(sys.argv[1])
