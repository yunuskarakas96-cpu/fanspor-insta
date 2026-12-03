#!/usr/bin/env python3
"""Fan Spor - profesyonel şablonlar (matchday, son dakika, istatistik)."""
import math, os, random
from PIL import ImageEnhance
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
W, H = 1080, 1350
NAVY, INK = (8, 12, 28), (4, 6, 14)
GOLD, CORAL, ELEC, WHITE = (255, 200, 61), (255, 59, 70), (47, 107, 255), (245, 247, 252)


def U(t):
    return t.replace("i", "İ").replace("ı", "I").upper()


def F(name, size, wght=None):
    f = ImageFont.truetype(os.path.join(FD, name), size)
    if wght:
        try:
            f.set_variation_by_axes([wght] if "Montserrat" in name or "Oswald" in name else [14, wght])
        except Exception:
            pass
    return f


def anton(s): return F("Anton-Regular.ttf", s)
def ital(s): return F("BarlowCondensed-ExtraBoldItalic.ttf", s)
def body(s, w=600): return F("Montserrat.ttf", s, w)


def grain(img, amount=18):
    n = Image.effect_noise(img.size, 64).convert("L")
    n = n.point(lambda v: 128 + (v - 128) * amount // 64)
    return ImageChops.overlay(img, Image.merge("RGB", (n, n, n)))


def vgrad(size, top, bot):
    w, h = size
    g = Image.new("RGB", size)
    d = ImageDraw.Draw(g)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return g


def glow(img, xy, r, color, strength=0.9):
    layer = Image.new("RGB", img.size)
    ImageDraw.Draw(layer).ellipse([xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r], fill=color)
    layer = layer.filter(ImageFilter.GaussianBlur(r * 0.55))
    return ImageChops.add(img, layer.point(lambda v: int(v * strength)))


def vignette(img, k=170):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).ellipse([-200, -150, W + 200, H + 150], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(k))
    return Image.composite(img, Image.new("RGB", img.size, INK), m)


def brand(d, y=56, chip=None, chip_col=CORAL):
    # amblem + yazı
    d.rounded_rectangle([60, y, 118, y + 58], radius=12, fill=GOLD)
    d.text((70, y + 2), "FS", font=anton(44), fill=INK)
    d.text((132, y + 2), "FAN SPOR", font=anton(46), fill=WHITE)
    if chip:
        f = body(26, 800)
        tw = d.textlength(chip, font=f)
        x = W - 60 - tw - 52
        d.rounded_rectangle([x, y + 8, W - 60, y + 52], radius=22, fill=chip_col)
        d.ellipse([x + 16, y + 24, x + 28, y + 36], fill=WHITE)
        d.text((x + 38, y + 13), chip, font=f, fill=WHITE)


def footer(d, src, page=None):
    d.line([(60, H - 118), (W - 60, H - 118)], fill=(255, 255, 255, 60), width=2)
    d.text((60, H - 96), "@fanspor.tr", font=body(30, 800), fill=WHITE)
    if src:
        d.text((60, H - 56), f"Kaynak: {src}", font=body(22, 500), fill=(160, 168, 190))
    if page:
        d.text((W - 60 - d.textlength(page, font=anton(40)), H - 100), page, font=anton(40), fill=GOLD)


def shield(img, cx, cy, size, c1, c2, txt):
    s = Image.new("RGBA", (size, int(size * 1.15)), (0, 0, 0, 0))
    sd = ImageDraw.Draw(s)
    w, h = s.size
    pts = [(0, 0), (w, 0), (w, h * 0.55), (w / 2, h), (0, h * 0.55)]
    sd.polygon(pts, fill=c1)
    sd.polygon([(w / 2, 0), (w, 0), (w, h * 0.55), (w / 2, h)], fill=c2)
    inner = Image.new("RGBA", s.size, (0, 0, 0, 0))
    ImageDraw.Draw(inner).polygon(pts, outline=(255, 255, 255, 220), width=8)
    s = Image.alpha_composite(s, inner)
    f = anton(int(size * 0.34))
    tw = sd.textlength(txt, font=f)
    ImageDraw.Draw(s).text(((w - tw) / 2, h * 0.24), txt, font=f, fill=WHITE, stroke_width=4, stroke_fill=(0, 0, 0))
    shadow = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 170), (40, 50), s)
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    img.paste(shadow, (int(cx - w / 2 - 40), int(cy - h / 2 - 30)), shadow)
    img.paste(s, (int(cx - w / 2), int(cy - h / 2)), s)


