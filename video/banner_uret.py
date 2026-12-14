"""YouTube kanal banner'ı için arka plan görselleri üretir (fal.ai, metinsiz). Sonuçlar video/marka/banner/."""
import os, sys, requests
MODEL = "fal-ai/flux-pro/v1.1-ultra"
PROMPTLAR = [
    "Cinematic ultra-wide photograph of an empty football stadium at night, dramatic floodlights cutting through light mist, "
    "dark moody atmosphere, deep black and charcoal tones with subtle silver highlights and a warm orange glow on the horizon, "
    "lush green pitch in perspective, shallow depth of field, premium sports broadcast aesthetic, 35mm, high detail",
    "Dark premium sports background, low angle view across a wet football pitch at night toward blinding stadium floodlights, "
    "lens flare, floating rain droplets, silver and orange color grade, empty center area, cinematic, photorealistic, high detail",
    "Football resting on the center spot of a night stadium pitch, extreme low angle, huge floodlit stands blurred in the background, "
    "smoke and haze, black and steel grey palette with orange rim light, epic cinematic composition, photorealistic, 8k",
    "Abstract premium football broadcast background, dark charcoal with brushed metal texture, glowing orange light streaks and "
    "subtle stadium crowd bokeh, elegant, minimal, high-end sports channel branding, no text",
]
NEG = "text, letters, words, logo, watermark, people faces, players, signage, low quality"
os.makedirs("video/marka/banner", exist_ok=True)
h = {"Authorization": "Key " + os.environ["FAL_KEY"]}
for i, p in enumerate(PROMPTLAR):
    r = requests.post(f"https://fal.run/{MODEL}", headers=h, timeout=300,
                      json={"prompt": p, "aspect_ratio": "16:9", "num_images": 1, "output_format": "jpeg",
                            "raw": False, "enable_safety_checker": True, "negative_prompt": NEG})
    if not r.ok:
        print("hata", i, r.status_code, r.text[:300]); continue
    url = r.json()["images"][0]["url"]
    open(f"video/marka/banner/arka_{i}.jpg", "wb").write(requests.get(url, timeout=120).content)
    print("üretildi", i)
