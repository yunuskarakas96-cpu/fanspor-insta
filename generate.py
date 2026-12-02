#!/usr/bin/env python3
"""Paylaşım üretici: bir post JSON'undan Instagram görseli, carousel veya reels üretir.

Kullanım:
    python3 generate.py posts/2026-11-29_01.json
Çıktı: output/<post_id>/ altında slide_*.jpg, (reels ise) reel.mp4 ve caption.txt
"""
import json, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
B = CFG["brand"]

SIZES = {"feed": (1080, 1350), "reel": (1080, 1920)}


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def tr_upper(t):
    return t.replace("i", "İ").replace("ı", "I").upper()


def font(bold, size):
    return ImageFont.truetype(B["font_bold"] if bold else B["font_regular"], size)


def gradient(w, h):
    top, bot = hex2rgb(B["bg_top"]), hex2rgb(B["bg_bottom"])
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return img


def background(w, h, photo=None):
    if photo and os.path.exists(photo):
        im = Image.open(photo).convert("RGB")
        r = max(w / im.width, h / im.height)
        im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1))
        l, t = (im.width - w) // 2, (im.height - h) // 2
        im = im.crop((l, t, l + w, t + h))
        # okunabilirlik için alt kısmı karart
        shade = Image.new("L", (w, h))
        sd = ImageDraw.Draw(shade)
        for y in range(h):
            sd.line([(0, y), (w, y)], fill=int(60 + 170 * (y / h)))
        black = Image.new("RGB", (w, h), (0, 0, 0))
        return Image.composite(black, im, shade)
    return gradient(w, h)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        test = (cur + " " + wd).strip()
        if draw.textlength(test, font=fnt) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, max_w, max_h, start, minimum, bold=True, spacing=1.18):
    size = start
    while size >= minimum:
        f = font(bold, size)
        lines = wrap(draw, text, f, max_w)
        if len(lines) * size * spacing <= max_h:
            return f, lines, size
        size -= 4
    f = font(bold, minimum)
    return f, wrap(draw, text, f, max_w), minimum


def draw_score(d, slide, w, y, fmt):
    """Skor kartı: ev sahibi - skor - deplasman."""
    pad, txt, accent, muted = 80, hex2rgb(B["text"]), hex2rgb(B["accent"]), hex2rgb(B["muted"])
    box_h = 300
    d.rounded_rectangle([pad, y, w - pad, y + box_h], radius=36, fill=(6, 22, 16), outline=accent, width=4)
    sf = font(True, 130)
    score = f"{slide['home_score']}-{slide['away_score']}"
    sw = d.textlength(score, font=sf)
    d.text(((w - sw) / 2, y + 55), score, font=sf, fill=accent)
    for name, side in ((slide["home"], 0), (slide["away"], 1)):
        ns = 44
        while ns > 24 and max(d.textlength(x, font=font(True, ns)) for x in name.split()) > 210:
            ns -= 2
        nf = font(True, ns); lines = wrap(d, name, nf, 210)
        cx = pad + 135 if side == 0 else w - pad - 135
        ty = y + (box_h - len(lines) * ns * 1.18) / 2
        for ln in lines:
            d.text((cx - d.textlength(ln, font=nf) / 2, ty), ln, font=nf, fill=txt)
            ty += ns * 1.18
    if slide.get("score_note"):
        nf = font(False, 32)
        d.text(((w - d.textlength(slide["score_note"], font=nf)) / 2, y + box_h + 24),
               slide["score_note"], font=nf, fill=muted)
        return y + box_h + 90
    return y + box_h + 40


def draw_table(d, slide, w, y, bottom):
    """Puan tablosu: rows = [[sıra, takım, puan], ...]; highlight = takım adı."""
    pad, txt, accent, muted = 80, hex2rgb(B["text"]), hex2rgb(B["accent"]), hex2rgb(B["muted"])
    rows = slide["rows"]
    hdr = slide.get("columns", ["#", "Takım", "P"])
    rh = min(96, int((bottom - y - 70) / (len(rows) + 1)))
    f, fb = font(False, int(rh * 0.42)), font(True, int(rh * 0.42))
    d.text((pad + 10, y), hdr[0], font=fb, fill=muted)
    d.text((pad + 110, y), hdr[1], font=fb, fill=muted)
    d.text((w - pad - 10 - d.textlength(hdr[2], font=fb), y), hdr[2], font=fb, fill=muted)
    y += rh
    for r in rows:
        hl = r[1] in slide.get("highlight", [])
        if hl:
            d.rounded_rectangle([pad - 10, y - 14, w - pad + 10, y + rh - 22], radius=14, fill=accent)
        col = (10, 10, 10) if hl else txt
        d.text((pad + 10, y), str(r[0]), font=fb, fill=col)
        d.text((pad + 110, y), str(r[1]), font=fb if hl else f, fill=col)
        p = str(r[2]); d.text((w - pad - 10 - d.textlength(p, font=fb), y), p, font=fb, fill=col)
        y += rh
    return y