def club_logo(img, cx, cy, box, path):
    """Kullanıcının verdiği kulüp logosu (şeffaf PNG): kırpılır, kutuya sığdırılır, arkasına ışık ve gölge."""
    lg = Image.open(path).convert("RGBA")
    bb = lg.getchannel("A").getbbox()
    if bb:
        lg = lg.crop(bb)
    r = min(box / lg.width, box / lg.height)
    lg = lg.resize((max(1, int(lg.width * r)), max(1, int(lg.height * r))), Image.LANCZOS)
    w, h = lg.size
    px = [p for p in lg.getdata() if p[3] > 200]
    lum = sum(0.3 * r_ + 0.59 * g + 0.11 * b for r_, g, b, _ in px) / max(1, len(px))
    if lum < 60:  # koyu logo (örn. lacivert): koyu zeminde görünsün diye ince açık kontur
        a = lg.getchannel("A").filter(ImageFilter.MaxFilter(9))
        ring = Image.new("RGBA", lg.size, (255, 255, 255, 0)); ring.putalpha(a.point(lambda v: int(v * 0.85)))
        ring.alpha_composite(lg); lg = ring
    halo = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse([cx - box * 0.62, cy - box * 0.62, cx + box * 0.62, cy + box * 0.62],
                                 fill=(255, 255, 255, 46))
    halo = halo.filter(ImageFilter.GaussianBlur(box * 0.18))
    sh = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (40, 52), lg)
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    base = img.convert("RGBA")
    base.alpha_composite(halo)
    base.alpha_composite(sh, (int(cx - w / 2 - 40), int(cy - h / 2 - 40)))
    base.alpha_composite(lg, (int(cx - w / 2), int(cy - h / 2)))
    img.paste(base.convert("RGB"))


def photo_bg(path, darken_from=0.35):
    """Fotoğrafı 1080x1350 kırpar, alttan karartır, sıcak kırmızı-turuncu ton verir."""
    im = Image.open(path).convert("RGB")
    r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    l, t = (im.width - W) // 2, max(0, int((im.height - H) * 0.3))
    im = im.crop((l, t, l + W, t + H))
    tint = Image.new("RGB", (W, H), (60, 10, 5))
    im = Image.blend(im, tint, 0.18)
    m = Image.new("L", (W, H))
    md = ImageDraw.Draw(m)
    for y in range(H):
        k = max(0.0, (y / H - darken_from) / (1 - darken_from))
        md.line([(0, y), (W, y)], fill=int(min(1, k * 1.15) * 245))
    top = Image.new("L", (W, H))
    td = ImageDraw.Draw(top)
    for y in range(260):
        td.line([(0, y), (W, y)], fill=int((1 - y / 260) * 170))
    m = ImageChops.lighter(m, top)
    return Image.composite(Image.new("RGB", (W, H), INK), im, m)


