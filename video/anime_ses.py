"""Anime/hikâye videoları için ElevenLabs karakter replikleri, efektler ve müzik.

python video/anime_ses.py video/projeler/<proje>
proje/ses_plan.json -> proje/ses/*.mp3
Hazır (premade/kütüphane) sesler adla seçilir; kullanıcının klon sesi kullanılmaz.
"""
import json, os, sys
import requests

API = "https://api.elevenlabs.io/v1"


def h():
    return {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"}


def sesler():
    r = requests.get(f"{API}/voices", headers=h(), timeout=60)
    r.raise_for_status()
    v = r.json().get("voices", [])
    print("Sesler:", [(x["name"], x["voice_id"], x.get("category")) for x in v])
    return {x["name"].split(" ")[0].split("-")[0].strip().lower(): x["voice_id"] for x in v}


def kutuphane_sesi(ara, onbellek):
    """Ücretsiz ses kütüphanesinden (shared voices) uygun sesi bulup hesaba ekler."""
    anahtar = json.dumps(ara, sort_keys=True)
    if anahtar in onbellek:
        return onbellek[anahtar]
    q = {k: v for k, v in ara.items() if k in ("language", "gender", "age", "use_cases", "search", "accent")}
    q["page_size"] = 30
    r = requests.get(f"{API}/shared-voices", headers=h(), params=q, timeout=60)
    v = r.json().get("voices", []) if r.ok else []
    if not v and "use_cases" in q:
        q.pop("use_cases"); r = requests.get(f"{API}/shared-voices", headers=h(), params=q, timeout=60); v = r.json().get("voices", []) if r.ok else []
    kullanilan = set(onbellek.values())
    v = [x for x in v if x["voice_id"] not in kullanilan] or v
    if not v:
        print("kütüphanede ses yok:", ara); onbellek[anahtar] = None; return None
    sec = v[min(ara.get("sira", 0), len(v) - 1)]
    print("kütüphane sesi:", ara, "->", sec.get("name"), sec["voice_id"], sec.get("description", "")[:80])
    yeni = sec.get("name", "ses")[:40]
    a = requests.post(f"{API}/voices/add/{sec['public_owner_id']}/{sec['voice_id']}", headers=h(), json={"new_name": "anime " + yeni}, timeout=60)
    vid = a.json().get("voice_id", sec["voice_id"]) if a.ok else sec["voice_id"]
    if not a.ok:
        print("hesaba eklenemedi (doğrudan denenecek):", a.status_code, a.text[:150])
    onbellek[anahtar] = vid
    return vid


def main(proje):
    plan = json.load(open(os.path.join(proje, "ses_plan.json"), encoding="utf-8"))
    out = os.path.join(proje, "ses")
    os.makedirs(out, exist_ok=True)
    vmap = sesler()
    kutuphane = {}
    for rp in plan.get("replikler", []):
        yol = os.path.join(out, rp["id"] + ".mp3")
        if os.path.exists(yol):
            continue
        vid = rp.get("voice_id") or vmap.get(rp["ses"].lower())
        if rp.get("ara"):
            vid = kutuphane_sesi(rp["ara"], kutuphane) or vid
        if not vid:
            print("ses yok:", rp["ses"]); continue
        ok = False
        for model in rp.get("modeller", ["eleven_v3", "eleven_multilingual_v2"]):
            metin = rp["metin"] if model == "eleven_v3" else rp.get("duz", rp["metin"])
            body = {"text": metin, "model_id": model, "language_code": rp.get("dil", "tr"),
                    "voice_settings": rp.get("ayar", {"stability": 0.4, "similarity_boost": 0.8, "style": 0.5, "use_speaker_boost": True})}
            if model == "eleven_v3":
                body["voice_settings"] = {"stability": 0.5}
            r = requests.post(f"{API}/text-to-speech/{vid}?output_format=mp3_44100_192", headers=h(), json=body, timeout=180)
            if r.ok and len(r.content) > 2000:
                open(yol, "wb").write(r.content); print("replik:", rp["id"], model); ok = True; break
            print("olmadı:", rp["id"], model, r.status_code, r.text[:200])
        if not ok:
            print("REPLIK BASARISIZ", rp["id"])
    for ef in plan.get("efektler", []):
        yol = os.path.join(out, ef["id"] + ".mp3")
        if os.path.exists(yol):
            continue
        r = requests.post(f"{API}/sound-generation", headers=h(), timeout=180,
                          json={"text": ef["prompt"], "duration_seconds": ef["sure"], "prompt_influence": ef.get("etki", 0.6)})
        if r.ok:
            open(yol, "wb").write(r.content); print("efekt:", ef["id"])
        else:
            print("efekt olmadı:", ef["id"], r.status_code, r.text[:200])
    m = plan.get("muzik")
    if m and not os.path.exists(os.path.join(out, "muzik.mp3")):
        for url, body in ((f"{API}/music", {"prompt": m["prompt"], "music_length_ms": m["ms"], "force_instrumental": True}),
                          (f"{API}/music", {"prompt": m["prompt"], "music_length_ms": m["ms"]}),
                          (f"{API}/music/compose", {"prompt": m["prompt"], "music_length_ms": m["ms"]})):
            r = requests.post(url, headers=h(), json=body, timeout=600)
            if r.ok and len(r.content) > 10000:
                open(os.path.join(out, "muzik.mp3"), "wb").write(r.content); print("müzik üretildi"); break
            print("müzik olmadı:", url, r.status_code, r.text[:200])


if __name__ == "__main__":
    main(sys.argv[1])
