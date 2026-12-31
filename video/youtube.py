"""Zamanı gelen videoları YouTube'a (Shorts) yükler.

Senaryoda: "yayin": {"youtube": "2026-12-14 19:00"}  (Türkiye saati)
Yüklenince projeye youtube.json yazılır (video kimliği), tekrar yüklenmez.
Gerekli ortam değişkenleri: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
"""
import time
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
    if not sen.get("uzun") and "#shorts" not in baslik.lower():
        baslik = (baslik[:86] + " #shorts").strip()
    meta = {
        "snippet": {"title": baslik, "description": sen.get("aciklama", ""),
                    "tags": sen.get("etiketler", []), "categoryId": "17", "defaultLanguage": "tr",
                    "defaultAudioLanguage": sen.get("ses_dili", "tr")},
        "status": {"privacyStatus": sen.get("gizlilik", "public"), "selfDeclaredMadeForKids": False, 
                   "containsSyntheticMedia": bool(sen.get("ai_fotolar") or sen.get("yapay_zeka") or sen.get("tarz") in ("klip", "anime"))},
    }
    if sen.get("youtube_zamanla"):  # simdi gizli yuklenir, YouTube bu saatte (TR) kendisi herkese acar
        meta["status"]["privacyStatus"] = "private"
        meta["status"]["publishAt"] = datetime.strptime(sen["youtube_zamanla"], "%Y-%m-%d %H:%M").replace(tzinfo=TR).isoformat()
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
    if sen.get("gizlilik", "public") == "public" and not sen.get("uzun"):
        instagram_kuyruk(proje, sen)


def parcalari_birlestir(proje, sen):
    """Uzun video 100 MB sinirini asar: senaryodaki "parca_dal" dalindan video.mp4.00, .01 ... alinip birlestirilir (sha256 denetimli)."""
    import hashlib, subprocess
    dal, hedef = sen["parca_dal"], os.path.join(proje, "video.mp4")
    subprocess.run(["git", "fetch", "-q", "--depth=1", "origin", dal], check=True)
    h = hashlib.sha256()
    with open(hedef + ".tmp", "wb") as o:
        for n in range(sen["parca_sayisi"]):
            b = subprocess.run(["git", "show", f"FETCH_HEAD:{proje}/video.mp4.{n:02d}"], check=True, capture_output=True).stdout
            h.update(b); o.write(b)
    if h.hexdigest() != sen["sha256"]:
        raise SystemExit("video parcalari bozuk: " + proje)
    os.replace(hedef + ".tmp", hedef)


