#!/usr/bin/env python3
"""Fan Spor - fotoğraflı, kesim (cutout) tabanlı tasarım araç seti."""
import os, sys, math
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance, ImageOps
import pro_templates as T

REPO = ROOT
W, H = 1080, 1350
CREAM = (244, 238, 226)
GOLD = (214, 178, 112)
INK = (6, 7, 10)


def serif(size, wght=500, italic=False):
    f = ImageFont.truetype(f"{ROOT}/fonts/{'PlayfairItalic' if italic else 'PlayfairDisplay'}.ttf", size)
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f


def _stem(path):
    import unicodedata
    b = os.path.splitext(os.path.basename(path))[0].replace("ı", "i")
    return unicodedata.normalize("NFKD", b).encode("ascii", "ignore").decode().lower()


MATTE_MODEL = os.environ.get("MATTE_MODEL", "birefnet-general")


def matte(im, model=None):
    """Profesyonel kesim: BiRefNet maske + iç boşlukları doldurma + kenar sertleştirme + renk temizleme (defringe)."""
    import numpy as np, cv2
    try:  # BiRefNet ~6 GB bellek ister; küçük makinede (Claude oturumu) çalıştırma, kesimi GitHub işçisi üretir
        mem = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30
    except Exception:
        mem = 99
    if (model or MATTE_MODEL).startswith("birefnet") and mem < 10 and not os.environ.get("MATTE_FORCE"):
        raise RuntimeError(f"Kesim bu makinede üretilemez ({mem:.0f} GB bellek); GitHub işçisi üretecek.")
    from rembg import remove, new_session
    im = im.convert("RGB")
    m = remove(im, session=new_session(model or MATTE_MODEL), only_mask=True)
    a = np.asarray(m.convert("L"), dtype=np.float32) / 255.0
    # ana gövde: en büyük bileşen
    hard = (a > 0.5).astype("uint8")
    n, lab, st, _ = cv2.connectedComponentsWithStats(hard, connectivity=8)
    if n > 1:
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        keep = (lab == big).astype("uint8")
        near = cv2.dilate(keep, np.ones((25, 25), np.uint8))
        a = a * near
        hard = keep
    # iç boşlukları doldur (yüzdeki/formadaki yarı saydam delikler = "hayalet" görünüm)
    inv = (1 - hard).astype("uint8")
    ff = inv.copy(); h, w = ff.shape
    cv2.floodFill(ff, np.zeros((h + 2, w + 2), np.uint8), (0, 0), 2)
    # sadece küçük ve yarı saydam delikleri doldur (bacak arası gibi gerçek boşluklar değil)
    holes = np.zeros_like(hard, dtype=bool)
    hn, hlab, hst, _ = cv2.connectedComponentsWithStats((ff == 1).astype("uint8"), connectivity=4)
    body = max(1, int(hard.sum()))
    for i in range(1, hn):
        reg = hlab == i
        if hst[i, cv2.CC_STAT_AREA] < 0.03 * body and a[reg].mean() > 0.12:
            holes |= reg
    core = cv2.erode(np.maximum(hard, holes.astype("uint8")), np.ones((5, 5), np.uint8)).astype(bool)
    # kenar kontrastı: yarı saydamlığı azalt, saç telleri için yumuşak geçişi koru
    a = np.clip((a - 0.12) / 0.76, 0, 1)
    a = a * a * (3 - 2 * a)
    a[core] = 1.0
    rgb = np.asarray(im, dtype=np.float64) / 255.0
    try:
        from pymatting import estimate_foreground_ml
        fg = estimate_foreground_ml(rgb, a.astype(np.float64))
    except Exception as e:
        print("defringe atlandi:", e); fg = rgb
    out = np.dstack([np.clip(fg * 255, 0, 255), a * 255]).astype("uint8")
    return Image.fromarray(out, "RGBA")


