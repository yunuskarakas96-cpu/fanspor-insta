"""Yapay zekâ video klipleri (fal.ai Kling) — tanınabilir gerçek kişi YOK.

python video/klip.py video/projeler/<proje>
senaryo.json: "klipler": [{"prompt": "...", "sure": 5}, ...]  ->  proje/klip_00.mp4 ...
Kural: promptlara gerçek kişi adı yazılmaz; insanlar yüzü görünmeden (arkadan, eller) çekilir.
"""
import json, os, sys, time
import requests

MODELLER = ["fal-ai/kling-video/v2.6/pro/text-to-video", "fal-ai/kling-video/v2.5-turbo/pro/text-to-video"]
NEG = "face visible, close-up face, logo, text, watermark, subtitles, blur, distortion, low quality, cartoon"


def uret(prompt, sure, cikti):
    h = {"Authorization": "Key " + os.environ["FAL_KEY"], "Content-Type": "application/json"}
    for model in MODELLER:
        body = {"prompt": prompt, "duration": "10" if sure > 5 else "5", "aspect_ratio": "9:16",
                "negative_prompt": NEG, "cfg_scale": 0.5, "generate_audio": False}
        r = requests.post(f"https://queue.fal.run/{model}", headers=h, json=body, timeout=60)
        if not r.ok:
            print("gönderilemedi:", model, r.status_code, r.text[:300])
            continue
        j = r.json()
        for _ in range(180):
            time.sleep(5)
            s = requests.get(j["status_url"], headers=h, timeout=30).json()
            if s.get("status") == "COMPLETED":
                break
        res = requests.get(j["response_url"], headers=h, timeout=60).json()
        url = (res.get("video") or {}).get("url")
        if url:
            open(cikti, "wb").write(requests.get(url, timeout=300).content)
            print("klip:", os.path.basename(cikti), model)
            return True
        print("sonuç yok:", model, str(res)[:300])
    return False


if __name__ == "__main__":
    proje = sys.argv[1]
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    for i, k in enumerate(sen.get("klipler", [])):
        yol = os.path.join(proje, f"klip_{i:02d}.mp4")
        if not os.path.exists(yol) and not uret(k["prompt"], k.get("sure", 5), yol):
            raise SystemExit(f"Klip üretilemedi: {i}")
