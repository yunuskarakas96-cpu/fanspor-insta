# 16:9 küçük resim (thumbnail)
import sys,os,subprocess,tempfile;V='/home/claude/fanspor-insta/video/';sys.path.insert(0,V);import kapak_neon as K
from PIL import Image
KY=K.KY;yz="".join(f"@font-face{{font-family:Ar;src:url({KY}/yazi/archivo-{s}-standard-normal.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:{u}}}" for s,u in(("latin","U+0000-00FF,U+2000-206F,U+20AC"),("latin-ext","U+0100-02BA")))
O=V+'remotion/public/uzun/'
h=f'''<!doctype html><meta charset=utf-8><style>{yz}*{{margin:0}}body{{width:1280px;height:720px;overflow:hidden;position:relative;background:#040906;font-family:Ar}}.a{{position:absolute}}.f{{position:absolute;inset:0}}</style><body>
<div class="a" style="left:0;top:0;width:700px;height:720px;overflow:hidden;clip-path:polygon(0 0,100% 0,84% 100%,0 100%)"><img src="{O}port_r.jpg" style="height:760px;position:absolute;left:-215px;top:-10px;filter:contrast(1.06)"></div>
<div class="a" style="left:588px;top:0;width:692px;height:720px;overflow:hidden;clip-path:polygon(16.2% 0,100% 0,100% 100%,0 100%)"><img src="{O}port_m.jpg" style="height:760px;position:absolute;left:-205px;top:-10px;filter:contrast(1.06)"></div>
<div class="f" style="background:#0e8a3c;mix-blend-mode:soft-light;opacity:.45"></div><div class="f" style="background:linear-gradient(180deg,transparent 45%,rgba(4,9,6,.72) 76%,rgba(4,9,6,.95) 100%)"></div>
<svg class="f" width="1280" height="720"><line x1="700" y1="0" x2="588" y2="720" stroke="#C8FF00" stroke-width="6" style="filter:drop-shadow(0 0 12px #C8FF00)"/></svg>
<div class="a" style="left:0;right:0;bottom:44px;text-align:center;font-weight:900;font-stretch:62%;font-size:148px;line-height:.9;color:#fff;letter-spacing:-.01em;word-spacing:.08em;text-shadow:0 6px 40px rgba(0,0,0,.6)">BİR DAHA <span style="color:#C8FF00">GELİR Mİ?</span></div>
<img class="a" src="{V}marka/logo.png" style="height:76px;left:40px;top:34px"></body>'''
open('/tmp/kp.html','w').write(h);subprocess.run([K.KROM,'--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--force-device-scale-factor=2','--window-size=1280,720','--virtual-time-budget=6000','--screenshot=/tmp/kp.png','file:///tmp/kp.html'],capture_output=True,check=True)
Image.open('/tmp/kp.png').convert('RGB').resize((1920,1080),Image.LANCZOS).save(V+'projeler/ronaldo-messi-uzun/kapak.jpg',quality=94)
