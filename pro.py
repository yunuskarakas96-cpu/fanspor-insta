#!/usr/bin/env python3
"""Fan Spor gönderi üretici (profesyonel şablonlar).

Kullanım:  python pro.py posts\\gonderi.json
Post JSON örneği:
{
  "id": "2026-12-01_01",
  "type": "image" | "carousel" | "reel",
  "slides": [
    {"template": "breaking", "kicker": "Son dakika", "headline": ["Satır 1", "Satır 2"],
     "highlight": ["KELİME"], "body": "...", "source": "...",
     "photo_keywords": ["icardi", "galatasaray"],          # fotograflar/ klasöründe aranır
     "bg_prompt": "night football stadium, rain, floodlights"}, # foto yoksa yapay zekayla üretilir
    {"template": "matchday", "home": "Beşiktaş", "away": "Galatasaray",
     "home_colors": ["#141414", "#EBEBEB"], "away_colors": ["#AA141E", "#FABE14"],
     "home_abbr": "BJK", "away_abbr": "GS", "when": "...", "sub": "...", "source": "..."},
    {"template": "cutout", "layout": "baslik_arka|isim_arka|portre|sahne|derbi",   # oyuncu kesimli premium tasarim (bkz. cutout_templates.py)
     "photo_keywords": ["vlahovic", "sus"], "title": "Sus.", "name": "Dušan Vlahović", "fallback": {...}},
    {"template": "stat", "kicker": "...", "big": "4", "unit": "takım", "title": ["..",".."],
     "bars": [["Takım", 31], ...], "source": "..."}
  ],
  "caption": "...", "hashtags": ["#..."]
}
"""
import json, os, re, sys, unicodedata, hashlib
import requests

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import pro_templates as T
from generate import render_reel, build_caption

PHOTOS = os.path.join(ROOT, "fotograflar")
CACHE = os.path.join(ROOT, "arkaplan_cache")
CFG = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))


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


def norm(t):
    t = t.lower().replace("ı", "i").replace("İ", "i")
    t = unicodedata.normalize("NFKD", t)
    return "".join(c for c in t if not unicodedata.combining(c))


LOGOS = os.path.join(ROOT, "logolar")


ALIAS = {"psg": ["parissaintgermain", "parissg"], "marsilya": ["marseille", "olympiquedemarseille", "om"],
         "bayern": ["bayernmunih", "bayernmunchen", "fcbayern"], "inter": ["internazionale", "intermilan"],
         "milan": ["acmilan"], "leverkusen": ["bayerleverkusen"], "leipzig": ["rbleipzig"],
         "dortmund": ["borussiadortmund", "bvb"], "atleticomadrid": ["atletico", "atleti"],
         "basaksehir": ["istanbulbasaksehir", "ramsbasaksehir"], "gaziantep": ["gaziantepfk"],
         "manchestercity": ["mancity"], "manchesterunited": ["manunited", "manutd"], "realmadrid": ["real"],
         "rizespor": ["caykurrizespor"], "amedspor": ["amed"], "corum": ["corumfk"], "alnassr": ["nassr"],
         "tottenham": ["spurs", "tottenhamhotspur"], "newcastle": ["newcastleunited"], "astonvilla": ["villa"],
         "sporting": ["sportinglizbon", "sportingcp"], "bocajuniors": ["boca"], "fenerbahce": ["fener"]}


def find_logo(team):
    """logolar/ klasöründe takım adıyla eşleşen PNG (örn. besiktas.png). Önce tam eşleşme, sonra takma adlar."""
    if not team or not os.path.isdir(LOGOS):
        return None
    key = lambda x: "".join(c for c in norm(x) if c.isalnum())
    t = key(team)
    files = {key(os.path.splitext(f)[0]): os.path.join(LOGOS, f) for f in os.listdir(LOGOS) if f.lower().endswith(".png")}
    if t in files:
        return files[t]
    for stem, al in ALIAS.items():
        if t in al and stem in files:
            return files[stem]
    for suf in ("fk", "sk", "jk", "fc", "cf", "spor kulubu"):
        if t.endswith(suf) and t[: -len(suf)] in files:
            return files[t[: -len(suf)]]
    return None


def find_photo(keywords, used):
    """fotograflar/ klasöründe (alt klasörler dahil) dosya adı en çok anahtar kelimeyle eşleşen fotoğraf."""
    if not keywords or not os.path.isdir(PHOTOS):
        return None
    kws = [norm(k) for k in keywords]
    best, score = None, 0
    for dp, _, files in os.walk(PHOTOS):
        for fn in files:
            if not fn.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                continue
            path = os.path.join(dp, fn)
            if path in used:
                continue
            name = norm(os.path.relpath(path, PHOTOS))
            s = sum(1 for k in kws if k in name)
            if s > score:
                best, score = path, s
    return best


