"""FANSPOR_IG_TOKEN'ın hangi hesaba ait olduğunu sorar (anahtarı yazdırmaz)."""
import os, requests
t = os.environ.get("FANSPOR_IG_TOKEN", "")
print("anahtar tanımlı:", bool(t))
IG = "17841422380045876"  # @fanspor.tr
for ad, url, p in [
    ("instagram /me", "https://graph.instagram.com/v21.0/me", {"fields": "user_id,username"}),
    ("facebook ig hesabı", f"https://graph.facebook.com/v21.0/{IG}", {"fields": "username,followers_count,media_count"}),
]:
    r = requests.get(url, params=dict(p, access_token=t), timeout=30)
    print(ad, "->", r.status_code, r.text[:300].replace(t, "***") if t else r.text[:300])
