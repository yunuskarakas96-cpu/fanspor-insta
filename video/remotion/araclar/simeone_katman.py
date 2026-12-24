"""Simeone 15 yıl katmanları (sane_katman yöntemi)."""
import cv2, numpy as np, os, json, subprocess
R = '/home/claude/fanspor-insta/'
U = R + 'video/projeler/simeone-15-yil/'
O = R + 'video/remotion/public/sim/'
os.makedirs(O, exist_ok=True)
rng = np.random.default_rng(11)
SZ = {}

def sharp(b, a=.5, s=1.6):
    return np.clip(b.astype(np.float32) * (1 + a) - cv2.GaussianBlur(b, (0, 0), s).astype(np.float32) * a, 0, 255)

def cut(src, name, k=1, rim=(80, 170, 255), rimw=14, rs=.9, sat=.95, con=1.12, keep=None, erode=1):
    im = cv2.imread(src, -1); b = im[..., :3]; a = im[..., 3].astype(np.float32) / 255
    if keep is not None:  # yalnız bu çokgenin içi
        m = np.zeros(a.shape, 'uint8'); cv2.fillPoly(m, [np.array(keep, np.int32)], 1); a *= cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)
    a = np.clip((a - .12) / .8, 0, 1); a[a < .04] = 0
    n, l, st, _ = cv2.connectedComponentsWithStats((a > .3).astype('uint8'))
    if n > 1:
        kp = np.isin(l, [i for i in range(1, n) if st[i, 4] > .03 * st[1:, 4].max()]); a *= cv2.dilate(kp.astype('uint8'), np.ones((9, 9)))
    core = cv2.erode((a > .95).astype(np.float32), np.ones((3, 3)), iterations=2)
    num = cv2.GaussianBlur(b.astype(np.float32) * core[..., None], (0, 0), 4); den = cv2.GaussianBlur(core, (0, 0), 4)[..., None]
    fill = np.where(den > 1e-3, num / np.maximum(den, 1e-3), b); mm = (1 - core)[..., None] * np.clip(den * 4, 0, 1)
    b = (b * (1 - mm * .8) + fill * mm * .8).astype('uint8')
    if k != 1:
        b = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); a = cv2.resize(a, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    if erode: a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3)), iterations=erode), (0, 0), .8)
    f = sharp(b) / 255
    y = (f @ np.array([.114, .587, .299], np.float32))[..., None]; f = y + (f - y) * sat
    f = np.clip((f - .5) * con + .49, 0, 1); f += (1 - y) ** 3 * np.array([.05, .02, .0], np.float32)
    pad = cv2.copyMakeBorder(a, 0, 60, 0, 0, cv2.BORDER_REPLICATE)
    ins = pad - cv2.GaussianBlur(pad, (0, 0), rimw); gb = cv2.GaussianBlur(pad, (0, 0), rimw / 2)
    gy = cv2.Sobel(gb, cv2.CV_32F, 0, 1); gx = cv2.Sobel(gb, cv2.CV_32F, 1, 0); mg = np.sqrt(gx * gx + gy * gy) + 1e-5
    r = (np.clip(ins * 2, 0, 1) * np.clip(.55 + .45 * gy / mg + .25 * np.abs(gx / mg), 0, 1))[:a.shape[0]]
    r = r[..., None] * (.35 + .65 * y) * rs
    f = 1 - (1 - np.clip(f, 0, 1)) * (1 - r * np.array(rim, np.float32) / 255)
    o = np.dstack([(f * 255).clip(0, 255), a * 255]).astype('uint8'); x, y0, w, h = cv2.boundingRect((a > .1).astype('uint8'))
    cv2.imwrite(O + name + '.png', o[y0:y0 + h, x:x + w]); SZ[name] = [x, y0, w, h, k]; print(name, SZ[name])

def grade(b, sat=.75, con=1.1, br=.8, tint=(1.08, 1, .94)):
    f = b.astype(np.float32) / 255; y = f.mean(2, keepdims=True); f = (y + (f - y) * sat); f = ((f - .5) * con + .5) * br * np.array(tint, np.float32)
    return (f.clip(0, 1) * 255).astype('uint8')

