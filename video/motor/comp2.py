# Fan Spor Anime — Wan klipleriyle kurgu: kesmeler, hız, yazılar, sarsıntı
import sys, json, math, subprocess
sys.path.insert(0, "/root/mc")
from engine import *  # W,H,FPS, text/overlay/efekt yardımcıları

V = "/ComfyUI/output/flf/"
# (klip, kaynak başlangıç sn, kaynak bitiş sn, hız)  — kaynak 32 fps
CUTS = json.load(open("/root/mc/cuts.json"))
EV = json.load(open("/root/mc/events.json"))  # altyazı/etki zamanları

def load(clip, a, b, sp):
    vf = f"trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V + clip, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)

def caption(tag, txt, tagc):
    f = ImageFont.truetype(FT, 88); fs = ImageFont.truetype(FT, 42)
    im = Image.new("RGBA", (W, 480), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lines = []; cur = ""
    for w_ in txt.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) > 940 and cur: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    tw = d.textlength(tag, font=fs); y = 10
    d.rounded_rectangle([540 - tw / 2 - 18, y, 540 + tw / 2 + 18, y + 60], 12, fill=tuple(tagc) + (255,))
    d.text((540, y + 30), tag, font=fs, fill=(12, 12, 30), anchor="mm"); y += 86
    for l in lines:
        d.text((540, y + 50), l, font=f, fill="white", anchor="mm", stroke_width=9, stroke_fill="black"); y += 104
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)

def hud(clock, score, hl=0):
    im = Image.new("RGBA", (520, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FT, 54); fc = ImageFont.truetype(FT, 50)
    d.rounded_rectangle([0, 10, 180, 100], 14, fill=(255, 84, 30, 235)); d.text((90, 55), clock, font=fc, fill="white", anchor="mm")
    d.rounded_rectangle([190, 10, 515, 100], 14, fill=(10, 14, 40, 225))
    d.text((352, 55), score, font=f, fill=(255, 230, 120) if hl else "white", anchor="mm")
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)

def banner(t1, t2, s2=150):
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(FT, 66); f2 = ImageFont.truetype(FT, s2)
    w1 = d.textlength(t1, font=f1)
    d.rounded_rectangle([540 - w1 / 2 - 24, 20, 540 + w1 / 2 + 24, 116], 14, fill=(255, 84, 30, 255))
    d.text((540, 68), t1, font=f1, fill="white", anchor="mm")
    d.text((540, 250), t2, font=f2, fill="white", anchor="mm", stroke_width=12, stroke_fill="black")
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)

CAPI = [(c["a"], c["b"], caption(c["tag"], c["txt"], c["col"])) for c in EV["caps"]]
HUD1 = hud("89:47", "MAVİ 1-1 KIRMIZI"); HUD2 = hud("90:00", "MAVİ 2-1 KIRMIZI", 1)
TITLE = banner("FAN SPOR ANİME", "SON SANİYE"); END = banner("BU GOLE PUANIN KAÇ?", "1'DEN 10'A YAZ", 124)
DON = text_rgba("ドンッ!!", FJ, 210, (40, 40, 230), (255, 255, 255), 10, (0, 0, 0), 8)
GOAL = text_rgba("ゴール!!", FJ, 200, (40, 40, 230), (255, 255, 255), 10, (0, 0, 0), 8)
LOGO = cv2.imread("/root/mc/logo.png", cv2.IMREAD_UNCHANGED)

def main(out):
    frames = []; starts = []
    for c in CUTS:
        starts.append(len(frames) / FPS)
        fr = load(c[0], c[1], c[2], c[3]); frames.extend(list(fr))
    TOTAL = len(frames) / FPS; print("toplam", TOTAL, "kesmeler", [round(s, 2) for s in starts], flush=True)
    json.dump({"total": TOTAL, "starts": starts}, open("/root/mc/timing.json", "w"))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "slow", "-b:v", "16M", "-maxrate", "22M", "-bufsize", "32M",
                            "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    imp = EV["impact"]; goal = EV["goal"]
    for fi, f in enumerate(frames):
        T = fi / FPS; f = f.copy()
        # kesmelerde kısa zoom vuruşu
        for s in starts[1:]:
            dt = T - s
            if 0 <= dt < 0.18 and any(abs(s - p) < 0.05 for p in EV.get("punch", [])):
                k = 1 - ease(dt / 0.18, "out"); M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1 + 0.10 * k)
                f = cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        if 0 <= T - imp < 0.7:
            t = T - imp
            if t < 0.35: focus_lines(f, int(t * 30), 540, 760, 520, 120, alpha=0.55 * (1 - t / 0.35))
            sfx_text(f, DON, 540, 1180, t, 0.7, -6)
            f = shake(f, t, 30 * max(0, 1 - t / 0.6), 5)
        if 0 <= T - goal < 1.4:
            t = T - goal; sfx_text(f, GOAL, 540, 420, t, 1.4, -6); f = shake(f, t, 18 * max(0, 1 - t / 0.8), 9)
        if T < 2.6:
            p = ease(min(1, (T - 0.2) / 0.4), "out"); paste_scaled(f, TITLE, 540, 430, 0.6 + 0.4 * p, 0, max(0, min(p, (2.6 - T) / 0.25)))
        if T < EV["hud_off"]: paste_rgba(f, HUD1, W - 300, 135, 1.0)
        if T > EV["hud2"]: paste_rgba(f, HUD2, W - 300, 135, 1.0)
        for a, b, im in CAPI:
            if a <= T <= b: paste_rgba(f, im, 540, 1640, min(1, (T - a) / 0.12, (b - T) / 0.12))
        if T > EV["end"]:
            p = ease(min(1, (T - EV["end"]) / 0.3), "out"); paste_scaled(f, END, 540, 1600, 0.7 + 0.3 * p, 0, p)
        if LOGO is not None: paste_rgba(f, LOGO, 165, 130, 1.0)
        enc.stdin.write(f.tobytes())
    enc.stdin.close(); enc.wait(); print("RENDER DONE", flush=True)

if __name__ == "__main__":
    main(sys.argv[1])
