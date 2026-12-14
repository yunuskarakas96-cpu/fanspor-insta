#!/usr/bin/env python3
"""Instagram Graph API ile otomatik paylaşım (görsel / carousel / reels).

Kendi bilgisayarında veya bir sunucuda çalıştır. Gerekli ortam değişkenleri (.env):
    IG_USER_ID       Instagram profesyonel hesap ID'si
    IG_ACCESS_TOKEN  Uzun ömürlü Instagram erişim anahtarı (60 gün; refresh_token.py ile yenile)
    Not: "Instagram API with Instagram Login" kullanılır, Facebook Sayfası GEREKMEZ.
    GITHUB_TOKEN     Görselleri herkese açık URL'ye koymak için (sadece görsel/carousel)

Kullanım:
    python3 publish.py output/<post_id>            # tek post
    python3 publish.py --queue                     # output/ içindeki yayınlanmamış ilk postu yayınla
"""
import base64, json, os, sys, time
import requests

ROOT = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
P = CFG["publish"]
HOST = "graph.instagram.com" if P.get("api_host", "instagram") == "instagram" else "graph.facebook.com"
GRAPH = f"https://{HOST}/{P['graph_api_version']}"


def load_env():
    path = os.path.join(ROOT, ".env")
    if os.path.exists(path):
        for line in open(path, encoding="utf-8-sig", errors="replace"):
            if "=" not in line or line.strip().startswith("#"):
                continue
            k, v = line.split("=", 1)
            k = k.strip().replace("İ", "I").replace("ı", "i").upper()
            parts = v.strip().split()
            v = parts[0] if parts else ""
            if not v or v.startswith(("Add-Content", "(", "\"")) or os.environ.get(k):
                continue
            os.environ[k] = v

load_env()
IG = os.environ.get("IG_USER_ID")
TOKEN = os.environ.get("IG_ACCESS_TOKEN")
# @fanspor.tr: Meta uygulaması "Fan Spor" (Birleşik Giriş, süresiz anahtar) -> FANSPOR_IG_TOKEN.
# Bu anahtar graph.facebook.com üzerinden, @fanspor.tr'nin Instagram işletme kimliğiyle çalışır.
FANSPOR_IG_ID = "17841422380045876"
if os.environ.get("FANSPOR_IG_TOKEN"):
    TOKEN = os.environ["FANSPOR_IG_TOKEN"]
    HOST = "graph.facebook.com"
    GRAPH = f"https://{HOST}/{P['graph_api_version']}"
    _me = requests.get(f"{GRAPH}/{FANSPOR_IG_ID}", params={"fields": "username", "access_token": TOKEN},
                       timeout=30).json()
    if _me.get("username") != "fanspor.tr":  # yanlış hesaba paylaşımı kesin olarak engelle
        raise SystemExit(f"FANSPOR_IG_TOKEN @fanspor.tr'ye ait değil: {_me}")
    IG = FANSPOR_IG_ID
    print("Instagram hesabı:", _me.get("username"))

def api(method, path, **params):
    params["access_token"] = TOKEN
    r = requests.request(method, f"{GRAPH}/{path}", data=params if method == "POST" else None,
                         params=params if method == "GET" else None, timeout=60)
    j = r.json()
    if "error" in j:
        raise RuntimeError(f"Instagram API hatası: {j['error'].get('message')}")
    return j


# ---------- Görsel barındırma (Instagram görseller için herkese açık URL ister) ----------
def host_image(local_path, post_id):
    repo, branch = P["github_repo"], P.get("github_branch", "main")
    name = f"media/{post_id}/{os.path.basename(local_path)}"
    content = base64.b64encode(open(local_path, "rb").read()).decode()
    h = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"}
    url = f"https://api.github.com/repos/{repo}/contents/{name}"
    sha = requests.get(url, headers=h, params={"ref": branch}).json().get("sha")
    body = {"message": f"media {post_id}", "content": content, "branch": branch}
    if sha:
        body["sha"] = sha
    r = requests.put(url, headers=h, json=body, timeout=60)
    r.raise_for_status()
    return f"https://raw.githubusercontent.com/{repo}/{branch}/{name}"


def wait_ready(container_id, max_wait=600):
    t0 = time.time()
    while time.time() - t0 < max_wait:
        st = api("GET", container_id, fields="status_code,status").get("status_code")
        if st == "FINISHED":
            return
        if st == "ERROR":
            raise RuntimeError("Medya işlenemedi: " + str(api("GET", container_id, fields="status")))
        time.sleep(5)
    raise TimeoutError("Medya işleme zaman aşımı")


