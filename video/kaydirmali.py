"""Neon Gece kaydırmalı gönderi (4:5, 1080x1350). python3 video/kaydirmali.py <proje> [kare no]
projeler/<proje>/kaydirmali.json: [{"foto":[[dosya, x,y,w,h, odak%x, odak%y, yakınlık, (clip-path)]], "etiket","ust","buyuk","alt"}]"""
import sys, os, json, html, subprocess, tempfile, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kapak_neon as K
from PIL import Image
KY = K.KY; BU = K.BU; PRJ = K.PRJ; L = K.LIME; W, H = 1080, 1350
yz = "".join(f"@font-face{{font-family:Ar;src:url({KY}/yazi/archivo-{s}-standard-normal.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:{u}}}" for s, u in (("latin", "U+0000-00FF,U+2000-206F,U+20AC"), ("latin-ext", "U+0100-02BA")))
CSS = yz + "*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Ar;background:#040906}.a{position:absolute}.f{position:absolute;inset:0}.t{white-space:nowrap;line-height:.86;font-weight:900;font-stretch:62%;letter-spacing:-.008em;word-spacing:.1em;width:max-content;text-shadow:0 6px 40px rgba(0,0,0,.55)}"


def keskin(p, en):
    """Küçük fotoğrafı Real-ESRGAN ile büyütür, önbelleğe alır."""
    o = "/tmp/kyd_" + os.path.relpath(p, PRJ).replace("/", "_") + ".jpg"
    if not os.path.exists(o):
        b = cv2.imread(p)
        if b.shape[1] < en * 2:
            b = K.buyut(b); r = min(1, 3000 / max(b.shape)); b = cv2.resize(b, None, fx=r, fy=r, interpolation=cv2.INTER_AREA)
        cv2.imwrite(o, b, [1, 95])
    return o


def kare(proje, s, n, top, yol):
    e = html.escape; h = ""
    for q in s["foto"]:
        f, x, y, w, hh, ox, oy, z = q[:8]; cp = f"clip-path:{q[8]};" if len(q) > 8 and q[8] else ""; r = os.path.join(PRJ, f); cp += q[9] if len(q) > 9 else ""
        h += f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;overflow:hidden;{cp}"><img src="{keskin(r, w)}" style="width:100%;height:100%;object-fit:cover;object-position:{ox}% {oy}%;transform:scale({z});transform-origin:{ox}% {oy}%;filter:contrast(1.05) saturate(.92)"></div>'
    for x1, y1, x2, y2 in s.get("cizgi", []):
        h += f'<svg class="f" width="{W}" height="{H}"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{L}" stroke-width="7" style="filter:drop-shadow(0 0 14px {L})"/></svg>'
    k = s.get("kara", 50)
    h += f'<div class="f" style="background:#0e8a3c;mix-blend-mode:soft-light;opacity:.55"></div><div class="f" style="background:linear-gradient(180deg,rgba(4,9,6,.55) 0%,transparent 17%,transparent {k}%,rgba(4,9,6,.62) {k+14}%,rgba(4,9,6,.92) {k+27}%,#040906 100%)"></div>'
    h += f'<img class="a" src="{BU}/marka/logo.png" style="height:98px;left:56px;top:52px"><div class="a" style="right:56px;top:84px;display:flex;gap:9px">' + "".join(f'<i style="width:{34 if i == n else 12}px;height:12px;border-radius:6px;background:{L if i == n else "rgba(255,255,255,.45)"}"></i>' for i in range(top)) + "</div>"
    h += '<div class="a" style="left:56px;bottom:62px;width:968px;display:flex;flex-direction:column;align-items:flex-start;gap:30px">'
    if s.get("etiket"): h += f'<div style="display:flex;align-items:center;gap:18px"><div style="width:62px;height:9px;background:{L}"></div><span style="font-weight:800;font-size:34px;letter-spacing:.04em;color:#fff;white-space:nowrap;text-shadow:0 2px 14px rgba(0,0,0,.9)">{e(s["etiket"])}</span></div>'
    for a, c in (("ust", "#fff"), ("buyuk", L)):
        if s.get(a): h += f'<div class="t w" data-m="{s.get("m", 190)}" style="color:{c}">{e(s[a])}</div>'
    if s.get("alt"): h += f'<div style="font-weight:600;font-size:37px;line-height:1.32;color:rgba(255,255,255,.93);text-shadow:0 2px 14px rgba(0,0,0,.9)">{e(s["alt"])}</div>'
    h += "</div>"
    js = '<script>document.fonts.ready.then(()=>document.querySelectorAll(".w").forEach(e=>{e.style.fontSize="100px";e.style.fontSize=Math.min(+e.dataset.m,96800/e.getBoundingClientRect().width)+"px"}))</script>'
    with tempfile.TemporaryDirectory() as d:
        open(d + "/k.html", "w").write(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{h}{js}</body>")
        subprocess.run([K.KROM, "--no-sandbox", "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=2", f"--window-size={W},{H}", "--virtual-time-budget=6000", f"--screenshot={d}/k.png", f"file://{d}/k.html"], capture_output=True, check=True)
        Image.open(d + "/k.png").convert("RGB").save(yol, quality=94, subsampling=0)


if __name__ == "__main__":
    p = os.path.join(PRJ, sys.argv[1]); S = json.load(open(p + "/kaydirmali.json")); os.makedirs(p + "/kare", exist_ok=True); sec = [int(x) for x in sys.argv[2:]]
    for i, s in enumerate(S):
        if not sec or i + 1 in sec: kare(p, s, i, len(S), f"{p}/kare/{i+1}.jpg")
    c = Image.new("RGB", (4 * 540 + 30, ((len(S) + 3) // 4) * 685), "#333")
    for i in range(len(S)):
        if os.path.exists(f"{p}/kare/{i+1}.jpg"): c.paste(Image.open(f"{p}/kare/{i+1}.jpg").resize((540, 675)), (i % 4 * 550, i // 4 * 685))
    c.save("/tmp/kyd.jpg")
