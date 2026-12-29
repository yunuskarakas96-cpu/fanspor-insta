"""Fan Spor kapak kalıbı "NEON GECE" (30 Aralık 2026, kullanıcının seçimi): bütün Shorts/Reels kapakları. 1080x1920.
Koyu yeşil bulanık stat + bulanık büyük kulüp logosu, kareyi dolduran TEK oyuncu, altta 3 satır: etiket / beyaz ad / neon vurgu.

Ayar video/kapaklar.json içinde (proje adı -> ayar) ya da senaryo.json "kapak" altında:
  kesim: projeler altından png | etiket, ust, buyuk: yazılar | logo: logolar/<ad>.png | st: zemin no (1-4, 4 = Kadıköy)
  yuz: [x,y,genişlik] kesimdeki yüz (bulunamazsa) | boy, dx, dy: ince ayar | kesim2: ikinci oyuncu | siluet: true (Futbolcuyu Tahmin Et)
Çalıştırma: python3 video/kapak_neon.py <proje> [proje...]   (KROM = chrome-headless-shell yolu; X4 = Real-ESRGAN x4 onnx, varsa küçük foto büyütülür)
"""
import glob, html, json, os, subprocess, sys, tempfile
import cv2, numpy as np
from PIL import Image, ImageFilter
BU = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(BU); PRJ = os.path.join(BU, "projeler"); KY = os.path.join(BU, "kapak_yeni")
sys.path.insert(0, BU)
from kapak import yuz_bul
KROM = os.environ.get("KROM") or (glob.glob("/opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell") or ["chromium"])[0]
X4 = os.environ.get("X4", "/home/claude/w/x4.onnx")
LIME = "#C8FF00"
SP = "M370 560C370 440 450 372 560 372C680 372 758 442 758 548C758 632 710 676 658 718C612 755 598 780 598 846L598 872L486 872L486 834C486 748 520 706 574 662C616 628 638 602 638 556C638 510 608 482 562 482C514 482 484 512 482 572Z"
_s = None


