#!/usr/bin/env python3
"""Instagram gönderi istatistiklerini toplar → istatistik/son.json (Growth Strategist bunu okur).

En fazla 3 saatte bir gerçekten çalışır (daha sık çağrılırsa atlar). Bir metrik alınamazsa
o metrik boş geçer, script çökmez; alınamayan metrikler 'eksik' alanında listelenir.
"""
import json, os, sys, time
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
OUT_DIR = os.path.join(ROOT, "istatistik")
OUT = os.path.join(OUT_DIR, "son.json")
TR = timezone(timedelta(hours=3))
METRICS = {
    "REELS": ["reach", "views", "saved", "shares", "total_interactions", "ig_reels_avg_watch_time"],
    "FEED": ["reach", "views", "saved", "shares", "total_interactions"],
}


def main(force=False):
    import requests
    import publish as P
    if not (P.IG and P.TOKEN):
        print("IG bilgileri yok, atlandı.")
        return
    try:  # dosya tarihi değil içindeki saat: GitHub her çalıştırmada dosyayı yeni tarihle indirir
        son = datetime.strptime(json.load(open(OUT, encoding="utf-8"))["alinma"], "%Y-%m-%d %H:%M").replace(tzinfo=TR)
        yeni = (datetime.now(TR) - son) < timedelta(hours=3)
    except Exception:
        yeni = False
    if not force and yeni:
        print("İstatistik yakın zamanda alındı, atlandı.")
        return
    g = P.GRAPH
    r = requests.get(f"{g}/{P.IG}/media", params={
        "fields": "id,caption,media_type,media_product_type,timestamp,permalink,like_count,comments_count",
        "limit": 50, "access_token": P.TOKEN}, timeout=30)
    r.raise_for_status()
    posts, eksik = [], set()
    for m in r.json().get("data", []):
        kind = "REELS" if m.get("media_product_type") == "REELS" else "FEED"
        row = {k: m.get(k) for k in ("id", "media_type", "media_product_type", "timestamp", "permalink", "like_count", "comments_count")}
        row["ilk_satir"] = (m.get("caption") or "").split("\n")[0][:120]
        for met in METRICS[kind]:
            q = requests.get(f"{g}/{m['id']}/insights", params={"metric": met, "access_token": P.TOKEN}, timeout=30)
            if q.ok and q.json().get("data"):
                d = q.json()["data"][0]
                row[met] = d.get("values", [{}])[0].get("value", d.get("total_value", {}).get("value"))
            else:
                row[met] = None
                eksik.add(f"{met}: {q.json().get('error', {}).get('message', q.status_code) if q.content else q.status_code}")
        posts.append(row)
    os.makedirs(OUT_DIR, exist_ok=True)
    data = {"alinma": datetime.now(TR).strftime("%Y-%m-%d %H:%M"), "gonderi_sayisi": len(posts),
            "eksik": sorted(eksik)[:10], "gonderiler": posts}
    json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(posts)} gönderinin istatistiği alındı. Eksik metrik: {len(eksik)}")


if __name__ == "__main__":
    try:
        main(force="--zorla" in sys.argv)
    except Exception as e:  # istatistik hatası yayını asla durdurmaz
        print("istatistik hatası:", e)
