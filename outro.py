#!/usr/bin/env python3
"""Hook tarzı kapanış: reels için animasyonlu (3 sn), carousel için tek kare.
Merak uyandıran başlık + Instagram tarzı profil kartı + 'Takip et' / 'Profili ziyaret et' butonları.
Reels'te imleç 'Takip et'e dokunur, buton 'Takip ediliyor ✓' olur, ok alttaki kullanıcı adına işaret eder."""
import math, random
from PIL import Image, ImageDraw
import pro_templates as T

HOOKS = [
    ("BU DAHA", "BAŞLANGIÇ"),
    ("SIRADAKİ BOMBA", "YOLDA"),
    ("YARIN DAHA", "BÜYÜĞÜ VAR"),
    ("BİR SONRAKİNİ", "KAÇIRMA"),
    ("GERÇEKLER", "BURADA ÇIKIYOR"),
    ("GÜNDEMİ", "İLK SEN ÖĞREN"),
]
SUBS = [
    "Futbolun nabzı her gün burada atıyor",
    "Her gün 3 yeni gelişme, sıfır gereksiz detay",
    "Maç, transfer, istatistik: hepsi tek yerde",
]
GREY = (190, 196, 210)


def pick(seed, hook=None):
    r = random.Random(seed)
    if hook:
        a, _, b = hook.partition("|")
        h = (T.U(a.strip()), T.U(b.strip()))
    else:
        h = r.choice(HOOKS)
    return h, r.choice(SUBS)


def ease_out(t):
    return 1 - (1 - min(max(t, 0), 1)) ** 3


