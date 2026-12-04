#!/usr/bin/env python3
"""fal.ai ile arka plan uretip 3 ornek tasarim olusturur -> test_ciktilar/ (GitHub Actions'ta calisir)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pro

MODEL = os.environ.get("FAL_MODEL") or None
POSTS = [
 {"template": "cutout", "layout": "skor_dikey", "photo_a": ["vlahovic", "coskulu"], "photo_b": ["osimhen", "alkis"],
  "home_logo": "besiktas", "away_logo": "galatasaray", "score": "1 - 1", "title": "Puan paylaşıldı.",
  "bg_prompt": "football stadium at night seen from the pitch, packed stands, floodlights, smoke and flares, cinematic, dark moody, shallow depth of field, photorealistic"},
 {"template": "cutout", "layout": "dev_baslik", "photo_keywords": ["salah", "gol"], "title": "On numara.", "name": "Mohamed Salah",
  "bg_prompt": "dark empty football stadium, single spotlight beam from above, fog on the pitch, black and white, high contrast, cinematic, photorealistic"},
 {"template": "cutout", "layout": "portre_halka", "photo_keywords": ["vedatmuriqi", "coskulu"], "title": ["Vedat Muriqi", "hâlâ gol atıyor."],
  "bg_prompt": "deep navy blue stadium atmosphere with golden yellow light bokeh, floodlights, cinematic, dark, photorealistic"},
]
import json, shutil
if os.path.exists("fal_test_posts.json"):  # ozel onizleme: verilen slaytlari uret (zemin de kaydedilir)
    POSTS = json.load(open("fal_test_posts.json", encoding="utf-8"))
os.makedirs("test_ciktilar", exist_ok=True)
for i, p in enumerate(POSTS, 1):
    if MODEL:
        p["bg_model"] = MODEL
    out = f"test_ciktilar/fal_test_{i}.jpg"
    pro.render(p, out, set())
    print("hazir:", out)
for f in os.listdir(pro.CACHE) if os.path.isdir(pro.CACHE) else []:
    shutil.copy(os.path.join(pro.CACHE, f), os.path.join("test_ciktilar", "zemin_" + f))
