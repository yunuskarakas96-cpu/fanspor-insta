#!/usr/bin/env python3
"""GitHub Actions işçisi: kuyruk/ içindeki zamanı gelmiş ilk gönderiyi üretir ve paylaşır.

Sağlamlık:
- Bozuk JSON ya da hatalı publish_at kuyruğu kilitlemez; o dosya hatali/ klasörüne taşınır.
- Geçici hatalarda (ağ, Instagram işleme) bir kez daha denenir.
- Her hata ve "bugün gönderi gelmedi" durumu GitHub'da bir Issue açar; GitHub mobil uygulaması
  depo sahibine bildirim gönderir. Aynı başlıkta açık Issue varsa tekrar açılmaz.
"""
import glob, json, os, shutil, sys, time, traceback
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT); sys.path.insert(0, ROOT)
TR = timezone(timedelta(hours=3))
Q, DONE, ERR = (os.path.join(ROOT, d) for d in ("kuyruk", "yayinlandi", "hatali"))
for d in (Q, DONE, ERR):
    os.makedirs(d, exist_ok=True)
REPO = os.environ.get("GITHUB_REPOSITORY", "yunuskarakas96-cpu/fanspor-insta")


def log(msg):
    line = f"{datetime.now(TR):%Y-%m-%d %H:%M:%S} | {msg}"
    print(line)
    open(os.path.join(ROOT, "kayit.txt"), "a", encoding="utf-8").write(line + "\n")


def alarm(title, body):
    """GitHub Issue aç (telefona bildirim). Aynı başlıkta açık Issue varsa tekrar açma."""
    tok = os.environ.get("GITHUB_TOKEN")
    if not tok:
        return
    try:
        import requests
        H = {"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json"}
        r = requests.get(f"https://api.github.com/repos/{REPO}/issues?state=open&per_page=50", headers=H, timeout=20)
        if r.ok and any(i.get("title") == title for i in r.json()):
            return
        requests.post(f"https://api.github.com/repos/{REPO}/issues", headers=H, timeout=20,
                      json={"title": title, "body": body[:6000]})
    except Exception as e:
        print("alarm gönderilemedi:", e)


def zaten_yayinda(f):
    """Instagram'daki son gönderilerde aynı açıklama varsa True (kayıt adımı çöktüyse mükerrer paylaşımı önler)."""
    try:
        import requests, pro, publish as P
        cap = pro.build_caption(json.load(open(f, encoding="utf-8"))).strip()
        r = requests.get(f"{P.GRAPH}/{P.IG}/media", params={"fields": "caption", "limit": 15, "access_token": P.TOKEN}, timeout=30)
        return r.ok and any((m.get("caption") or "").strip() == cap for m in r.json().get("data", []))
    except Exception as e:
        print("mükerrer kontrolü yapılamadı:", e)
        return False


def gunluk_kontrol(now):
    """14:00'ten sonra bugünün tarihini taşıyan hiçbir gönderi (kuyrukta ya da yayınlanmış) yoksa uyar."""
    today = now.strftime("%Y-%m-%d")
    names = [os.path.basename(p) for p in glob.glob(os.path.join(Q, "*.json")) + glob.glob(os.path.join(DONE, "*.json"))]
    if now.hour >= 14 and not any(n.startswith(today) for n in names):
        alarm(f"🚨 {today}: bugün hiç gönderi hazırlanmadı",
              "10:41'deki günlük görev kuyruğa hiçbir gönderi koymadı. Büyük ihtimalle görev GitHub'a erişemedi "
              "ya da hata verdi. Claude'a 'bugün gönderi gelmedi, kontrol et' yaz.")


def git(*a):
    import subprocess
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)


def senkron(mesaj=None):
    """Depodaki yeni kuyruk dosyalarını al; varsa durumu commit edip gönder (çakışmada tekrar dener)."""
    if mesaj:
        git("add", "-A", "kuyruk", "yayinlandi", "hatali", "kayit.txt")
        if git("diff", "--cached", "--quiet").returncode != 0:
            git("commit", "-qm", mesaj)
    for _ in range(5):
        git("pull", "-q", "--rebase", "origin", "main")
        if not mesaj or git("push", "-q", "origin", "HEAD:main").returncode == 0:
            return
        time.sleep(5)


