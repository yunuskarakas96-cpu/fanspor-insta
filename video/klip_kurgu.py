"""Sesiz (sadece müzik) yapay zekâ klip kurgusu.

python video/klip_kurgu.py video/projeler/<proje> [--onizleme 1,5,9]
senaryo.json:
  "tarz": "klip",
  "klipler": [{"prompt": "...", "sure": 4.5, "bas": 0.3,
               "yazilar": [{"t": 0, "ust": "küçük satır", "alt": "BÜYÜK SATIR", "vurus": true}]}],
  "son": {"sure": 2.5, "ust": "...", "alt": "...", "alt2": "..."}
Gerekli: klip_XX.mp4 (video/klip.py), muzik.mp3 (video/muzik.py). İsteğe bağlı: video/sfx/*.mp3
"""
import json, math, os, subprocess, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import W, H, FPS, KOK, ANTON, OSWALD, TURUNCU, BEYAZ, font, ease_out, ease_back, yazi, yazi_genislik
from kurgu import logo, oku, yaz_wav, SR


def kareler(yol, bas, sure):
    """Klibi 1080x1920'ye kırpıp kare kare döndürür (RGB uint8)."""
    vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{bas:.2f}", "-i", yol, "-t", f"{sure:.2f}", "-vf", vf,
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = int(round(sure * FPS))
    son, k = None, 0
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        son = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        k += 1
        yield son
    p.stdout.close()
    p.wait()
    for _ in range(n - k):  # klip kısa kaldıysa son kareyi tut
        yield son


def golge():
    yy = np.linspace(0, 1, H)[:, None]
    m = 0.55 * np.clip((0.55 - yy) / 0.55, 0, 1) ** 1.3 + 0.35 * np.clip((yy - 0.8) / 0.2, 0, 1)
    return (1 - m)[..., None].astype(np.float32)


def yazi_bas(im, y, u):
    dr = ImageDraw.Draw(im, "RGBA")
    a = min(1.0, u / 0.12)
    g = ease_back(u / 0.3)
    if y.get("ust"):
        f = font(ANTON, 64)
        yazi(dr, (W / 2, 470), y["ust"], f, BEYAZ + (int(240 * a),), kontur=5, kontur_renk=(0, 0, 0, int(220 * a)))
    if y.get("alt"):
        boy = 150 * (0.8 + 0.2 * min(g, 1.15))
        f = font(ANTON, boy)
        gw = yazi_genislik(dr, y["alt"], f, 7)
        if gw > W - 100:
            f = font(ANTON, boy * (W - 100) / gw)
        renk = TURUNCU if y.get("renk", "turuncu") == "turuncu" else BEYAZ
        yazi(dr, (W / 2, 600), y["alt"], f, renk + (int(255 * a),), kontur=7, kontur_renk=(0, 0, 0, int(230 * a)))


def ust_bilgi(im, t, sure):
    lg = logo()
    if lg:
        im.alpha_composite(lg, (48, 56))
    dr = ImageDraw.Draw(im, "RGBA")
    yazi(dr, (48 + (lg.width if lg else 0) + 16, 112), "YAPAY ZEKÂ İLE ÜRETİLDİ", font(OSWALD, 26),
         (255, 255, 255, 150), merkez=False)
    dr.rectangle((0, H - 8, int(W * t / sure), H), fill=TURUNCU)


def plan(proje):
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    t, parca = 0.0, []
    for i, k in enumerate(sen["klipler"]):
        parca.append(dict(k, i=i, t=t))
        t += k.get("sure", 5)
    son = sen.get("son")
    return sen, parca, son, t + (son["sure"] if son else 0)