def cut(photo_path):
    """Oyuncu kesimi: kesim/<ad>.png varsa onu, yoksa matte() ile fotoğraftan üretir (ve kesim/ içine kaydeder).
    Ana gövdeden kopuk küçük parçaları temizler."""
    import numpy as np, cv2
    f = os.path.join(ROOT, "kesim", _stem(photo_path) + ".png")
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f), exist_ok=True)
        matte(Image.open(photo_path)).save(f)
    im = Image.open(f).convert("RGBA")
    a = np.array(im.getchannel("A"))
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 24).astype("uint8"), connectivity=8)
    if n > 2:
        areas = st[1:, cv2.CC_STAT_AREA]; big = areas.max()
        keep = np.zeros(n, bool)
        for i, ar in enumerate(areas, start=1):
            if ar >= 0.12 * big: keep[i] = True
        a = np.where(keep[lab], a, 0).astype("uint8")
        im.putalpha(Image.fromarray(a))
    bb = im.getchannel("A").getbbox()
    return im.crop(bb) if bb else im


def photo(path):
    return Image.open(path).convert("RGB")


def cover(im, w, h, cx=0.5, cy=0.5):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    l = int((im.width - w) * cx); t = int((im.height - h) * cy)
    return im.crop((l, t, l + w, t + h))


def grade(im, gray=0.0, bright=1.0, contrast=1.0, tint=None, tint_k=0.0):
    if gray:
        g = ImageOps.grayscale(im).convert("RGB")
        im = Image.blend(im, g, gray)
    im = ImageEnhance.Brightness(im).enhance(bright)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    if tint and tint_k:
        im = Image.blend(im, Image.new("RGB", im.size, tint), tint_k)
    return im


def photo_bg(name, w=W, h=H, blur=0, cx=0.5, cy=0.5, **g):
    im = cover(photo(name), w, h, cx, cy)
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    return grade(im, **g)


def fit(c, height=None, width=None, sharpen=True):
    r = (height / c.height) if height else (width / c.width)
    n = c.resize((max(1, int(c.width * r)), max(1, int(c.height * r))), Image.LANCZOS)
    if sharpen and r > 1.15:
        n = n.filter(ImageFilter.UnsharpMask(radius=2.2, percent=90, threshold=2))
    return n


def place(canvas, c, cx, bottom=None, top=None, rim=None, rim_k=0.55, shadow=True, flip=False):
    """Kesimi yerleştirir (cx: yatay merkez). Arkasına yumuşak gölge ve renkli kenar ışığı ekler."""
    if flip:
        c = ImageOps.mirror(c)
    x = int(cx - c.width / 2)
    y = int(top) if top is not None else int(bottom - c.height)
    a = c.getchannel("A")
    base = canvas.convert("RGBA")
    pad = 80
    if rim:
        halo = Image.new("L", (c.width + pad * 2, c.height + pad * 2), 0)
        halo.paste(a, (pad, pad))
        halo = halo.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16))
        col = Image.new("RGBA", halo.size, rim + (0,))
        col.putalpha(halo.point(lambda v: int(v * rim_k)))
        base.alpha_composite(col, (x - pad, y - pad)) if (x - pad >= 0 and y - pad >= 0) else _safe_comp(base, col, x - pad, y - pad)
    if shadow:
        sh = Image.new("L", (c.width + pad * 2, c.height + pad * 2), 0)
        sh.paste(a, (pad, pad))
        sh = sh.filter(ImageFilter.GaussianBlur(26))
        blk = Image.new("RGBA", sh.size, (0, 0, 0, 0)); blk.putalpha(sh.point(lambda v: int(v * 0.55)))
        _safe_comp(base, blk, x - pad + 14, y - pad + 24)
    _safe_comp(base, c, x, y)
    return base.convert("RGB")


def _safe_comp(base, layer, x, y):
    """alpha_composite negatif / taşan konumlarda da çalışsın."""
    L = Image.new("RGBA", base.size, (0, 0, 0, 0))
    L.paste(layer, (x, y))
    base.alpha_composite(L)