def publish_container(cid):
    wait_ready(cid)
    return api("POST", f"{IG}/media_publish", creation_id=cid)["id"]


def publish_image(m):
    url = host_image(m["images"][0], m["id"])
    cid = api("POST", f"{IG}/media", image_url=url, caption=m["caption"])["id"]
    return publish_container(cid)


def publish_story(m):
    # Hikâye: 1080x1920 görsel, açıklama yok (Instagram hikâyede caption göstermez)
    url = host_image(m["images"][0], m["id"])
    cid = api("POST", f"{IG}/media", image_url=url, media_type="STORIES")["id"]
    return publish_container(cid)


def publish_carousel(m):
    children = []
    for p in m["images"][:10]:
        url = host_image(p, m["id"])
        children.append(api("POST", f"{IG}/media", image_url=url, is_carousel_item="true")["id"])
    for c in children:
        wait_ready(c)
    cid = api("POST", f"{IG}/media", media_type="CAROUSEL", children=",".join(children),
              caption=m["caption"])["id"]
    return publish_container(cid)


def _kapak(m):
    """Reels kapağı: depodaki kapak dosyasının herkese açık adresi (depo herkese açık)."""
    if not m.get("cover_file"):
        return {}
    repo = os.environ.get("GITHUB_REPOSITORY") or P["github_repo"]
    return {"cover_url": f"https://raw.githubusercontent.com/{repo}/{P.get('github_branch', 'main')}/{m['cover_file']}"}


def publish_reel(m):
    # 1. yol: dosyayı doğrudan yükle (herkese açık URL gerekmez)
    video = m["video"]
    try:
        cid = api("POST", f"{IG}/media", media_type="REELS", upload_type="resumable",
                  caption=m["caption"], share_to_feed="true", **_kapak(m))["id"]
        size = os.path.getsize(video)
        r = requests.post(f"https://rupload.facebook.com/ig-api-upload/{P['graph_api_version']}/{cid}",
                          headers={"Authorization": f"OAuth {TOKEN}", "offset": "0", "file_size": str(size)},
                          data=open(video, "rb"), timeout=600)
        if not r.ok:
            raise RuntimeError(f"Doğrudan yükleme olmadı: {r.status_code} {r.text[:500]}")
        return publish_container(cid)
    except Exception as e:
        print("Reels doğrudan yükleme başarısız, herkese açık URL ile deneniyor:", e)
    # 2. yol: depodaki dosyanın herkese açık adresi (depo herkese açık)
    repo = os.environ.get("GITHUB_REPOSITORY") or P["github_repo"]
    rel = os.path.relpath(video, ROOT).replace(os.sep, "/")
    url = f"https://raw.githubusercontent.com/{repo}/{P.get('github_branch', 'main')}/{rel}"
    cid = api("POST", f"{IG}/media", media_type="REELS", video_url=url,
              caption=m["caption"], share_to_feed="true", **_kapak(m))["id"]
    return publish_container(cid)


def publish(folder):
    m = json.load(open(os.path.join(folder, "manifest.json"), encoding="utf-8"))
    if m.get("published_id"):
        print("Zaten yayınlandı:", m["id"])
        return m["published_id"]
    fn = {"image": publish_image, "carousel": publish_carousel, "reel": publish_reel, "story": publish_story}[m["type"]]
    media_id = fn(m)
    m["published_id"], m["published_at"] = media_id, time.strftime("%Y-%m-%d %H:%M")
    json.dump(m, open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print("Yayınlandı:", m["id"], "→", media_id)
    return media_id


def next_in_queue():
    base = os.path.join(ROOT, "output")
    for d in sorted(os.listdir(base)):
        mf = os.path.join(base, d, "manifest.json")
        if os.path.exists(mf) and not json.load(open(mf, encoding="utf-8")).get("published_id"):
            return os.path.join(base, d)
    return None


if __name__ == "__main__":
    if not (IG and TOKEN):
        sys.exit(".env içinde IG_USER_ID ve IG_ACCESS_TOKEN tanımlı olmalı.")
    if sys.argv[1:] == ["--queue"]:
        f = next_in_queue()
        print("Kuyrukta yayınlanacak post yok.") if not f else publish(f)
    else:
        for f in sys.argv[1:]:
            publish(f)