def bgblur(p, name, s, tint, br, crop=None, sat=.6):
    b = cv2.imread(p)
    if crop: y0, y1, x0, x1 = crop; b = b[y0:y1, x0:x1]
    h, w = b.shape[:2]; t = 1180 / 2080
    if w / h > t: x = (w - int(h * t)) // 2; b = b[:, x:x + int(h * t)]
    else: b = b[:int(w / t)]
    b = cv2.resize(b, (590, 1040), interpolation=cv2.INTER_CUBIC); b = cv2.GaussianBlur(b, (0, 0), s)
    b = grade(b, sat, 1.35, br, tint); b = cv2.resize(b, (1180, 2080), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    b += rng.normal(0, 1.6, b.shape); cv2.imwrite(O + name + '.jpg', b.clip(0, 255).astype('uint8'), [1, 90])

ALT = (80, 200, 255); KIR = (70, 70, 255); BUZ = (255, 210, 120)  # BGR
K = U + 'kesim/'; F = U + 'foto/'
cut(K + 'kenar.png', 'kenar', 1.15, KIR, rs=.8, sat=.95, con=1.12)
cut(K + 'profil.png', 'profil', 1, BUZ, rs=.7, sat=.9)
cut(K + 'facepalm.png', 'facepalm', 1.4, KIR, rs=.8, sat=.7)
cut(K + 'uzgun.png', 'uzgun', 1.15, BUZ, rs=.6, sat=.95)
cut(K + 'havada21.png', 'havada', 1, ALT, rs=.8, keep=[[0, 0], [1008, 0], [1008, 430], [860, 580], [850, 900], [560, 940], [390, 960], [230, 850], [90, 790]])
def tam(src, name, x0, x1, w=1200, h=2134, **kw):
    im = cv2.imread(F + src); hh = int((x1 - x0) * h / w); y0 = kw.pop('y0', 0); im = im[y0:y0 + hh, x0:x1]
    im = cv2.resize(im, (w, h), interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(O + name + '.jpg', grade(sharp(im, .4).astype('uint8'), **{'sat': .95, 'con': 1.12, 'br': .92, 'tint': (1.02, 1, .98), **kw}), [1, 92])
# şampiyonluk fotoğrafları: üst üste iki yarım ekran
tam('lig_2014.jpg', 'p14', 170, 860, 1140, 1010, y0=30)
tam('lig_2021.jpg', 'p21', 262, 878, 1140, 1010, y0=285)
tam('lyon_2018.jpg', 'lyon', 0, 1080)
tam('metropolitano.jpg', 'metro', 150, 1050, br=.75)
tam('metropolitano2.jpg', 'metro2', 150, 1050, br=.85)
bgblur(F + 'lyon_2018.jpg', 'bg_altin', 12, (.5, .8, 1.4), .5)
bgblur(F + 'lyon_2018.jpg', 'bg_kirmizi', 10, (.6, .6, 1.5), .5)
bgblur(F + 'final_uzgun.jpg', 'bg_gri', 10, (1.15, 1.0, .9), .45, sat=.15)
bgblur(F + 'metropolitano2.jpg', 'bg_stat', 4, (1.15, .95, 1.0), .6)
# duman ve gren
def fbm(w, h, o=6, base=3):
    out = np.zeros((h, w), np.float32); amp = 1
    for i in range(o):
        n = base * 2 ** i; g = rng.random((n * h // w + 1, n)).astype(np.float32); g = np.hstack([g, g[:, :1]])
        z = cv2.resize(g, (w + w // n, h), interpolation=cv2.INTER_CUBIC)[:, :w]; out += z * amp; amp *= .52
    out -= out.min(); return out / out.max()
s = fbm(1600, 1200); s = np.clip((s - .42) * 2.2, 0, 1) ** 1.4 * np.sin(np.linspace(0, np.pi, 1200))[:, None]
s = np.hstack([s, s[:, ::-1]])  # dikişsiz tekrar
cv2.imwrite(O + 'duman.png', np.dstack([np.full((1200, 3200, 3), 255, 'uint8'), (s * 255).astype('uint8')]))
g = rng.normal(128, 44, (512, 512)).clip(0, 255).astype('uint8'); cv2.imwrite(O + 'gren.png', cv2.GaussianBlur(g, (0, 0), .7))
json.dump(SZ, open(R + 'video/remotion/src/simeone_olcu.json', 'w')); print(SZ)
