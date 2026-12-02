#!/usr/bin/env python3
"""Animasyonlu reels motoru (1080x1920, 30 fps).
Yapı: HOOK (ilk 1.6 sn, vurucu yazı) -> slaytlar (yukarı kayarak giriş, yavaş zoom, kaydırmalı geçiş,
istatistik çubukları dolarak) -> hook tarzı takip kapanışı. Üstte hikaye tarzı ilerleme çubukları."""
import math, os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import pro_templates as T

VW, VH, FPS = 1080, 1920, 30


def ease_out(t):
    return 1 - (1 - min(max(t, 0), 1)) ** 3


def ease_in_out(t):
    t = min(max(t, 0), 1)
    return 3 * t * t - 2 * t * t * t


def bg_from(card):
    """Kartın bulanık, karartılmış hali dikey arka planı doldurur."""
    r = max(VW / card.width, VH / card.height)
    b = card.resize((int(card.width * r) + 2, int(card.height * r) + 2)).filter(ImageFilter.GaussianBlur(40))
    l, t = (b.width - VW) // 2, (b.height - VH) // 2
    b = b.crop((l, t, l + VW, t + VH))
    return ImageEnhance.Brightness(b).enhance(0.45)


def progress_bars(frame, n, idx, t):
    d = ImageDraw.Draw(frame, "RGBA")
    gap, x0, w_all = 10, 40, VW - 80
    w = (w_all - gap * (n - 1)) / n
    for i in range(n):
        x = x0 + i * (w + gap)
        d.rounded_rectangle([x, 60, x + w, 68], radius=4, fill=(255, 255, 255, 70))
        fill = 1 if i < idx else (t if i == idx else 0)
        if fill > 0:
            d.rounded_rectangle([x, 60, x + max(8, w * fill), 68], radius=4, fill=(255, 255, 255, 235))


def place(frame, card, scale, dx=0, dy=0, alpha=1.0):
    cw, ch = int(1080 * scale), int(1350 * scale)
    c = card.resize((cw, ch), Image.LANCZOS) if scale != 1 else card
    x, y = (VW - cw) // 2 + int(dx), (VH - ch) // 2 + int(dy)
    shadow = Image.new("RGBA", (cw + 80, ch + 80), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([40, 50, cw + 40, ch + 50], radius=36, fill=(0, 0, 0, int(160 * alpha)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(24))
    frame.paste(shadow, (x - 40, y - 40), shadow)
    mask = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw, ch], radius=28, fill=int(255 * alpha))
    frame.paste(c, (x, y), mask)


def hook_frames(text, first_card, n):
    base = bg_from(first_card)
    red = Image.new("RGB", (VW, VH), (90, 8, 12))
    base = Image.blend(base, red, 0.35)
    lines = text.upper().replace("i", "İ") if False else T.U(text)
    words = lines.split()
    # 2-3 satıra böl
    rows, cur = [], ""
    for w in words:
        if len(cur + " " + w) > 14 and cur:
            rows.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    rows.append(cur)
    for k in range(n):
        t = k / max(1, n - 1)
        f = base.copy()
        d = ImageDraw.Draw(f, "RGBA")
        s = 1.25 - 0.25 * ease_out(t * 2.2)
        shake = (math.sin(k * 2.7) * 10 * max(0, 1 - t * 5))
        size = int(150 * s)
        fnt = T.anton(size)
        y = VH / 2 - len(rows) * size * 0.55
        for i, row in enumerate(rows):
            col = T.GOLD if i == len(rows) - 1 else T.WHITE
            d.text((VW / 2 + shake, y), row, font=fnt, fill=col, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
            y += size * 1.1
        wipe = ease_out((t - 0.25) * 3)
        if wipe > 0:
            d.rectangle([VW / 2 - 300, y + 10, VW / 2 - 300 + 600 * wipe, y + 26], fill=T.CORAL)
        d.text((VW / 2, VH - 230), "FAN SPOR", font=T.anton(54), fill=(255, 255, 255, 200), anchor="mm")
        yield f


def build(post, card_paths, out_dir, render_fn):
    cards = [Image.open(p).convert("RGB") for p in card_paths]
    sps = float(post.get("seconds_per_slide", 3.0))
    hook = post.get("hook") or " ".join(post["slides"][0].get("headline", ["Fan Spor"]))
    music = post.get("music")
    mp4 = os.path.join(out_dir, "reel.mp4")
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-"]
    if music and os.path.exists(music):
        cmd += ["-i", music, "-shortest", "-c:a", "aac", "-b:a", "160k"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    w = proc.stdin.write

    for f in hook_frames(hook, cards[0], int(1.6 * FPS)):
        w(f.tobytes())

    n = len(cards)
    per = int(sps * FPS)
    trans = int(0.35 * FPS)
    for i, card in enumerate(cards):
        bg = bg_from(card)
        slide = post["slides"][i]
        stat_frames = []
        if slide.get("template") == "stat":
            tmp = os.path.join(out_dir, "_stat_tmp.jpg")
            for k in range(12):
                s2 = dict(slide, _progress=(k + 1) / 12)
                render_fn(s2, tmp, set())
                stat_frames.append(Image.open(tmp).convert("RGB"))
        for k in range(per):
            t = k / per
            f = bg.copy()
            cur = card
            if stat_frames:
                si = min(len(stat_frames) - 1, max(0, int((k - trans) / 1.5)))
                cur = stat_frames[si] if k < trans + 18 else card
            enter = ease_out(k / trans) if k < trans else 1
            zoom = 0.86 + 0.03 * ease_in_out(t)
            if i == 0:
                place(f, cur, zoom * (0.9 + 0.1 * enter), dy=(1 - enter) * 260, alpha=enter)
            else:
                place(f, cur, zoom, dx=(1 - enter) * VW * 0.9)
                if k < trans:  # önceki kart sola kayarak çıkar
                    prev = cards[i - 1]
                    place(f, prev, 0.89, dx=-enter * VW * 0.9, alpha=1 - enter * 0.5)
            progress_bars(f, n, i, t)
            w(f.convert("RGB").tobytes())

    # kapanış: hook tarzı takip / profili ziyaret et animasyonu
    import outro
    seed = post.get("id") or hook
    for f in outro.reel_frames(seed, post.get("cta_hook")):
        progress_bars(f, n, n, 0)
        w(f.convert("RGB").tobytes())
    proc.stdin.close()
    proc.wait()
    return mp4
