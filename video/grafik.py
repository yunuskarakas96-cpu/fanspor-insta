"""Fan Spor istatistik grafikleri (koyu zemin + neon).

Senaryoda bir karede "grafik" anahtarı varsa fotoğraf yerine bu sahne çizilir:
  {"tip": "halka", "deger": 18, "max": 25, "ondalik": 0, "onek": "", "sonek": "",
   "kicker": "İLK 3 SEZON", "baslik": "ARDA GÜLER", "alt_baslik": "GOL", "etiket": "112 MAÇTA"}
  {"tip": "kiyas", "kicker": "İLK 3 SEZON", "baslik": "GOL + ASİST",
   "satirlar": [{"ad": "VINICIUS", "deger": 30, "not": "118 MAÇ"}, {"ad": "ARDA", "deger": 43, "not": "112 MAÇ"}],
   "rozet": "+13"}
Halka/çubuk ~1.1 sn'de dolar (yay etkili), sayı onunla birlikte sayar, bitişte parlama vuruşu olur.
Şekiller cairo ile kenar yumuşatmalı çizilir; parlamalar çeyrek boyutta bulanıklaştırılır.
"""
import math
import numpy as np
import cv2
import cairocffi as cairo
from PIL import Image, ImageDraw
from render import W, H, ANTON, OSWALD, TURUNCU, BEYAZ, font, ease_out, ease_back, yazi, yazi_genislik

# Yayın paleti (16 Aralık 2026): koyu lacivert zemin, buz mavisi vurgu, beyaz rakam
SARI = (64, 214, 255)          # vurgu (kicker, alt başlık, etiket kutusu) - buz mavisi
PARLAMA = (40, 150, 255)       # rakam parlaması
ZEMIN_RENK = (8, 12, 22)
G1 = (0.10, 0.42, 1.00)        # gradyan başı (kobalt)
G2 = (0.30, 0.88, 1.00)        # gradyan sonu (buz mavisi)
DOLUM = 0.8  # sn


def _zemin():
    """Koyu dokulu zemin: dikey şeritler + vinyet + yatay tarama çizgisi. Bir kez çizilir."""
    z = np.full((H, W, 3), ZEMIN_RENK, np.float32)
    for x in range(0, W, 120):  # hafif dikey şeritler
        z[:, x:x + 60] += 5
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.55 * np.clip(np.hypot((xx - W / 2) / (W * 0.75), (yy - H * 0.45) / (H * 0.6)), 0, 1) ** 2
    z *= v[..., None]
    # merkezde sıcak ışık
    z += (np.exp(-(((xx - W / 2) / 520) ** 2 + ((yy - 820) / 520) ** 2)) * 22)[..., None] * np.array([0.25, 0.55, 1.0])
    return np.clip(z, 0, 255).astype(np.uint8)


ZEMIN = None


def _yuzey():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    return s, cairo.Context(s)


def _np(s):
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)
    bgra = a.astype(np.float32)
    alfa = bgra[..., 3:4] / 255.0
    rgb = bgra[..., [2, 1, 0]]  # premultiplied
    return rgb, alfa


def _bindir(f, rgb, alfa):
    return f * (1 - alfa) + rgb


def _parlama(f, rgb, guc):
    k = cv2.resize(rgb, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    k = cv2.GaussianBlur(k, (0, 0), 9)
    k = cv2.resize(k, (W, H), interpolation=cv2.INTER_LINEAR)
    return f + k * guc


def _sayi(deger, p, ondalik):
    v = deger * p
    if ondalik:
        return f"{v:.{ondalik}f}".replace(".", ",")
    return str(int(round(v)))


def _metin(f, k, u, cizimler):
    im = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).convert("RGBA")
    dr = ImageDraw.Draw(im, "RGBA")
    for c in cizimler:
        c(dr, im)
    return np.asarray(im.convert("RGB")).astype(np.float32)


