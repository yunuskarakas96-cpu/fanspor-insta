"""YouTube kanalının 'Hakkında' metnini ve banner'ını günceller (video/marka/)."""
import json, os, requests
from youtube import erisim_anahtari
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tok = erisim_anahtari(); h = {"Authorization": f"Bearer {tok}"}
k = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "brandingSettings", "mine": "true"},
                 headers=h, timeout=30).json()["items"][0]
b = k["brandingSettings"]
print("önceki banner:", b.get("image", {}).get("bannerExternalUrl"))
b.setdefault("channel", {})
if not os.environ.get("SADECE_BANNER"):
    b["channel"]["description"] = open(os.path.join(KOK, "video/marka/kanal_hakkinda.txt"), encoding="utf-8").read().strip()
    b["channel"]["keywords"] = 'futbol "futbol hikayeleri" rekorlar efsaneler "süper lig" "şampiyonlar ligi" "futbol shorts"'
    b["channel"]["defaultLanguage"] = "tr"
    b["channel"]["country"] = "TR"
r = requests.post("https://www.googleapis.com/upload/youtube/v3/channelBanners/insert",
                  headers=dict(h, **{"Content-Type": "image/jpeg"}),
                  data=open(os.path.join(KOK, "video/marka/banner/banner.jpg"), "rb").read(), timeout=120)
print("banner yükleme:", r.status_code, r.text[:200] if not r.ok else "")
r.raise_for_status()
b.setdefault("image", {})["bannerExternalUrl"] = r.json()["url"]
r2 = requests.put("https://www.googleapis.com/youtube/v3/channels", params={"part": "brandingSettings"},
                  headers=dict(h, **{"Content-Type": "application/json"}), data=json.dumps({"id": k["id"], "brandingSettings": b}), timeout=60)
print("kanal güncelleme:", r2.status_code, r2.text[:300] if not r2.ok else "tamam")
r2.raise_for_status()
k = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "brandingSettings,snippet", "mine": "true"}, headers=h, timeout=30).json()["items"][0]
print("kanal:", k["snippet"]["title"], "| yeni banner:", k["brandingSettings"].get("image", {}).get("bannerExternalUrl"))