def matchday(out, home, away, hc, ac, h_abbr, a_abbr, when, sub, src, photo=None, center="VS", chip="MAÇ GÜNÜ",
             h_logo=None, a_logo=None, ghost=""):
    img = photo_bg(photo, 0.3) if photo else vgrad((W, H), (14, 6, 10), INK)
    # takım renkleriyle diyagonal ikiye bölünmüş zemin
    left = Image.new("RGB", (W, H), hc[0]); right = Image.new("RGB", (W, H), ac[0])
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(0, 0), (W * 0.62, 0), (W * 0.38, H), (0, H)], fill=255)
    split = Image.composite(left, right, m)
    img = Image.blend(img, split, 0.25 if photo else 0.55)
    # ışık hüzmeleri
    beams = Image.new("RGB", (W, H)); bd = ImageDraw.Draw(beams)
    for x in (140, 940):
        bd.polygon([(x - 30, 0), (x + 30, 0), (x + 260, H), (x - 260, H)], fill=(70, 70, 60))
    img = ImageChops.add(img, beams.filter(ImageFilter.GaussianBlur(60)))
    img = glow(img, (W // 2, 640), 260, (120, 90, 40), 0.8)
    d = ImageDraw.Draw(img, "RGBA")
    # arkada dev boş "DERBİ" yazısı
    if ghost:
        bg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(bg).text((W / 2, 470), U(ghost), font=anton(400 if len(ghost) <= 5 else 300), fill=(255, 255, 255, 22), anchor="mm",
                                stroke_width=3, stroke_fill=(255, 255, 255, 70))
        img = Image.alpha_composite(img.convert("RGBA"), bg).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")
    if h_logo or a_logo:
        for cx, lg in ((290, h_logo), (790, a_logo)):
            if lg:
                club_logo(img, cx, 600, 250, lg)
        d = ImageDraw.Draw(img, "RGBA")
        d.text((W / 2, 610), center, font=ital(150 if center == "VS" else 130), fill=GOLD, anchor="mm",
               stroke_width=6, stroke_fill=INK)
        for cx, name in ((290, home), (790, away)):
            d.text((cx, 790), U(name), font=anton(54), fill=WHITE, anchor="mm")
    else:  # logo yoksa: sahte arma yok, alt alta iri tipografi
        d = ImageDraw.Draw(img, "RGBA")
        fn = lambda t: anton(118 if len(t) <= 9 else 100)
        d.text((W / 2, 420), U(home), font=fn(home), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=INK)
        d.text((W / 2, 610), center, font=ital(200 if center != "VS" else 150), fill=GOLD, anchor="mm",
               stroke_width=7, stroke_fill=INK)
        d.text((W / 2, 800), U(away), font=fn(away), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=INK)
    # alt bilgi bandı
    d.rounded_rectangle([60, 900, W - 60, 1060], radius=26, fill=(0, 0, 0, 150), outline=(255, 255, 255, 40), width=2)
    d.text((W / 2, 952), U(when), font=anton(66), fill=GOLD, anchor="mm")
    d.text((W / 2, 1020), sub, font=body(30, 600), fill=WHITE, anchor="mm")
    brand(d, chip=chip, chip_col=CORAL)
    img = vignette(grain(img, 22))
    d = ImageDraw.Draw(img, "RGBA"); footer(d, src)
    img.save(out, quality=97, subsampling=0, optimize=True)


def breaking(out, kicker, headline, highlight, body_txt, src, photo=None, chip="SON DAKİKA"):
    if photo:
        img = photo_bg(photo, 0.4)
    else:
        img = vgrad((W, H), (20, 18, 10), INK)
        img = glow(img, (900, 260), 380, (120, 30, 20), 0.9)
    d = ImageDraw.Draw(img, "RGBA")
    if not photo:
        for i in range(-H, W, 46):  # ince diyagonal doku
            d.line([(i, 0), (i + H, H)], fill=(255, 255, 255, 8), width=14)
    oy = 300 if photo else 0
    d.polygon([(0, 300 + oy), (W, 250 + oy), (W, 420 + oy), (0, 470 + oy)], fill=GOLD)
    d.text((70, 330 + oy), U(kicker), font=ital(110), fill=INK)
    # başlık (vurgulu kelime mercan)
    y, f = 560 + oy - (60 if photo else 0), anton(118 if not photo else 96)
    for line in headline:
        x = 60
        for word in line.split(" "):
            col = CORAL if U(word.strip(",.!?")) in highlight else WHITE
            d.text((x, y), U(word), font=f, fill=col)
            x += d.textlength(U(word) + " ", font=f)
        y += 132 if not photo else 106
    d.rectangle([60, y + 20, 200, y + 30], fill=CORAL)
    yy = y + 62
    bf = body(34, 500)
    words, cur = body_txt.split(), ""
    for w_ in words:
        if d.textlength(cur + " " + w_, font=bf) > W - 140:
            d.text((60, yy), cur.strip(), font=bf, fill=(220, 224, 235)); yy += 50; cur = ""
        cur += " " + w_
    d.text((60, yy), cur.strip(), font=bf, fill=(220, 224, 235))
    brand(d, chip=chip, chip_col=CORAL)
    img = vignette(grain(img, 26))
    d = ImageDraw.Draw(img, "RGBA"); footer(d, src)
    img.save(out, quality=97, subsampling=0, optimize=True)


def stat(out, kicker, big, unit, title, bars, src, progress=1.0):
    img = vgrad((W, H), (24, 8, 8), INK)
    img = glow(img, (250, 420), 420, (150, 30, 20), 1.0)
    img = glow(img, (900, 1100), 320, (170, 80, 10), 0.8)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, W, 54):  # ızgara
        d.line([(x, 0), (x, H)], fill=(255, 255, 255, 7))
    for y in range(0, H, 54):
        d.line([(0, y), (W, y)], fill=(255, 255, 255, 7))
    d.text((60, 190), U(kicker), font=body(30, 800), fill=GOLD)
    d.text((40, 200), big, font=anton(400), fill=WHITE)
    bw = d.textlength(big, font=anton(400))
    d.text((60 + bw + 10, 470), U(unit), font=anton(80), fill=GOLD)
    yy = 680
    for line in title:
        d.text((60, yy), U(line), font=anton(64), fill=WHITE); yy += 74
    # karşılaştırmalı çubuklar (cam kart)
    top = yy + 24
    d.rounded_rectangle([60, top, W - 60, top + 50 + 70 * len(bars)], radius=28, fill=(255, 255, 255, 16),
                        outline=(255, 255, 255, 40), width=2)
    mx = max(v for _, v, _ in bars)
    for i, (name, v, hl) in enumerate(bars):
        y = top + 30 + i * 70
        d.text((96, y), name, font=body(28, 700), fill=WHITE)
        x0, x1 = 400, W - 180
        d.rounded_rectangle([x0, y + 6, x1, y + 34], radius=14, fill=(255, 255, 255, 25))
        d.rounded_rectangle([x0, y + 6, x0 + max(28, (x1 - x0) * v / mx * progress), y + 34], radius=14, fill=(255, 140, 30) if hl else CORAL)
        d.text((W - 96, y + 20), str(v), font=anton(44), fill=WHITE, anchor="rm")
    brand(d, chip="İSTATİSTİK", chip_col=(255, 120, 20))
    img = vignette(grain(img, 18), 200)
    d = ImageDraw.Draw(img, "RGBA"); footer(d, src)
    img.save(out, quality=97, subsampling=0, optimize=True)




def cta(out, line1="Takip et", line2="Hiçbir gelişmeyi kaçırma", photo=None):
    """Son slayt: takip / kaydet çağrısı."""
    img = photo_bg(photo, 0.2) if photo else vgrad((W, H), (24, 8, 8), INK)
    img = glow(img, (W // 2, 560), 360, (150, 40, 20), 0.9)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([W / 2 - 110, 330, W / 2 + 110, 550], radius=40, fill=GOLD)
    d.text((W / 2, 440), "FS", font=anton(150), fill=INK, anchor="mm")
    d.text((W / 2, 680), U(line1), font=anton(130), fill=WHITE, anchor="mm")
    d.text((W / 2, 790), "@fanspor.tr", font=body(48, 800), fill=GOLD, anchor="mm")
    d.text((W / 2, 870), line2, font=body(34, 500), fill=(215, 220, 232), anchor="mm")
    for i, (ic, t) in enumerate((("🔔", "Bildirimleri aç"), ("🔖", "Kaydet"), ("↗", "Paylaş"))):
        x = 200 + i * 340
        d.rounded_rectangle([x - 140, 980, x + 140, 1060], radius=40, outline=(255, 255, 255, 90), width=3)
        d.text((x, 1020), t, font=body(28, 700), fill=WHITE, anchor="mm")
    brand(d, chip="FAN SPOR", chip_col=CORAL)
    img = vignette(grain(img, 22))
    img.save(out, quality=97, subsampling=0, optimize=True)


def photo_post(out, photo, line=None, kicker=None, title=None, big=None):
    """Fotoğraf odaklı gönderi (büyük medya hesapları tarzı): tam ekran gerçek maç fotoğrafı,
    hafif sinematik renk, köşede küçük logo. Yazı yok ya da en fazla tek kısa satır."""
    from PIL import ImageOps
    im = Image.open(photo).convert("RGB")
    im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(0.5, 0.4))
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im = ImageEnhance.Color(im).enhance(0.92)
    warm = Image.new("RGB", (W, H), (255, 140, 60))
    im = Image.blend(im, warm, 0.04)
    im = vignette(grain(im, 10), 120)
    if kicker or big:  # haber kartı: alttan koyulaşan zemin + sarı üst başlık + dev italik başlık
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        for i in range(720):
            sd.line([(0, H - i), (W, H - i)], fill=(8, 8, 10, int(250 * min(1, (1 - i / 720) * 1.5) ** 1.3)))
        im = Image.alpha_composite(im.convert("RGBA"), sh).convert("RGB")
        d = ImageDraw.Draw(im, "RGBA")
        fit = lambda txt, fnt, mx, start: next(sz for sz in range(start, 30, -4) if d.textlength(U(txt), font=fnt(sz)) <= mx)
        y = H - 70
        if big:
            sz = fit(big, ital, W - 90, 210)
            d.text((W / 2, y), U(big), font=ital(sz), fill=WHITE, anchor="ms"); y -= sz * 0.92
        if title:
            sz = fit(title, ital, W - 160, 112)
            d.text((W / 2, y), U(title), font=ital(sz), fill=WHITE, anchor="ms"); y -= sz * 0.95
        if kicker:
            kf = body(96, 900)
            kw = d.textlength(U(kicker), font=kf)
            if kw > W - 160:
                kf = body(int(96 * (W - 160) / kw), 900); kw = d.textlength(U(kicker), font=kf)
            y -= 34
            d.line([(W / 2 - kw / 2 - 16, y + 18), (W / 2 + kw / 2 + 16, y + 18)], fill=WHITE, width=5)
            d.line([(W / 2 - kw / 2 - 16, y + 18), (W / 2 - kw / 2 - 16, y + 4)], fill=WHITE, width=5)
            d.line([(W / 2 + kw / 2 + 16, y + 18), (W / 2 + kw / 2 + 16, y + 4)], fill=WHITE, width=5)
            d.text((W / 2, y), U(kicker), font=kf, fill=GOLD, anchor="ms")
    elif line:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        for i in range(380):
            sd.line([(0, H - i), (W, H - i)], fill=(0, 0, 0, int(190 * (1 - i / 380) ** 1.6)))
        im = Image.alpha_composite(im.convert("RGBA"), sh).convert("RGB")
        d = ImageDraw.Draw(im, "RGBA")
        d.text((W / 2, H - 120), U(line), font=anton(84), fill=WHITE, anchor="mm")
    d = ImageDraw.Draw(im, "RGBA")
    logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "marka_logo.png")
    if os.path.exists(logo_path):
        lg = Image.open(logo_path).convert("RGBA"); lg.thumbnail((120, 120))
        im.paste(lg, (48, 48), lg)
    else:  # kendi logon gelene kadar sade beyaz rozet
        d.rounded_rectangle([48, 48, 136, 136], radius=22, fill=(255, 255, 255, 235))
        d.text((92, 94), "FS", font=anton(56), fill=INK, anchor="mm")
    im.save(out, quality=97, subsampling=0, optimize=True)


def duo(out, photo_a, photo_b, label_a, label_b, top, center):
    """Tek görsel, iki oyuncu yan yana (çapraz bölünmüş). Üstte koyu bantta samimi başlık, altta skor."""
    from PIL import ImageOps
    TOP = 270
    ph = H - TOP
    pw = int(W * 0.64)
    a0 = ImageOps.fit(Image.open(photo_a).convert("RGB"), (pw, ph), Image.LANCZOS, centering=(0.5, 0.15))
    b0 = ImageOps.fit(Image.open(photo_b).convert("RGB"), (pw, ph), Image.LANCZOS, centering=(0.5, 0.15))
    a0, b0 = (x.filter(ImageFilter.UnsharpMask(2, 60, 2)) for x in (a0, b0))
    a = Image.new("RGB", (W, H), INK); a.paste(a0, (0, TOP))
    b = Image.new("RGB", (W, H), INK); b.paste(b0, (W - pw, TOP))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(0, 0), (W * 0.57, 0), (W * 0.43, H), (0, H)], fill=255)
    img = Image.composite(a, b, m)
    img = ImageEnhance.Contrast(img).enhance(1.06)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rectangle([0, 0, W, TOP], fill=(12, 10, 12, 255))
    for i in range(90):
        sd.line([(0, TOP + i), (W, TOP + i)], fill=(12, 10, 12, int(255 * (1 - i / 90))))
    for i in range(460):
        sd.line([(0, H - i), (W, H - i)], fill=(0, 0, 0, int(230 * (1 - i / 460) ** 1.4)))
    img = Image.alpha_composite(img.convert("RGBA"), sh).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")
    d.line([(W * 0.57 - (W * 0.14) * TOP / H, TOP), (W * 0.43, H)], fill=WHITE, width=8)
    img = vignette(grain(img, 10), 100)
    d = ImageDraw.Draw(img, "RGBA")
    sz = next(s for s in range(140, 40, -4) if d.textlength(U(top), font=ital(s)) <= W - 120)
    d.text((W / 2, 175), U(top), font=ital(sz), fill=WHITE, anchor="mm")
    d.rectangle([W / 2 - 90, 228, W / 2 + 90, 236], fill=GOLD)
    d.text((W / 2, H - 250), center, font=ital(190), fill=GOLD, anchor="mm", stroke_width=7, stroke_fill=INK)
    for x, lab in ((W * 0.24, label_a), (W * 0.76, label_b)):
        d.text((x, H - 95), U(lab), font=ital(70), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=INK)
    d.rounded_rectangle([44, 40, 116, 112], radius=18, fill=(255, 255, 255, 235))
    d.text((80, 77), "FS", font=anton(46), fill=INK, anchor="mm")
    img.save(out, quality=97, subsampling=0, optimize=True)


