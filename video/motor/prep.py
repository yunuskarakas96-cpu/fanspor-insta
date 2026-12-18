# Paneller: 4x anime upscale -> 2x boyut (1792x3200), derinlik haritası, karakter maskesi
import sys, os, glob, numpy as np, cv2, torch
from PIL import Image
SRC = "/ComfyUI/output/mc"; DST = "/root/mc/a"; os.makedirs(DST, exist_ok=True)
names = sys.argv[1].split(",") if len(sys.argv) > 1 and sys.argv[1] else None
files = sorted(glob.glob(SRC + "/*_00001_.png"))
pick = {}
for f in files:  # aynı isimde en son üretileni al
    n = os.path.basename(f).rsplit("_", 2)[0]
    pick[n] = f
for f in sorted(glob.glob(SRC + "/*.png")):
    n = os.path.basename(f).rsplit("_", 2)[0]
    pick[n] = f
from spandrel import ModelLoader
up = ModelLoader().load_from_file("/ComfyUI/models/upscale_models/RealESRGAN_x4plus_anime_6B.pth").cuda().eval().half()
from transformers import pipeline
dep = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Large-hf", device=0)
from rembg import new_session, remove
ses = new_session("isnet-anime")
for n, f in sorted(pick.items()):
    if names and n not in names:
        continue
    im = Image.open(f).convert("RGB")
    W, H = im.size
    x = torch.from_numpy(np.asarray(im)).permute(2, 0, 1)[None].half().cuda() / 255
    with torch.no_grad():
        y = up(x)
    y = (y[0].clamp(0, 1).permute(1, 2, 0).float().cpu().numpy() * 255).astype(np.uint8)
    y = cv2.resize(y, (W * 2, H * 2), interpolation=cv2.INTER_AREA)
    cv2.imwrite(f"{DST}/{n}.jpg", cv2.cvtColor(y, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 96])
    d = np.asarray(dep(im)["depth"], dtype=np.float32)
    d = (d - d.min()) / (d.max() - d.min() + 1e-6)
    d = cv2.resize(d, (W * 2, H * 2), interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(f"{DST}/{n}_d.png", (d * 255).astype(np.uint8))
    m = remove(im, session=ses, only_mask=True)
    m = cv2.resize(np.asarray(m), (W * 2, H * 2), interpolation=cv2.INTER_LINEAR)
    cv2.imwrite(f"{DST}/{n}_m.png", m)
    print("ok", n, flush=True)
print("PREP DONE", flush=True)
