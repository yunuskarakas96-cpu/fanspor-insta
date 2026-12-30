"""Neon Gece kapağı, zemin yerine maçın kendi fotoğrafı (meşale arkasına düşerken)."""
import subprocess,glob
from PIL import Image
B='/home/claude/fanspor-insta/video/';L='#C8FF00';K=glob.glob('/opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell')[0]
h=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:D;src:url({B}remotion/public/rojas/dar-latin.ttf);unicode-range:U+0000-00FF}}@font-face{{font-family:D;src:url({B}remotion/public/rojas/dar-latin-ext.ttf);unicode-range:U+0100-02BA}}@font-face{{font-family:G;src:url({B}remotion/public/rojas/genis-latin.ttf);unicode-range:U+0000-00FF}}@font-face{{font-family:G;src:url({B}remotion/public/rojas/genis-latin-ext.ttf);unicode-range:U+0100-02BA}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#040906}}.f{{position:absolute;inset:0}}.t{{font-family:D;white-space:nowrap;line-height:.86;letter-spacing:-.008em;word-spacing:.1em;width:max-content}}</style>
<img src="{B}remotion/public/rojas/f1.jpg" style="position:absolute;height:1580px;left:-460px;top:-370px;filter:contrast(1.06) saturate(1.12)">
<div class=f style="background:radial-gradient(70% 40% at 50% 28%,rgba(120,255,120,.10),transparent)"></div><div class=f style="background:linear-gradient(180deg,rgba(4,9,6,.5) 0%,transparent 18%,transparent 49%,rgba(4,9,6,.72) 57%,#040906 62.6%)"></div>
<div style="position:absolute;left:60px;bottom:250px;width:960px;display:flex;flex-direction:column;gap:40px"><div style="display:flex;align-items:center;gap:22px"><div style="width:80px;height:12px;background:{L}"></div><span style="font-family:G;font-size:44px;letter-spacing:.04em;color:#fff">BREZİLYA - ŞİLİ · 1989</span></div><div class="t w" style="color:#fff">KENDİNİ KESEN</div><div class="t w" style="color:{L}">KALECİ</div></div>
<img src="{B}marka/logo.png" style="position:absolute;height:118px;left:64px;top:150px">
<script>document.fonts.ready.then(()=>document.querySelectorAll(".w").forEach(e=>{{e.style.fontSize="100px";e.style.fontSize=Math.min(290,96000/e.getBoundingClientRect().width)+"px"}}))</script>'''
open('/tmp/rj/k.html','w').write(h)
subprocess.run([K,'--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--force-device-scale-factor=2','--window-size=1080,1920','--virtual-time-budget=6000','--screenshot=/tmp/rj/k.png','file:///tmp/rj/k.html'],capture_output=True,check=True)
Image.open('/tmp/rj/k.png').convert('RGB').resize((1080,1920),Image.LANCZOS).save(B+'projeler/rojas-jilet/kapak.jpg',quality=95,subsampling=0)