def ai_background(prompt, raw=False, model=None, crowd=False):
    """Telifsiz atmosfer görseli üretir. Sıra: fal.ai (FAL_KEY) -> Cloudflare (ücretsiz) -> Pollinations (ücretsiz)."""
    if not prompt:
        return None
    os.makedirs(CACHE, exist_ok=True)
    out = os.path.join(CACHE, hashlib.md5((prompt + str(raw) + str(model) + ("crowd" if crowd else "")).encode()).hexdigest()[:12] + ".jpg")
    if os.path.exists(out):
        return out
    if crowd:  # tribun/taraftar sahnesi: kalabalik serbest, taninabilir yuz/logo/yazi yok
        full = prompt + ", no text, no readable writing, no logos, no club crests, no recognizable faces"
    elif raw:  # prompt'a ek renk/stil katma; sadece guvenlik ekleri
        full = prompt + ", no text, no logos, no people, no faces"
    else:
        full = (prompt + ", cinematic sports photography, dramatic lighting, red and orange tones, "
                "no text, no logos, no recognizable people, no faces")
    import base64, urllib.parse
    def _fal():
        mdl = model or CFG.get("fal", {}).get("image_model", "fal-ai/flux/schnell")
        r = requests.post(f"https://fal.run/{mdl}", headers={"Authorization": f"Key {os.environ['FAL_KEY']}"},
                          json={"prompt": full, "image_size": {"width": 1080, "height": 1350}}, timeout=180)
        r.raise_for_status()
        open(out, "wb").write(requests.get(r.json()["images"][0]["url"], timeout=120).content)

    def _cf():
        url = (f"https://api.cloudflare.com/client/v4/accounts/{os.environ['CF_ACCOUNT_ID']}"
               "/ai/run/@cf/black-forest-labs/flux-1-schnell")
        r = requests.post(url, headers={"Authorization": f"Bearer {os.environ['CF_API_TOKEN']}"},
                          json={"prompt": full, "steps": 6}, timeout=180)
        r.raise_for_status()
        open(out, "wb").write(base64.b64decode(r.json()["result"]["image"]))

    def _poll():
        q = urllib.parse.quote(full)
        r = requests.get(f"https://image.pollinations.ai/prompt/{q}?width=1080&height=1350&nologo=true&model=flux",
                         timeout=180)
        r.raise_for_status()
        open(out, "wb").write(r.content)

    chain = []
    if os.environ.get("FAL_KEY"): chain.append(("fal.ai", _fal))
    if os.environ.get("CF_ACCOUNT_ID") and os.environ.get("CF_API_TOKEN"): chain.append(("cloudflare", _cf))
    chain.append(("pollinations", _poll))
    errs = []
    for name, fn in chain:
        try:
            fn()
            print("Arka plan uretildi:", name)
            return out
        except Exception as e:
            print(f"Arka plan kaynagi basarisiz ({name}):", e)
            errs.append(f"{name}: {e}")
    raise RuntimeError("; ".join(errs))


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def render(slide, out, used):
    if slide.get("template") == "cutout":
        try:
            import cutout_templates as CT
            return CT.render(slide, out, find_photo, used)
        except FileNotFoundError as e:
            if slide.get("fallback"):
                print("Cutout fotoğrafı yok, yedek şablon:", e)
                return render(slide["fallback"], out, used)
            raise
    if slide.get("template") in ("photo", "duo") and slide.get("fallback"):
        need = [slide.get("photo_keywords")] if slide["template"] == "photo" else [slide.get("photo_a"), slide.get("photo_b")]
        if not all(find_photo(k, used) for k in need):
            print("Fotoğraf yok, yedek şablon kullanılıyor:", need)
            return render(slide["fallback"], out, used)
    photo = find_photo(slide.get("photo_keywords"), used)
    if photo:
        used.add(photo)
    elif slide.get("bg_prompt"):
        try:
            photo = ai_background(slide["bg_prompt"])
        except Exception as e:
            # Tum kaynaklar coktu: duz arka planli kalitesiz gonderi yayinlama (worker 2 kez dener, sonra hatali/ + Issue)
            raise RuntimeError(f"Arka plan uretilemedi, yayin durduruldu: {e}")
    t = slide["template"]
    if t == "breaking":
        T.breaking(out, slide.get("kicker", "Son dakika"), slide["headline"],
                   {T.U(w) for w in slide.get("highlight", [])}, slide.get("body", ""), slide.get("source", ""), photo,
                   slide.get("chip", "SON DAKİKA"))
    elif t == "matchday":
        T.matchday(out, slide["home"], slide["away"],
                   tuple(hexc(c) for c in slide["home_colors"]), tuple(hexc(c) for c in slide["away_colors"]),
                   slide["home_abbr"], slide["away_abbr"], slide["when"], slide.get("sub", ""),
                   slide.get("source", ""), photo, slide.get("center", "VS"), slide.get("chip", "MAÇ GÜNÜ"),
                   find_logo(slide.get("home_logo") or slide["home"]), find_logo(slide.get("away_logo") or slide["away"]), slide.get("ghost", ""))
    elif t == "stat":
        T.stat(out, slide["kicker"], slide["big"], slide["unit"], slide["title"],
               [(n, v, False) for n, v in slide["bars"]], slide.get("source", ""), slide.get("_progress", 1.0))
    elif t == "duo":
        pa, pb = find_photo(slide["photo_a"], used), find_photo(slide["photo_b"], used)
        if not (pa and pb):
            raise ValueError("duo için iki fotoğraf da bulunamadı")
        T.duo(out, pa, pb, slide["label_a"], slide["label_b"], slide["top"], slide.get("center", ""))
    elif t == "photo":
        if not photo:
            raise ValueError("Fotoğraf gönderisi için fotograflar/ klasöründe eşleşen fotoğraf yok")
        T.photo_post(out, photo, slide.get("line"), slide.get("kicker"), slide.get("title"), slide.get("big"))
    elif t == "cta":
        import outro
        outro.static(out, slide.get("seed") or out, slide.get("hook"), photo)
    else:
        raise ValueError("Bilinmeyen şablon: " + t)
    return out


