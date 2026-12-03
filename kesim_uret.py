#!/usr/bin/env python3
"""fotograflar/ içindeki tüm oyuncu fotoğraflarının kesimlerini BiRefNet ile yeniden üretir (GitHub Actions'ta çalışır).
Eski kesimler kesim_eski/ içine taşınır; karşılaştırma: kesim_karsilastirma.jpg"""
import os, sys, glob, shutil, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import kit

ATLA = {"oku", "mo-salah"}  # mo-salah başka sayfanın hazır tasarımı
KORU = {"vedatmuriqi"}  # elle düzeltilmiş kesim, yeniden üretme
os.makedirs("kesim_eski", exist_ok=True)
rows = []
for f in sorted(glob.glob("fotograflar/**/*", recursive=True)):
    if not f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        continue
    st = kit._stem(f)
    if st in ATLA or st in KORU:
        continue
    dst = f"kesim/{st}.png"
    old = None
    if os.path.exists(dst):
        shutil.copy(dst, f"kesim_eski/{st}.png"); old = Image.open(dst).convert("RGBA")
    t = time.time()
    new = kit.matte(Image.open(f))
    bb = new.getchannel("A").getbbox(); new = new.crop(bb) if bb else new
    new.save(dst)
    print(f"{st}: {time.time() - t:.1f}s")
    rows.append((old, new))

def tile(c):
    if c is None:
        return Image.new("RGB", (300, 380), (90, 0, 0))
    bb = c.getchannel("A").getbbox(); c = c.crop(bb) if bb else c
    bg = Image.new("RGB", c.size, (52, 52, 58)); bg.paste(c, (0, 0), c); bg.thumbnail((300, 380))
    out = Image.new("RGB", (300, 380), (20, 20, 20)); out.paste(bg, ((300 - bg.width) // 2, 0)); return out

sheet = Image.new("RGB", (4 * 610, ((len(rows) + 3) // 4) * 390), (0, 0, 0))
for i, (o, n) in enumerate(rows):
    x, y = (i % 4) * 610, (i // 4) * 390
    sheet.paste(tile(o), (x, y)); sheet.paste(tile(n), (x + 305, y))
sheet.save("kesim_karsilastirma.jpg", quality=88)
