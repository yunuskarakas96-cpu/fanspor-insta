"""Uzun video için fal.ai çekimleri. python video/fal_cekim.py <proje>/fal gorsel|video
gorsel: her çekim için 2 aday kare. video: plan.json'daki "sec" (ör. a_1.png) karesinden Kling 3 Pro klip. Gerçek kişi adı yazılmaz."""
import base64, json, os, sys, time
import requests
H = {"Authorization": "Key " + os.environ["FAL_KEY"], "Content-Type": "application/json"}
def cagir(model, body):
    r = requests.post("https://queue.fal.run/" + model, headers=H, json=body, timeout=90)
    if not r.ok: raise SystemExit(f"FAL HATA {model} {r.status_code} {r.text[:300]}")
    j = r.json()
    for _ in range(240):
        time.sleep(5); s = requests.get(j["status_url"], headers=H, timeout=30).json()
        if s.get("status") == "COMPLETED": break
    r = requests.get(j["response_url"], headers=H, timeout=90)
    if not r.ok: print("sonuç hatası", r.status_code, r.text[:300]); return {}
    return r.json()
def main(d, asama):
    p = json.load(open(d + "/plan.json", encoding="utf-8"))
    for c in p["cekimler"]:
        if asama == "gorsel":
            if os.path.exists(f"{d}/{c['id']}_1.png"): continue
            o = cagir("fal-ai/nano-banana-pro", {"prompt": c["gorsel"] + " " + c.get("stil", p["stil"]), "num_images": 2, "aspect_ratio": "21:9", "resolution": "2K", "output_format": "png"})
            for i, g in enumerate(o.get("images", []), 1): open(f"{d}/{c['id']}_{i}.png", "wb").write(requests.get(g["url"], timeout=120).content); print("kare", c["id"], i)
        elif asama == "yazi":  # tek adım: yazıdan Kling 3 Pro klip, 16:9 1080p, sessiz
            if not c.get("onay") or os.path.exists(f"{d}/{c['id']}.mp4"): continue
            o = cagir("fal-ai/kling-video/v3/pro/text-to-video", {"prompt": c["prompt"], "duration": str(c.get("sure", 5)), "aspect_ratio": "16:9", "generate_audio": False, "negative_prompt": "recognizable face, text, logo, letters, scoreboard text, watermark, morphing, cartoon, CGI, video game, oversaturated, blur, distort, low quality"})
            if not o.get("video"): raise SystemExit("klip yok " + str(o)[:300])
            open(f"{d}/{c['id']}.mp4", "wb").write(requests.get(o["video"]["url"], timeout=300).content); print("klip", c["id"])
        elif c.get("sec") and not os.path.exists(f"{d}/{c['id']}.mp4"):
            b = "data:image/png;base64," + base64.b64encode(open(f"{d}/{c['sec']}", "rb").read()).decode()
            o = cagir("fal-ai/kling-video/v3/pro/image-to-video", {"start_image_url": b, "prompt": c["hareket"], "duration": c["sure"], "generate_audio": False, "negative_prompt": "face visible, text, logo, letters, watermark, extra limbs, two balls, morphing, cartoon, blur, distort, low quality"})
            if o.get("video"): open(f"{d}/{c['id']}.mp4", "wb").write(requests.get(o["video"]["url"], timeout=300).content); print("klip", c["id"])
main(*sys.argv[1:3])
