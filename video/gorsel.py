"""Senaryodaki sahneler için dikey atmosfer görselleri üretir (fal.ai -> Cloudflare -> Pollinations).

Gerçek oyuncu yüzü, logo ya da yazı üretmez; sadece atmosfer ve silüet.
Kullanım: python video/gorsel.py video/projeler/<proje>
"""
import base64, json, os, sys, urllib.parse
import requests

EK = (", cinematic sports photography, dramatic floodlight lighting, deep shadows, film grain, "
      "vertical composition, no text, no letters, no logos, no club crests, no recognizable faces")
MODEL = os.environ.get("VIDEO_FAL_MODEL", "fal-ai/flux/dev")
GEN, YUK = 1088, 1920


def fal(prompt, yol):
    r = requests.post(f"https://fal.run/{MODEL}", headers={"Authorization": f"Key {os.environ['FAL_KEY']}"},
                      json={"prompt": prompt, "image_size": {"width": GEN, "height": YUK},
                            "num_inference_steps": 28, "enable_safety_checker": True}, timeout=300)
    r.raise_for_status()
    open(yol, "wb").write(requests.get(r.json()["images"][0]["url"], timeout=120).content)


def cf(prompt, yol):
    url = (f"https://api.cloudflare.com/client/v4/accounts/{os.environ['CF_ACCOUNT_ID']}"
           "/ai/run/@cf/black-forest-labs/flux-1-schnell")
    r = requests.post(url, headers={"Authorization": f"Bearer {os.environ['CF_API_TOKEN']}"},
                      json={"prompt": prompt, "steps": 8, "width": GEN, "height": YUK}, timeout=300)
    r.raise_for_status()
    open(yol, "wb").write(base64.b64decode(r.json()["result"]["image"]))


def poll(prompt, yol):
    q = urllib.parse.quote(prompt)
    r = requests.get(f"https://image.pollinations.ai/prompt/{q}?width={GEN}&height={YUK}&nologo=true&model=flux",
                     timeout=300)
    r.raise_for_status()
    open(yol, "wb").write(r.content)


def main(proje):
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    zincir = []
    if os.environ.get("FAL_KEY"):
        zincir.append(("fal.ai", fal))
    if os.environ.get("CF_ACCOUNT_ID") and os.environ.get("CF_API_TOKEN"):
        zincir.append(("cloudflare", cf))
    zincir.append(("pollinations", poll))
    for i, s in enumerate(sen.get("sahneler", [])):
        yol = os.path.join(proje, f"sahne_{i:02d}.jpg")
        if os.path.exists(yol):
            continue
        for ad, fn in zincir:
            try:
                fn(s["prompt"] + EK, yol)
                print(f"sahne {i}: {ad}")
                break
            except Exception as e:
                print(f"sahne {i}: {ad} olmadı -> {e}")
        else:
            print(f"sahne {i}: görsel üretilemedi, düz zemin kullanılacak")


if __name__ == "__main__":
    main(sys.argv[1])
