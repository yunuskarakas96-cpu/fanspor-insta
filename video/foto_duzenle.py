"""Senaryodaki "foto_duzenle" işlerini fal.ai FLUX Fill ile uygular (GitHub Actions'ta, FAL_KEY ile).

Her iş: {"girdi": "ham/x.jpg", "cikti": "foto/y.jpg", "prompt": "...",
         "maske": {"tip": "arka_plan", "alt_sinir": 0.76}   # alt_sinir üstündeki zemin (kişiler hariç) yeniden üretilir
                | {"tip": "kutu", "kutular": [[x0, y0, x1, y1], ...]},  # 0-1 oranlarıyla, orijinal görsele göre
         "genislet": [sol, ust, sag, alt]}  # isteğe bağlı, orijinal genişlik/yüksekliğe oranla eklenecek kenar
Kural: gerçek, tanınabilir kişi üretilmez; yalnızca zemin ya da hayali yüzler.
"""
import base64, io, json, os, sys
import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFilter

MODEL = "fal-ai/flux-pro/v1/fill"
OLCEK = 2  # küçük haber fotoğrafları önce büyütülür


def data_uri(im, fmt="PNG"):
    b = io.BytesIO()
    im.save(b, fmt)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(b.getvalue()).decode()


def kisi_maskesi(im):
    from rembg import remove, new_session
    a = np.array(remove(im, session=new_session("u2net_human_seg"), only_mask=True))
    m = Image.fromarray((a > 100).astype(np.uint8) * 255)
    return m.filter(ImageFilter.MaxFilter(9))  # kişilerin kenarını koru


def isle(proje, is_):
    im = Image.open(os.path.join(proje, is_["girdi"])).convert("RGB")
    im = im.resize((im.width * OLCEK, im.height * OLCEK), Image.LANCZOS)
    w, h = im.size
    mk = Image.new("L", (w, h), 0)
    m = is_["maske"]
    if m["tip"] == "arka_plan":
        ust = Image.new("L", (w, h), 0)
        ImageDraw.Draw(ust).rectangle([0, 0, w, int(h * m["alt_sinir"])], fill=255)
        kisi = kisi_maskesi(im)
        mk = Image.fromarray(np.minimum(np.array(ust), 255 - np.array(kisi)).astype(np.uint8))
    else:
        d = ImageDraw.Draw(mk)
        for x0, y0, x1, y1 in m["kutular"]:
            d.ellipse([x0 * w, y0 * h, x1 * w, y1 * h], fill=255)
        mk = mk.filter(ImageFilter.GaussianBlur(6))
    if is_.get("genislet"):
        sl, su, sg, sa = [int(v * s) for v, s in zip(is_["genislet"], (w, h, w, h))]
        yeni = Image.new("RGB", (w + sl + sg, h + su + sa), (40, 40, 40))
        yeni.paste(im, (sl, su))
        ymk = Image.new("L", yeni.size, 255)
        ymk.paste(Image.new("L", (w - 16, h - 16), 0), (sl + 8, su + 8))
        ymk.paste(Image.fromarray(np.maximum(np.array(ymk.crop((sl, su, sl + w, su + h))), np.array(mk))), (sl, su))
        im, mk = yeni, ymk
    r = requests.post(f"https://fal.run/{MODEL}", headers={"Authorization": "Key " + os.environ["FAL_KEY"]}, timeout=300,
                      json={"image_url": data_uri(im, "JPEG"), "mask_url": data_uri(mk.convert("RGB")),
                            "prompt": is_["prompt"], "num_images": 1, "output_format": "jpeg",
                            "enable_safety_checker": True, "safety_tolerance": "2"})
    if not r.ok:
        raise SystemExit(f"hata {is_['cikti']}: {r.status_code} {r.text[:300]}")
    out = Image.open(io.BytesIO(requests.get(r.json()["images"][0]["url"], timeout=120).content)).convert("RGB")
    yol = os.path.join(proje, is_["cikti"])
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    out.save(yol, quality=95)
    mk.save(yol.rsplit(".", 1)[0] + "_maske.png")
    print("hazır:", yol, out.size)


if __name__ == "__main__":
    proje = sys.argv[1]
    sen = json.load(open(os.path.join(proje, "senaryo.json"), encoding="utf-8"))
    for is_ in sen.get("foto_duzenle", []):
        if os.path.exists(os.path.join(proje, is_["cikti"])) and "--yeniden" not in sys.argv:
            continue
        isle(proje, is_)
