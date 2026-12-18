# Fan Spor Anime: "Son Saniye" — zaman çizelgesi ve render
import sys, json, math, random, subprocess
sys.path.insert(0, "/root/mc")
from engine import *

TOTAL = 36.6
J = FJ

def C(a, b, ease_="io", **k):
    d = dict(a=a, b=b, ease=ease_); d.update(k); return d

# ---------- yazı katmanları (bir kere hazırlanır) ----------
def caption(tag, txt, tagc):
    f = ImageFont.truetype(FT, 92); fs = ImageFont.truetype(FT, 44)
    im = Image.new("RGBA", (W, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lines = []; cur = ""
    for w_ in txt.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) > 940 and cur: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    tw = d.textlength(tag, font=fs); y = 10
    d.rounded_rectangle([540 - tw / 2 - 18, y, 540 + tw / 2 + 18, y + 64], 12, fill=tagc + (255,))
    d.text((540, y + 32), tag, font=fs, fill=(12, 12, 30), anchor="mm"); y += 92
    for l in lines:
        d.text((540, y + 52), l, font=f, fill="white", anchor="mm", stroke_width=9, stroke_fill="black"); y += 108
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)

BL = (64, 200, 255); YE = (255, 200, 40)
CAPS = [  # (başla, bitir, etiket, metin, renk)
    (0.45, 3.70, "SPİKER", "SÜRE BİTİYOR... MAVİLER HÜCUMDA!", BL),
    (4.85, 7.10, "SPİKER", "10 NUMARA KANATTAN FIRLIYOR!", BL),
    (12.45, 13.45, "SPİKER", "ORTA!", BL),
    (16.10, 18.55, "SPİKER", "YOKSA... RÖVAŞATA MI?!", BL),
    (18.75, 21.30, "REN #7", "HAYDİİİİ!", YE),
    (25.95, 27.55, "SPİKER", "GOOOOOL!!", BL),
    (31.20, 34.40, "SPİKER", "7 NUMARA REN! MUCİZE RÖVAŞATA!", BL),
]
CAPI = [(a, b, caption(t, x, c)) for a, b, t, x, c in CAPS]

