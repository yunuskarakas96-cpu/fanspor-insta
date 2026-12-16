"""Instagram hesap takibi (Business Discovery API, ücretsiz, resmi).
haber/ig_hesaplar.txt'teki herkese açık işletme/üretici hesaplarının son paylaşımlarını okur.
Çıktı: haber/ham/ig_son.json  (son SAAT saatteki paylaşımlar + etkileşim)"""
import os, json, requests
from datetime import datetime, timezone, timedelta
KOK = os.path.dirname(__file__)
TOKEN = os.environ["FANSPOR_IG_TOKEN"]; IG = "17841422380045876"
V = os.environ.get("GRAPH_V", "v21.0"); SAAT = float(os.environ.get("SAAT", "6"))
sinir = datetime.now(timezone.utc) - timedelta(hours=SAAT)
hesaplar = [l.split("#")[0].strip().lstrip("@") for l in open(os.path.join(KOK, "ig_hesaplar.txt"), encoding="utf-8") if l.split("#")[0].strip()]
out, durum = [], {}
for h in hesaplar:
    alan = f"business_discovery.username({h}){{username,followers_count,media.limit(12){{caption,timestamp,like_count,comments_count,permalink,media_type}}}}"
    try:
        r = requests.get(f"https://graph.facebook.com/{V}/{IG}", params={"fields": alan, "access_token": TOKEN}, timeout=30).json()
    except Exception as e:
        durum[h] = "hata"; continue
    if "error" in r:
        durum[h] = r["error"].get("message", "")[:90]; continue
    bd = r.get("business_discovery", {}); n = 0
    for m in bd.get("media", {}).get("data", []):
        t = datetime.fromisoformat(m["timestamp"].replace("+0000", "+00:00"))
        if t < sinir: continue
        n += 1
        out.append({"hesap": h, "takipci": bd.get("followers_count"), "zaman": t.isoformat(), "begeni": m.get("like_count"),
                    "yorum": m.get("comments_count"), "tur": m.get("media_type"), "link": m.get("permalink"),
                    "yazi": (m.get("caption") or "")[:400]})
    durum[h] = f"ok ({n} yeni, {bd.get('followers_count')} takipçi)"
out.sort(key=lambda x: (x["begeni"] or 0), reverse=True)
os.makedirs(os.path.join(KOK, "ham"), exist_ok=True)
json.dump({"zaman": datetime.now(timezone.utc).isoformat(), "durum": durum, "paylasimlar": out},
          open(os.path.join(KOK, "ham", "ig_son.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ok = sum(1 for v in durum.values() if v.startswith("ok"))
print(f"IG hesap {len(hesaplar)} | okunan {ok} | yeni paylaşım {len(out)}")
for h, v in durum.items(): print(" ", h, "->", v)
