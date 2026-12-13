"""ElevenLabs ile altyapı müziği ve ses efektleri.

python video/muzik.py video/projeler/<proje>
- proje/muzik.mp3: senaryodaki "muzik.prompt" ile, seslendirme süresi + 3 sn
- video/sfx/*.mp3: geçiş, tribün, vuruş efektleri (bir kez üretilir, sonra yeniden kullanılır)
"""
import json, os, subprocess, sys
import requests

API = "https://api.elevenlabs.io/v1"
SFX = {
    "whoosh": ("fast cinematic whoosh transition swoosh, punchy, short", 1.0),
    "vurus": ("deep cinematic impact boom hit with sub bass, trailer style", 1.6),
    "tribun": ("huge football stadium crowd roaring and cheering after a goal", 4.0),
    "tik": ("digital scoreboard counter ticking fast, clean clicks", 1.0),
}


def h():
    return {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"}


def efektler(kok):
    d = os.path.join(kok, "video", "sfx")
    os.makedirs(d, exist_ok=True)
    for ad, (prompt, sure) in SFX.items():
        yol = os.path.join(d, ad + ".mp3")
        if os.path.exists(yol):
            continue
        r = requests.post(f"{API}/sound-generation", headers=h(), timeout=180,
                          json={"text": prompt, "duration_seconds": sure, "prompt_influence": 0.6})
        if r.ok:
            open(yol, "wb").write(r.content)
            print("efekt:", ad)
        else:
            print("efekt olmadı:", ad, r.status_code, r.text[:200])


def sure(yol):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", yol],
                                capture_output=True, text=True).stdout.strip() or 0)


def muzik(proje):
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    m = sen.get("muzik")
    yol = os.path.join(proje, "muzik.mp3")
    if not m or os.path.exists(yol):
        return
    ses = os.path.join(proje, "ses.mp3")
    if os.path.exists(ses):
        ms = int((sure(ses) + 3) * 1000)
    else:  # sesiz klip videosu: kliplerin toplam süresi
        ms = int((sum(k.get("sure", 5) for k in sen.get("klipler", [])) + sen.get("son_sure", 0) + 2) * 1000)
    ms = max(10000, min(ms, 300000))
    for url, body in ((f"{API}/music", {"prompt": m["prompt"], "music_length_ms": ms}),
                      (f"{API}/music/compose", {"prompt": m["prompt"], "music_length_ms": ms})):
        r = requests.post(url, headers=h(), json=body, timeout=600)
        if r.ok and len(r.content) > 10000:
            open(yol, "wb").write(r.content)
            print("müzik üretildi:", ms / 1000, "sn")
            return
        print("müzik olmadı:", url, r.status_code, r.text[:200])


if __name__ == "__main__":
    proje = sys.argv[1]
    kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    efektler(kok)
    muzik(proje)