def _pitch(img, alpha=26):
    """Koddan çizilmiş, çok silik saha çizgileri (dokuyu verir, AI gerekmez)."""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    c = (255, 255, 255, alpha)
    cx, cy = W // 2, int(H * 0.47)
    d.line([(0, cy), (W, cy)], fill=c, width=4)
    d.ellipse([cx - 330, cy - 330, cx + 330, cy + 330], outline=c, width=4)
    d.rectangle([cx - 420, -10, cx + 420, 250], outline=c, width=4)
    d.rectangle([cx - 420, H - 150, cx + 420, H + 10], outline=c, width=4)
    base = img.convert("RGBA"); base.alpha_composite(lay)
    return base.convert("RGB")


def hero(out, big_a, big_b=None, label_a="", label_b="", punch="", punch_hl=(), meta="", chip=None,
         win="b"):
    """Fotoğrafsız gönderiler için: tek dev odak (skor ya da rakam) + en fazla 3-4 kelimelik vuruş."""
    img = Image.new("RGB", (W, H), (10, 6, 9))
    img = glow(img, (W // 2, int(H * 0.44)), 520, (150, 18, 24), 0.85)
    img = glow(img, (W // 2, int(H * 0.44)), 260, (255, 90, 30), 0.25)
    img = _pitch(img)
    img = vignette(img, 150)
    d = ImageDraw.Draw(img, "RGBA")
    brand(d, chip=chip)

    cy = int(H * 0.44)
    if big_b is None:  # tek dev rakam
        f = ital(640)
        tw = d.textlength(big_a, font=f)
        d.text(((W - tw) / 2 + 8, cy + 14), big_a, font=f, fill=(0, 0, 0, 140), anchor="lm")
        d.text(((W - tw) / 2, cy), big_a, font=f, fill=GOLD, anchor="lm")
    else:  # skor: A - B, kazanan taraf kırmızı/beyaz parlak, diğeri soluk
        f = ital(500)
        col_a = WHITE if win == "a" else (150, 142, 150)
        col_b = WHITE if win == "b" else (150, 142, 150)
        gap = 150
        d.text((W / 2 - gap / 2, cy), big_a, font=f, fill=col_a, anchor="rm")
        d.text((W / 2 + gap / 2, cy), big_b, font=f, fill=col_b, anchor="lm")
        d.rounded_rectangle([W / 2 - 34, cy - 12, W / 2 + 34, cy + 12], 8, fill=CORAL)
        fl = anton(46)
        wa, wb = d.textlength(big_a, font=f), d.textlength(big_b, font=f)
        d.text((W / 2 - gap / 2 - wa / 2, cy - 290), U(label_a), font=fl, fill=col_a, anchor="mm")
        d.text((W / 2 + gap / 2 + wb / 2, cy - 290), U(label_b), font=fl, fill=col_b, anchor="mm")

    # vuruş cümlesi: ortalı, vurgulu kelime altın
    if punch:
        fp = anton(118)
        words = U(punch).split()
        hl = {U(w) for w in punch_hl}
        sp = d.textlength(" ", font=fp)
        total = sum(d.textlength(w, font=fp) for w in words) + sp * (len(words) - 1)
        x, y = (W - total) / 2, int(H * 0.73)
        for w in words:
            d.text((x, y), w, font=fp, fill=GOLD if w in hl else WHITE, anchor="lm")
            x += d.textlength(w, font=fp) + sp
    if meta:
        fm = body(30, 700)
        d.text((W / 2, int(H * 0.81)), U(meta), font=fm, fill=(200, 190, 196), anchor="mm")
    d.text((W / 2, H - 70), "@fanspor.tr", font=body(28, 800), fill=(235, 235, 240), anchor="mm")
    img = grain(img, 14)
    img.save(out, quality=95, subsampling=0)
    return out