def _ust(dr, k, u):
    a = ease_out(u / 0.35)
    y = 250 - 40 * (1 - a)
    if k.get("kicker"):
        f = font(OSWALD, 40)
        tw = yazi_genislik(dr, k["kicker"], f)
        x = W / 2 - (tw + 40) / 2
        dr.rectangle((x, y - 13, x + 26, y + 13), fill=SARI + (int(255 * a),))
        dr.rectangle((x + 7, y - 6, x + 19, y + 6), fill=ZEMIN_RENK + (int(255 * a),))
        yazi(dr, (x + 40 + tw / 2, y), k["kicker"], f, SARI + (int(255 * a),))
    if k.get("baslik"):
        f = font(ANTON, 150)
        bw = yazi_genislik(dr, k["baslik"], f)
        if bw > W - 240:
            f = font(ANTON, int(150 * (W - 240) / bw))
        yazi(dr, (W / 2, y + 115), k["baslik"], f, BEYAZ + (int(255 * a),))
    if k.get("alt_baslik"):
        a2 = ease_out((u - 0.12) / 0.35)
        yazi(dr, (W / 2, y + 255), k["alt_baslik"], font(ANTON, 72), SARI + (int(255 * max(0, a2)),))


def halka(k, u):
    global ZEMIN
    if ZEMIN is None:
        ZEMIN = _zemin()
    f = ZEMIN.astype(np.float32)
    cx, cy, R, kal = W / 2, 930, 320, 34
    p = ease_out(min(1.0, max(0.0, (u - 0.05) / DOLUM)))
    oran = min(1.0, k["deger"] / k.get("max", k["deger"])) * p
    gir = ease_back(min(1.0, u / 0.4))
    s, c = _yuzey()
    # tarama çizgisi
    sw = min(1.0, u / 0.5)
    c.set_source_rgba(1, 1, 1, 0.25)
    c.set_line_width(2)
    c.move_to(W / 2 - W / 2 * sw, cy); c.line_to(W / 2 + W / 2 * sw, cy); c.stroke()
    # iz
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(kal)
    c.set_source_rgba(1, 1, 1, 0.08 * gir)
    c.arc(cx, cy, R * (0.85 + 0.15 * gir), 0, 2 * math.pi); c.stroke()
    bas = -math.pi / 2
    if oran > 0.002:
        g = cairo.LinearGradient(cx - R, cy + R, cx + R, cy - R)
        g.add_color_stop_rgb(0, *G1)
        g.add_color_stop_rgb(1, *G2)
        c.set_source(g)
        c.arc(cx, cy, R, bas, bas + 2 * math.pi * oran); c.stroke()
        # uçtaki nokta
        ux, uy = cx + R * math.cos(bas + 2 * math.pi * oran), cy + R * math.sin(bas + 2 * math.pi * oran)
        c.set_source_rgb(1, 1, 1); c.arc(ux, uy, 13, 0, 2 * math.pi); c.fill()
    rgb, al = _np(s)
    vurus = max(0.0, 1 - abs(u - 0.05 - DOLUM) / 0.25) if p > 0.95 else 0.0
    f = _parlama(f, rgb, 1.3 + 1.6 * vurus)
    f = _bindir(f, rgb, al)

    def yazilar(dr, im):
        _ust(dr, k, u)
        olcek = 1.0 + 0.07 * vurus
        sayi = k.get("onek", "") + _sayi(k["deger"], p, k.get("ondalik", 0)) + k.get("sonek", "")
        boy = int(250 * olcek * (0.9 + 0.1 * gir))
        katman = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d2 = ImageDraw.Draw(katman)
        yazi(d2, (cx, cy), sayi, font(ANTON, boy), (255, 255, 255, int(255 * min(1, u / 0.2))))
        gl = katman.resize((W // 4, H // 4)).filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(6))
        gl = gl.resize(im.size)
        arr = np.asarray(gl).astype(np.float32)
        arr[..., :3] = np.array(PARLAMA, np.float32)
        arr[..., 3] *= 0.9 + 0.6 * vurus
        im.alpha_composite(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)))
        im.alpha_composite(katman)
        if k.get("etiket") and p > 0.6:
            a = ease_back((p - 0.6) / 0.4)
            fe = font(ANTON, 56)
            w = yazi_genislik(dr, k["etiket"], fe)
            y = cy + R + 90 + 30 * (1 - a)
            dr.rounded_rectangle((W / 2 - w / 2 - 28, y - 44, W / 2 + w / 2 + 28, y + 44), 12,
                                 fill=SARI + (int(255 * min(1, a)),))
            yazi(dr, (W / 2, y), k["etiket"], fe, ZEMIN_RENK + (int(255 * min(1, a)),))
    return _metin(f, k, u, [yazilar])


