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