def instagram_kuyruk(proje, sen):
    """Aynı videoyu @fanspor.tr Reels kuyruğuna ekler (worker_bulut.py yayınlar)."""
    import re, shutil
    if sen.get("instagram") is False:
        return
    simdi = datetime.now(TR).strftime("%Y-%m-%d %H:%M")
    saat = max(simdi, sen.get("youtube_zamanla") or simdi)  # YouTube ileri saate kurulduysa Reels de aynı saatte çıkar
    ad = saat[:10] + "_" + os.path.basename(proje.rstrip("/"))
    os.makedirs(os.path.join(KOK, "hazir_video"), exist_ok=True)
    os.makedirs(os.path.join(KOK, "kuyruk"), exist_ok=True)
    shutil.copy(os.path.join(proje, "video.mp4"), os.path.join(KOK, "hazir_video", ad + ".mp4"))
    kapak = None
    if os.path.exists(os.path.join(proje, "kapak.jpg")):
        shutil.copy(os.path.join(proje, "kapak.jpg"), os.path.join(KOK, "hazir_video", ad + "_kapak.jpg"))
        kapak = f"hazir_video/{ad}_kapak.jpg"
    metin = sen.get("aciklama", sen.get("baslik", ""))
    etiketler = re.findall(r"#\w+", metin)[:3]
    metin = re.sub(r"\s*#\w+", "", metin).strip()
    json.dump({"id": ad, "type": "reel", "video_file": f"hazir_video/{ad}.mp4", "caption": metin,
               "hashtags": etiketler, "publish_at": saat,
               **({"cover_file": kapak} if kapak else {})},
              open(os.path.join(KOK, "kuyruk", ad + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Instagram kuyruğuna eklendi:", ad)


def kapak_ayarla(proje, tok):
    """Kapak (kapak.jpg) YouTube'a henüz konmadıysa koyar. Video işlenmeden konursa tutmayabilir: sonraki saatte tekrar dener."""
    yj = os.path.join(proje, "youtube.json")
    kj = os.path.join(proje, "kapak.jpg")
    if not (os.path.exists(yj) and os.path.exists(kj)):
        return
    y = json.load(open(yj, encoding="utf-8"))
    if y.get("kapak") == os.path.getmtime(kj) or y.get("kapak_tamam"):
        return
    v = requests.get("https://www.googleapis.com/youtube/v3/videos", params={"part": "processingDetails", "id": y["id"]},
                     headers={"Authorization": f"Bearer {tok}"}, timeout=30).json()
    it = v.get("items") or []
    if not it:
        return
    durum = it[0].get("processingDetails", {}).get("processingStatus")
    if durum and durum != "succeeded":
        print("kapak bekliyor (video işleniyor):", proje)
        return
    from PIL import Image
    im = Image.open(kj).convert("RGB")
    tmp = kj + ".yt.jpg"
    q = 90
    while True:
        im.save(tmp, quality=q)
        if os.path.getsize(tmp) < 1900000 or q < 50:
            break
        q -= 10
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set", params={"videoId": y["id"]},
                      headers={"Authorization": f"Bearer {tok}", "Content-Type": "image/jpeg"},
                      data=open(tmp, "rb"), timeout=120)
    os.remove(tmp)
    print("kapak", y["id"], r.status_code, r.text[:300])
    if r.ok:
        y["kapak_tamam"] = True
        json.dump(y, open(yj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def saat_guncelle(proje, tok):
    """Yuklenmis ama zamanlanmis videoda "youtube_zamanla" degistiyse YouTube'daki saati gunceller ve sonucu yazar."""
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    yj = os.path.join(proje, "youtube.json")
    y = json.load(open(yj, encoding="utf-8"))
    if not sen.get("youtube_zamanla"):
        return
    h = datetime.strptime(sen["youtube_zamanla"], "%Y-%m-%d %H:%M").replace(tzinfo=TR)
    eski = y.get("durum", {}).get("publishAt")
    if h < datetime.now(TR) or (eski and datetime.fromisoformat(eski.replace("Z", "+00:00")) == h):
        return
    st = {"privacyStatus": "private", "publishAt": h.isoformat(), "selfDeclaredMadeForKids": False,
          "containsSyntheticMedia": bool(sen.get("yapay_zeka")), "embeddable": True, "license": "youtube", "publicStatsViewable": True}
    r = requests.put("https://www.googleapis.com/youtube/v3/videos", params={"part": "status"},
                     headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
                     data=json.dumps({"id": y["id"], "status": st}), timeout=60)
    print("saat", y["id"], r.status_code, r.text[:600])
    r.raise_for_status()
    y["durum"] = r.json()["status"]
    json.dump(y, open(yj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def sil(vid, tok):
    r = requests.delete("https://www.googleapis.com/youtube/v3/videos", params={"id": vid},
                        headers={"Authorization": f"Bearer {tok}"}, timeout=60)
    print("silme", vid, r.status_code, r.text[:300])
    r.raise_for_status()


def gizle(vid, tok):
    r = requests.put("https://www.googleapis.com/youtube/v3/videos", params={"part": "status"},
                     headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
                     data=json.dumps({"id": vid, "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False}}),
                     timeout=60)
    print("gizleme", vid, r.status_code, r.text[:300])
    r.raise_for_status()


def main():
    if os.environ.get("YT_GIZLE"):
        gizle(os.environ["YT_GIZLE"], erisim_anahtari())
        return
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
        # video bazında performans
        up = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "contentDetails", "mine": "true"},
                          headers={"Authorization": f"Bearer {tok}"}, timeout=30).json()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        pl = requests.get("https://www.googleapis.com/youtube/v3/playlistItems", params={"part": "contentDetails", "playlistId": up, "maxResults": 50},
                          headers={"Authorization": f"Bearer {tok}"}, timeout=30).json()
        ids = ",".join(i["contentDetails"]["videoId"] for i in pl.get("items", []))
        vs = requests.get("https://www.googleapis.com/youtube/v3/videos", params={"part": "snippet,statistics", "id": ids},
                          headers={"Authorization": f"Bearer {tok}"}, timeout=30).json()
        ek = requests.get("https://www.googleapis.com/youtube/v3/videos", params={"part": "status,contentDetails,processingDetails", "id": ",".join(ids.split(",")[:6])},
                          headers={"Authorization": f"Bearer {tok}"}, timeout=30).json()
        for v in ek.get("items", []):  # telif / ülke engeli ve işlenme durumu
            c, d = v.get("contentDetails", {}), v.get("status", {})
            print("DURUM", v["id"], d.get("uploadStatus"), d.get("privacyStatus"), d.get("rejectionReason"), "| lisansli", c.get("licensedContent"),
                  "| cozunurluk", c.get("definition"), "| engel", json.dumps(c.get("regionRestriction")), "| islem", v.get("processingDetails", {}).get("processingStatus"))
        for v in vs.get("items", []):
            st = v["statistics"]
            print("VIDEO", v["id"], v["snippet"]["publishedAt"][:16], "| izlenme", st.get("viewCount"), "| beğeni", st.get("likeCount"),
                  "| yorum", st.get("commentCount"), "|", v["snippet"]["title"][:70])
        try:
            a = requests.get("https://youtubeanalytics.googleapis.com/v2/reports", params={
                "ids": "channel==MINE", "startDate": "2026-12-01", "endDate": datetime.now(TR).strftime("%Y-%m-%d"),
                "metrics": "views,averageViewPercentage,averageViewDuration,subscribersGained", "dimensions": "video",
                "sort": "-views", "maxResults": 25}, headers={"Authorization": f"Bearer {tok}"}, timeout=30).json()
            for r in a.get("rows", []):
                print("ANALIZ", r)
        except Exception as e:
            print("analiz hatası", e)
        for c in k.get("items", []):
            print("Kanal:", c["snippet"]["title"], "| abone:", c["statistics"].get("subscriberCount"),
                  "| video:", c["statistics"].get("videoCount"), "| izlenme:", c["statistics"].get("viewCount"))
        return
    simdi = datetime.now(TR).replace(tzinfo=None)
    tok = None
    if os.environ.get("YT_KAPAK_BEKLE"):  # yeni yüklenen videonun işlenmesini bekle, kapağı hemen koy
        for _ in range(40):
            eksik = []
            for yj in glob.glob("video/projeler/*/youtube.json"):
                pr = os.path.dirname(yj)
                if os.path.exists(os.path.join(pr, "kapak.jpg")) and not json.load(open(yj, encoding="utf-8")).get("kapak_tamam"):
                    eksik.append(pr)
            if not eksik:
                return
            tok = tok or erisim_anahtari()
            for pr in eksik:
                try:
                    kapak_ayarla(pr, tok)
                except Exception as e:
                    print("kapak hatası:", pr, e)
            time.sleep(20)
        return
    for sf in sorted(glob.glob("video/projeler/*/senaryo.json")):
        proje = os.path.dirname(sf)
        sen = json.load(open(sf, encoding="utf-8"))
        zaman = (sen.get("yayin") or {}).get("youtube")
        if os.path.exists(os.path.join(proje, "youtube.json")):
            if sen.get("youtube_zamanla") and datetime.strptime(sen["youtube_zamanla"], "%Y-%m-%d %H:%M") > simdi:
                tok = tok or erisim_anahtari()
                saat_guncelle(proje, tok)
            if os.path.exists(os.path.join(proje, "kapak.jpg")):
                tok = tok or erisim_anahtari()
                try:
                    kapak_ayarla(proje, tok)
                except Exception as e:
                    print("kapak hatası:", proje, e)
            continue
        if not zaman:
            continue
        if datetime.strptime(zaman, "%Y-%m-%d %H:%M") > simdi:
            continue
        if not os.path.exists(os.path.join(proje, "video.mp4")):
            if not sen.get("parca_dal"):
                continue
            parcalari_birlestir(proje, sen)
        tok = tok or erisim_anahtari()
        yukle(proje, tok)


if __name__ == "__main__":
    main()