def hud(clock, score, hl=0):
    im = Image.new("RGBA", (520, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FT, 54); fc = ImageFont.truetype(FT, 50)
    d.rounded_rectangle([0, 10, 180, 100], 14, fill=(255, 84, 30, 235))
    d.text((90, 55), clock, font=fc, fill="white", anchor="mm")
    d.rounded_rectangle([190, 10, 515, 100], 14, fill=(10, 14, 40, 225))
    d.text((352, 55), score, font=f, fill=(255, 230, 120) if hl else "white", anchor="mm")
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
HUD1 = hud("89:47", "MAVİ 1-1 KIRMIZI"); HUD2 = hud("90:00", "MAVİ 2-1 KIRMIZI", 1)

def title_img():
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(FT, 66); f2 = ImageFont.truetype(FT, 150)
    t1 = "FAN SPOR ANİME"; w1 = d.textlength(t1, font=f1)
    d.rounded_rectangle([540 - w1 / 2 - 24, 20, 540 + w1 / 2 + 24, 116], 14, fill=(255, 84, 30, 255))
    d.text((540, 68), t1, font=f1, fill="white", anchor="mm")
    d.text((540, 250), "SON SANİYE", font=f2, fill="white", anchor="mm", stroke_width=12, stroke_fill="black")
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
TITLE = title_img()

def end_img():
    im = Image.new("RGBA", (W, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(FT, 70); f2 = ImageFont.truetype(FT, 124)
    t1 = "BU GOLE PUANIN KAÇ?"; w1 = d.textlength(t1, font=f1)
    d.rounded_rectangle([540 - w1 / 2 - 26, 20, 540 + w1 / 2 + 26, 122], 14, fill=(255, 84, 30, 255))
    d.text((540, 71), t1, font=f1, fill="white", anchor="mm")
    d.text((540, 260), "1'DEN 10'A YAZ", font=f2, fill="white", anchor="mm", stroke_width=11, stroke_fill="black")
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
END = end_img()

def name_tag():
    im = Image.new("RGBA", (700, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, 40), (660, 20), (640, 200), (20, 230)], fill=(255, 200, 40, 255))
    d.text((330, 95), "REN", font=ImageFont.truetype(FT, 120), fill=(15, 15, 35), anchor="mm")
    d.text((330, 185), "7 NUMARA • FORVET", font=ImageFont.truetype(FT, 44), fill=(15, 15, 35), anchor="mm")
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
NAME = name_tag()

SFX = {k: text_rgba(t, J, s, (40, 40, 230), (255, 255, 255), 10, (0, 0, 0), 8)
       for k, t, s in [("zuza", "ズザッ!", 210), ("basi", "バシュッ!", 200), ("doku", "ドクン", 190),
                       ("don", "ドンッ!!", 220), ("goal", "ゴール!!", 210)]}
LOGO = cv2.imread("/root/mc/logo.png", cv2.IMREAD_UNCHANGED)

conf = Confetti(7); conf2 = Confetti(9, 160); grass = Grass(3, 540, 1500)

# ---------- sahneler ----------
def silhouette(n, p):
    """p12v0'dan siluet + parlak ışık"""
    f = render_cam(n, p, C((0.5, 0.45, 1.12), (0.5, 0.42, 1.22), "out"))
    m = render_cam(n + "_mask", p, C((0.5, 0.45, 1.12), (0.5, 0.42, 1.22), "out"))[:, :, 0].astype(np.float32) / 255
    bg = cv2.addWeighted(f, 0.35, np.full_like(f, (255, 250, 245)), 0.65, 0).astype(np.float32)
    sil = np.zeros_like(bg); sil[:] = (25, 12, 8)
    edge = cv2.GaussianBlur(m, (0, 0), 6)
    rim = np.clip((m - cv2.erode(m, np.ones((15, 15), np.uint8))) * 1.0, 0, 1)[..., None]
    m3 = m[..., None]
    out = bg * (1 - m3) + sil * m3 + 255 * rim * 0.85
    return np.clip(out, 0, 255).astype(np.uint8)

def S(t0, t1, fn): return (t0, t1, fn)

def s01(t, d):
    f = render_cam("p01", t / d, C((0.5, 0.42, 1.2), (0.5, 0.6, 1.38), par=(0, 140), dolly=0.18))
    return f
def s02(t, d):
    f = render_cam("p02", t / d, C((0.5, 0.5, 1.02), (0.5, 0.42, 1.22), "out", dolly=0.22))
    p = ease(min(1, (t - 0.15) / 0.35), "out")
    paste_scaled(f, NAME, lerp(-300, 330, p), 1060, 1.0, -4, min(1, (d - t) / 0.2))
    return f
def s03(t, d):
    f = render_cam("p03", t / d, C((0.48, 0.5, 1.05), (0.56, 0.56, 1.22), par=(220, 0)))
    speed_streaks(f, int(t * 15), True, 34, 0.35)
    return f
def s04(t, d):
    f = render_cam("p04", t / d, C((0.5, 0.5, 1.0), (0.48, 0.6, 1.3), "out"))
    grass.draw(f, t * 0.9)
    sfx_text(f, SFX["zuza"], 560, 560, t - 0.05, d - 0.05, -10)
    return shake(f, t, 16 * max(0, 1 - t / 0.5))
def s05(t, d):
    f = render_cam(P05, t / d, C((0.5, 0.53, 1.08), (0.5, 0.43, 1.2), "o2", par=(0, 160)))
    speed_streaks(f, int(t * 15), False, 30, 0.3)
    return f
def s06(t, d):
    return render_cam("p06", t / d, C((0.5, 0.5, 1.0), (0.5, 0.42, 1.32), dolly=0.3))
def s07(t, d):
    f = render_cam("p07", t / d, C((0.55, 0.5, 1.12), (0.44, 0.52, 1.18), "lin", par=(-260, 0)))
    speed_streaks(f, int(t * 15), True, 46, 0.45)
    return f
def s08(t, d):
    f = render_cam("p08", t / d, C((0.55, 0.5, 1.12), (0.5, 0.5, 1.0), "out"))
    focus_lines(f, int(t * 15), 760, 900, 380, 120, alpha=0.8)
    sfx_text(f, SFX["basi"], 560, 470, t - 0.05, d, -8)
    return shake(f, t, 12 * max(0, 1 - t / 0.4))
BALL09 = [(0.0, 160, 1700, 120, 0, "o2"), (1.25, 560, 760, 210, 260, "lin"), (2.5, 980, 520, 150, 520)]
def s09(t, d):
    f = render_cam("p09", t / d, C((0.5, 0.52, 1.12), (0.5, 0.46, 1.22), rot=(-4, 4)))
    x, y, s, r, vx, vy = path_at(BALL09, t); draw_ball(f, x, y, s, r, vx * 1.4, vy * 1.4)
    return f
def s10(t, d):
    f = render_cam("p10", t / d, C((0.5, 0.48, 1.05), (0.5, 0.37, 1.45), "lin", dolly=0.25))
    # kalp atışı nabzı
    for hb in (0.35, 1.05):
        k = max(0, 1 - abs(t - hb) / 0.12)
        if k > 0:
            M = cv2.getRotationMatrix2D((W / 2, H * 0.4), 0, 1 + 0.035 * k); f = cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    sfx_text(f, SFX["doku"], 300, 1130, t - 0.3, 0.9, 6)
    return f
def s11(t, d):
    return render_cam(P11, t / d, C((0.5, 0.5, 1.02), (0.5, 0.43, 1.18), "o2", par=(0, 120)))
def s12(t, d):
    f = render_cam(P12A, t / d, C((0.5, 0.5, 1.12), (0.52, 0.44, 1.28), rot=(3, -5)))
    speed_streaks(f, int(t * 15), False, 26, 0.25)
    return f
def s13(t, d):
    f = render_cam(P12B, t / d, C((0.5, 0.47, 1.08), (0.5, 0.41, 1.25), "lin", dolly=0.2))
    focus_lines(f, int(t * 6), 540, 520, 560, 90, alpha=0.35 + 0.4 * t / d)
    return f
def s14(t, d):
    f = render_cam(P13, t / d, C((0.5, 0.39, 1.3), (0.5, 0.45, 1.12), "out"))
    fi = int(t * FPS)
    if fi <= 2: impact_frame(f, 0)
    elif fi <= 4: impact_frame(f, 1)
    else:
        focus_lines(f, fi // 2, 540, 560, 520, 130, alpha=0.75)
        rr = (t - 0.15) * 2600
        if rr < 1600: cv2.circle(f, (540, 560), int(rr), (255, 255, 255), max(4, int(40 - rr / 45)), cv2.LINE_AA)
    sfx_text(f, SFX["don"], 540, 1250, t - 0.03, d, -6)
    return shake(f, t, 34 * max(0, 1 - t / 0.8), 5)
BALL15 = [(0.0, 560, 380, 150, 0, "in"), (0.9, 1250, 1500, 260, 400)]
def s15(t, d):
    f = silhouette(P12B, t / d)
    x, y, s, r, vx, vy = path_at(BALL15, t); draw_ball(f, x, y, s, r, vx * 1.6, vy * 1.6)
    return f
BALL16 = [(0.0, 1250, 560, 200, 0, "lin"), (0.55, -250, 900, 230, -500)]
def s16(t, d):
    f = render_cam("p15", t / d, C((0.53, 0.5, 1.08), (0.43, 0.52, 1.18), "o2", par=(-200, 0)))
    x, y, s, r, vx, vy = path_at(BALL16, t); draw_ball(f, x, y, s, r, vx * 1.5, vy * 1.5)
    return shake(f, t, 6)
BALL17 = [(0.0, 560, 1080, 40, 0, "in"), (0.95, 540, 980, 1300, 300)]
def s17(t, d):
    f = render_cam("p16", t / d, C((0.5, 0.52, 1.05), (0.5, 0.52, 1.12), "lin"))
    x, y, s, r, vx, vy = path_at(BALL17, t); draw_ball(f, x, y, s, r, 0, 0, trail=False)
    if t > 0.75: focus_lines(f, int(t * 30), 540, 980, 700, 90, (255, 255, 255), 0.6)
    return f
def s18(t, d):
    f = render_cam("p17", t / d, C((0.5, 0.5, 1.0), (0.47, 0.47, 1.08), "out"))
    amp = 160 * math.exp(-t * 2.2) * abs(math.cos(t * 9)) + 20 * math.exp(-t)
    net_bulge(f, 620, 900, amp, 420)
    draw_ball(f, 640 + 30 * math.exp(-t * 3), 900, 330, t * 300, trail=False)
    sfx_text(f, SFX["goal"], 540, 380, t - 0.05, d, -6)
    return shake(f, t, 26 * max(0, 1 - t / 0.9), 9)
def s19(t, d):
    f = render_cam("p18", t / d, C((0.5, 0.5, 1.05), (0.5, 0.48, 1.18), "lin", rot=(2, -2)))
    conf.draw(f, t)
    return shake(f, t, 7)
def s20(t, d):
    return render_cam("p19", t / d, C((0.5, 0.48, 1.05), (0.5, 0.4, 1.25), dolly=0.2))
def s21(t, d):
    f = render_cam(P20, t / d, C((0.5, 0.47, 1.06), (0.5, 0.455, 1.12), "out", par=(0, 70), dolly=0.12))
    conf2.draw(f, t + 2)
    return f

P05, P11, P12A, P12B, P13, P20 = "p05b0", "p11v3", "p12v2", "p12v0", "p13v2", "p20v1"
SHOTS = [S(0.0, 2.8, s01), S(2.8, 4.6, s02), S(4.6, 7.2, s03), S(7.2, 8.1, s04), S(8.1, 9.4, s05),
         S(9.4, 11.2, s06), S(11.2, 12.4, s07), S(12.4, 13.5, s08), S(13.5, 16.0, s09), S(16.0, 17.4, s10),
         S(17.4, 18.6, s11), S(18.6, 19.8, s12), S(19.8, 21.6, s13), S(21.6, 22.7, s14), S(22.7, 23.6, s15),
         S(23.6, 24.15, s16), S(24.15, 25.1, s17), S(25.1, 27.6, s18), S(27.6, 29.4, s19), S(29.4, 31.0, s20),
         S(31.0, TOTAL, s21)]
PUNCH = {3: 1, 7: 1, 10: 1, 13: 1, 17: 1, 18: 1, 20: 1}  # kesmede zoom vuruşu

def frame_at(T, fi):
    for i, (a, b, fn) in enumerate(SHOTS):
        if a <= T < b or (i == len(SHOTS) - 1 and T >= a):
            t = T - a; f = fn(t, b - a); break
    if i in PUNCH and t < 0.2:
        k = 1 - ease(t / 0.2, "out")
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1 + 0.12 * k); f = cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        if t < 0.1: f = cv2.GaussianBlur(f, (0, 0), 6 * k)
    f = finish(f, fi)
    # sabit katmanlar
    if T < 2.6:
        p = ease(min(1, (T - 0.2) / 0.4), "out"); paste_scaled(f, TITLE, 540, 420, 0.6 + 0.4 * p, 0, min(p, (2.6 - T) / 0.25))
    if T < 16.0:
        paste_rgba(f, HUD1, W - 300, 135, 1.0)
    elif T > 33.0:
        paste_scaled(f, HUD2, W - 300, 135, 1.0 + 0.25 * max(0, 1 - (T - 33.0) / 0.2), 0, 1)
    for a, b, im in CAPI:
        if a <= T <= b:
            al = min(1, (T - a) / 0.12, (b - T) / 0.12)
            paste_rgba(f, im, 540, 1400 + 260, al)
    if T > 34.45:
        p = ease(min(1, (T - 34.45) / 0.3), "out"); paste_scaled(f, END, 540, 1600, 0.7 + 0.3 * p, 0, p)
    if LOGO is not None: paste_rgba(f, LOGO, 165, 130, 1.0)
    return f

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "sheet":  # belirli anlar
        ts = [float(x) for x in sys.argv[2].split(",")]
        ims = [cv2.resize(frame_at(T, int(T * FPS)), (216, 384)) for T in ts]
        for im, T in zip(ims, ts): cv2.putText(im, f"{T:.2f}", (6, 376), 0, 0.8, (0, 255, 255), 2)
        while len(ims) % 8: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite("/tmp/sheet.jpg", np.vstack([np.hstack(ims[i:i + 8]) for i in range(0, len(ims), 8)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
    else:
        out = sys.argv[2]; n = int(TOTAL * FPS)
        f0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0; f1 = int(sys.argv[4]) if len(sys.argv) > 4 else n
        cv2.setNumThreads(2)
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for fi in range(f0, min(f1, n)):
            enc.stdin.write(frame_at(fi / FPS, fi).tobytes())
            if fi % 60 == 0: print("frame", fi, n, flush=True)
        enc.stdin.close(); enc.wait(); print("RENDER DONE", flush=True)