def siradaki():
    """(zamanı gelmiş ilk dosya ya da None, en yakın gelecek yayın zamanı ya da None)"""
    now = datetime.now(TR).replace(tzinfo=None)
    sonraki = None
    for f in sorted(glob.glob(os.path.join(Q, "*.json"))):
        try:
            at = json.load(open(f, encoding="utf-8")).get("publish_at")
            due = datetime.strptime(at.strip(), "%Y-%m-%d %H:%M") if at else now
        except Exception:
            return f, None  # bozuk dosya: tek_tur hatali/ klasörüne taşır
        if due <= now:
            return f, None
        sonraki = due if sonraki is None or due < sonraki else sonraki
    return None, sonraki


def dongu(sure_dk=335):
    """GitHub zamanlayıcısı saatlerce gecikebiliyor. Bu yüzden kuyrukta yakın zamanlı gönderi varsa
    iş akışı kapanmaz: saati gelene kadar bekler, dakikasında yayınlar. Gönderi kalmayınca çıkar."""
    if not os.environ.get("FANSPOR_IG_TOKEN"):
        print("FANSPOR_IG_TOKEN yok: @fanspor.tr bağlanana kadar paylaşım bekletiliyor (kuyruk korunuyor).")
        return
    bitis = time.time() + sure_dk * 60
    while time.time() < bitis:
        senkron()
        f, sonraki = siradaki()
        if f:
            main()
            senkron("yayin durumu")
            continue
        if sonraki is None:
            print("Kuyruk boş, çıkılıyor.")
            return
        kalan = (sonraki - datetime.now(TR).replace(tzinfo=None)).total_seconds()
        if time.time() + kalan > bitis:
            print(f"Sıradaki gönderi ({sonraki}) bu çalışmanın süresinden sonra; sonraki çalışmaya bırakıldı.")
            return
        time.sleep(max(15, min(kalan, 300)))  # en fazla 5 dk uyu: araya yeni gönderi girerse yakala


def main():
    import pro, publish
    now = datetime.now(TR).replace(tzinfo=None)
    for f in sorted(glob.glob(os.path.join(Q, "*.json"))):
        name = os.path.basename(f)
        try:
            post = json.load(open(f, encoding="utf-8"))
            at = post.get("publish_at")
            due = datetime.strptime(at.strip(), "%Y-%m-%d %H:%M") if at else now
        except Exception as e:
            shutil.move(f, os.path.join(ERR, name))
            log(f"HATA {name}: dosya okunamadı ({e})")
            alarm(f"🚨 Bozuk gönderi dosyası: {name}", f"Dosya okunamadı ve hatali/ klasörüne taşındı.\n\n{e}")
            continue
        if now < due:
            continue
        if zaten_yayinda(f):
            shutil.move(f, os.path.join(DONE, name))
            log(f"ATLANDI {name}: aynı açıklamayla zaten Instagram'da (mükerrer önlendi)")
            break
        err = None
        for deneme in (1, 2):
            try:
                res = pro.generate(f)
                mid = publish.publish(os.path.join(ROOT, "output", res["id"]))
                shutil.move(f, os.path.join(DONE, name))
                log(f"YAYINLANDI {name} -> {mid}" + (" (2. denemede)" if deneme == 2 else ""))
                err = None
                break
            except Exception as e:
                err = (e, traceback.format_exc())
                print(f"deneme {deneme} başarısız: {e}")
                if deneme == 1:
                    time.sleep(60)
        if err:
            shutil.move(f, os.path.join(ERR, name))
            log(f"HATA {name}: {err[0]}\n{err[1]}")
            alarm(f"🚨 Gönderi yayınlanamadı: {name}",
                  f"İki deneme de başarısız oldu, dosya hatali/ klasörüne taşındı.\n\nHata: {err[0]}\n\n```\n{err[1][-3000:]}\n```\n\n"
                  "Claude'a bu Issue'yu göster ya da 'hatali klasörünü kontrol et' yaz.")
        break


if __name__ == "__main__":
    if "--dongu" in sys.argv:
        dongu()
    else:
        main()