def render_slide(slide, fmt, out_path, index=None, total=None):
    w, h = SIZES[fmt]
    img = background(w, h, slide.get("photo"))
    d = ImageDraw.Draw(img)
    pad = 80
    accent, txt, muted = hex2rgb(B["accent"]), hex2rgb(B["text"]), hex2rgb(B["muted"])

    # Etiket (SON DAKİKA / BİLİYOR MUYDUN? vb.)
    y = 110 if fmt == "feed" else int(h * 0.30) - 110
    label = slide.get("label")
    if label:
        lf = font(True, 34)
        lw = d.textlength(tr_upper(label), font=lf)
        d.rounded_rectangle([pad, y, pad + lw + 44, y + 64], radius=14, fill=accent)
        d.text((pad + 22, y + 12), tr_upper(label), font=lf, fill=(15, 15, 15))
        y += 110

    # Başlık
    has_photo = bool(slide.get("photo"))
    area_h = (h * 0.42) if not has_photo else (h * 0.30)
    if slide.get("layout"):
        area_h = h * 0.16
    if has_photo:
        y = int(h * 0.52)
    elif fmt == "reel":
        y = int(h * 0.30)
    hf, hlines, hs = fit_text(d, slide.get("title", ""), w - 2 * pad, area_h, 96, 48)
    for ln in hlines:
        d.text((pad, y), ln, font=hf, fill=txt)
        y += int(hs * 1.18)

    layout = slide.get("layout")
    if layout == "score":
        y = draw_score(d, slide, w, y + 30, fmt)
    elif layout == "table":
        y = draw_table(d, slide, w, y + 30, h - (200 if fmt == "feed" else 430))

    # Gövde
    body = slide.get("body")
    if body:
        y += 30
        d.rectangle([pad, y, pad + 120, y + 8], fill=accent)
        y += 40
        bottom_limit = h - (190 if fmt == "feed" else 420)
        bf, blines, bs = fit_text(d, body, w - 2 * pad, bottom_limit - y, 46, 30, bold=False, spacing=1.35)
        for ln in blines:
            d.text((pad, y), ln, font=bf, fill=muted)
            y += int(bs * 1.35)

    # Alt bilgi: hesap adı + kaynak + sayfa no
    fy = h - (110 if fmt == "feed" else 330)
    ff = font(True, 32)
    d.text((pad, fy), CFG["profile"]["handle"], font=ff, fill=txt)
    src = slide.get("source")
    if src:
        sf = font(False, 26)
        d.text((pad, fy + 44), "Kaynak: " + src, font=sf, fill=muted)
    if index is not None and total and total > 1:
        pf = font(True, 30)
        s = f"{index}/{total}"
        d.text((w - pad - d.textlength(s, font=pf), fy), s, font=pf, fill=accent)

    img.save(out_path, "JPEG", quality=93)
    return out_path


def render_reel(slide_paths, out_mp4, seconds=4.0, music=None):
    """Her slayta hafif zoom + slaytlar arası geçiş; 1080x1920, 30fps H.264."""
    fps, n = 30, len(slide_paths)
    frames = int(seconds * fps)
    inputs, filters = [], []
    for i, p in enumerate(slide_paths):
        inputs += ["-loop", "1", "-t", str(seconds), "-i", p]
        filters.append(
            f"[{i}:v]scale=1188:2112,zoompan=z='min(zoom+0.0007,1.08)':d={frames}:"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps={fps},setsar=1[v{i}]")
    xf, last, offset = 0.5, "v0", seconds - 0.5
    for i in range(1, n):
        filters.append(f"[{last}][v{i}]xfade=transition=fade:duration={xf}:offset={offset:.2f}[x{i}]")
        last, offset = f"x{i}", offset + seconds - xf
    total = seconds * n - xf * (n - 1)
    cmd = ["ffmpeg", "-y", *inputs]
    if music and os.path.exists(music):
        cmd += ["-i", music]
    cmd += ["-filter_complex", ";".join(filters), "-map", f"[{last}]"]
    if music and os.path.exists(music):
        cmd += ["-map", f"{n}:a", "-af", f"afade=t=out:st={max(total-1.5,0):.2f}:d=1.5", "-c:a", "aac", "-b:a", "128k"]
    cmd += ["-t", f"{total:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_mp4]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return out_mp4


def build_caption(post):
    tags = post.get("hashtags") or CFG["profile"]["default_hashtags"]
    cap = post["caption"].strip()
    if post.get("source_url"):
        cap += f"\n\nKaynak: {post['source_url']}"
    return cap + "\n\n" + " ".join(tags[:15])


def generate(post_file):
    post = json.load(open(post_file, encoding="utf-8"))
    pid = post["id"]
    out = os.path.join(ROOT, "output", pid)
    os.makedirs(out, exist_ok=True)
    kind = post["type"]  # image | carousel | reel
    fmt = "reel" if kind == "reel" else "feed"
    slides = post["slides"][:10]
    paths = [render_slide(s, fmt, os.path.join(out, f"slide_{i+1:02d}.jpg"), i + 1, len(slides))
             for i, s in enumerate(slides)]
    result = {"id": pid, "type": kind, "images": paths}
    if kind == "reel":
        result["video"] = render_reel(paths, os.path.join(out, "reel.mp4"),
                                      post.get("seconds_per_slide", 4.0), post.get("music"))
    cap = build_caption(post)
    open(os.path.join(out, "caption.txt"), "w", encoding="utf-8").write(cap)
    result["caption"] = cap
    json.dump(result, open(os.path.join(out, "manifest.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    return result


if __name__ == "__main__":
    for f in sys.argv[1:]:
        r = generate(f)
        print("Hazır:", r["id"], r["type"], r.get("video") or r["images"])
