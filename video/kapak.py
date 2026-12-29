"""Fan Spor ortak kapak kalıbı (26 Aralık 2026): bütün Shorts/Reels kapakları AYNI görünür. 1080x1920.

Senaryoda:
  "kapak": {"foto": "arda_portre.jpg", "ust": "ARDA", "buyuk": "GÜLERİNHO?"}
Kalıp: koyu zemin + turuncu-kırmızı ışık, sol üstte logo, üstte iki satır yazı (beyaz + #FF541E), altında TEK büyük oyuncu.
İsteğe bağlı: "kesim": "tahmin-et-4/kesim/neymar.png" (projeler altından), "yuz": [x,y,genişlik] (kesimde yüz kutusu, elle),
"boy": yüz büyüklüğü çarpanı, "dx"/"dy": kaydırma, "foto2"/"kesim2": ikinci oyuncu (kıyas), "siluet": true (tahmin serisi).
YouTube Shorts sayfası kapağı 2:3 kırpar: önemli her şey y=250..1680 arasında durur (Instagram profili de 3:4 kırpar). Rozet, çerçeve, başka renk YOK.
"""
import json, os, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

BU = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(BU)
PRJ = os.path.join(BU, "projeler")
W, H = 1080, 1920
RENK = (255, 84, 30)
FONT = os.path.join(KOK, "fonts", "Anton-Regular.ttf")


def zemin():
    """Koyu zemin, arkadan gelen turuncu-kırmızı ışık, hafif duman ve kumlanma. Her kapakta birebir aynı."""
    r = np.random.default_rng(7)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / 620) ** 2 + ((yy - 930) / 720) ** 2)
    isik = np.exp(-(d ** 2) * 1.25)
    duman = np.zeros((H, W), np.float32)
    for n, k in ((5, .5), (11, .3), (24, .2)):
        g = r.random((n * 2, n)).astype(np.float32)
        duman += cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC) * k
    isik = isik * (.55 + .75 * duman)
    a = np.array([13, 11, 13], np.float32) + isik[..., None] * np.array([158, 40, 14], np.float32)
    # ince çapraz doku
    cizgi = ((xx + yy) % 14 < 1.6).astype(np.float32) * 5 * (0.4 + isik)
    a += cizgi[..., None]
    a += r.normal(0, 5.5, (H, W, 1)).astype(np.float32)
    kenar = np.clip(1.12 - (np.abs(xx - W / 2) / (W / 2)) ** 3 * .45, 0, 1)
    return np.clip(a * kenar[..., None], 0, 255)


def yuz_bul(rgba):
    a = np.asarray(rgba)
    rgb = (a[..., :3] * (a[..., 3:] / 255.0) + 90 * (1 - a[..., 3:] / 255.0)).astype(np.uint8)
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    s = 700 / max(g.shape)
    g = cv2.equalizeHist(cv2.resize(g, None, fx=s, fy=s))
    enb = None
    for ad in ("haarcascade_frontalface_default.xml", "haarcascade_frontalface_alt2.xml", "haarcascade_profileface.xml"):
        for x, y, w, h in cv2.CascadeClassifier(os.path.join(BU, "marka", "yuz", ad)).detectMultiScale(g, 1.06, 5, minSize=(40, 40)):
            if enb is None or w > enb[2]:
                enb = (x, y, w)
        if enb:
            break
    return tuple(v / s for v in enb) if enb else None


def oyuncu(im, k, son, cx, yuz_en, siluet=False, tam=940):
    p = os.path.join(PRJ, k["kesim" + son]) if k.get("kesim" + son) else None
    c = Image.open(p).convert("RGBA")
    c = c.crop(c.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
    yz = k.get("yuz" + son) or yuz_bul(c)
    if not yz:
        yz = (c.width * .38, c.height * .06, c.width * .24)
        print("  UYARI yüz bulunamadı:", k.get("kesim" + son), c.size)
    fx, fy, fw = yz
    r = yuz_en / fw
    r = min(max(r, tam / c.width), r * 1.4) * k.get("boy" + son, 1)      # gövde kapağı doldursun
    c = c.resize((max(1, int(c.width * r)), max(1, int(c.height * r))), Image.LANCZOS if r < 1 else Image.BICUBIC)
    x = int(cx + k.get("dx" + son, 0) - (fx + fw / 2) * r)
    # tepe (saç) sabit çizgide: yazının hemen altı
    y = int(762 + k.get("dy" + son, 0))
    a = np.asarray(c).astype(np.float32)
    if k.get("yumusat"):                                               # tırtıklı hazır kesimler
        n = int(k["yumusat"])
        m = cv2.GaussianBlur(a[..., 3], (0, 0), n)
        a[..., 3] = np.minimum(np.clip((m - 150) * 6, 0, 255), 255)
    al = a[..., 3] / 255
    rgb = a[..., :3]
    if r > 1.3:
        b = cv2.GaussianBlur(rgb, (0, 0), 1.6 * min(r, 2.5) / 1.3)
        rgb = np.clip(rgb * 1.45 - b * .45, 0, 255)
    # ortak renk: biraz soluk, kontrastlı, sıcak gölge
    gr = rgb @ np.array([.299, .587, .114], np.float32)
    rgb = gr[..., None] * .2 + rgb * .8
    rgb = np.clip((rgb - 118) * 1.1 + 110, 0, 255) * np.array([1.02, .97, .94], np.float32)
    if siluet:
        rgb = np.zeros_like(rgb) + np.array([9, 7, 8], np.float32)
    # tuvale yerleştir
    T = np.zeros((H, W, 4), np.float32)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + c.width), min(H, y + c.height)
    T[y0:y1, x0:x1, :3] = rgb[y0 - y:y1 - y, x0 - x:x1 - x]
    T[y0:y1, x0:x1, 3] = al[y0 - y:y1 - y, x0 - x:x1 - x]
    A = T[..., 3]
    alt = y + c.height
    son_y = min(alt, 1760)
    yy = np.arange(H, dtype=np.float32)
    A = A * np.clip((son_y - yy) / 260, 0, 1)[:, None] ** .8          # alttan erime
    # fotoğraf kenarında kesilen omuz yumuşar
    xx = np.arange(W, dtype=np.float32)
    if x > 0:
        kes = (al[:, 1:4] > .5).mean() > .06
        if kes: A = A * np.clip((xx - x) / 90, 0, 1)[None]
    if x + c.width < W:
        kes = (al[:, -4:-1] > .5).mean() > .06
        if kes: A = A * np.clip((x + c.width - xx) / 90, 0, 1)[None]
    A = cv2.GaussianBlur(A, (0, 0), .8)
    kucuk = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    genis = cv2.resize(cv2.GaussianBlur(kucuk, (0, 0), 13), (W, H))
    dar = cv2.resize(cv2.GaussianBlur(kucuk, (0, 0), 3), (W, H))
    sol = np.clip((1700 - yy) / 500, 0, 1)[:, None]
    im = im + (genis * .42 + dar * .55)[..., None] * sol[..., None] * np.array([255, 84, 30], np.float32) * (1 - A[..., None])
    # iç kenar ışığı
    ic = np.clip(A - cv2.GaussianBlur(A, (0, 0), 9), 0, 1) * (A > .5)
    out = T[..., :3] + ic[..., None] * np.array([255, 110, 50], np.float32) * (1.3 if siluet else .55)
    return np.clip(im, 0, 255) * (1 - A[..., None]) + np.clip(out, 0, 255) * A[..., None]


