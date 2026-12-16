"""Haber toplayıcı: haber/kaynaklar.txt'teki her kaynağın RSS'ini okur, son SAAT saatteki haberleri toplar.
Çıktı: haber/ham/YYYY-MM-DD-HH.json (haberler) ve haber/ham/son.json (aynısı) + kapsama özeti."""
import os, sys, json, re, html
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
from concurrent.futures import ThreadPoolExecutor
import requests
import xml.etree.ElementTree as ET

KOK = os.path.dirname(__file__)
SAAT = float(os.environ.get("SAAT", "6"))
UA = {"User-Agent": "Mozilla/5.0 (FanSpor haber toplayici)"}
simdi = datetime.now(timezone.utc)
sinir = simdi - timedelta(hours=SAAT)

def tarih(s):
    if not s: return None
    s = s.strip()
    try:
        d = parsedate_to_datetime(s)
    except Exception:
        try:
            d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        except Exception:
            return None
    if d.tzinfo is None: d = d.replace(tzinfo=timezone.utc)
    return d

def temiz(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t or ""))).strip()

def oku(satir):
    ad, tur, url = [x.strip() for x in satir.split("|", 2)]
    sonuc = {"ad": ad, "tur": tur, "url": url, "durum": "", "toplam": 0, "yeni": 0, "haberler": []}
    try:
        r = requests.get(url, headers=UA, timeout=25)
        if r.status_code != 200:
            sonuc["durum"] = f"HTTP {r.status_code}"; return sonuc
        kok = ET.fromstring(r.content)
    except Exception as e:
        sonuc["durum"] = "hata: " + type(e).__name__; return sonuc
    ns = {"a": "http://www.w3.org/2005/Atom"}
    ogeler = kok.findall(".//item") or kok.findall(".//a:entry", ns)
    sonuc["toplam"] = len(ogeler)
    for o in ogeler:
        def g(*adlar):
            for a in adlar:
                e = o.find(a, ns) if ":" in a else o.find(a)
                if e is not None:
                    return e.text or e.get("href") or ""
            return ""
        d = tarih(g("pubDate", "a:published", "a:updated", "{http://purl.org/dc/elements/1.1/}date"))
        if d and d < sinir: continue
        if d is None: continue
        sonuc["haberler"].append({"kaynak": ad, "tur": tur, "baslik": temiz(g("title", "a:title"))[:220],
                                  "ozet": temiz(g("description", "a:summary", "a:content"))[:300],
                                  "link": (g("link") or (o.find("a:link", ns).get("href") if o.find("a:link", ns) is not None else "")).strip(),
                                  "zaman": d.isoformat()})
    sonuc["yeni"] = len(sonuc["haberler"])
    sonuc["durum"] = "ok"
    return sonuc

satirlar = [l for l in open(os.path.join(KOK, "kaynaklar.txt"), encoding="utf-8") if l.strip() and not l.startswith("#")]
with ThreadPoolExecutor(16) as ex:
    sonuclar = list(ex.map(oku, satirlar))
haberler = sorted([h for s in sonuclar for h in s["haberler"]], key=lambda h: h["zaman"], reverse=True)
calisan = [s for s in sonuclar if s["durum"] == "ok"]
ozet = {"zaman": simdi.isoformat(), "saat": SAAT, "kaynak_sayisi": len(sonuclar), "calisan_kaynak": len(calisan),
        "haber_veren_kaynak": sum(1 for s in calisan if s["yeni"]), "haber_sayisi": len(haberler),
        "tur_dagilimi": {t: sum(1 for s in calisan if s["tur"] == t) for t in sorted({s["tur"] for s in sonuclar})},
        "kaynaklar": [{k: s[k] for k in ("ad", "tur", "durum", "toplam", "yeni")} for s in sonuclar]}
os.makedirs(os.path.join(KOK, "ham"), exist_ok=True)
ad = (simdi + timedelta(hours=3)).strftime("%Y-%m-%d-%H")
for yol in (f"ham/{ad}.json", "ham/son.json"):
    json.dump({"ozet": ozet, "haberler": haberler}, open(os.path.join(KOK, yol), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"kaynak {ozet['kaynak_sayisi']} | çalışan {ozet['calisan_kaynak']} | haber veren {ozet['haber_veren_kaynak']} | haber {ozet['haber_sayisi']}")
print("tür:", ozet["tur_dagilimi"])
for s in sonuclar:
    if s["durum"] != "ok": print("ÇALIŞMADI", s["ad"], s["durum"])
