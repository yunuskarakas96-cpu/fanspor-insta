"""Zamanı gelen videoları YouTube'a (Shorts) yükler.

Senaryoda: "yayin": {"youtube": "2026-12-14 19:00"}  (Türkiye saati)
Yüklenince projeye youtube.json yazılır (video kimliği), tekrar yüklenmez.
Gerekli ortam değişkenleri: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
"""
import glob, json, os, sys
from datetime import datetime, timedelta, timezone
import requests

TR = timezone(timedelta(hours=3))
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def erisim_anahtari():
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=60)
    r.raise_for_status()
    if os.environ.get("YT_TEST") == "1":
        print("Verilen izinler:", r.json().get("scope"))
    return r.json()["access_token"]


def yukle(proje, tok):
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    video = os.path.join(proje, "video.mp4")
    baslik = sen.get("baslik", "")[:95]
    if "#shorts" not in baslik.lower():
        baslik = (baslik[:86] + " #shorts").strip()
    meta = {
        "snippet": {"title": baslik, "description": sen.get("aciklama", ""),
                    "tags": sen.get("etiketler", []), "categoryId": "17", "defaultLanguage": "tr",
                    "defaultAudioLanguage": "tr"},
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
                   "containsSyntheticMedia": True},
    }
    boy = os.path.getsize(video)
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                      headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                               "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(boy)},
                      data=json.dumps(meta), timeout=60)
    if not r.ok:
        print("YouTube hatası:", r.status_code, r.text[:800])
    r.raise_for_status()
    r2 = requests.put(r.headers["Location"], headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"},
                      data=open(video, "rb"), timeout=1800)
    r2.raise_for_status()
    d = r2.json()
    json.dump({"id": d["id"], "durum": d.get("status", {}), "zaman": datetime.now(TR).strftime("%Y-%m-%d %H:%M")},
              open(os.path.join(proje, "youtube.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("YouTube'a yüklendi:", proje, "->", d["id"], d.get("status", {}).get("privacyStatus"))
    instagram_kuyruk(proje, sen)


def instagram_kuyruk(proje, sen):
    """Aynı videoyu @fanspor.tr Reels kuyruğuna ekler (worker_bulut.py yayınlar)."""
    import re, shutil
    if sen.get("instagram") is False:
        return
    ad = datetime.now(TR).strftime("%Y-%m-%d") + "_" + os.path.basename(proje.rstrip("/"))
    os.makedirs(os.path.join(KOK, "hazir_video"), exist_ok=True)
    os.makedirs(os.path.join(KOK, "kuyruk"), exist_ok=True)
    shutil.copy(os.path.join(proje, "video.mp4"), os.path.join(KOK, "hazir_video", ad + ".mp4"))
    metin = sen.get("aciklama", sen.get("baslik", ""))
    etiketler = re.findall(r"#\w+", metin)[:3]
    metin = re.sub(r"\s*#\w+", "", metin).strip()
    json.dump({"id": ad, "type": "reel", "video_file": f"hazir_video/{ad}.mp4", "caption": metin,
               "hashtags": etiketler, "publish_at": datetime.now(TR).strftime("%Y-%m-%d %H:%M")},
              open(os.path.join(KOK, "kuyruk", ad + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Instagram kuyruğuna eklendi:", ad)


def sil(vid, tok):
    r = requests.delete("https://www.googleapis.com/youtube/v3/videos", params={"id": vid},
                        headers={"Authorization": f"Bearer {tok}"}, timeout=60)
    print("silme", vid, r.status_code, r.text[:300])
    r.raise_for_status()


def main():
    if os.environ.get("YT_SIL"):
        sil(os.environ["YT_SIL"], erisim_anahtari())
        return
    if not all(os.environ.get(k) for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
        print("YouTube anahtarları tanımlı değil, atlanıyor.")
        return
    if os.environ.get("YT_TEST") == "1":
        tok = erisim_anahtari()
        print("YouTube bağlantısı ÇALIŞIYOR (erişim anahtarı alındı).")
        k = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "snippet,statistics", "mine": "true"},
                         headers={"Authorization": f"Bearer {tok}"}, timeout=30).json()
        for c in k.get("items", []):
            print("Kanal:", c["snippet"]["title"], "| abone:", c["statistics"].get("subscriberCount"),
                  "| video:", c["statistics"].get("videoCount"), "| izlenme:", c["statistics"].get("viewCount"))
        return
    simdi = datetime.now(TR).replace(tzinfo=None)
    tok = None
    for sf in sorted(glob.glob("video/projeler/*/senaryo.json")):
        proje = os.path.dirname(sf)
        sen = json.load(open(sf, encoding="utf-8"))
        zaman = (sen.get("yayin") or {}).get("youtube")
        if not zaman or os.path.exists(os.path.join(proje, "youtube.json")):
            continue
        if not os.path.exists(os.path.join(proje, "video.mp4")):
            continue
        if datetime.strptime(zaman, "%Y-%m-%d %H:%M") > simdi:
            continue
        tok = tok or erisim_anahtari()
        yukle(proje, tok)


if __name__ == "__main__":
    main()