def _sigdir(m, en, enb):
    p = enb
    while p > 60 and ImageFont.truetype(FONT, p).getlength(m) > en:
        p -= 2
    return p


def ciz(k, yol):
    im = zemin()
    if k.get("kesim2"):
        im = oyuncu(im, k, "", 320, 235, tam=560)
        im = oyuncu(im, k, "2", 765, 235, tam=560)
    else:
        im = oyuncu(im, k, "", W / 2, 285, bool(k.get("siluet")))
    yy = np.arange(H, dtype=np.float32)[:, None, None]
    im = im * (1 - np.clip((yy - 1380) / 400, 0, 1) * .8)             # alt karartma
    im = im * (1 - np.clip((640 - yy) / 640, 0, 1) * .35)
    if k.get("siluet"):                                                # tahmin serisi: yüzde soru işareti
        G = Image.new("L", (W, H), 0)
        ImageDraw.Draw(G).text((W / 2, 1010), "?", font=ImageFont.truetype(FONT, 330), fill=255, anchor="mm")
        g = np.asarray(G).astype(np.float32) / 255
        im = im + cv2.GaussianBlur(g, (0, 0), 26)[..., None] * np.array(RENK, np.float32) * .7
        im = im * (1 - g[..., None]) + g[..., None] * np.array([255, 255, 255], np.float32)
    P = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(P)
    # yazı: iki satır tek blok; alt çizgi sabit, üst satır alttakinin hemen üstünde
    f2 = ImageFont.truetype(FONT, _sigdir(k["buyuk"], 940, 215))
    satir = [(k["buyuk"], RENK, 715, f2)]
    if k.get("ust"):
        nokta = any(h in "İÖÜ" for h in k["buyuk"])
        yuk = f2.getbbox("H", anchor="ls")
        satir.append((k["ust"], (255, 255, 255), int(715 + yuk[1] - f2.size * (.30 if nokta else .17)),
                      ImageFont.truetype(FONT, _sigdir(k["ust"], 740, 150))))
    for m, renk, taban, f in satir:
        G = Image.new("L", (W, H), 0)
        ImageDraw.Draw(G).text((W / 2, taban), m, font=f, fill=255, anchor="ms")
        g = cv2.GaussianBlur(np.asarray(G), (0, 0), 14)
        P.paste((0, 0, 0), (0, 8), Image.fromarray(np.clip(g.astype(np.float32) * 1.25, 0, 235).astype(np.uint8)))
    for m, renk, taban, f in satir:
        d.text((W / 2, taban), m, font=f, fill=renk, anchor="ms")
    lg = Image.open(os.path.join(BU, "marka", "logo.png")).convert("RGBA")
    lg = lg.crop(lg.getbbox())
    lg = lg.resize((int(118 * lg.width / lg.height), 118), Image.LANCZOS)
    P.alpha_composite(lg, (58, 256))
    P.convert("RGB").save(yol, quality=94, subsampling=0)
    return yol


def uret(proje):
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    ad = os.path.basename(os.path.normpath(proje))
    kj = os.path.join(BU, "kapaklar.json")
    if ad in json.load(open(kj, encoding="utf-8")) or "etiket" in sen.get("kapak", {}):   # 30 Aralık 2026'dan beri kalıp: NEON GECE
        import kapak_neon
        return kapak_neon.uret(ad)
    k = dict(sen["kapak"])
    for s in ("", "2"):
        if k.get("foto" + s) and not k.get("kesim" + s):
            yol = os.path.join(ad, "kesim", os.path.splitext(k["foto" + s])[0] + ".png")
            if not os.path.exists(os.path.join(PRJ, yol)):
                from kurgu import kesim_al
                kesim_al(proje, k["foto" + s])
            k["kesim" + s] = yol
    yol = ciz(k, os.path.join(proje, "kapak.jpg"))
    print("kapak:", yol)
    return yol


if __name__ == "__main__":
    sys.path.insert(0, BU)
    uret(sys.argv[1])