def spot(img, xy, r, color, k=0.8):
    return T.glow(img, xy, r, color, k)


def vfade(img, y0, y1, color=INK, a0=0.0, a1=0.92):
    """y0->y1 arasında color'a doğru yumuşak geçiş (a0->a1)."""
    m = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(m)
    lo, hi = min(y0, y1), max(y0, y1)
    for y in range(img.height):
        if y <= lo: t = 0.0 if y0 < y1 else 1.0
        elif y >= hi: t = 1.0 if y0 < y1 else 0.0
        else:
            t = (y - lo) / (hi - lo); t = t if y0 < y1 else 1 - t
        t = t * t * (3 - 2 * t)
        d.line([(0, y), (img.width, y)], fill=int((a0 + (a1 - a0) * t) * 255))
    return Image.composite(Image.new("RGB", img.size, color), img, m)


def text_mask(size, xy, txt, font, anchor="mm", spacing=0):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    if spacing:
        tw = sum(d.textlength(ch, font=font) for ch in txt) + spacing * (len(txt) - 1)
        x, y = xy
        if anchor[0] == "m": x -= tw / 2
        for ch in txt:
            d.text((x, y), ch, font=font, fill=255, anchor="l" + anchor[1]); x += d.textlength(ch, font=font) + spacing
    else:
        d.text(xy, txt, font=font, fill=255, anchor=anchor)
    return m


def paint(img, mask, color, alpha=1.0):
    m = mask.point(lambda v: int(v * alpha))
    return Image.composite(Image.new("RGB", img.size, color), img, m)


def outline(img, mask, color, width=4, alpha=1.0, fill_alpha=0.0, fill=None):
    big = mask.filter(ImageFilter.MaxFilter(width * 2 + 1))
    ring = ImageChops.subtract(big, mask)
    img = paint(img, ring, color, alpha)
    if fill_alpha:
        img = paint(img, mask, fill or color, fill_alpha)
    return img


def badge(img, x=None, y=54, light=True):
    """Sağ üstte küçük Fan Spor imzası."""
    d = ImageDraw.Draw(img, "RGBA")
    f = T.anton(34)
    tw = d.textlength("FAN SPOR", font=f)
    right = W - 54
    d.text((right, y + 29), "FAN SPOR", font=f, fill=CREAM if light else INK, anchor="rm")
    d.rounded_rectangle([right - tw - 14 - 44, y + 4, right - tw - 14, y + 54], radius=10, fill=T.GOLD)
    d.text((right - tw - 14 - 22, y + 29), "FS", font=T.anton(30), fill=INK, anchor="mm")
    return img


def logo(img, name, cx, cy, box):
    lg = Image.open(f"{REPO}/logolar/{name}.png").convert("RGBA")
    bb = lg.getchannel("A").getbbox()
    lg = lg.crop(bb) if bb else lg
    r = min(box / lg.width, box / lg.height)
    lg = lg.resize((int(lg.width * r), int(lg.height * r)), Image.LANCZOS)
    base = img.convert("RGBA")
    sh = Image.new("RGBA", (lg.width + 60, lg.height + 60), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 140), (30, 38), lg); sh = sh.filter(ImageFilter.GaussianBlur(10))
    _safe_comp(base, sh, int(cx - lg.width / 2 - 30), int(cy - lg.height / 2 - 30))
    _safe_comp(base, lg, int(cx - lg.width / 2), int(cy - lg.height / 2))
    return base.convert("RGB")


def finish(img, vig=140, grain=13, size=None):
    w, h = img.size
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).ellipse([-w * 0.25, -h * 0.18, w * 1.25, h * 1.18], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(vig))
    img = Image.composite(img, Image.new("RGB", (w, h), INK), m)
    return T.grain(img, grain)


def save(img, name):
    p = name
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    img.save(p, quality=95, subsampling=0)
    return p
