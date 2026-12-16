"""Fotoğraf tabanlı hızlı kurgu (B/R tarzı): oyuncu kesimi + bulanık derinlik zemini,
arkada dev sayaçlar, zoom geçişler, müzik ve efektler.

python video/kurgu.py video/projeler/<proje> [--onizleme 1,5,9]
Gerekenler: senaryo.json ("tarz": "foto", "kareler"), ses.mp3, zamanlama.json, foto/ klasörü.
İsteğe bağlı: muzik.mp3, video/sfx/*.mp3
"""
import json, math, os, subprocess, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import (W, H, FPS, KOK, ANTON, OSWALD, TURUNCU, BEYAZ, KIRMIZI, font, tr_buyuk, ease_out, ease_back,
                    Zaman, altyazi_parcalari, yazi, yazi_genislik, yuvarlak)

sys.path.insert(0, KOK)
SR = 44100


# ---------------- hazırlık ----------------
def kesim_al(proje, foto):
    os.makedirs(os.path.join(proje, "kesim"), exist_ok=True)
    yol = os.path.join(proje, "kesim", os.path.splitext(foto)[0] + ".png")
    if not os.path.exists(yol):
        import kit
        im = Image.open(os.path.join(proje, "foto", foto))
        kit.matte(im).save(yol)
        print("kesim:", foto)
    im = Image.open(yol).convert("RGBA")
    bb = im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
    return im.crop(bb) if bb else im


def cover(im, w, h, ox=0.5):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x, y = int((im.width - w) * ox), (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


class KlipOkuyucu:
    """Bir video klibini sırayla kare kare okur (sesi kullanılmaz). Geri sarınca yeniden açar."""

    def __init__(self, yol, bas):
        self.yol, self.bas = yol, bas
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", yol], capture_output=True, text=True).stdout.strip().split(",")
        sw, sh = int(r[0]), int(r[1])
        # siyah kenar (letterbox) varsa kırp: aksi halde sahne geçişlerinde ekran kararıyor
        cd = subprocess.run(["ffmpeg", "-v", "info", "-ss", f"{bas:.2f}", "-i", yol, "-t", "3", "-vf",
                             "cropdetect=24:2:0", "-f", "null", "-"], capture_output=True, text=True).stderr
        import re
        cr = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", cd)
        self.kirp = ""
        if cr:
            cw, ch, cx, cy = map(int, max(set(cr), key=cr.count))
            if (cw < sw - 8 or ch < sh - 8) and cw > sw * 0.6 and ch > sh * 0.6:
                self.kirp = f"crop={cw}:{ch}:{cx}:{cy},"
                sw, sh = cw, ch
        self.w = W
        self.h = int(round(sh * W / sw / 2) * 2)
        self.p, self.i, self.son = None, -1, None

    def _ac(self):
        if self.p:
            self.p.kill()
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{self.bas:.2f}", "-i", self.yol, "-an",
                                   "-vf", f"{self.kirp}fps={FPS},scale={self.w}:{self.h}", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                   "-"], stdout=subprocess.PIPE)
        self.i = -1

    def kare(self, u):
        hedef = int(u * FPS)
        if self.p is None or hedef < self.i:
            self._ac()
        while self.i < hedef:
            b = self.p.stdout.read(self.w * self.h * 3)
            if len(b) < self.w * self.h * 3:
                break  # klip bitti: son kare donar
            self.son = np.frombuffer(b, np.uint8).reshape(self.h, self.w, 3)
            self.i += 1
        return self.son