def buyut(b):
    global _s
    import onnxruntime as ort
    _s = _s or ort.InferenceSession(X4)
    h, w = b.shape[:2]; f = b[..., ::-1].astype(np.float32) / 255; o = np.zeros((h * 4, w * 4, 3), np.float32)
    for y in range(0, h, 256):
        for x in range(0, w, 256):
            y0, x0 = max(0, y - 12), max(0, x - 12); ye, xe = min(h, y + 256), min(w, x + 256)
            r = _s.run(None, {"in": f[y0:min(h, y + 268), x0:min(w, x + 268)].transpose(2, 0, 1)[None]})[0][0].transpose(1, 2, 0)
            o[y * 4:ye * 4, x * 4:xe * 4] = r[(y - y0) * 4:(ye - y0) * 4, (x - x0) * 4:(xe - x0) * 4]
    k = cv2.resize(b, (w * 4, h * 4), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    return np.clip(o.clip(0, 1)[..., ::-1] * 255 * .72 + k * .28, 0, 255).astype(np.uint8)


def oyuncu(k, s, d, cx, yuz_en, tepe):
    """Kesimi kapaktaki son boyuna getirir; (html, dosya, sol, üst, genişlik) döner."""
    im = Image.open(os.path.join(PRJ, k["kesim" + s])).convert("RGBA")
    if k.get("kirp" + s): im = im.crop(k["kirp" + s])
    kutu = im.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox(); im = im.crop(kutu)
    yz = k.get("yuz" + s) or yuz_bul(im)
    if not yz:
        yz = (im.width * .35, im.height * .06, im.width * .3); print("  UYARI yüz bulunamadı:", k["kesim" + s], im.size)
    r = yuz_en / yz[2] * k.get("boy" + s, 1); w, h = round(im.width * r), round(im.height * r)
    a = np.asarray(im).copy(); al = a[..., 3]
    rgb = a[..., :3][..., ::-1].copy()
    m = al < 200                                                       # kenar rengini içeriden al: saçak kalmasın
    if m.any(): rgb = cv2.inpaint(rgb, ((al < 200) & (al > 4)).astype(np.uint8), 3, cv2.INPAINT_TELEA) if im.width < 2200 else rgb
    if r * 2 > 1.6 and os.path.exists(X4):
        rgb = buyut(rgb)
    rgb = cv2.resize(rgb, (w * 2, h * 2), interpolation=cv2.INTER_AREA if rgb.shape[1] > w * 2 else cv2.INTER_CUBIC)
    al = cv2.resize(al, (w * 2, h * 2), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    if k.get("yumusat"):                                               # tırtıklı hazır kesim: içeri al, kenarı yuvarla
        n = int(k["yumusat"]) * 2; al = cv2.erode(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n * 2 + 1, n * 2 + 1)))
        al = np.clip((cv2.GaussianBlur(al, (0, 0), n * 1.1) - 95) * 5, 0, 255)
    al = cv2.GaussianBlur(al, (0, 0), max(1.2, r * 1.1)); al = np.clip((al - 110) * 255 / 110, 0, 255)
    x, y = round(cx + k.get("dx" + s, 0) - (yz[0] + yz[2] / 2) * r), tepe + k.get("dy" + s, 0)
    if k.get("siluet"):                                                # içteki delikleri doldur (forma yazısı ipucu vermesin)
        kn, _ = cv2.findContours((al > 60).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        dl = np.zeros(al.shape, np.uint8); cv2.drawContours(dl, kn, -1, 255, -1); dl = cv2.erode(dl, np.ones((5, 5), np.uint8)); al = np.maximum(al, dl.astype(np.float32))
        al[int((900 - y) * 2):] = np.maximum(al[int((900 - y) * 2):], cv2.morphologyEx(al[int((900 - y) * 2):], cv2.MORPH_CLOSE, np.ones((61, 61), np.uint8))) if y < 900 else 0
    if k.get("siluet") and y + h < 1950:                               # siluet alta kadar uzar
        ek = (1950 - y - h) * 2; al = np.vstack([al[:-6], np.repeat(al[-7:-6], ek + 6, 0)]); rgb = np.vstack([rgb, np.repeat(rgb[-1:], ek, 0)]); h += ek // 2
    if y + h < 1700: al *= np.clip((h * 2 - np.arange(h * 2)) / 420, 0, 1)[:, None]
    if k.get("renk"): rgb = np.clip(rgb * np.array(k["renk"][::-1], np.float32), 0, 255).astype(np.uint8)
    if k.get("siluet"):
        mz = np.where(al[..., None] > 128, rgb, np.array([0, 255, 200], np.uint8)); n = max(8, round(w / 56))
        mz = cv2.resize(cv2.resize(mz.astype(np.uint8), (n, round(h * n / w)), interpolation=cv2.INTER_AREA), (w * 2, h * 2), interpolation=cv2.INTER_NEAREST)
        cv2.imwrite(os.path.join(d, "moz.png"), mz); rgb = np.zeros_like(rgb)
    f = os.path.join(d, f"o{s}.png"); cv2.imwrite(f, np.dstack([rgb, al.astype(np.uint8)]))
    flt = "drop-shadow(0 0 1.5px %s) drop-shadow(0 0 22px %s55)" % (LIME, LIME) if k.get("siluet") else "contrast(1.06) saturate(1.04) drop-shadow(0 0 40px rgba(0,0,0,.45))"
    st = f"width:{w}px;left:{x}px;top:{y}px;"
    h1 = f'<img class="a" src="{f}" style="{st}filter:{flt}">'
    if k.get("siluet"):
        mk = f"url(&quot;data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920'><path d='{SP}'/><circle cx='542' cy='962' r='68'/></svg>&quot;)"
        h1 += f'<div class="f" style="-webkit-mask-image:{mk};-webkit-mask-size:1080px 1920px"><div class="f" style="background:{LIME}"></div><img class="a" src="{d}/moz.png" style="{st}filter:brightness(1.12) contrast(1.12) saturate(1.25)"></div><svg class="f" width="1080" height="1920"><g fill="none" stroke="{LIME}" stroke-width="9"><path d="{SP}"/><circle cx="542" cy="962" r="68"/></g></svg>'
    return h1


def ciz(k, yol):
    with tempfile.TemporaryDirectory() as d:
        yz = "".join(f"@font-face{{font-family:Ar;src:url({KY}/yazi/archivo-{s}-standard-normal.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:{u}}}" for s, u in (("latin", "U+0000-00FF,U+2000-206F,U+20AC"), ("latin-ext", "U+0100-02BA")))
        css = yz + """*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Ar;background:#040906}.a{position:absolute}.f{position:absolute;inset:0}
.t{white-space:nowrap;line-height:.86;font-weight:900;font-stretch:62%;letter-spacing:-.008em;word-spacing:.1em;width:max-content}.gren{position:absolute;inset:0;opacity:.10;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2'/><feColorMatrix type='saturate' values='0'/></filter><rect width='400' height='400' filter='url(%23n)'/></svg>")}"""
        h = f'<div class="a" style="inset:-80px;background:url({KY}/zemin/st{k.get("st", 1)}.jpg) 50% 30%/cover;filter:blur(12px) grayscale(1) brightness(.95) contrast(1.35)"></div><div class="f" style="background:#0e8a3c;mix-blend-mode:multiply"></div><div class="f" style="background:radial-gradient(60% 34% at 50% 30%,rgba(120,255,120,.28),transparent)"></div>'
        if k.get("logo"):
            h += f'<img class="a" src="{KOK}/logolar/{k["logo"]}.png" style="width:800px;height:800px;object-fit:contain;left:{k.get("logo_x", 430)}px;top:130px;opacity:.6;transform:rotate(-7deg);filter:blur(8px)">'
        h += '<div class="f" style="background:radial-gradient(90% 55% at 50% 42%,transparent 40%,rgba(4,7,8,.7) 100%)"></div>'
        if k.get("kesim2"): h += oyuncu(k, "2", d, 765, 262, 300) + oyuncu(k, "", d, 315, 262, 300)
        else: h += oyuncu(k, "", d, 540, 400 if k.get("siluet") else 335, 235)
        h += '<div class="f" style="background:linear-gradient(180deg,rgba(4,9,6,.45) 0%,transparent 16%,transparent 48%,rgba(4,9,6,.55) 60%,rgba(4,9,6,.82) 70%,#040906 86%)"></div><div class="gren"></div>'
        e = html.escape
        h += f'<div class="a" style="left:60px;bottom:250px;width:960px;display:flex;flex-direction:column;align-items:flex-start;gap:40px"><div style="display:flex;align-items:center;gap:22px"><div style="width:80px;height:12px;background:{LIME}"></div><span id="e" style="font-weight:800;font-stretch:100%;font-size:44px;letter-spacing:.04em;color:#fff;white-space:nowrap;text-shadow:0 2px 14px rgba(0,0,0,.8)">{e(k["etiket"])}</span></div><div class="t w" style="color:#fff">{e(k["ust"])}</div><div class="t w" style="color:{LIME}">{e(k["buyuk"])}</div></div><img class="a" src="{BU}/marka/logo.png" style="height:118px;left:64px;top:150px">'
        js = '<script>document.fonts.ready.then(()=>{document.querySelectorAll(".w").forEach(e=>{e.style.fontSize="100px";e.style.fontSize=Math.min(270,96000/e.getBoundingClientRect().width)+"px"});let q=document.getElementById("e"),w=q.getBoundingClientRect().width;if(w>856)q.style.fontSize=44*856/w+"px"})</script>'
        p = os.path.join(d, "k.html"); open(p, "w", encoding="utf-8").write(f"<!doctype html><meta charset=utf-8><style>{css}</style><body>{h}{js}</body>")
        subprocess.run([KROM, "--no-sandbox", "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1920", "--virtual-time-budget=6000", f"--screenshot={d}/k.png", "file://" + p], capture_output=True, check=True)
        Image.open(d + "/k.png").convert("RGB").resize((1080, 1920), Image.LANCZOS).save(yol, quality=95, subsampling=0)
    print("kapak:", yol)


def uret(ad):
    ad = os.path.basename(os.path.normpath(ad)); K = json.load(open(os.path.join(BU, "kapaklar.json"), encoding="utf-8"))
    k = K.get(ad) or json.load(open(os.path.join(PRJ, ad, "senaryo.json"), encoding="utf-8"))["kapak"]
    ciz(k, os.path.join(os.environ.get("KAPAK_CIKTI") or os.path.join(PRJ, ad), (ad + ".jpg") if os.environ.get("KAPAK_CIKTI") else "kapak.jpg"))


if __name__ == "__main__":
    for a in sys.argv[1:]: uret(a)