def kiyas(k, u):
    global ZEMIN
    if ZEMIN is None:
        ZEMIN = _zemin()
    f = ZEMIN.astype(np.float32)
    sat = k["satirlar"]
    mx = max(r["deger"] for r in sat)
    kazanan = max(range(len(sat)), key=lambda i: sat[i]["deger"])
    x0, x1 = 140, W - 140
    n = len(sat)
    bas, ara = (760, 300) if n <= 2 else (620, min(260, 700 // (n - 1)))
    ys = [bas + i * ara for i in range(n)]
    s, c = _yuzey()
    ps = []
    for i, r in enumerate(sat):
        p = ease_out(min(1.0, max(0.0, (u - 0.1 - 0.1 * i) / DOLUM)))
        ps.append(p)
        y = ys[i]
        c.set_source_rgba(1, 1, 1, 0.07)
        c.rectangle(x0, y, x1 - x0, 70); c.fill()
        w = (x1 - x0) * r["deger"] / mx * p
        if w > 1:
            if i == kazanan:
                g = cairo.LinearGradient(x0, 0, x1, 0)
                g.add_color_stop_rgb(0, *G1); g.add_color_stop_rgb(1, *G2)
                c.set_source(g)
            else:
                c.set_source_rgba(0.42, 0.47, 0.56, 1)
            c.rectangle(x0, y, w, 70); c.fill()
    rgb, al = _np(s)
    bitis = 0.1 + 0.1 * (len(sat) - 1) + DOLUM
    vurus = max(0.0, 1 - abs(u - bitis) / 0.25) if u > bitis - 0.25 else 0.0
    f = _parlama(f, rgb, 0.8 + 1.4 * vurus)
    f = _bindir(f, rgb, al)

    def yazilar(dr, im):
        _ust(dr, k, u)
        for i, r in enumerate(sat):
            y = ys[i]
            a = ease_out(min(1, max(0, (u - 0.1 - 0.12 * i) / 0.3)))
            dr.text((x0, y - 24), r["ad"], font=font(ANTON, 66), fill=BEYAZ + (int(255 * a),), anchor="ls")
            if r.get("not"):
                dr.text((x1, y - 24), r["not"], font=font(OSWALD, 40), fill=(170, 170, 175, int(255 * a)), anchor="rs")
            w = (x1 - x0) * r["deger"] / mx * ps[i]
            sayi = _sayi(r["deger"], ps[i], 0)
            renk = (20, 20, 20) if i == kazanan else (20, 20, 20)
            if w > 160:
                dr.text((x0 + w - 24, y + 37), sayi, font=font(ANTON, 60), fill=renk + (255,), anchor="rm")
        if k.get("rozet") and u > bitis - 0.05 and len(sat) <= 3:
            a = ease_back((u - bitis + 0.05) / 0.35)
            fr = font(ANTON, int(110 * min(1.15, a)))
            y = ys[-1] + 230
            w = yazi_genislik(dr, k["rozet"], fr)
            dr.rounded_rectangle((W / 2 - w / 2 - 36, y - 70, W / 2 + w / 2 + 36, y + 70), 18,
                                 fill=SARI + (int(255 * min(1, a)),))
            yazi(dr, (W / 2, y), k["rozet"], fr, ZEMIN_RENK + (int(255 * min(1, a)),))
    return _metin(f, k, u, [yazilar])


def ciz(k, u):
    g = k["grafik"]
    g2 = dict(g)
    f = halka(g2, u) if g["tip"] == "halka" else kiyas(g2, u)
    return np.clip(f, 0, 255).astype(np.uint8)


def bitis_zamani(g):
    if g["tip"] == "halka":
        return 0.05 + DOLUM
    return 0.1 + 0.1 * (len(g["satirlar"]) - 1) + DOLUM
