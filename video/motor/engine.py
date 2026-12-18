# Fan Spor motion-comic motoru: 2.5D kamera + top katmanı + anime efektleri
import numpy as np, cv2, math, random, os, subprocess
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
A = "/root/mc/a"
FJ = "/root/mc/fonts/Dela.ttf"
FT = "/root/mc/fonts/Anton.ttf"
_cache = {}

def ease(p, k="io"):
    p = min(1, max(0, p))
    if k == "lin": return p
    if k == "out": return 1 - (1 - p) ** 3
    if k == "in": return p ** 3
    if k == "o2": return 1 - (1 - p) ** 2
    return 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2

def asset(n):
    if n not in _cache:
        base = n[:-5] if n.endswith("_mask") else n
        im = cv2.imread(f"{A}/{base}_m.png") if n.endswith("_mask") else cv2.imread(f"{A}/{n}.jpg")
        d = cv2.imread(f"{A}/{base}_d.png", 0)
        d = cv2.GaussianBlur(d, (0, 0), 6).astype(np.float32) / 255 if d is not None else np.full(im.shape[:2], .5, np.float32)
        _cache[n] = (im, d)
    return _cache[n]

_gx, _gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))

def lerp(a, b, p): return a + (b - a) * p

def render_cam(n, p, cam, w=W, h=H):
    """cam: dict a=(cx,cy,zoom) b=(cx,cy,zoom) ease, par=(px,py) in source px, dolly, rot=(r0,r1) deg"""
    im, d = asset(n)
    sh, sw = im.shape[:2]
    e = ease(p, cam.get("ease", "io"))
    cx = lerp(cam["a"][0], cam["b"][0], e) * sw
    cy = lerp(cam["a"][1], cam["b"][1], e) * sh
    z = lerp(cam["a"][2], cam["b"][2], e)
    s = sh / (h * z)  # source px per output px
    gx, gy = (_gx, _gy) if (w, h) == (W, H) else np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    ux = (gx - w / 2) * s; uy = (gy - h / 2) * s
    r = math.radians(lerp(*cam.get("rot", (0, 0)), e))
    if r:
        c, si = math.cos(r), math.sin(r); ux, uy = ux * c - uy * si, ux * si + uy * c
    x = cx + ux; y = cy + uy
    par = cam.get("par"); dol = cam.get("dolly", 0)
    if par or dol:
        dd = cv2.remap(d, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) - 0.5
        q = e - 0.5
        if par:
            x = x - dd * par[0] * q; y = y - dd * par[1] * q
        if dol:
            k = 1 - dol * dd * e
            x = cx + (x - cx) * k; y = cy + (y - cy) * k
    return cv2.remap(im, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------- top katmanı ----------
_ball = None
def ball_sprite():
    global _ball
    if _ball is None:
        im = cv2.imread(f"{A}/ball.jpg")
        hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
        bg = cv2.inRange(hsv, (135, 80, 80), (170, 255, 255))
        fg = 255 - bg
        n, lab, st, _ = cv2.connectedComponentsWithStats((fg > 0).astype(np.uint8))
        i = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
        x, y, w, h = st[i, :4]
        m = (lab == i).astype(np.uint8) * 255
        m = cv2.erode(m, np.ones((5, 5), np.uint8))
        m = cv2.GaussianBlur(m, (0, 0), 1.5)
        rgba = np.dstack([im, m])[y:y + h, x:x + w]
        sz = max(w, h); pad = np.zeros((sz, sz, 4), np.uint8)
        pad[(sz - h) // 2:(sz - h) // 2 + h, (sz - w) // 2:(sz - w) // 2 + w] = rgba
        _ball = pad
    return _ball

def paste_rgba(fr, rgba, x, y, alpha=1.0):
    h, w = rgba.shape[:2]
    x0, y0 = int(round(x - w / 2)), int(round(y - h / 2))
    ax0, ay0 = max(0, x0), max(0, y0); ax1, ay1 = min(fr.shape[1], x0 + w), min(fr.shape[0], y0 + h)
    if ax1 <= ax0 or ay1 <= ay0: return
    sub = rgba[ay0 - y0:ay1 - y0, ax0 - x0:ax1 - x0]
    a = sub[:, :, 3:4].astype(np.float32) / 255 * alpha
    roi = fr[ay0:ay1, ax0:ax1].astype(np.float32)
    fr[ay0:ay1, ax0:ax1] = (roi * (1 - a) + sub[:, :, :3].astype(np.float32) * a).astype(np.uint8)

def draw_ball(fr, x, y, size, rot, vx=0, vy=0, trail=True):
    b = ball_sprite()
    size = max(6, int(size))
    sp = cv2.resize(b, (size, size), interpolation=cv2.INTER_AREA)
    M = cv2.getRotationMatrix2D((size / 2, size / 2), rot, 1)
    sp = cv2.warpAffine(sp, M, (size, size), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    v = math.hypot(vx, vy)
    if trail and v > size * 0.15:
        # anime hız izi: topun arkasında beyaz-mavi şeritler
        ov = fr.copy(); ux, uy = vx / v, vy / v; L = min(v * 3.2, 900)
        nx, ny = -uy, ux
        for k in range(-3, 4):
            off = k * size * 0.12
            x0 = x + nx * off; y0 = y + ny * off
            ln = L * (1 - abs(k) * 0.22)
            cv2.line(ov, (int(x0), int(y0)), (int(x0 - ux * ln), int(y0 - uy * ln)), (255, 245, 235), max(2, int(size * 0.07)), cv2.LINE_AA)
        cv2.addWeighted(ov, 0.55, fr, 0.45, 0, fr)
        steps = 5
        for i in range(steps, 0, -1):
            paste_rgba(fr, sp, x - vx * i / steps * 0.8, y - vy * i / steps * 0.8, 0.18)
    paste_rgba(fr, sp, x, y, 1.0)

def path_at(keys, t):
    """keys: [(t,x,y,size,rot)] -> interpolated (x,y,size,rot,vx,vy)"""
    if t <= keys[0][0]: k = keys[0]; return k[1], k[2], k[3], k[4], 0, 0
    for a, b in zip(keys, keys[1:]):
        if a[0] <= t <= b[0]:
            p = (t - a[0]) / (b[0] - a[0] + 1e-9)
            e = ease(p, a[5] if len(a) > 5 else "lin")
            x = lerp(a[1], b[1], e); y = lerp(a[2], b[2], e)
            e2 = ease(min(1, p + 1 / FPS / (b[0] - a[0] + 1e-9)), a[5] if len(a) > 5 else "lin")
            vx = (lerp(a[1], b[1], e2) - x); vy = (lerp(a[2], b[2], e2) - y)
            return x, y, lerp(a[3], b[3], e), lerp(a[4], b[4], p), vx, vy
    k = keys[-1]; return k[1], k[2], k[3], k[4], 0, 0

# ---------- efektler ----------
def focus_lines(fr, seed, cx=W / 2, cy=H / 2, inner=420, n=110, color=(0, 0, 0), alpha=0.85, width=14):
    rnd = random.Random(seed); ov = fr.copy()
    R = 2300
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi); w = rnd.uniform(0.003, 0.012) * width / 10
        r0 = inner * rnd.uniform(0.85, 1.6)
        p1 = (cx + math.cos(a - w) * R, cy + math.sin(a - w) * R)
        p2 = (cx + math.cos(a + w) * R, cy + math.sin(a + w) * R)
        p3 = (cx + math.cos(a) * r0, cy + math.sin(a) * r0)
        cv2.fillPoly(ov, [np.array([p1, p2, p3], np.int32)], color, cv2.LINE_AA)
    cv2.addWeighted(ov, alpha, fr, 1 - alpha, 0, fr)

def speed_streaks(fr, seed, horizontal=True, n=40, alpha=0.5, color=(255, 255, 255)):
    rnd = random.Random(seed); ov = fr.copy()
    for i in range(n):
        if horizontal:
            y = rnd.uniform(0, H); x = rnd.uniform(-300, W); L = rnd.uniform(200, 700)
            cv2.line(ov, (int(x), int(y)), (int(x + L), int(y)), color, rnd.randint(2, 6), cv2.LINE_AA)
        else:
            x = rnd.uniform(0, W); y = rnd.uniform(-300, H); L = rnd.uniform(200, 800)
            cv2.line(ov, (int(x), int(y)), (int(x), int(y + L)), color, rnd.randint(2, 6), cv2.LINE_AA)
    cv2.addWeighted(ov, alpha, fr, 1 - alpha, 0, fr)

def impact_frame(fr, variant=0):
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    g = cv2.GaussianBlur(g, (0, 0), 1)
    if variant == 0:  # siyah zemin, kırmızı-beyaz mürekkep
        hi = g > 120
        out = np.zeros_like(fr); out[:] = (20, 10, 10)
        out[hi] = (60, 40, 235)
        out[g > 200] = (235, 235, 245)
    else:  # negatif mürekkep
        hi = g > 110
        out = np.zeros_like(fr); out[:] = (40, 20, 200)
        out[hi] = (15, 10, 10)
    fr[:] = out

def net_bulge(fr, cx, cy, amp, rad):
    if amp <= 0.5: return
    dx = _gx - cx; dy = _gy - cy; r = np.sqrt(dx * dx + dy * dy) + 1e-3
    f = amp * np.exp(-(r / rad) ** 2)
    mx = _gx + dx / r * f; my = _gy + dy / r * f
    fr[:] = cv2.remap(fr, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

class Confetti:
    def __init__(self, seed, n=220):
        r = random.Random(seed)
        cols = [(235, 90, 30), (255, 255, 255), (40, 200, 255), (60, 60, 230), (250, 210, 40)]
        self.p = [[r.uniform(0, W), r.uniform(-H, 0), r.uniform(-60, 60), r.uniform(250, 520), r.uniform(0, 6.28), r.uniform(3, 9), r.choice(cols), r.uniform(10, 22)] for _ in range(n)]
    def draw(self, fr, t):
        for x, y, vx, vy, ph, w, c, s in self.p:
            X = x + vx * t + 40 * math.sin(ph + t * 3); Y = (y + vy * t) % (H + 200) - 100
            a = ph + t * w; hw = s * abs(math.cos(a)) + 2
            pts = cv2.boxPoints(((X, Y), (hw, s * 0.6), math.degrees(a)))
            cv2.fillPoly(fr, [pts.astype(np.int32)], c, cv2.LINE_AA)

class Grass:
    def __init__(self, seed, x, y, n=60, spread=900):
        r = random.Random(seed)
        self.p = [[x + r.uniform(-60, 60), y + r.uniform(-30, 30), r.uniform(-spread, spread), r.uniform(-1300, -300), r.uniform(6, 16), r.uniform(0, 6)] for _ in range(n)]
    def draw(self, fr, t):
        for x, y, vx, vy, s, a in self.p:
            X = x + vx * t; Y = y + vy * t + 1400 * t * t
            col = (40, 160, 60) if a > 2 else (255, 255, 255)
            cv2.ellipse(fr, (int(X), int(Y)), (int(s), int(s * 0.35)), math.degrees(a + t * 8), 0, 360, col, -1, cv2.LINE_AA)

def shake(fr, t, amp, seed=0):
    if amp < 0.5: return fr
    r = random.Random(int(t * 1000) + seed)
    dx, dy, a = r.uniform(-amp, amp), r.uniform(-amp, amp), r.uniform(-amp, amp) * 0.04
    M = cv2.getRotationMatrix2D((W / 2, H / 2), a, 1 + amp / 900); M[0, 2] += dx; M[1, 2] += dy
    return cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)

# ---------- yazılar ----------
def text_rgba(txt, font, size, fill, stroke, sw, stroke2=None, sw2=0, pad=60):
    f = ImageFont.truetype(font, size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    bb = d0.textbbox((0, 0), txt, font=f, stroke_width=sw + sw2)
    im = Image.new("RGBA", (bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    o = (pad - bb[0], pad - bb[1])
    if stroke2: d.text(o, txt, font=f, fill=stroke2, stroke_width=sw + sw2, stroke_fill=stroke2)
    d.text(o, txt, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
    a = np.array(im); return cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA)

def paste_scaled(fr, rgba, x, y, sc, rot=0, alpha=1):
    if sc <= 0.01: return
    h, w = rgba.shape[:2]
    r = cv2.resize(rgba, (max(1, int(w * sc)), max(1, int(h * sc))), interpolation=cv2.INTER_LINEAR)
    if rot:
        hh, ww = r.shape[:2]; M = cv2.getRotationMatrix2D((ww / 2, hh / 2), rot, 1)
        r = cv2.warpAffine(r, M, (ww, hh), borderValue=(0, 0, 0, 0))
    paste_rgba(fr, r, x, y, alpha)

def sfx_text(fr, img, x, y, t, dur, rot=-8):
    if t < 0 or t > dur: return
    p = t / 0.12
    sc = 1.6 - 0.6 * ease(min(1, p), "out") if p < 1 else 1 + 0.03 * math.sin(t * 40) * max(0, 1 - t)
    al = min(1, (dur - t) / 0.15)
    paste_scaled(fr, img, x, y, sc, rot, al)

# ---------- görüntü işleme ----------
_vig = None; _grain = None
def finish(fr, fi):
    global _vig, _grain
    if _vig is None:
        r = np.sqrt(((_gx - W / 2) / (W * 0.75)) ** 2 + ((_gy - H / 2) / (H * 0.75)) ** 2)
        _vig = np.clip(1.08 - 0.42 * r ** 2.2, 0.55, 1).astype(np.float32)[..., None]
        rg = np.random.default_rng(1)
        _grain = [rg.normal(0, 4.5, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    small = cv2.resize(fr, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    br = cv2.threshold(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY), 205, 255, cv2.THRESH_TOZERO)[1]
    glow = cv2.GaussianBlur(cv2.bitwise_and(small, small, mask=(br > 0).astype(np.uint8)), (0, 0), 9)
    glow = cv2.resize(glow, (W, H), interpolation=cv2.INTER_LINEAR)
    f = fr.astype(np.float32) * _vig + glow.astype(np.float32) * 0.45
    g = cv2.resize(_grain[fi % 6], (W, H), interpolation=cv2.INTER_NEAREST)[..., None]
    return np.clip(f + g, 0, 255).astype(np.uint8)
