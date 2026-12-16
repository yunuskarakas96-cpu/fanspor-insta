"""Örnek video analizi (GitHub Actions'ta): yt-dlp ile indirir, sahne kesimlerini, kare kontak tablolarını,
ses seviyelerini ve konuşma dökümünü çıkarır. Video dosyası depoya yazılmaz; çıktı: video/analiz/<id>/"""
import json, os, subprocess, sys, glob
url = sys.argv[1]
vid = url.split("v=")[-1].split("&")[0]
out = f"video/analiz/{vid}"; os.makedirs(out, exist_ok=True)
tmp = "/tmp/ornek"; os.makedirs(tmp, exist_ok=True)
subprocess.run(["yt-dlp", "-f", "bv*[height<=720]+ba/b[height<=720]", "--merge-output-format", "mp4",
                "--write-info-json", "-o", f"{tmp}/v.%(ext)s", url], check=True)
info = json.load(open(f"{tmp}/v.info.json"))
meta = {k: info.get(k) for k in ("title", "channel", "duration", "upload_date", "view_count", "like_count", "description", "chapters", "width", "height", "fps")}
json.dump(meta, open(f"{out}/meta.json", "w"), ensure_ascii=False, indent=1)
V = f"{tmp}/v.mp4"
dur = float(info["duration"])
# sahne kesimleri
r = subprocess.run(["ffmpeg", "-i", V, "-vf", "select='gt(scene,0.3)',showinfo", "-an", "-f", "null", "-"],
                   capture_output=True, text=True)
kes = [float(l.split("pts_time:")[1].split()[0]) for l in r.stderr.splitlines() if "pts_time:" in l]
json.dump({"kesimler": kes, "sayi": len(kes), "ort_sahne_sn": dur / (len(kes) + 1)}, open(f"{out}/sahneler.json", "w"), indent=1)
# kontak tabloları: 4 sn'de bir kare, her tabloda 6x5=30 kare (2 dk)
os.makedirs(f"{tmp}/k", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-vf", "fps=1/4,scale=320:-1", f"{tmp}/k/%05d.jpg"], check=True)
from PIL import Image, ImageDraw
fs = sorted(glob.glob(f"{tmp}/k/*.jpg"))
for t in range(0, len(fs), 30):
    ims = [Image.open(f) for f in fs[t:t + 30]]
    w, h = ims[0].size
    c = Image.new("RGB", (w * 6, h * 5), (0, 0, 0)); d = ImageDraw.Draw(c)
    for i, im in enumerate(ims):
        x, y = (i % 6) * w, (i // 6) * h; c.paste(im, (x, y))
        s = (t + i) * 4; d.text((x + 4, y + 4), f"{s//60}:{s%60:02d}", fill=(255, 255, 0))
    c.save(f"{out}/kontak_{t//30:02d}.jpg", quality=80)
# hareket analizi: ilk 3 dk'da 0.5 sn aralıklı kareler (kamera hareketi görmek için)
os.makedirs(f"{tmp}/h", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-t", "60", "-i", V, "-vf", "fps=2,scale=240:-1", f"{tmp}/h/%04d.jpg"], check=True)
hs = sorted(glob.glob(f"{tmp}/h/*.jpg"))[:120]
ims = [Image.open(f) for f in hs]; w, h = ims[0].size
c = Image.new("RGB", (w * 10, h * 12)); d = ImageDraw.Draw(c)
for i, im in enumerate(ims):
    c.paste(im, ((i % 10) * w, (i // 10) * h)); d.text(((i % 10) * w + 3, (i // 10) * h + 3), f"{i/2:.1f}", fill=(255, 255, 0))
c.save(f"{out}/hareket_ilk60sn.jpg", quality=80)
# ses: ses yüksekliği zaman çizelgesi
r = subprocess.run(["ffmpeg", "-i", V, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
open(f"{out}/ses_ebur128.txt", "w").write("\n".join(l for l in r.stderr.splitlines() if "Summary" in l or "I:" in l or "LRA" in l)[-3000:])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V, "-ac", "1", "-ar", "16000", f"{tmp}/a.wav"], check=True)
# döküm
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, inf = m.transcribe(f"{tmp}/a.wav", vad_filter=True)
with open(f"{out}/dokum.txt", "w") as f:
    f.write(f"dil: {inf.language}\n")
    for s in segs:
        f.write(f"[{int(s.start)//60}:{int(s.start)%60:02d}] {s.text.strip()}\n")
# müzik/konuşma ayrımı kaba: konuşma olmayan bölümlerin ses seviyesi
print("hazır", out)
