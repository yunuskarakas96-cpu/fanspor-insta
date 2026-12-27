"""Uzun film anlatımı: plan.json içindeki her parçayı istenen sayıda seslendirir, harf zamanlarını ve
geri dinleme (konuşmadan yazıya) sonucunu yanına yazar. Kullanım: python video/film_tts.py <plan.json>
Parça: {"id","metin","ses_ayar"?,"adet"?,"model"?,"onceki"?,"sonraki"?}. Var olan dosya atlanır."""
import base64, json, os, sys
import requests
from tts import API, AYAR, SES_ID, model_sec
from okunus import duzelt, denetle

def main(yol):
    h = {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}; d = os.path.dirname(yol); p = json.load(open(yol, encoding="utf-8"))
    for f in p.get("dinle", []):  # bitmiş kaydı geri dinle: metinle karşılaştırmak için yazıya dök
        if os.path.exists(f"{d}/{f}.json"): continue
        q = requests.post(f"{API}/speech-to-text", headers=h, data={"model_id": "scribe_v1", "language_code": "tr", "tag_audio_events": "true"}, files={"file": (f, open(f"{d}/{f}", "rb"), "audio/mpeg")}, timeout=600)
        print(f, q.status_code); json.dump(q.json(), open(f"{d}/{f}.json", "w", encoding="utf-8"), ensure_ascii=False)
    if p.get("bilgi"):  # hesap ve ses kopyasının model eğitim durumu
        b = {}
        for ad, yol2 in (("hak", "/user/subscription"), ("ses", f"/voices/{SES_ID}"), ("modeller", "/models")):
            q = requests.get(API + yol2, headers=h, timeout=60); b[ad] = q.json() if q.ok else {"hata": q.status_code, "m": q.text[:300]}
        v = b["ses"]; hk = b["hak"]
        b = {"hak": {k: hk.get(k) for k in ("tier", "character_count", "character_limit", "next_character_count_reset_unix", "hata", "m") if k in hk},
             "ses": {k: v.get(k) for k in ("name", "category", "fine_tuning", "settings", "high_quality_base_model_ids", "hata", "m") if k in v},
             "modeller": [{k: m.get(k) for k in ("model_id", "maximum_text_length_per_request", "can_be_finetuned", "model_rates")} for m in b["modeller"]] if isinstance(b["modeller"], list) else b["modeller"]}
        json.dump(b, open(f"{d}/bilgi.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if not p.get("parcalar"): return
    modeller = model_sec(h); stt = True
    for x in p["parcalar"]:
        metin = duzelt(x["metin"]) if x.get("okunus", True) else x["metin"]
        for u in denetle(metin): print("UYARI", x["id"], u)
        for k in range(1, x.get("adet", 1) + 1):
            ad = f"{d}/{x['id']}_{k}"
            if os.path.exists(ad + ".mp3"): continue
            for m in ([x["model"]] if x.get("model") else modeller):
                b = {"text": metin, "model_id": m, "voice_settings": {**AYAR, **p.get("ses_ayar", {}), **x.get("ses_ayar", {})}, "language_code": "tr", "seed": 1000 + k * 77}
                r = requests.post(f"{API}/text-to-speech/{SES_ID}/with-timestamps?output_format=mp3_44100_192", headers=h, json=b, timeout=300)
                if r.ok: break
                print(x["id"], m, r.status_code, r.text[:200])
            else: raise SystemExit("seslendirme olmadı")
            j = r.json(); ses = base64.b64decode(j["audio_base64"]); open(ad + ".mp3", "wb").write(ses)
            c = {"model": m, "hiza": j["alignment"], "hiza_n": j.get("normalized_alignment")}
            if stt:
                q = requests.post(f"{API}/speech-to-text", headers=h, data={"model_id": "scribe_v1", "language_code": "tr", "tag_audio_events": "true", "timestamps_granularity": "character"}, files={"file": ("s.mp3", ses, "audio/mpeg")}, timeout=300)
                if q.ok: c["yazi"] = q.json()
                else: print("stt", q.status_code, q.text[:200]); stt = False
            json.dump(c, open(ad + ".json", "w", encoding="utf-8"), ensure_ascii=False); print(ad, m, c.get("yazi", {}).get("text", "")[:200])

if __name__ == "__main__": main(sys.argv[1])
