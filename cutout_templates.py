#!/usr/bin/env python3
"""Fan Spor - fotoğraflı oyuncu-kesim şablonları (kit.py üzerinde).

Şablon adı: "cutout". Slide alanları:
  layout: "baslik_arka" | "isim_arka" | "portre" | "sahne" | "derbi"
  photo_keywords: oyuncu fotoğrafı (fotograflar/ içinde aranır)
  title:   dev başlık (baslik_arka: oyuncunun ARKASINDA, serif; portre: iki satır liste; sahne: tek satır)
  name:    oyuncu adı (alt yazı), club: kulüp (isim_arka / portre için küçük satır)
  accent:  vurgu rengi [r,g,b] (opsiyonel)
  derbi için: photo_a, photo_b, home_logo, away_logo, score ("1 - 1"), label ("MAÇ SONU"), title
"""
from kit import *


def _name_line(img, name, y=1238, italic=False, color=GOLD, size=62):
    d = ImageDraw.Draw(img, "RGBA")
    d.text((W // 2, y), name, font=serif(size, 500, italic), fill=color, anchor="mm")
    d.line([(W // 2 - 60, y + 52), (W // 2 + 60, y + 52)], fill=color + (170,), width=2)
    return img


def baslik_arka(s, ph, out):
    img = photo_bg(ph, blur=14, gray=0.92, bright=0.42, contrast=1.1)
    img = spot(img, (W // 2, 560), 430, (120, 118, 125), 0.55)
    img = vfade(img, 900, 1350, INK, 0.0, 0.96)
    title = s.get("title", "")
    size = 400 if len(title) <= 5 else (300 if len(title) <= 8 else 220)
    m = text_mask((W, H), (W // 2, 262), title, serif(size, 500), "mm")
    img = paint(img, m, CREAM, 0.98)
    c = fit(cut(ph), height=1010)
    img = place(img, c, W // 2 + 8, top=330, rim=(255, 255, 255), rim_k=0.30)
    img = vfade(img, 900, 1215, INK, 0.0, 1.0)
    img = _name_line(img, s.get("name", ""), italic=True, size=60)
    return finish(badge(img), grain=12)


def isim_arka(s, ph, out):
    img = photo_bg(ph, blur=34, gray=0.93, bright=0.46, contrast=1.1)
    img = spot(img, (W // 2, 640), 420, (120, 118, 125), 0.5)
    img = T.vignette(img, 150)
    word = (s.get("title") or s.get("name", "").split()[-1]).upper()
    f = T.anton(400)
    wtxt = f.getbbox(word)[2] - f.getbbox(word)[0]
    f = T.anton(max(120, min(520, int(400 * 1000 / wtxt))))
    m = text_mask((W, H), (W // 2, 400), word, f, "mm")
    img = paint(img, m, (255, 255, 255), 0.10)
    img = outline(img, m, CREAM, 3, 0.80)
    c = fit(cut(ph), width=1120)
    img = place(img, c, W // 2, bottom=1130, rim=(255, 255, 255), rim_k=0.28)
    img = vfade(img, 930, 1135, INK, 0.0, 1.0)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((W // 2, 1222), s.get("name", ""), font=serif(64, 500), fill=CREAM, anchor="mm")
    if s.get("club"):
        d.text((W // 2, 1284), " ".join(str(s["club"]).upper()), font=T.body(24, 700), fill=(214, 178, 112), anchor="mm")
    return finish(badge(img), grain=13)


def portre(s, ph, out):
    img = photo_bg(ph, blur=34, gray=0.92, bright=0.27, contrast=1.1, cy=0.2)
    img = spot(img, (W // 2, 760), 420, (120, 118, 125), 0.45)
    img = T.vignette(img, 160)
    c = fit(cut(ph), width=1060)
    img = place(img, c, W // 2 + 6, top=400, rim=(255, 255, 255), rim_k=0.22)
    img = vfade(img, 1120, 1350, (4, 6, 16), 0.0, 0.9)
    d = ImageDraw.Draw(img, "RGBA")
    t = s.get("title") or [s.get("name", ""), ""]
    if isinstance(t, str):
        t = [t, ""]
    acc = tuple(s.get("accent", (236, 196, 70)))
    d.text((W // 2, 190), t[0], font=serif(118, 500), fill=CREAM, anchor="mm")
    if len(t) > 1 and t[1]:
        d.text((W // 2, 312), t[1], font=serif(118, 500, True), fill=acc, anchor="mm")
    return finish(badge(img), grain=12)


def sahne(s, ph, out):
    img = photo_bg(ph, blur=0, cy=0.60, gray=0.55, bright=0.78, contrast=1.15)
    img = img.filter(ImageFilter.GaussianBlur(0.6))
    img = vfade(img, 0, 520, INK, 0.92, 0.0)
    img = vfade(img, 850, 1280, INK, 0.0, 0.97)
    d = ImageDraw.Draw(img, "RGBA")
    t = s.get("title", "")
    d.text((W // 2, 178), t, font=serif(176 if len(t) <= 10 else 120, 500), fill=CREAM, anchor="mm")
    img = _name_line(img, s.get("name", ""), italic=True, size=64)
    return finish(badge(img), grain=13)


def derbi(s, pa, pb, out):
    L = photo_bg(pa, blur=30, gray=0.95, bright=0.40, contrast=1.1)
    R = photo_bg(pb, blur=30, gray=0.80, bright=0.42, contrast=1.1, tint=(150, 40, 20), tint_k=0.16)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon([(W * 0.58, 0), (W, 0), (W, H), (W * 0.42, H)], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(2))
    img = T.vignette(Image.composite(R, L, mask), 150)
    img = place(img, fit(cut(pa), width=800), 385, bottom=1180, rim=(255, 255, 255), rim_k=0.28)
    img = place(img, fit(cut(pb), height=610), 800, bottom=1180, rim=(255, 140, 50), rim_k=0.4)
    img = vfade(img, 960, 1190, INK, 0.0, 1.0)
    for key, cx in (("home_logo", 190), ("away_logo", W - 190)):
        if s.get(key):
            try:
                img = logo(img, s[key], cx, 190, 150)
            except Exception as e:
                print("logo yok:", s[key], e)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((W // 2, 150), " ".join(s.get("label", "MAÇ SONU").upper()), font=T.body(26, 800), fill=GOLD, anchor="mm")
    d.text((W // 2, 300), s.get("score", "1 - 1"), font=T.anton(250), fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 1250), s.get("title", ""), font=serif(92 if len(s.get("title", "")) < 16 else 70, 500), fill=CREAM, anchor="mm")
    return finish(badge(img, y=34), grain=12)


def render(s, out, find_photo, used):
    lay = s.get("layout", "baslik_arka")
    if lay == "derbi":
        pa, pb = find_photo(s.get("photo_a"), used), find_photo(s.get("photo_b"), used)
        if not (pa and pb):
            raise FileNotFoundError(f"derbi fotoğrafı yok: {s.get('photo_a')} / {s.get('photo_b')}")
        used.update([pa, pb])
        img = derbi(s, pa, pb, out)
    else:
        ph = find_photo(s.get("photo_keywords"), used)
        if not ph:
            raise FileNotFoundError(f"oyuncu fotoğrafı yok: {s.get('photo_keywords')}")
        used.add(ph)
        img = {"baslik_arka": baslik_arka, "isim_arka": isim_arka, "portre": portre, "sahne": sahne}[lay](s, ph, out)
    img.save(out, quality=95, subsampling=0)
    return out


# ---------------- Premium yerleşimler (referans: ince serif rakamlar, dev başlık, atmosfer) ----------------

def _ai_bg(s, dark=0.55):
    """slide'da bg_prompt varsa fal.ai arka planini (yoksa None) 1080x1350 olarak dondurur."""
    if not s.get("bg_prompt"):
        return None
    import pro
    p = pro.ai_background(s["bg_prompt"], raw=True, model=s.get("bg_model"))
    return grade(cover(Image.open(p).convert("RGB"), W, H), bright=dark, contrast=1.05)


def _thin(d, xy, txt, size, fill, anchor="mm", italic=False, wght=400):
    d.text(xy, txt, font=serif(size, wght, italic), fill=fill, anchor=anchor)


def skor_dikey(s, pa, pb, out):
    """Maç sonu: solda ince serif dikey skor sütunu (armalar + 'Maç Sonu'), sağda iki oyuncu."""
    base = _ai_bg(s, 0.8) or photo_bg(pb, blur=28, gray=0.9, bright=0.36, contrast=1.1)
    img = vfade(base, 0, 380, INK, 0.55, 0.0)
    img = spot(img, (700, 520), 460, (150, 60, 40), 0.30)
    img = T.vignette(img, 150)
    sc = str(s.get("score", "1 - 1")).replace("–", "-").split("-")
    a, b = sc[0].strip(), sc[1].strip()
    img = place(img, fit(cut(pa), height=860), 660, bottom=1190, rim=(255, 255, 255), rim_k=0.12)
    img = place(img, fit(cut(pb), height=800), 930, bottom=1190, rim=(255, 140, 50), rim_k=0.18)
    # sol sütun için koyu geçiş
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    for x in range(0, 420):
        dm.line([(x, 0), (x, H)], fill=int(205 * (1 - x / 420) ** 1.5))
    img = Image.composite(Image.new("RGB", (W, H), INK), img, m)
    img = vfade(img, 980, 1230, INK, 0.0, 1.0)
    cx = 150
    for key, cy in (("home_logo", 150), ("away_logo", 1135)):
        if s.get(key):
            try: img = logo(img, s[key], cx, cy, 92)
            except Exception as e: print("logo yok:", e)
    d = ImageDraw.Draw(img, "RGBA")
    d.line([(cx, 215), (cx, 270)], fill=CREAM + (120,), width=2)
    _thin(d, (cx, 470), a, 330, CREAM)
    d.line([(cx - 38, 655), (cx + 38, 655)], fill=GOLD + (200,), width=2)
    _thin(d, (cx, 700), s.get("label", "Maç Sonu"), 38, GOLD, italic=True)
    d.line([(cx - 38, 748), (cx + 38, 748)], fill=GOLD + (200,), width=2)
    _thin(d, (cx, 920), b, 330, CREAM)
    d.line([(cx, 1050), (cx, 1085)], fill=CREAM + (120,), width=2)
    _thin(d, (W // 2, 1255), s.get("title", ""), 76 if len(s.get("title", "")) < 18 else 58, CREAM, italic=True)
    d.line([(W // 2 - 60, 1326), (W // 2 + 60, 1326)], fill=GOLD + (170,), width=2)
    return finish(badge(img), grain=12)


def dev_baslik(s, ph, out):
    """'Çöküş.' tarzı: ekran boyu dev serif başlık, altında tam boy oyuncu, spot ışık."""
    img = _ai_bg(s, 0.7) or photo_bg(ph, blur=26, gray=0.95, bright=0.34, contrast=1.15)
    img = spot(img, (W // 2, 820), 520, (200, 200, 205), 0.38)
    img = T.vignette(img, 170)
    t = s.get("title", "")
    size = 270 if len(t) <= 8 else (210 if len(t) <= 11 else 160)
    d0 = ImageDraw.Draw(img)
    while d0.textlength(t, font=serif(size, 500)) > W - 90 and size > 90:
        size -= 6
    m = text_mask((W, H), (W // 2, 195), t, serif(size, 500), "mm")
    img = paint(img, m, CREAM, 0.98)
    c = fit(cut(ph), height=1010)
    img = place(img, c, W // 2, bottom=1320, rim=(255, 255, 255), rim_k=0.15)
    img = vfade(img, 1130, 1350, INK, 0.0, 0.97)
    d = ImageDraw.Draw(img, "RGBA")
    if s.get("name"):
        d.text((W // 2, 1268), s["name"], font=serif(52, 500, True), fill=GOLD, anchor="mm")
    return finish(badge(img), grain=13)


def portre_halka(s, ph, out):
    """Lacivert atmosfer, iki satır ince serif başlık, oyuncu büyük, arkasında ince vurgu halkası."""
    acc = tuple(s.get("accent", (236, 196, 70)))
    base = _ai_bg(s, 0.75) or photo_bg(ph, blur=36, gray=0.6, bright=0.45, contrast=1.1, tint=(8, 24, 70), tint_k=0.55)
    img = vfade(base, 0, 1350, (4, 10, 34), 0.25, 0.55)
    img = spot(img, (W // 2, 700), 460, (40, 80, 170), 0.35)
    img = T.vignette(img, 160)
    ring = Image.new("L", (W, H), 0)
    ImageDraw.Draw(ring).ellipse([W // 2 - 390, 720 - 390, W // 2 + 390, 720 + 390], outline=255, width=4)
    img = paint(img, ring.filter(ImageFilter.GaussianBlur(0.8)), acc, 0.85)
    c = fit(cut(ph), width=1020)
    img = place(img, c, W // 2, top=380, rim=acc, rim_k=0.20)
    img = vfade(img, 1130, 1350, (4, 8, 24), 0.0, 0.95)
    d = ImageDraw.Draw(img, "RGBA")
    t = s.get("title") or [s.get("name", ""), ""]
    if isinstance(t, str): t = [t, ""]
    _thin(d, (W // 2, 170), t[0], 104, CREAM, wght=500)
    if len(t) > 1 and t[1]:
        _thin(d, (W // 2, 290), t[1], 104, acc, italic=True, wght=500)
    return finish(badge(img), grain=12)


def tribun(s, out, ph=None):
    """Fotografsiz tribun/taraftar karti: yapay zeka stadyum zemini (bg_prompt, kalabalik serbest), iki renk vurgu,
    dev serif baslik. Alanlar: bg_prompt, title ("15 yıl."), name (alt satir), kicker (ust kucuk satir),
    colors [[r,g,b],[r,g,b]] (birinci: zemin tonu, ikinci: vurgu)."""
    import pro
    c1, c2 = (tuple(x) for x in s.get("colors", [(120, 22, 48), (110, 185, 235)]))
    p = ph or pro.ai_background(s["bg_prompt"], raw=True, model=s.get("bg_model"), crowd=True)
    z = float(s.get("bg_zoom", 1.0))
    src = Image.open(p).convert("RGB")
    src = cover(src, int(W * z), int(H * z), cx=float(s.get("bg_x", 0.5)), cy=float(s.get("bg_y", 0.5)))
    ox, oy = int((src.width - W) * float(s.get("bg_x", 0.5))), int((src.height - H) * float(s.get("bg_y", 0.5)))
    src = src.crop((ox, oy, ox + W, oy + H)).filter(ImageFilter.GaussianBlur(float(s.get("bg_blur", 0))))
    img = grade(src, bright=0.82, contrast=1.06)
    img = vfade(img, 0, 260, INK, 0.55, 0.0)
    img = vfade(img, 560, 1350, tuple(int(v * 0.35) for v in c1), 0.0, 0.97)
    img = vfade(img, 700, 1000, INK, 0.0, 0.45)
    d = ImageDraw.Draw(img, "RGBA")
    t = s.get("title", "")
    size = 300 if len(t) <= 7 else 230
    while d.textlength(t, font=serif(size, 500)) > W - 120 and size > 100:
        size -= 6
    if s.get("kicker"):
        k = s["kicker"].upper(); kw = d.textlength(k, font=serif(34, 600)) + 70
        d.rounded_rectangle([W // 2 - kw / 2, 760, W // 2 + kw / 2, 822], 31, fill=(8, 8, 12, 190), outline=c2 + (200,), width=2)
        _thin(d, (W // 2, 791), k, 34, c2, wght=600)
    m = text_mask((W, H), (W // 2, 950), t, serif(size, 500), "mm")
    img = paint(img, m, CREAM, 0.98)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([W // 2 - 90, 1172, W // 2 - 2, 1178], fill=c1 + (255,))
    d.rectangle([W // 2 + 2, 1172, W // 2 + 90, 1178], fill=c2 + (255,))
    if s.get("name"):
        d.text((W // 2, 1248), s["name"], font=serif(54, 500, True), fill=CREAM, anchor="mm")
    return finish(badge(img), grain=12)


def mac_poster(s, out, ph=None):
    """Dikey (1080x1920) mac gunu afisi: iki kulup renginde isik, dev serif rakam/baslik, iki arma, saat.
    Oyuncu kesimi (photo_keywords) varsa dev rakamin onune yerlesir. Alanlar: big ("42"), big_sub, top, home_logo,
    away_logo, time ("20:00"), venue, colors [[ev],[dep]], cta."""
    W9, H9 = 1080, 1920
    ca, cb = (tuple(x) for x in s.get("colors", [(190, 20, 35), (0, 120, 70)]))
    img = Image.new("RGB", (W9, H9), (7, 7, 10))
    img = T.glow(img, (120, 520), 760, ca, 0.95)
    img = T.glow(img, (960, 1100), 760, cb, 0.95)
    img = T.glow(img, (W9 // 2, 760), 420, (90, 80, 70), 0.35)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(-H9, W9, 38):
        d.line([(i, 0), (i + H9 * 0.55, H9)], fill=(255, 255, 255, 6), width=10)
    img = vfade(img, 1250, 1920, INK, 0.0, 0.9)
    img = vfade(img, 260, 0, INK, 0.0, 0.6)
    d = ImageDraw.Draw(img, "RGBA")
    bold = bool(s.get("bold"))  # kullanici karari 2026-12-05: kalin Anton tercih ediliyor
    if bold:
        d.text((W9 // 2, 215), T.U(s.get("top", "")), font=T.anton(40), fill=GOLD, anchor="mm")
    else:
        _thin(d, (W9 // 2, 250), " ".join(s.get("top", "").upper()), 30, GOLD, wght=600)
    big = s.get("big", "")
    size = 820 if len(big) <= 2 else 520
    bigfont = T.anton(int(size * 0.95)) if bold else serif(size, 500)
    m = text_mask((W9, H9), (W9 // 2, 650), big, bigfont, "mm")
    if ph:
        img = paint(img, m, CREAM, 0.95)
        cc = cut(ph)
        cc = fit(cc, height=900) if cc.width / cc.height < 0.75 else fit(cc, width=680)
        img = place(img, cc, W9 // 2, bottom=1190, rim=(255, 255, 255), rim_k=0.18)
        img = vfade(img, 1040, 1190, INK, 0.0, 0.85)
        img = outline(img, m, CREAM, width=3, alpha=0.9)
    else:
        img = paint(img, m, CREAM, 0.97)
    d = ImageDraw.Draw(img, "RGBA")
    if s.get("big_sub"):
        if bold:
            d.text((W9 // 2, 1235), T.U(s["big_sub"]), font=T.anton(78), fill=CREAM, anchor="mm")
        else:
            d.text((W9 // 2, 1240), s["big_sub"], font=serif(66, 500, True), fill=CREAM, anchor="mm")
    d.line([(W9 // 2 - 70, 1315), (W9 // 2 + 70, 1315)], fill=GOLD + (200,), width=2)
    if s.get("home_logo"): img = logo(img, s["home_logo"], 250, 1465, 190)
    if s.get("away_logo"): img = logo(img, s["away_logo"], W9 - 250, 1465, 190)
    d = ImageDraw.Draw(img, "RGBA")
    if bold:
        d.text((W9 // 2, 1450), s.get("time", ""), font=T.anton(120), fill=CREAM, anchor="mm")
        d.text((W9 // 2, 1548), T.U(s.get("venue", "")), font=T.anton(30), fill=GOLD, anchor="mm")
    else:
        _thin(d, (W9 // 2, 1450), s.get("time", ""), 110, CREAM, wght=500)
        _thin(d, (W9 // 2, 1540), s.get("venue", "").upper(), 26, GOLD, wght=600)
    if s.get("cta"):
        t = T.U(s["cta"]); f = T.anton(54); tw = d.textlength(t, font=f) + 120
        d.rounded_rectangle([W9 / 2 - tw / 2, 1632, W9 / 2 + tw / 2, 1732], 50, fill=T.CORAL)
        d.text((W9 / 2, 1682), t, font=f, fill=(255, 255, 255), anchor="mm")
    img = finish(badge(img, y=110), vig=160, grain=12)
    return img


def _inter(size, wght=600):
    f = ImageFont.truetype(os.path.join(ROOT, "fonts", "Inter.ttf"), size)
    try:
        f.set_variation_by_axes([14, wght])
    except Exception:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f


def mac_sonu(s, out, ph=None):
    """Mac sonu posteri (4:5): dev kalin baslik (Anton) oyuncunun ARKASINDA, altta logolu skor bandi ve goller.
    Alanlar: big ["SERİ", "43"], label ("MAÇ SONU · SÜPER LİG"), home_logo, away_logo, score ("3-2"),
    scorers ("Barış Alper 10' 27' (P) · Deniz Gül 65'"), accent [r,g,b], tint [r,g,b], photo_keywords (ops.), bg_prompt (ops.)."""
    acc = tuple(s.get("accent", (255, 196, 40)))
    tint = tuple(s.get("tint", (150, 14, 28)))
    if ph:
        img = photo_bg(ph, blur=28, gray=0.35, bright=0.32, contrast=1.15, tint=tint, tint_k=0.22)
    else:
        img = _ai_bg(s, 0.5) or T.vgrad((W, H), (18, 6, 8), INK)
        img = grade(img, tint=tint, tint_k=0.18)
    img = T.glow(img, (W // 2, 560), 560, tint, 0.55)
    img = vfade(img, 0, 220, INK, 0.5, 0.0)
    d = ImageDraw.Draw(img, "RGBA")
    big = s.get("big", ["", ""])
    if ph:  # oyuncu varken tek satir: okunur kalsin, bas yaziya hafifce binsin
        big = [" ".join(big)]
    # 1. satir: genis, tam genislik; 2. satir: dev
    y = 150
    for i, line in enumerate(big):
        t = T.U(line)
        size = 600
        while d.textlength(t, font=T.anton(size)) > W - 90 and size > 60:
            size -= 8
        size = min(size, 230 if i == 0 and len(big) > 1 else (380 if ph else 760))
        f = T.anton(size)
        bb = d.textbbox((W // 2, y), t, font=f, anchor="mt")
        m = text_mask((W, H), (W // 2, y - (bb[1] - y)), t, f, "mt")
        img = paint(img, m, CREAM if i == 0 else acc, 0.97)
        d = ImageDraw.Draw(img, "RGBA")
        y += (bb[3] - bb[1]) + 26
    if ph:
        cc = cut(ph)
        cc = fit(cc, height=940) if cc.width / cc.height < 0.8 else fit(cc, width=820)
        img = place(img, cc, W // 2, bottom=1150, rim=acc, rim_k=0.22)
    img = vfade(img, 940, 1110, INK, 0.0, 1.0)
    d = ImageDraw.Draw(img, "RGBA")
    if s.get("label"):
        lab = " ".join(T.U(s["label"]))
        d.text((60, 82), lab, font=T.body(24, 800), fill=acc, anchor="lm")
    # --- skor bandi: ortada skor, iki yanda arma, altta iki sutun golcu ---
    cx, ys = W // 2, 1168
    d.line([(60, 1100), (W - 60, 1100)], fill=(255, 255, 255, 40), width=1)
    sc = str(s.get("score", "")).replace("–", "-").split("-")
    fsc = T.F("Oswald.ttf", 118, 700)
    if len(sc) == 2:
        d.text((cx - 48, ys), sc[0].strip(), font=fsc, fill=(255, 255, 255), anchor="rm")
        d.text((cx + 48, ys), sc[1].strip(), font=fsc, fill=(255, 255, 255), anchor="lm")
        d.rectangle([cx - 13, ys - 3, cx + 13, ys + 3], fill=(255, 255, 255, 200))
    if s.get("home_logo"): img = logo(img, s["home_logo"], cx - 260, ys, 112)
    if s.get("away_logo"): img = logo(img, s["away_logo"], cx + 260, ys, 112)
    d = ImageDraw.Draw(img, "RGBA")
    goals = s.get("goals")
    if goals:
        fn, fm = _inter(26, 600), _inter(26, 800)
        d.line([(cx, 1238), (cx, 1318)], fill=(255, 255, 255, 50), width=1)
        for side, x, anc in (("home", cx - 34, "r"), ("away", cx + 34, "l")):
            rows = goals.get(side, [])
            mw = max([d.textlength(m, font=fm) for _, m in rows] or [0])
            for i, (name, mins) in enumerate(rows):
                yy = 1256 + i * 40
                if anc == "r":  # dakika sutunu ortaya yakin, isimler ayni hizada biter
                    d.text((x, yy), mins, font=fm, fill=acc, anchor="rm")
                    d.text((x - mw - 18, yy), name, font=fn, fill=(235, 235, 240), anchor="rm")
                else:
                    d.text((x, yy), mins, font=fm, fill=acc, anchor="lm")
                    d.text((x + mw + 18, yy), name, font=fn, fill=(235, 235, 240), anchor="lm")
    elif s.get("scorers"):
        d.text((cx, 1290), s["scorers"], font=_inter(26, 600), fill=(200, 200, 208), anchor="mm")
    return finish(badge(img), vig=150, grain=11)


_old_render = render


def render(s, out, find_photo, used):
    lay = s.get("layout", "baslik_arka")
    if lay == "mac_sonu":
        ph = find_photo(s.get("photo_keywords"), used) if s.get("photo_keywords") else None
        if ph: used.add(ph)
        mac_sonu(s, out, ph).save(out, quality=95, subsampling=0)
        return out
    if lay == "mac_poster":
        ph = find_photo(s.get("photo_keywords"), used) if s.get("photo_keywords") else None
        if ph: used.add(ph)
        mac_poster(s, out, ph).save(out, quality=95, subsampling=0)
        return out
    if lay == "tribun":
        ph = find_photo(s.get("photo_keywords"), used) if s.get("photo_keywords") else None
        if ph: used.add(ph)
        tribun(s, out, ph).save(out, quality=95, subsampling=0)
        return out
    if lay in ("skor_dikey", "dev_baslik", "portre_halka"):
        if lay == "skor_dikey":
            pa, pb = find_photo(s.get("photo_a"), used), find_photo(s.get("photo_b"), used)
            if not (pa and pb):
                raise FileNotFoundError(f"fotoğraf yok: {s.get('photo_a')} / {s.get('photo_b')}")
            used.update([pa, pb]); img = skor_dikey(s, pa, pb, out)
        else:
            ph = find_photo(s.get("photo_keywords"), used)
            if not ph:
                raise FileNotFoundError(f"oyuncu fotoğrafı yok: {s.get('photo_keywords')}")
            used.add(ph); img = (dev_baslik if lay == "dev_baslik" else portre_halka)(s, ph, out)
        img.save(out, quality=95, subsampling=0)
        return out
    return _old_render(s, out, find_photo, used)
