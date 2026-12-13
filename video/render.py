"""Fan Spor dikey video kurgusu: senaryo.json + ses.mp3 + zamanlama.json -> video.mp4

Kullanım: python video/render.py video/projeler/<proje> [--onizleme 0,5,20]
"""
import json, math, os, subprocess, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(KOK, "fonts")
ANTON = os.path.join(FONT, "Anton-Regular.ttf")
OSWALD = os.path.join(FONT, "Oswald.ttf")
INTER = os.path.join(FONT, "Inter.ttf")
TURUNCU = (255, 122, 26)
KIRMIZI = (226, 35, 35)
BEYAZ = (255, 255, 255)
_fc = {}


def font(yol, boy):
    k = (yol, int(boy))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(yol, int(boy))
    return _fc[k]


def tr_buyuk(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def norm(w):
    return "".join(c for c in w.lower() if c.isalnum() or c in "çğıöşü")


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def ease_back(t):
    t = max(0.0, min(1.0, t))
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


# ---------- arka plan ----------
def arka_plan_hazirla(filigran):
    y = np.linspace(0, 1, H)[:, None]
    ust = np.array([10, 12, 18], float)
    alt = np.array([20, 8, 8], float)
    bg = (ust * (1 - y) + alt * y)[:, None, :].repeat(W, 1).reshape(H, W, 3)
    # turuncu üst parıltı
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W * 0.9)) ** 2 + ((yy - H * 0.05) / (H * 0.45)) ** 2)
    bg += np.clip(1 - d, 0, 1)[..., None] ** 2 * np.array([60, 25, 5])
    # vinyet
    v = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2)
    bg *= np.clip(1.25 - v * 0.55, 0.35, 1)[..., None]
    bg = np.clip(bg, 0, 255).astype(np.uint8)
    # büyük soluk filigran
    if filigran:
        im = Image.fromarray(bg)
        dr = ImageDraw.Draw(im)
        f = font(ANTON, 560)
        bb = dr.textbbox((0, 0), filigran, font=f)
        dr.text(((W - (bb[2] - bb[0])) / 2 - bb[0], H * 0.40), filigran, font=f, fill=(34, 26, 26))
        bg = np.array(im)
    # ışık hüzmeleri (çeyrek boyutta bulanık)
    hz = np.zeros((H // 4, W // 4), np.uint8)
    for x0, ang in ((0.15, 18), (0.85, -18)):
        pts = np.array([[W // 4 * x0, -10], [W // 4 * x0 - 14, -10],
                        [W // 4 * x0 + math.tan(math.radians(ang)) * H // 4 - 70, H // 4],
                        [W // 4 * x0 + math.tan(math.radians(ang)) * H // 4 + 70, H // 4]], np.int32)
        cv2.fillConvexPoly(hz, pts, 70)
    hz = cv2.GaussianBlur(hz, (0, 0), 18)
    hz = cv2.resize(hz, (W, H))
    rng = np.random.default_rng(1)
    gren = [cv2.resize(rng.integers(0, 18, (H // 3, W // 3), dtype=np.uint8), (W, H)) for _ in range(6)]
    return bg, hz, gren


def sahneleri_yukle(proje, plan, bg):
    sah = []
    for i, s in enumerate(plan["sen"].get("sahneler", [])):
        yol = os.path.join(proje, f"sahne_{i:02d}.jpg")
        if not os.path.exists(yol):
            continue
        im = cv2.cvtColor(cv2.imread(yol), cv2.COLOR_BGR2RGB)
        h, w = im.shape[:2]
        k = max(W * 1.12 / w, H * 1.12 / h)
        im = cv2.resize(im, (int(w * k), int(h * k)), interpolation=cv2.INTER_AREA)
        h, w = im.shape[:2]
        x0, y0 = (w - int(W * 1.12)) // 2, (h - int(H * 1.12)) // 2
        im = im[y0:y0 + int(H * 1.12), x0:x0 + int(W * 1.12)]
        # renk düzeni: koyulaştır (altyazı ve skorbord okunsun), hafif sıcak ton
        yy = np.linspace(0, 1, im.shape[0])[:, None, None]
        kar = 0.62 - 0.22 * np.clip((yy - 0.55) / 0.35, 0, 1) - 0.12 * np.clip((0.18 - yy) / 0.18, 0, 1)
        im = im.astype(np.float32) * kar
        im[..., 0] *= 1.06
        im[..., 2] *= 0.92
        sah.append({"t": plan["sahne_t"][i], "im": im.clip(0, 255).astype(np.uint8), "yon": i % 2})
    return sah


def sahne_kare(t, sah):
    if not sah:
        return None
    idx = max([i for i, s in enumerate(sah) if s["t"] <= t] or [0])

    def kare(i):
        s = sah[i]
        sonraki = sah[i + 1]["t"] if i + 1 < len(sah) else s["t"] + 12
        p = max(0.0, min(1.0, (t - s["t"]) / max(1.0, sonraki - s["t"] + 0.6)))
        z = 1.0 + 0.10 * p if s["yon"] == 0 else 1.10 - 0.10 * p
        im = s["im"]
        hh, ww = im.shape[:2]
        cw, ch = int(W * 1.12 / z), int(H * 1.12 / z)
        cx = (ww - cw) // 2 + int((ww - cw) * 0.25 * (p - 0.5) * (1 if s["yon"] else -1))
        cy = (hh - ch) // 2
        return cv2.resize(im[cy:cy + ch, cx:cx + cw], (W, H), interpolation=cv2.INTER_LINEAR)

    f = kare(idx)
    if idx > 0 and t - sah[idx]["t"] < 0.5:
        a = (t - sah[idx]["t"]) / 0.5
        f = cv2.addWeighted(kare(idx - 1), 1 - a, f, a, 0)
    return f


def arka_plan(t, bg, hz, gren, sah=None):
    sk = sahne_kare(t, sah)
    if sk is not None:
        f = cv2.addWeighted(sk, 0.82, bg, 0.18, 0)
    else:
        s = 1.0 + 0.04 * (t / 60.0)  # yavaş zoom
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
        f = cv2.warpAffine(bg, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    puls = 0.6 + 0.4 * math.sin(t * 0.8)
    kay = int(40 * math.sin(t * 0.35))
    h2 = np.roll(hz, kay, axis=1)
    f = cv2.add(f, cv2.merge([(h2 * 0.35 * puls).astype(np.uint8), (h2 * 0.55 * puls).astype(np.uint8),
                              (h2 * 0.75 * puls).astype(np.uint8)]))
    g = gren[int(t * 12) % len(gren)]
    f = cv2.add(f, cv2.merge([g, g, g]))
    return f


# ---------- çizim yardımcıları ----------
def yazi(dr, xy, s, f, dolgu, kontur=0, kontur_renk=(0, 0, 0), merkez=True):
    bb = dr.textbbox((0, 0), s, font=f, stroke_width=kontur)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    x, y = xy
    if merkez:
        x -= w / 2 + bb[0]
        y -= h / 2 + bb[1]
    dr.text((x, y), s, font=f, fill=dolgu, stroke_width=kontur, stroke_fill=kontur_renk)
    return w, h


def yazi_genislik(dr, s, f, kontur=0):
    bb = dr.textbbox((0, 0), s, font=f, stroke_width=kontur)
    return bb[2] - bb[0]


def yuvarlak(dr, kutu, r, dolgu, cizgi=None, kalin=0):
    dr.rounded_rectangle(kutu, radius=r, fill=dolgu, outline=cizgi, width=kalin)


# ---------- zamanlama ----------
class Zaman:
    def __init__(self, kelimeler):
        self.k = kelimeler

    def bul(self, kelime, sonra=0.0, son=False):
        hedef = norm(kelime)
        adaylar = [w for w in self.k if norm(w["w"]) == hedef and w["s"] >= sonra - 1e-6]
        if not adaylar:
            raise SystemExit(f"Kelime bulunamadı: {kelime}")
        w = adaylar[0]
        return w["e"] if son else w["s"]


def altyazi_parcalari(kelimeler):
    parcalar, cur = [], []
    for w in kelimeler:
        cur.append(w)
        uzun = sum(len(x["w"]) for x in cur)
        if len(cur) >= 3 or uzun > 16 or w["w"][-1] in ".!?,:":
            parcalar.append(cur)
            cur = []
    if cur:
        parcalar.append(cur)
    out = []
    for i, p in enumerate(parcalar):
        s = p[0]["s"]
        e = parcalar[i + 1][0]["s"] if i + 1 < len(parcalar) else p[-1]["e"] + 0.6
        e = min(e, p[-1]["e"] + 0.9)
        out.append({"s": s, "e": e, "k": p})
    return out


# ---------- sahne ----------
def kur(proje):
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    zam = json.load(open(os.path.join(proje, "zamanlama.json"), encoding="utf-8"))
    kel = zam["kelimeler"]
    Z = Zaman(kel)
    sure = kel[-1]["e"] + 2.4
    plan = {"sure": sure, "sen": sen, "kel": kel, "parca": altyazi_parcalari(kel), "sfx": []}
    plan["sahne_t"] = []
    son_t = 0.0
    for sh in sen.get("sahneler", []):
        tt = Z.bul(sh["kelime"], sonra=son_t) - 0.15 if plan["sahne_t"] else 0.0
        plan["sahne_t"].append(max(0.0, tt))
        son_t = max(son_t, tt)
    hk = sen.get("hook")
    plan["hook_bit"] = Z.bul(hk["bitis"], son=True) if hk else 0
    sk = sen.get("skor")
    if sk:
        b = Z.bul(sk["baslangic"])
        ups, t0 = [], b
        for u in sk["guncellemeler"]:
            t0 = Z.bul(u["kelime"], sonra=t0)
            ups.append({"t": t0, "skor": u["skor"], "dk": u.get("dk", "")})
            plan["sfx"].append(("gol", t0))
        plan["skor"] = {"s": b, "e": Z.bul(sk["bitis"], son=True) if sk.get("bitis") else sure, "ups": ups,
                        "ilk": sk["ilk"], "ev": sk["ev"], "dep": sk["dep"]}
        plan["sfx"].append(("whoosh", b - 0.15))
    plan["olay"] = []
    for o in sen.get("olaylar", []):
        t = Z.bul(o["kelime"])
        plan["olay"].append({"t": t, "metin": o["metin"]})
        plan["sfx"].append(("vurus", t))
    so = sen.get("son")
    plan["son_t"] = Z.bul(so["kelime"]) if so else sure
    if so:
        plan["sfx"].append(("whoosh", plan["son_t"] - 0.1))
    plan["sfx"].append(("whoosh", plan["hook_bit"]))
    return plan


def ciz(t, plan, taban):
    sen = plan["sen"]
    im = Image.fromarray(taban)
    dr = ImageDraw.Draw(im, "RGBA")

    # marka
    dr.ellipse((60, 92, 84, 116), fill=TURUNCU)
    yazi(dr, (98, 86), "FAN SPOR", font(ANTON, 40), BEYAZ, merkez=False)

    hook_bit = plan["hook_bit"]
    son_t = plan["son_t"]

    # kicker
    if t > hook_bit - 0.2 and t < son_t:
        a = ease_out((t - hook_bit + 0.2) / 0.5)
        f = font(OSWALD, 42)
        s = sen.get("kicker", "")
        w = yazi_genislik(dr, s, f)
        x = W / 2 - w / 2 - 28
        y = 300 - 30 * (1 - a)
        yuvarlak(dr, (x, y, x + w + 56, y + 72), 36, (255, 122, 26, int(235 * a)))
        yazi(dr, (W / 2, y + 36), s, f, (20, 10, 5, int(255 * a)))

    # hook
    if t < hook_bit + 0.35:
        satirlar = sen["hook"]["satirlar"]
        cik = ease_out((t - hook_bit) / 0.35) if t > hook_bit else 0
        for i, s in enumerate(satirlar):
            gir = ease_back((t - 0.08 * i) / 0.45)
            boy = 210 * (0.6 + 0.4 * gir) * (1 + 0.15 * cik)
            renk = TURUNCU if i == 0 else BEYAZ
            alfa = int(255 * min(1, gir * 1.4) * (1 - cik))
            yazi(dr, (W / 2, 720 + i * 230), s, font(ANTON, boy), renk + (alfa,), kontur=6,
                 kontur_renk=(0, 0, 0, alfa))

    # skorbord
    sk = plan.get("skor")
    if sk and sk["s"] <= t < min(sk["e"], son_t + 0.3):
        a = ease_back((t - sk["s"]) / 0.5)
        cik = ease_out((t - son_t) / 0.3) if t > son_t else 0
        y0 = 520 + 60 * (1 - a) - 80 * cik
        alfa = int(255 * min(1, a) * (1 - cik))
        skor = list(sk["ilk"])
        son_up, dk = None, ""
        for u in sk["ups"]:
            if t >= u["t"]:
                skor, son_up, dk = u["skor"], u, u["dk"]
        sars = 0
        flas = 0
        if son_up:
            g = t - son_up["t"]
            if g < 0.5:
                sars = int(14 * math.sin(g * 60) * (1 - g / 0.5))
            flas = max(0, 1 - g / 0.8)
        x0, x1 = 70 + sars, W - 70 + sars
        yuvarlak(dr, (x0, y0, x1, y0 + 260), 34, (12, 14, 20, int(225 * alfa / 255)),
                 cizgi=(255, 122, 26, alfa), kalin=4)
        yazi(dr, (x0 + 200, y0 + 130), sk["ev"], font(ANTON, 66), BEYAZ + (alfa,))
        yazi(dr, (x1 - 200, y0 + 130), sk["dep"], font(ANTON, 66), BEYAZ + (alfa,))
        bounce = 1 + 0.35 * flas * abs(math.sin(flas * 3))
        skor_renk = tuple(int(BEYAZ[i] * (1 - flas) + TURUNCU[i] * flas) for i in range(3)) + (alfa,)
        yazi(dr, (W / 2, y0 + 130), f"{skor[0]}-{skor[1]}", font(ANTON, 150 * bounce), skor_renk)
        if dk:
            f = font(ANTON, 48)
            w = yazi_genislik(dr, dk, f)
            yuvarlak(dr, (W / 2 - w / 2 - 22, y0 - 40, W / 2 + w / 2 + 22, y0 + 30), 20, KIRMIZI + (alfa,))
            yazi(dr, (W / 2, y0 - 5), dk, f, BEYAZ + (alfa,))

    # olay bandı
    for o in plan["olay"]:
        g = t - o["t"]
        if 0 <= g < 3.2 and t < son_t:
            a = ease_back(g / 0.35) * (1 - ease_out((g - 2.8) / 0.4))
            f = font(ANTON, 58)
            w = yazi_genislik(dr, o["metin"], f)
            x = W / 2 - (w / 2 + 34) * min(1, a)
            yuvarlak(dr, (x, 860, W - x, 960), 18, KIRMIZI + (int(240 * min(1, max(a, 0))),))
            if a > 0.6:
                yazi(dr, (W / 2, 910), o["metin"], f, BEYAZ)

    # bitiş kartı
    if t >= son_t:
        g = t - son_t
        a = ease_out(g / 0.6)
        dr.rectangle((0, 0, W, H), fill=(0, 0, 0, int(120 * a)))
        sat = sen["son"]["satirlar"]
        yazi(dr, (W / 2, 760 - 40 * (1 - a)), sat[0], font(ANTON, 200), TURUNCU + (int(255 * a),), kontur=5,
             kontur_renk=(0, 0, 0, int(255 * a)))
        if len(sat) > 1:
            yazi(dr, (W / 2, 930), sat[1], font(OSWALD, 64), BEYAZ + (int(255 * ease_out((g - 0.3) / 0.6)),))

    # altyazı
    for p in plan["parca"]:
        if p["s"] <= t < p["e"]:
            gir = ease_back((t - p["s"]) / 0.18)
            boy = 92 * (0.85 + 0.15 * gir)
            f = font(ANTON, boy)
            kel = [tr_buyuk(w["w"]) for w in p["k"]]
            bosluk = yazi_genislik(dr, " ", f)
            gen = [yazi_genislik(dr, k, f, 7) for k in kel]
            toplam = sum(gen) + bosluk * (len(kel) - 1)
            satirlar = [list(range(len(kel)))]
            if toplam > W - 140:
                yarim = max(1, len(kel) // 2)
                satirlar = [list(range(yarim)), list(range(yarim, len(kel)))]
            for si, idx in enumerate(satirlar):
                tw = sum(gen[i] for i in idx) + bosluk * (len(idx) - 1)
                x = W / 2 - tw / 2
                y = 1290 + si * 120 - (60 if len(satirlar) > 1 else 0)
                for i in idx:
                    aktif = p["k"][i]["s"] <= t < (p["k"][i + 1]["s"] if i + 1 < len(p["k"]) else p["e"])
                    renk = TURUNCU if aktif else BEYAZ
                    dr.text((x, y), kel[i], font=f, fill=renk, stroke_width=7, stroke_fill=(0, 0, 0), anchor="lm")
                    x += gen[i] + bosluk
            break

    # ilerleme çizgisi
    dr.rectangle((0, H - 8, int(W * t / plan["sure"]), H), fill=TURUNCU)
    return np.asarray(im.convert("RGB"))


# ---------- ses ----------
def sfx_uret(plan, sr=44100):
    n = int(plan["sure"] * sr) + sr
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(3)

    def ekle(sig, t):
        i = int(max(0, t) * sr)
        j = min(n, i + len(sig))
        out[i:j] += sig[: j - i]

    for tur, t in plan["sfx"]:
        if tur == "whoosh":
            L = int(0.55 * sr)
            nz = rng.standard_normal(L).astype(np.float32)
            env = np.sin(np.linspace(0, math.pi, L)) ** 2
            k = np.linspace(0.02, 0.25, L)  # basit süpürme: hareketli ortalama
            sig = np.convolve(nz, np.ones(9) / 9, "same") * env * 0.10
            ekle(sig * (0.5 + k), t - 0.25)
        elif tur in ("gol", "vurus"):
            L = int(0.9 * sr)
            tt = np.arange(L) / sr
            boom = np.sin(2 * math.pi * 52 * tt) * np.exp(-tt * 5) * 0.35
            klik = rng.standard_normal(L).astype(np.float32) * np.exp(-tt * 60) * 0.12
            ekle((boom + klik).astype(np.float32), t)
    # tribün ambiyansı
    nz = rng.standard_normal(n).astype(np.float32)
    b = np.convolve(nz, np.ones(30) / 30, "same") - np.convolve(nz, np.ones(300) / 300, "same")
    tt = np.arange(n) / sr
    env = 0.025 + 0.008 * np.sin(tt * 0.5)
    for tur, t in plan["sfx"]:
        if tur == "gol":
            env = env + 0.07 * np.exp(-np.clip(tt - t, 0, None) * 0.9) * (tt >= t)
    out += b * env * 3
    return out, sr


def miks(proje, plan, cikti_wav):
    sfx, sr = sfx_uret(plan)
    sfx_yol = os.path.join(proje, "_sfx.wav")
    import wave
    with wave.open(sfx_yol, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes())
    ses_eq = ("highpass=f=90,equalizer=f=300:t=q:w=1.2:g=-5,equalizer=f=150:t=q:w=1:g=-1.5,"
              "equalizer=f=3500:t=q:w=1.0:g=5,treble=g=4:f=8000,acompressor=threshold=-18dB:ratio=3:attack=10:release=120")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(proje, "ses.mp3"), "-i", sfx_yol,
                    "-filter_complex",
                    f"[0:a]{ses_eq},adelay=0|0,apad[v];[1:a]volume=0.9[s];[v][s]amix=inputs=2:duration=longest:normalize=0,"
                    f"atrim=0:{plan['sure']:.2f},loudnorm=I=-14:TP=-1.5:LRA=9",
                    "-ar", "44100", "-ac", "2", cikti_wav], check=True)


def main(proje, onizleme=None):
    plan = kur(proje)
    bg, hz, gren = arka_plan_hazirla(plan["sen"].get("filigran", ""))
    sah = sahneleri_yukle(proje, plan, bg)
    if sah:  # görsel varsa filigranı soluklaştırılmış düz zemin karışımı yeter
        bg, _, _ = arka_plan_hazirla("")
    if onizleme:
        for t in onizleme:
            fr = ciz(t, plan, arka_plan(t, bg, hz, gren, sah))
            cv2.imwrite(os.path.join(proje, f"onizleme_{t:05.1f}.jpg"), cv2.cvtColor(fr, cv2.COLOR_RGB2BGR),
                        [cv2.IMWRITE_JPEG_QUALITY, 85])
        return
    wav = os.path.join(proje, "_miks.wav")
    miks(proje, plan, wav)
    cikti = os.path.join(proje, "video.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                          "-movflags", "+faststart", cikti], stdin=subprocess.PIPE)
    n = int(plan["sure"] * FPS)
    for i in range(n):
        t = i / FPS
        p.stdin.write(ciz(t, plan, arka_plan(t, bg, hz, gren, sah)).tobytes())
        if i % 300 == 0:
            print(f"{i}/{n} kare", flush=True)
    p.stdin.close()
    p.wait()
    for f in ("_miks.wav", "_sfx.wav"):
        try:
            os.remove(os.path.join(proje, f))
        except OSError:
            pass
    print("Hazır:", cikti)


if __name__ == "__main__":
    pr = sys.argv[1]
    on = None
    if "--onizleme" in sys.argv:
        on = [float(x) for x in sys.argv[sys.argv.index("--onizleme") + 1].split(",")]
    main(pr, on)