def background(w, h):
    img = T.vgrad((w, h), (40, 8, 8), T.INK)
    img = T.glow(img, (w // 2, int(h * 0.30)), int(w * 0.45), (170, 40, 20), 0.9)
    img = T.glow(img, (w // 2, int(h * 0.62)), int(w * 0.40), (120, 30, 10), 0.6)
    return T.vignette(T.grain(img, 20))


def check(d, cx, cy, s, col, width=7):
    d.line([(cx - s, cy), (cx - s * 0.3, cy + s * 0.7), (cx + s, cy - s * 0.7)], fill=col, width=width, joint="curve")


def profile_card(img, cx, top, e=1.0, followed=False, press=0.0, glow_amt=0.0):
    """Instagram tarzı profil kartı. e: giriş animasyonu (0-1)."""
    if e <= 0.01:
        return (cx - 450 + 50 + 200, top + 270 + 52)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    btn = _card(layer, cx, top + (1 - e) * 160, followed, press, glow_amt)
    if e < 1:
        al = layer.getchannel("A").point(lambda v: int(v * e))
        layer.putalpha(al)
    base = img.convert("RGBA")
    base.alpha_composite(layer)
    img.paste(base.convert("RGB"))
    return btn


def _card(img, cx, top, followed, press, glow_amt, e=1.0):
    d = ImageDraw.Draw(img, "RGBA")
    cw, ch = 900, 430
    y = top
    a = int(255 * e)
    x0 = cx - cw / 2
    d.rounded_rectangle([x0, y, x0 + cw, y + ch], radius=44, fill=(14, 14, 18, int(225 * e)),
                        outline=(255, 255, 255, int(40 * e)), width=2)
    # avatar + hikaye halkası
    ax, ay, ar = x0 + 130, y + 125, 78
    for i in range(10):
        col = tuple(int(T.GOLD[j] + (T.CORAL[j] - T.GOLD[j]) * i / 9) for j in range(3))
        d.arc([ax - ar - 10, ay - ar - 10, ax + ar + 10, ay + ar + 10], 200 + i * 36, 236 + i * 36,
              fill=col + (a,), width=9)
    d.ellipse([ax - ar, ay - ar, ax + ar, ay + ar], fill=T.GOLD + (a,))
    d.text((ax, ay + 4), "FS", font=T.anton(78), fill=T.INK + (a,), anchor="mm")
    d.text((x0 + 250, y + 92), "Fan Spor", font=T.body(50, 800), fill=(255, 255, 255, a), anchor="lm")
    d.text((x0 + 250, y + 150), "@fanspor.tr  ·  Futbol medyası", font=T.body(30, 500), fill=GREY + (a,), anchor="lm")
    # butonlar
    by = y + 270
    bw1, bh = 400, 104
    s = 1 - 0.06 * press
    bx1 = x0 + 50
    c1 = (bx1 + bw1 / 2, by + bh / 2)
    r1 = [c1[0] - bw1 / 2 * s, c1[1] - bh / 2 * s, c1[0] + bw1 / 2 * s, c1[1] + bh / 2 * s]
    if glow_amt > 0 and not followed:
        g = int(18 * glow_amt)
        d.rounded_rectangle([r1[0] - g, r1[1] - g, r1[2] + g, r1[3] + g], radius=30 + g,
                            fill=T.CORAL + (int(70 * glow_amt * e),))
    if followed:
        d.rounded_rectangle(r1, radius=26, fill=(52, 52, 60, a))
        d.text((c1[0] + 24, c1[1]), "Takip ediliyor", font=T.body(34, 800), fill=(255, 255, 255, a), anchor="mm")
        check(d, r1[0] + 40, c1[1], 13, (255, 255, 255, a), 6)
    else:
        d.rounded_rectangle(r1, radius=26, fill=T.CORAL + (a,))
        d.text(c1, "Takip et  +", font=T.body(38, 800), fill=(255, 255, 255, a), anchor="mm")
    bx2 = bx1 + bw1 + 20
    d.rounded_rectangle([bx2, by, x0 + cw - 50, by + bh], radius=26, outline=(255, 255, 255, int(150 * e)),
                        width=3, fill=(255, 255, 255, int(14 * e)))
    d.text(((bx2 + x0 + cw - 50) / 2, by + bh / 2), "Profili ziyaret et", font=T.body(32, 700),
           fill=(255, 255, 255, a), anchor="mm")
    return c1


def headline(d, w, y, hook, sub, t=1.0, big=150):
    s = 1.3 - 0.3 * ease_out(t * 2.5)
    a = int(255 * ease_out(t * 3))
    size = int(big * s)
    d.text((w / 2, y), hook[0], font=T.anton(size), fill=(255, 255, 255, a), anchor="mm",
           stroke_width=5, stroke_fill=(0, 0, 0, a))
    d.text((w / 2, y + size * 1.05), hook[1], font=T.anton(size), fill=T.GOLD + (a,), anchor="mm",
           stroke_width=5, stroke_fill=(0, 0, 0, a))
    wipe = ease_out((t - 0.3) * 3)
    yl = y + size * 1.05 + size * 0.62
    if wipe > 0:
        d.rectangle([w / 2 - 260, yl, w / 2 - 260 + 520 * wipe, yl + 14], fill=T.CORAL)
    sa = int(255 * ease_out((t - 0.35) * 3))
    d.text((w / 2, yl + 70), sub, font=T.body(38, 600), fill=(225, 228, 238, sa), anchor="mm")


def arrow(d, x, y, bounce, a=255):
    """Aşağı-sola işaret eden ok (Reels'te kullanıcı adı sol altta)."""
    ox, oy = x - bounce * 0.6, y + bounce
    d.line([(ox + 150, oy - 150), (ox, oy)], fill=T.GOLD + (a,), width=14)
    d.polygon([(ox - 14, oy + 14), (ox + 70, oy + 6), (ox + 6, oy - 70)], fill=T.GOLD + (a,))


def reel_frames(seed, hook=None, w=1080, h=1920, fps=30, secs=3.2):
    hk, sub = pick(seed, hook)
    base = background(w, h)
    n = int(secs * fps)
    tap_at, tap_dur = int(1.55 * fps), int(0.25 * fps)
    for k in range(n):
        f = base.copy()
        d = ImageDraw.Draw(f, "RGBA")
        sec = k / fps
        headline(d, w, 380, hk, sub, t=sec / 0.9)
        e = ease_out((sec - 0.45) / 0.45)
        followed = k >= tap_at + tap_dur // 2
        press = math.sin(math.pi * (k - tap_at) / tap_dur) if tap_at <= k < tap_at + tap_dur else 0
        pulse = 0.5 + 0.5 * math.sin(sec * 2 * math.pi * 1.6) if k < tap_at else 0
        btn = profile_card(f, w / 2, 860, e, followed, press, pulse * e)
        d = ImageDraw.Draw(f, "RGBA")
        # imleç: sağ alttan butona gelir, dokunur, dalga yayılır
        if 0.95 <= sec:
            m = ease_out((sec - 0.95) / 0.55)
            cx = btn[0] + 260 * (1 - m) + 40
            cy = btn[1] + 330 * (1 - m) + 30
            r = 34 * (1 - 0.25 * press)
            fade = 1 - ease_out((sec - 2.3) / 0.4)
            if fade > 0:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, int(200 * fade)),
                          outline=(0, 0, 0, int(120 * fade)), width=3)
        if k >= tap_at:
            rt = (k - tap_at) / (0.5 * fps)
            if rt < 1:
                rr = 40 + 160 * ease_out(rt)
                d.ellipse([btn[0] - rr, btn[1] - rr, btn[0] + rr, btn[1] + rr],
                          outline=(255, 255, 255, int(200 * (1 - rt))), width=6)
        # alt yönlendirme
        ta = ease_out((sec - 1.9) / 0.4)
        if ta > 0:
            a = int(255 * ta)
            d.text((w / 2 + 40, 1420), "Kullanıcı adına dokun", font=T.body(40, 800), fill=(255, 255, 255, a), anchor="mm")
            d.text((w / 2 + 40, 1475), "her gün ilk sen haberdar ol", font=T.body(32, 500), fill=GREY + (a,), anchor="mm")
            arrow(d, 150, 1600, 18 * abs(math.sin(sec * math.pi * 2.2)), a)
        yield f


def static(out, seed, hook=None, photo=None):
    """Carousel son slaytı (1080x1350)."""
    w, h = T.W, T.H
    hk, sub = pick(seed, hook)
    img = T.photo_bg(photo, 0.2) if photo else background(w, h)
    d = ImageDraw.Draw(img, "RGBA")
    headline(d, w, 300, hk, sub, t=1.0, big=128)
    profile_card(img, w / 2, 700, 1.0, False, 0, 1.0)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((w / 2, 1215), "Kaydet  ·  Paylaş  ·  Bildirimleri aç", font=T.body(32, 700), fill=GREY, anchor="mm")
    T.brand(d)
    img.save(out, quality=97, subsampling=0, optimize=True)
