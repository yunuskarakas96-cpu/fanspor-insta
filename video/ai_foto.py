"""Senaryodaki "ai_fotolar" ({dosya: prompt}) için eksik görselleri fal.ai ile üretir (dikey 9:16), proje/foto/ altına.
Gerçek, tanınabilir kişi çizilmez: promptlar yüzsüz/arkadan/silüet/nesne/mekân olmalı."""
import os, sys, json, requests
MODEL = "fal-ai/flux-pro/v1.1-ultra"
NEG = ("text, letters, words, logo, watermark, recognizable face, celebrity, famous person, real person likeness, "
       "team crest, brand logo, low quality, blurry")
EK = ", photorealistic, cinematic sports photography, dramatic lighting, high detail, no text, no logos, faces not visible"
proje = sys.argv[1]
sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
istek = sen.get("ai_fotolar") or {}
os.makedirs(os.path.join(proje, "foto"), exist_ok=True)
h = {"Authorization": "Key " + os.environ["FAL_KEY"]}
for ad, p in istek.items():
    yol = os.path.join(proje, "foto", ad)
    if os.path.exists(yol):
        continue
    for deneme in range(3):
        r = requests.post(f"https://fal.run/{MODEL}", headers=h, timeout=300,
                          json={"prompt": p + EK, "aspect_ratio": "9:16", "num_images": 1, "output_format": "jpeg",
                                "enable_safety_checker": True, "negative_prompt": NEG})
        if r.ok:
            open(yol, "wb").write(requests.get(r.json()["images"][0]["url"], timeout=120).content)
            print("ai foto:", ad); break
        print("hata", ad, r.status_code, r.text[:200])
    else:
        raise SystemExit(f"görsel üretilemedi: {ad}")