def video_zemin(kh, u):
    """Video karesi: arkada bulanık kopya, ortada klibin kendisi (tam genişlik)."""
    v = kh["video"].kare(u)
    if v is None:
        return np.zeros((H, W, 3), np.uint8)
    s = 1.0 + 0.05 * max(0.0, 1 - u / 0.25)
    kucuk = cv2.resize(v, (W // 6, max(2, int(v.shape[0] * W / v.shape[1] / 6))))
    bg = cv2.resize(cv2.GaussianBlur(kucuk, (0, 0), 5), (W, int(H)), interpolation=cv2.INTER_LINEAR)
    bg = (bg.astype(np.float32) * 0.6).astype(np.uint8)
    z = max(1.0, 1150 / v.shape[0]) * s  # yatay klipler: en az 1000 px yükseklik, yanlar kırpılır
    fg = cv2.resize(v, (int(W * z), int(v.shape[0] * z)))
    fh, fw = fg.shape[:2]
    x0 = (fw - W) // 2
    fg = fg[:, x0:x0 + W]
    y = 900 - fh // 2
    y0, y1 = max(0, y), min(H, y + fh)
    bg[y0:y1] = fg[y0 - y:y1 - y]
    return bg


def kare_hazirla(proje, k):
    if k.get("grafik"):
        return {"grafik": True, "kes": None}
    if k.get("video"):
        return {"video": KlipOkuyucu(os.path.join(proje, "klip", k["video"]), k.get("bas", 0.0)), "kes": None,
                "keskin": True}
    foto = Image.open(os.path.join(proje, "foto", k["foto"])).convert("RGB")
    BW, BH = int(W * 1.16), int(H * 1.16)
    zemin = cover(foto, BW, BH, k.get("odak_x", 0.5))
    keskin = not k.get("kesim") and not k.get("sadece_zemin")
    if keskin:  # yatay/aksiyon fotoğrafı: net, hafif karartılmış
        z = np.asarray(zemin).astype(np.float32) * 0.78
    else:  # derinlik zemini: bulanık + koyu
        kucuk = zemin.resize((BW // 4, BH // 4))
        z = np.asarray(kucuk.filter(ImageFilter.GaussianBlur(9))).astype(np.float32)
        z = cv2.resize(z, (BW, BH)) * 0.40
    yy = np.linspace(0, 1, BH)[:, None, None]
    z *= (1 - 0.55 * np.clip((yy - 0.62) / 0.38, 0, 1))  # alt kısım koyu: altyazı okunsun
    z *= (1 - 0.35 * np.clip((0.12 - yy) / 0.12, 0, 1))
    z[..., 0] *= 1.04
    zemin = np.clip(z, 0, 255).astype(np.uint8)
    kes = None
    if k.get("kesim"):
        c = kesim_al(proje, k["foto"])
        hedef_h = int(H * 0.68)
        r = min(hedef_h / c.height, (W * 1.02) / c.width)
        c = c.resize((int(c.width * r), int(c.height * r)), Image.LANCZOS)
        a = np.asarray(c)
        kes = {"rgb": a[..., :3].astype(np.float32), "a": a[..., 3:].astype(np.float32) / 255.0}
        # turuncu kenar ışıması
        g = cv2.GaussianBlur(a[..., 3], (0, 0), 22).astype(np.float32) / 255.0
        kes["glow"] = g
    return {"zemin": zemin, "kes": kes, "keskin": keskin}


# ---------------- çizim ----------------
def zemin_kare(kh, u, L):
    BW, BH = kh["zemin"].shape[1], kh["zemin"].shape[0]
    p = min(1.0, u / max(L, 0.5))
    z = 1.0 + 0.07 * p + 0.05 * max(0.0, 1 - u / 0.25)  # giriş vuruşu + yavaş itme
    cw, ch = int(W * 1.16 / z), int(H * 1.16 / z)
    x0 = (BW - cw) // 2 - int(30 * p)
    y0 = (BH - ch) // 2
    return cv2.resize(kh["zemin"][y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LINEAR)


def kesim_bas(f, kh, u, L):
    k = kh["kes"]
    s = 1.0 + 0.10 * (1 - ease_out(u / 0.45)) + 0.025 * min(1, u / max(L, 0.5))
    h, w = k["a"].shape[:2]
    nw, nh = int(w * s), int(h * s)
    rgb = cv2.resize(k["rgb"], (nw, nh))
    a = cv2.resize(k["a"], (nw, nh))[..., None]
    gl = cv2.resize(k["glow"], (nw, nh))[..., None]
    x = (W - nw) // 2 + int(18 * min(1, u / max(L, 0.5)))
    y = H - nh + int(40 * s) - 40
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + nw), min(H, y + nh)
    sx, sy = x0 - x, y0 - y
    reg = f[y0:y1, x0:x1].astype(np.float32)
    A = a[sy:sy + (y1 - y0), sx:sx + (x1 - x0)]
    G = gl[sy:sy + (y1 - y0), sx:sx + (x1 - x0)]
    reg = reg + G * np.array(TURUNCU, np.float32) * 0.28  # arkadan ışık
    reg = reg * (1 - A) + rgb[sy:sy + (y1 - y0), sx:sx + (x1 - x0)] * A
    f[y0:y1, x0:x1] = np.clip(reg, 0, 255).astype(np.uint8)


def arka_yazi(im, k, u):
    """Oyuncunun ARKASINA çizilen dev öğeler: kanca yazısı, sayaç, ilerleme."""
    dr = ImageDraw.Draw(im, "RGBA")
    if k.get("hook"):
        a = ease_back(u / 0.35)
        s1, s2 = k["hook"]
        b1 = 150 * (0.7 + 0.3 * min(a, 1.2))
        gw = yazi_genislik(dr, s1, font(ANTON, 150))
        if gw > W - 240:  # sığmayan kanca satırını küçült
            b1 *= (W - 240) / gw
        yazi(dr, (W / 2, 250), s1, font(ANTON, b1), BEYAZ + (int(235 * min(1, a)),))
        b2 = 300 * (0.7 + 0.3 * min(a, 1.2))
        gw2 = yazi_genislik(dr, s2, font(ANTON, 300))
        if gw2 > W - 240:
            b2 *= (W - 240) / gw2
        yazi(dr, (W / 2, 470), s2, font(ANTON, b2), TURUNCU + (int(255 * min(1, a)),))
    if k.get("sayac") is not None:
        hedef = k["sayac"]
        deger = hedef if k.get("sayac_sabit") else int(round(hedef * ease_out(u / 0.8)))
        boy = 380 if hedef < 1000 else 360
        a = min(1.0, u / 0.15)
        yazi(dr, (W / 2, 470), str(deger), font(ANTON, boy), TURUNCU + (int(250 * a),))
    if k.get("skor"):
        a_, b_ = k["skor"]
        g = ease_back(u / 0.35)
        al = int(255 * min(1.0, u / 0.15))
        f = font(ANTON, 330 * (0.75 + 0.25 * min(g, 1.15)))
        yazi(dr, (W / 2 - 230, 470), str(a_), f, (BEYAZ if a_ < b_ else TURUNCU) + (al,))
        yazi(dr, (W / 2, 470), "-", f, (255, 255, 255, int(al * 0.6)))
        yazi(dr, (W / 2 + 230, 470), str(b_), f, (TURUNCU if b_ > a_ else BEYAZ) + (al,))
        fk = font(OSWALD, 52)
        ta, tb = k.get("takimlar") or ["ATLETICO", "BETIS"]
        yazi(dr, (W / 2 - 230, 690), ta, fk, (255, 255, 255, int(al * 0.85)))
        yazi(dr, (W / 2 + 230, 690), tb, fk, (255, 255, 255, int(al * 0.85)))
    if k.get("ilerleme"):
        n, top = k["ilerleme"]
        a = ease_out(u / 0.5)
        yazi(dr, (W / 2, 560), f"{n}", font(ANTON, 300), BEYAZ + (int(255 * a),))
        yazi(dr, (W / 2, 760), f"/ {top}", font(ANTON, 110), (255, 255, 255, int(170 * a)))
        x0, x1, y = 110, W - 110, 900
        dr.rounded_rectangle((x0, y, x1, y + 44), 22, fill=(255, 255, 255, int(50 * a)))
        oran = n / top * ease_out(u / 1.0)
        dr.rounded_rectangle((x0, y, x0 + (x1 - x0) * oran, y + 44), 22, fill=TURUNCU + (int(255 * a),))
        if k.get("ilerleme_alt"):
            yazi(dr, (W / 2, 1010), k["ilerleme_alt"], font(ANTON, 96), TURUNCU + (int(255 * ease_out((u - 0.4) / 0.4)),))


_LOGO = None


def logo():
    """Marka logosu: sol üst köşe, küçük (video/marka/logo.png)."""
    global _LOGO
    if _LOGO is None:
        yol = os.path.join(KOK, "video", "marka", "logo.png")
        if os.path.exists(yol):
            lg = Image.open(yol).convert("RGBA")
            h = 120
            lg = lg.resize((int(lg.width * h / lg.height), h), Image.LANCZOS)
            a = lg.getchannel("A").point(lambda v: int(v * 0.9))
            lg.putalpha(a)
            _LOGO = lg
        else:
            _LOGO = False
    return _LOGO


AI_DOSYALAR = set()


def on_yazi(im, k, u, plan, t):
    lg = logo()
    if lg:
        im.alpha_composite(lg, (120, 56))
    dr = ImageDraw.Draw(im, "RGBA")
    if k.get("foto") in AI_DOSYALAR:
        yazi(dr, (120 + (lg.width if lg else 0) + 16, 112), "GÖRSEL YAPAY ZEKÂ İLE ÜRETİLDİ", font(OSWALD, 24),
             (255, 255, 255, 150), merkez=False)
    if k.get("etiket"):
        a = ease_out(u / 0.3)
        f = font(ANTON, 60)
        s = k["etiket"]
        w = yazi_genislik(dr, s, f)
        x = W / 2 - w / 2
        y = 205 - 20 * (1 - a)
        dr.rectangle((x - 26, y, x + w + 26, y + 84), fill=(0, 0, 0, int(150 * a)))
        dr.rectangle((x - 26, y + 80, x - 26 + (w + 52) * a, y + 86), fill=TURUNCU)
        yazi(dr, (W / 2, y + 42), s, f, BEYAZ + (int(255 * a),))
    if k.get("sayac") is not None:
        alt = k.get("sayac_alt") or "GOL"
        a = ease_out((u - 0.5) / 0.3)
        if a > 0:
            f = font(ANTON, 54)
            w = yazi_genislik(dr, alt, f)
            dr.rounded_rectangle((W / 2 - w / 2 - 22, 668, W / 2 + w / 2 + 22, 742), 14, fill=(0, 0, 0, int(170 * a)))
            yazi(dr, (W / 2, 705), alt, f, BEYAZ + (int(255 * a),))
    if k.get("dakika") and k.get("skor"):
        a = ease_out(u / 0.25)
        f = font(ANTON, 58)
        w = yazi_genislik(dr, k["dakika"], f)
        y = 300 if not k.get("etiket") else 800
        dr.rounded_rectangle((W / 2 - w / 2 - 26, y - 40, W / 2 + w / 2 + 26, y + 40), 16, fill=TURUNCU + (int(235 * a),))
        yazi(dr, (W / 2, y), k["dakika"], f, (0, 0, 0, int(255 * a)))
    if k.get("son"):
        a = ease_out(u / 0.5)
        yazi(dr, (W / 2, 330), k["son"][0], font(ANTON, 170), TURUNCU + (int(255 * a),), kontur=5,
             kontur_renk=(0, 0, 0, int(255 * a)))
        yazi(dr, (W / 2, 490), k["son"][1], font(ANTON, 76), BEYAZ + (int(255 * a),), kontur=4,
             kontur_renk=(0, 0, 0, int(255 * a)))
    # altyazı
    for p in plan["parca"]:
        if p["s"] <= t < p["e"]:
            gir = ease_back((t - p["s"]) / 0.16)
            f = font(ANTON, 82 * (0.86 + 0.14 * gir))
            kel = [tr_buyuk(w["w"]) for w in p["k"]]
            bos = yazi_genislik(dr, " ", f)
            gen = [yazi_genislik(dr, x, f, 7) for x in kel]
            sat = [list(range(len(kel)))]
            if sum(gen) + bos * (len(kel) - 1) > W - 240:
                y2 = max(1, len(kel) // 2)
                sat = [list(range(y2)), list(range(y2, len(kel)))]
            for si, idx in enumerate(sat):
                tw = sum(gen[i] for i in idx) + bos * (len(idx) - 1)
                x = W / 2 - tw / 2
                y = 1470 + si * 104 - (52 if len(sat) > 1 else 0)
                for i in idx:
                    aktif = p["k"][i]["s"] <= t < (p["k"][i + 1]["s"] if i + 1 < len(p["k"]) else p["e"])
                    dr.text((x, y), kel[i], font=f, fill=TURUNCU if aktif else BEYAZ, stroke_width=7,
                            stroke_fill=(0, 0, 0), anchor="lm")
                    x += gen[i] + bos
            break
    dr.rectangle((0, H - 8, int(W * t / plan["sure"]), H), fill=TURUNCU)



def gecis(f, u, sure=0.16):
    """Sahne geçişi: zoom vuruşu + hareket bulanıklığı. Parlaklık DEĞİŞMEZ.
    (Beyaz flaş kullanılmaz: iPhone'un 'Yanıp Sönen Işıkları Azalt' özelliği ve YouTube oynatıcıları
    flaşı yakalayınca ekranı kısa süre karartıyor; ayrıca ışığa duyarlı izleyiciler için risk.)"""
    if u >= sure:
        return f
    a = 1 - u / sure
    z = 1.0 + 0.10 * a * a
    M = np.float32([[z, 0, (1 - z) * f.shape[1] / 2], [0, z, (1 - z) * f.shape[0] / 2]])
    f = cv2.warpAffine(f, M, (f.shape[1], f.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    k = int(2 + 40 * a) | 1
    kern = np.zeros((k, 1), np.float32); kern[:, 0] = 1.0 / k
    return cv2.filter2D(f, -1, kern)

def kare(t, plan, hazir, gren):
    ks = plan["kareler"]
    i = max([j for j, k in enumerate(ks) if k["t"] <= t] or [0])
    k = ks[i]
    u = t - k["t"]
    L = (ks[i + 1]["t"] if i + 1 < len(ks) else plan["sure"]) - k["t"]
    kh = hazir[i]
    if kh.get("grafik"):
        import grafik
        f = grafik.ciz(k, u)
    else:
        f = video_zemin(kh, u) if kh.get("video") else zemin_kare(kh, u, L)
        im = Image.fromarray(f)
        arka_yazi(im, k, u)
        f = np.asarray(im).copy()
    if kh["kes"] is not None:
        kesim_bas(f, kh, u, L)
    im = Image.fromarray(f).convert("RGBA")
    on_yazi(im, k, u, plan, t)
    f = np.asarray(im.convert("RGB")).copy()
    if i > 0:
        f = gecis(f, u)
    g = gren[int(t * 15) % len(gren)]
    return cv2.add(f, cv2.merge([g, g, g]))


# ---------------- ses ----------------
def oku(yol):
    if not os.path.exists(yol):
        return None
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", yol, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def miks(proje, plan, cikti):
    """Ses önceliği kalıcı kural: müzik + efektler (taraftar dahil) sesin ALTINDA kalır.
    1) Yatak (müzik+efekt) 1-4 kHz bandında oyulur -> sesin anlaşılırlık bandı boş kalır.
    2) Ses konuşurken yatak otomatik kısılır (ducking), konuşma bitince yavaşça geri gelir.
    3) Kontrol: her kelimede ses, yataktan en az 14 dB yüksek olmalı; değilse yatak kısılıp tekrar denenir.
    """
    sure = plan["sure"]
    n = int((sure + 1) * SR)
    # "Doğal" ses ayarı (16 Aralık 2026, kullanıcı seçti): yumuşak EQ, hafif sıkıştırma, çok hafif oda havası
    eq = ("highpass=f=110,equalizer=f=200:t=q:w=1:g=-3,equalizer=f=3000:t=q:w=1.2:g=1.5,"
          "acompressor=threshold=-20dB:ratio=2:attack=20:release=200,dynaudnorm=f=250:g=15:p=0.9:m=3,"
          "aecho=0.85:0.6:28|47:0.14|0.08,loudnorm=I=-16:TP=-2")  # dynaudnorm: cümle sonunda kısılan kelimeleri yükseltir
    vtmp = os.path.join(proje, "_v.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(proje, "ses.mp3"), "-af", eq, "-ar", str(SR),
                    "-ac", "1", vtmp], check=True)
    v = np.zeros(n, np.float32)
    vv = oku(vtmp); v[:min(n, len(vv))] = vv[:n]
    os.remove(vtmp)

    bed = np.zeros(n, np.float32)  # önce efektler
    sfx = {a: oku(os.path.join(KOK, "video", "sfx", a + ".mp3")) for a in ("whoosh", "vurus", "tribun", "tik")}

    def koy(ad, t, kazanc):
        x = sfx.get(ad)
        if x is None:
            return
        i = int(max(0, t) * SR); j = min(n, i + len(x))
        bed[i:j] += x[: j - i] * kazanc

    for i, k in enumerate(plan["kareler"]):
        if i > 0:
            koy("whoosh", k["t"] - 0.18, 0.40)
        if k.get("sayac") is not None and not k.get("sayac_sabit"):
            koy("tik", k["t"] + 0.05, 0.22)
            koy("vurus", k["t"] + 0.75, 0.50)
        if k.get("skor"):
            koy("vurus", k["t"] + 0.08, 0.5)
        if k.get("grafik"):
            import grafik
            koy("tik", k["t"] + 0.15, 0.22)
            koy("vurus", k["t"] + grafik.bitis_zamani(k["grafik"]) - 0.05, 0.55)
        if k.get("hook") or k.get("ilerleme"):
            koy("vurus", k["t"] + 0.1, 0.55)
        if k.get("sayac") == 989 or k.get("son"):
            koy("tribun", k["t"], 0.30)
    efekt = bed.copy()
    bed = np.zeros(n, np.float32)
    m = oku(os.path.join(proje, "muzik.mp3"))
    if m is not None:
        mses = plan["sen"].get("muzik", {}).get("ses", 0.22)
        L = min(n, len(m))
        f = np.ones(L, np.float32)
        fl = int(1.5 * SR); e = min(L, int(sure * SR))
        f[max(0, e - fl):e] = np.linspace(1, 0, e - max(0, e - fl)); f[e:] = 0
        bed[:L] += m[:L] * mses * 1.6 * f
    # 1) yatakta konuşma bandını oy
    def oy(x):
        btmp, btmp2 = os.path.join(proje, "_b.wav"), os.path.join(proje, "_b2.wav")
        yaz_wav(btmp, x)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", btmp, "-af",
                        "equalizer=f=2000:t=q:w=0.8:g=-7,equalizer=f=1000:t=q:w=1:g=-3", "-ar", str(SR), "-ac", "1",
                        btmp2], check=True)
        y = np.zeros(n, np.float32); bb = oku(btmp2); y[:min(n, len(bb))] = bb[:n]
        os.remove(btmp); os.remove(btmp2)
        return y
    bed, efekt = oy(bed), oy(efekt)

    # 2) ducking: konuşma zarfı (kelime zamanlarından + gerçek ses seviyesinden)
    win = int(0.02 * SR)
    rms = np.sqrt(np.convolve(v * v, np.ones(win) / win, "same"))
    konus = (rms > 0.01).astype(np.float32)
    for w in plan["kelime"]:
        konus[max(0, int((w["s"] - 0.06) * SR)):int(w["e"] * SR)] = 1.0
    konus = np.maximum(konus, np.concatenate([konus[int(0.06 * SR):], np.zeros(int(0.06 * SR), np.float32)]))
    # atak 30 ms, bırakma 400 ms
    zarf = np.zeros(n, np.float32); g = 0.0
    ka, kr = 1 - math.exp(-1 / (0.03 * SR)), 1 - math.exp(-1 / (0.4 * SR))
    adim = 64
    for i in range(0, n, adim):
        h = konus[i:i + adim].max()
        g += (h - g) * (1 - (1 - (ka if h > g else kr)) ** adim)
        zarf[i:i + adim] = g

    def olc(kis_db):
        kis, kis_e = 10 ** (kis_db / 20), 10 ** ((kis_db - 12) / 20)  # efektler konuşmada müzikten 12 dB daha fazla kısılır
        bed_d = bed * (1 - zarf * (1 - kis)) + efekt * (1 - zarf * (1 - kis_e))
        en_kotu = 99.0
        for w in plan["kelime"]:
            i, j = int(w["s"] * SR), int(w["e"] * SR)
            if j - i < win:
                continue
            # kelimenin gerçekten konuşulan kısmı: sondaki sönümleme/nefes değil, kelimenin kendi tepesine yakın bölüm
            akt = rms[i:j] > max(0.01, 0.3 * rms[i:j].max())
            if akt.sum() < win:
                continue
            vr = np.sqrt(np.mean(v[i:j][akt] ** 2)) + 1e-9
            br = np.sqrt(np.mean(bed_d[i:j][akt] ** 2)) + 1e-9
            en_kotu = min(en_kotu, 20 * math.log10(vr / br))
        return bed_d, en_kotu

    kis_db = -12.0
    bed_d, fark = olc(kis_db)
    while fark < 14 and kis_db > -24:
        kis_db -= 3
        bed_d, fark = olc(kis_db)
    print(f"ses kontrol: yatak konuşmada {kis_db:.0f} dB kısıldı, en kötü kelimede ses yataktan {fark:.1f} dB yüksek")
    if fark < 14:
        raise SystemExit("SES KONTROLÜ GEÇMEDİ: arka plan sesi bastırıyor")
    mix = v + bed_d
    mtmp = os.path.join(proje, "_m.wav")
    yaz_wav(mtmp, mix[:int(sure * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mtmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", str(SR), "-ac", "2", cikti], check=True)
    os.remove(mtmp)


def yaz_wav(yol, x):
    import wave
    with wave.open(yol, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


# ---------------- ana ----------------
def kur(proje):
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    AI_DOSYALAR.update((sen.get("ai_fotolar") or {}).keys())
    kel = json.load(open(os.path.join(proje, "zamanlama.json"), encoding="utf-8"))["kelimeler"]
    Z = Zaman(kel)
    ks, son = [], 0.0
    for i, k in enumerate(sen["kareler"]):
        t = 0.0 if i == 0 else Z.bul(k["kelime"], sonra=son) - 0.08
        son = t + 0.1
        ks.append(dict(k, t=max(0.0, t)))
    return {"sen": sen, "kelime": kel, "kareler": ks, "parca": altyazi_parcalari(kel), "sure": kel[-1]["e"] + 1.6}


def main(proje, onizleme=None):
    plan = kur(proje)
    hazir = [kare_hazirla(proje, k) for k in plan["kareler"]]
    rng = np.random.default_rng(2)
    gren = [cv2.resize(rng.integers(0, 7, (H // 3, W // 3), dtype=np.uint8), (W, H)) for _ in range(5)]
    if onizleme:
        for t in onizleme:
            cv2.imwrite(os.path.join(proje, f"onizleme_{t:05.1f}.jpg"),
                        cv2.cvtColor(kare(t, plan, hazir, gren), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
        return
    wav = os.path.join(proje, "_miks.wav")
    miks(proje, plan, wav)
    cikti = os.path.join(proje, "video.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                          cikti], stdin=subprocess.PIPE)
    n = int(plan["sure"] * FPS)
    for i in range(n):
        p.stdin.write(kare(i / FPS, plan, hazir, gren).tobytes())
        if i % 300 == 0:
            print(f"{i}/{n} kare", flush=True)
    p.stdin.close()
    p.wait()
    os.remove(wav)
    print("Hazır:", cikti)


if __name__ == "__main__":
    pr = sys.argv[1]
    on = None
    if "--onizleme" in sys.argv:
        on = [float(x) for x in sys.argv[sys.argv.index("--onizleme") + 1].split(",")]
    main(pr, on)