def miks(proje, sen, parca, sure, cikti):
    n = int((sure + 1) * SR)
    bed = np.zeros(n, np.float32)
    sfx = {a: oku(os.path.join(KOK, "video", "sfx", a + ".mp3")) for a in ("whoosh", "vurus", "tribun")}

    def koy(ad, t, g):
        x = sfx.get(ad)
        if x is None:
            return
        i = int(max(0, t) * SR); j = min(n, i + len(x))
        bed[i:j] += x[: j - i] * g

    for p in parca:
        if p["i"] > 0:
            koy("whoosh", p["t"] - 0.15, 0.5)
        for y in p.get("yazilar", []):
            if y.get("vurus"):
                koy("vurus", p["t"] + y["t"], 0.7)
    if sen.get("son"):
        koy("vurus", sure - sen["son"]["sure"], 0.8)
        koy("tribun", sure - sen["son"]["sure"], 0.45)
    m = oku(os.path.join(proje, "muzik.mp3"))
    if m is not None:
        L = min(n, len(m))
        f = np.ones(L, np.float32)
        e = min(L, int(sure * SR)); fl = int(1.2 * SR)
        f[max(0, e - fl):e] = np.linspace(1, 0, e - max(0, e - fl)); f[e:] = 0
        bed[:L] += m[:L] * sen.get("muzik", {}).get("ses", 0.8) * f
    tmp = os.path.join(proje, "_m.wav")
    yaz_wav(tmp, bed[:int(sure * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", str(SR), "-ac", "2", cikti], check=True)
    os.remove(tmp)


def main(proje, onizleme=None):
    sen, parca, son, sure = plan(proje)
    gol = golge()
    cikti = os.path.join(proje, "video.mp4")
    wav = os.path.join(proje, "_miks.wav")
    if not onizleme:
        miks(proje, sen, parca, sure, wav)
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast",
                                "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                                "-movflags", "+faststart", cikti], stdin=subprocess.PIPE)
    istek = sorted(onizleme or [])
    fi, son_kare = 0, None
    for p in parca:
        yol = os.path.join(proje, f"klip_{p['i']:02d}.mp4")
        yz = sorted(p.get("yazilar", []), key=lambda y: y["t"])
        for j, f in enumerate(kareler(yol, p.get("bas", 0.0), p.get("sure", 5))):
            t = fi / FPS
            u = j / FPS
            z = 1.0 + 0.04 * u / max(p.get("sure", 5), 1)  # hafif itme
            if z > 1.0:
                f = cv2.warpAffine(f, np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]]), (W, H))
            f = (f.astype(np.float32) * gol).astype(np.uint8)
            if p["i"] > 0 and u < 0.12:
                a = 1 - u / 0.12
                f = cv2.addWeighted(f, 1 - 0.7 * a, np.full_like(f, 255), 0.7 * a, 0)
            im = Image.fromarray(f).convert("RGBA")
            akt = [y for y in yz if y["t"] <= u]
            if akt:
                yazi_bas(im, akt[-1], u - akt[-1]["t"])
            ust_bilgi(im, t, sure)
            out = np.asarray(im.convert("RGB"))
            son_kare = f
            if onizleme:
                if istek and t >= istek[0]:
                    cv2.imwrite(os.path.join(proje, f"onizleme_{t:05.1f}.jpg"), cv2.cvtColor(out, cv2.COLOR_RGB2BGR))
                    istek.pop(0)
            else:
                enc.stdin.write(out.tobytes())
            fi += 1
        if onizleme and not istek:
            return
    if son:
        zemin = cv2.GaussianBlur(cv2.resize(son_kare, (W // 4, H // 4)), (0, 0), 6)
        zemin = (cv2.resize(zemin, (W, H)).astype(np.float32) * 0.35).astype(np.uint8)
        for j in range(int(son["sure"] * FPS)):
            t = fi / FPS; u = j / FPS
            im = Image.fromarray(zemin).convert("RGBA")
            dr = ImageDraw.Draw(im, "RGBA")
            a = ease_out(u / 0.4)
            yazi(dr, (W / 2, 640), son.get("ust", ""), font(ANTON, 72), BEYAZ + (int(255 * a),))
            yazi(dr, (W / 2, 820), son.get("alt", ""), font(ANTON, 200 * (0.8 + 0.2 * min(ease_back(u / 0.35), 1.15))),
                 TURUNCU + (int(255 * a),))
            yazi(dr, (W / 2, 1010), son.get("alt2", ""), font(ANTON, 64), BEYAZ + (int(230 * ease_out((u - 0.5) / 0.4)),))
            ust_bilgi(im, t, sure)
            out = np.asarray(im.convert("RGB"))
            if onizleme:
                if istek and t >= istek[0]:
                    cv2.imwrite(os.path.join(proje, f"onizleme_{t:05.1f}.jpg"), cv2.cvtColor(out, cv2.COLOR_RGB2BGR))
                    istek.pop(0)
            else:
                enc.stdin.write(out.tobytes())
            fi += 1
    if not onizleme:
        enc.stdin.close(); enc.wait(); os.remove(wav)
        print("Hazır:", cikti)


if __name__ == "__main__":
    pr = sys.argv[1]
    on = [float(x) for x in sys.argv[sys.argv.index("--onizleme") + 1].split(",")] if "--onizleme" in sys.argv else None
    main(pr, on)
