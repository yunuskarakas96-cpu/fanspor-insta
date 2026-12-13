"""Bir Instagram gönderisinin durumunu yazdırır: python ig_kontrol.py <media_id>"""
import os, sys, json, requests
tok = os.environ["IG_ACCESS_TOKEN"]
cfg = json.load(open("config.json", encoding="utf-8"))
ver = cfg.get("profile", {}).get("graph_api_version") or cfg.get("graph_api_version") or "v21.0"
G = f"https://graph.facebook.com/{ver}"
for mid in sys.argv[1:]:
    r = requests.get(f"{G}/{mid}", params={"fields": "id,media_type,media_product_type,permalink,timestamp,username,caption",
                                           "access_token": tok}, timeout=60)
    print(mid, r.status_code, json.dumps(r.json(), ensure_ascii=False)[:600])
r = requests.get(f"{G}/{os.environ['IG_USER_ID']}", params={"fields": "username,media_count", "access_token": tok}, timeout=60)
print("hesap:", r.json())
r = requests.get(f"{G}/{os.environ['IG_USER_ID']}/media", params={"fields": "id,media_product_type,permalink,timestamp", "limit": 3, "access_token": tok}, timeout=60)
print("son gönderiler:", json.dumps(r.json(), ensure_ascii=False)[:800])