def story_frame(src, out, text=None):
    """1080x1350 tasarımı 1080x1920 hikâyeye koyar: arkada bulanık/koyu aynı görsel, üstte marka, altta etkileşim çağrısı."""
    from PIL import Image, ImageFilter, ImageDraw
    W9, H9 = 1080, 1920
    im = Image.open(src).convert("RGB")
    bg = im.resize((int(im.width * H9 / im.height), H9)).filter(ImageFilter.GaussianBlur(40))
    bg = bg.crop(((bg.width - W9) // 2, 0, (bg.width - W9) // 2 + W9, H9))
    bg = Image.blend(bg, Image.new("RGB", (W9, H9), (8, 8, 10)), 0.55)
    card = im.resize((1000, 1250))
    y = (H9 - 1250) // 2 - 40
    sh = Image.new("RGBA", (W9, H9), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, y + 18, 1040, y + 1268], 36, fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(20))
    bg = Image.alpha_composite(bg.convert("RGBA"), sh)
    m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 999, 1249], 36, fill=255)
    bg.paste(card, (40, y), m)
    d = ImageDraw.Draw(bg)
    d.text((W9 / 2, 170), "FAN SPOR", font=T.anton(64), fill=T.GOLD, anchor="mm")
    if text:
        d.rounded_rectangle([140, H9 - 330, W9 - 140, H9 - 230], 50, fill=T.CORAL)
        d.text((W9 / 2, H9 - 280), T.U(text), font=T.anton(52), fill=(255, 255, 255), anchor="mm")
    bg.convert("RGB").save(out, quality=95, subsampling=0)
    return out


def generate(post_file):
    post = json.load(open(post_file, encoding="utf-8"))
    out = os.path.join(ROOT, "output", post["id"])
    os.makedirs(out, exist_ok=True)
    if post.get("video_file"):  # önceden hazırlanmış video (örn. Remotion ile üretilmiş, sesli reels)
        res = {"id": post["id"], "type": "reel", "images": [], "video": os.path.join(ROOT, post["video_file"]),
               "caption": build_caption(post)}
        if post.get("cover_file"):
            res["cover_file"] = post["cover_file"]
        json.dump(res, open(os.path.join(out, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        return res
    if post.get("image_files"):  # önceden hazırlanmış görseller (Neon Gece kaydırmalı: video/kaydirmali.py)
        res = {"id": post["id"], "type": post["type"], "images": [os.path.join(ROOT, p) for p in post["image_files"]], "caption": build_caption(post)}
        json.dump(res, open(os.path.join(out, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        return res
    used, paths = set(), []
    for i, s in enumerate(post.get("slides", [])[:10]):
        paths.append(render(s, os.path.join(out, f"slide_{i + 1:02d}.jpg"), used))
    if post["type"] == "story" and not post.get("story_native"):  # 4:5 tasarımı 9:16 hikâye karesine yerleştir
        paths = [story_frame(paths[0], os.path.join(out, "story.jpg"), post.get("story_text"))]
    res = {"id": post["id"], "type": post["type"], "images": paths}
    if post["type"] == "reel":
        import anim_reel
        res["video"] = anim_reel.build(post, paths, out, render)
    res["caption"] = build_caption(post)
    open(os.path.join(out, "caption.txt"), "w", encoding="utf-8").write(res["caption"])
    json.dump(res, open(os.path.join(out, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return res


if __name__ == "__main__":
    for f in sys.argv[1:]:
        r = generate(f)
        print("Hazır:", r["id"], r.get("video") or r["images"])
