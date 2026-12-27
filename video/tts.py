"""ElevenLabs seslendirme: senaryo.json -> ses.mp3 + zamanlama.json

Metindeki {okunus|ekran} kalıbı: seslendirmeye "okunus", altyazıya "ekran" gider.
Kullanım: python video/tts.py video/projeler/<proje>
Gerekli ortam değişkeni: ELEVENLABS_API_KEY
"""
import base64, json, os, re, sys
import requests
from okunus import duzelt, denetle

API = "https://api.elevenlabs.io/v1"
SES_ID = os.environ.get("ELEVENLABS_VOICE_ID", "r03Swd5M1ECHPsKk7Ibb")  # fanspor yunus
MODEL_SIRASI = ["eleven_v4", "eleven_v3", "eleven_multilingual_v2"]
# 27 Aralık 2026: Yunus'un onayladığı "sakin podcast" sesi (bkz. ANLATIM.md); son ton video/ses_ton.sh ile verilir
AYAR = {"stability": 0.6, "similarity_boost": 0.75, "clone_strength": 0}
ETIKET = "[calm, relaxed podcast host, soft even voice] "
TOKEN = re.compile(r"\{([^|}]*)\|([^}]*)\}")


def metinleri_ayir(metin):
    """(seslendirme metni, [(okunus_kelimesi, ekran_kelimesi), ...])"""
    parcalar, son = [], 0
    for m in TOKEN.finditer(metin):
        for w in metin[son:m.start()].split():
            parcalar.append((w, w))
        a, b = m.group(1).split(), m.group(2).split()
        if len(a) != len(b):
            raise SystemExit(f"Kelime sayısı tutmuyor: {m.group(0)}")
        parcalar += list(zip(a, b))
        son = m.end()
    for w in metin[son:].split():
        parcalar.append((w, w))
    return " ".join(p[0] for p in parcalar), parcalar


def model_sec(h):
    try:
        r = requests.get(f"{API}/models", headers=h, timeout=30)
        r.raise_for_status()
        var = {m["model_id"] for m in r.json() if m.get("can_do_text_to_speech", True)}
        print("Mevcut modeller:", sorted(var))
        return [m for m in MODEL_SIRASI if m in var] or ["eleven_multilingual_v2"]
    except Exception as e:
        print("Model listesi alınamadı:", e)
        return MODEL_SIRASI


def main(proje):
    anahtar = os.environ["ELEVENLABS_API_KEY"]
    h = {"xi-api-key": anahtar, "Content-Type": "application/json"}
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    ses_metni, parcalar = metinleri_ayir(sen["metin"])
    ses_metni = duzelt(ses_metni); parcalar = [(duzelt(a), b) for a, b in parcalar]
    for u in denetle(ses_metni): print("UYARI", u)
    hata = None
    for model in model_sec(h):
        body = {"text": ses_metni, "model_id": model, "voice_settings": {**AYAR, **sen.get("ses_ayar", {})}, "language_code": "tr"}
        r = requests.post(f"{API}/text-to-speech/{SES_ID}/with-timestamps?output_format=mp3_44100_192",
                          headers=h, json=body, timeout=300)
        if r.status_code == 400 and "language_code" in r.text:
            body.pop("language_code")
            r = requests.post(f"{API}/text-to-speech/{SES_ID}/with-timestamps?output_format=mp3_44100_192",
                              headers=h, json=body, timeout=300)
        if r.ok:
            print("Kullanılan model:", model)
            break
        hata = f"{model}: {r.status_code} {r.text[:300]}"
        print("Olmadı ->", hata)
    else:
        raise SystemExit("Seslendirme başarısız: " + str(hata))

    d = r.json()
    open(os.path.join(proje, "ses.mp3"), "wb").write(base64.b64decode(d["audio_base64"]))
    al = d.get("normalized_alignment") or d["alignment"]
    chars, bas, bit = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    metin2 = "".join(chars)
    # kelime zamanları: boşluklarla ayrılan her kelimenin ilk/son karakteri
    kelimeler, i = [], 0
    for okunus, ekran in parcalar:
        j = metin2.find(okunus, i)
        if j < 0:  # normalizasyon farkı: sıradaki boşluk olmayan bloğu al
            while i < len(metin2) and metin2[i].isspace():
                i += 1
            j = i
            k = j
            while k < len(metin2) and not metin2[k].isspace():
                k += 1
        else:
            k = j + len(okunus)
        k = max(k, j + 1)
        kelimeler.append({"w": ekran, "s": float(bas[min(j, len(bas) - 1)]), "e": float(bit[min(k - 1, len(bit) - 1)])})
        i = k
    json.dump({"kelimeler": kelimeler, "model": model}, open(os.path.join(proje, "zamanlama.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{len(kelimeler)} kelime, süre ~{kelimeler[-1]['e']:.1f} sn")


if __name__ == "__main__":
    main(sys.argv[1])
