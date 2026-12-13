"""Fotoğraf tabanlı hızlı kurgu (B/R tarzı): oyuncu kesimi + bulanık derinlik zemini,
arkada dev sayaçlar, flaş geçişler, müzik ve efektler.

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


def kare_hazirla(proje, k):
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
        yazi(dr, (W / 2, 250), s1, font(ANTON, 150 * (0.7 + 0.3 * min(a, 1.2))), BEYAZ + (int(235 * min(1, a)),))
        yazi(dr, (W / 2, 470), s2, font(ANTON, 300 * (0.7 + 0.3 * min(a, 1.2))), TURUNCU + (int(255 * min(1, a)),))
    if k.get("sayac") is not None:
        hedef = k["sayac"]
        deger = hedef if k.get("sayac_sabit") else int(round(hedef * ease_out(u / 0.8)))
        boy = 380 if hedef < 1000 else 360
        a = min(1.0, u / 0.15)
        yazi(dr, (W / 2, 470), str(deger), font(ANTON, boy), TURUNCU + (int(250 * a),))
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


def on_yazi(im, k, u, plan, t):
    dr = ImageDraw.Draw(im, "RGBA")
    dr.ellipse((60, 92, 84, 116), fill=TURUNCU)
    yazi(dr, (98, 86), "FAN SPOR", font(ANTON, 40), BEYAZ, merkez=False)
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
            if sum(gen) + bos * (len(kel) - 1) > W - 140:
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


def kare(t, plan, hazir, gren):
    ks = plan["kareler"]
    i = max([j for j, k in enumerate(ks) if k["t"] <= t] or [0])
    k = ks[i]
    u = t - k["t"]
    L = (ks[i + 1]["t"] if i + 1 < len(ks) else plan["sure"]) - k["t"]
    kh = hazir[i]
    f = zemin_kare(kh, u, L)
    im = Image.fromarray(f)
    arka_yazi(im, k, u)
    f = np.asarray(im).copy()
    if kh["kes"] is not None:
        kesim_bas(f, kh, u, L)
    im = Image.fromarray(f)
    on_yazi(im, k, u, plan, t)
    f = np.asarray(im.convert("RGB")).copy()
    if i > 0 and u < 0.14:  # flaş geçiş
        a = 1 - u / 0.14
        f = cv2.addWeighted(f, 1 - 0.75 * a, np.full_like(f, 255), 0.75 * a, 0)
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
    n = int((plan["sure"] + 1) * SR)
    buf = np.zeros(n, np.float32)
    sfx = {a: oku(os.path.join(KOK, "video", "sfx", a + ".mp3")) for a in ("whoosh", "vurus", "tribun", "tik")}

    def koy(ad, t, kazanc):
        s = sfx.get(ad)
        if s is None:
            return
        i = int(max(0, t) * SR)
        j = min(n, i + len(s))
        buf[i:j] += s[: j - i] * kazanc

    for i, k in enumerate(plan["kareler"]):
        if i > 0:
            koy("whoosh", k["t"] - 0.18, 0.45)
        if k.get("sayac") is not None and not k.get("sayac_sabit"):
            koy("tik", k["t"] + 0.05, 0.25)
            koy("vurus", k["t"] + 0.75, 0.55)
        if k.get("hook") or k.get("ilerleme"):
            koy("vurus", k["t"] + 0.1, 0.6)
        if k.get("sayac") == 989 or k.get("son"):
            koy("tribun", k["t"], 0.35)
    sfx_yol = os.path.join(proje, "_sfx.wav")
    import wave
    with wave.open(sfx_yol, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(buf, -1, 1) * 32767).astype(np.int16).tobytes())
    eq = ("highpass=f=90,equalizer=f=300:t=q:w=1.2:g=-5,equalizer=f=150:t=q:w=1:g=-1.5,"
          "equalizer=f=3500:t=q:w=1.0:g=5,treble=g=4:f=8000,acompressor=threshold=-18dB:ratio=3:attack=10:release=120")
    muz = os.path.join(proje, "muzik.mp3")
    mses = plan["sen"].get("muzik", {}).get("ses", 0.22)
    girdi = ["-i", os.path.join(proje, "ses.mp3"), "-i", sfx_yol]
    if os.path.exists(muz):
        girdi += ["-i", muz]
        fc = (f"[0:a]{eq},asplit=2[v][vk];[2:a]volume={mses},afade=t=out:st={plan['sure'] - 1.5:.2f}:d=1.5[m];"
              f"[m][vk]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];"
              f"[v][1:a][md]amix=inputs=3:duration=longest:normalize=0,")
    else:
        fc = f"[0:a]{eq}[v];[v][1:a]amix=inputs=2:duration=longest:normalize=0,"
    fc += f"atrim=0:{plan['sure']:.2f},loudnorm=I=-14:TP=-1.5:LRA=9"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *girdi, "-filter_complex", fc, "-ar", str(SR), "-ac", "2", cikti],
                   check=True)
    os.remove(sfx_yol)


# ---------------- ana ----------------
def kur(proje):
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    kel = json.load(open(os.path.join(proje, "zamanlama.json"), encoding="utf-8"))["kelimeler"]
    Z = Zaman(kel)
    ks, son = [], 0.0
    for i, k in enumerate(sen["kareler"]):
        t = 0.0 if i == 0 else Z.bul(k["kelime"], sonra=son) - 0.08
        son = t + 0.1
        ks.append(dict(k, t=max(0.0, t)))
    return {"sen": sen, "kareler": ks, "parca": altyazi_parcalari(kel), "sure": kel[-1]["e"] + 1.6}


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
