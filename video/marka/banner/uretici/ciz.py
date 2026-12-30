import subprocess
from PIL import Image,ImageDraw
D='/home/claude/w/kp/bn/';B='/home/claude/fanspor-insta/video/';KY=B+'kapak_yeni';L='#C8FF00'
yz=''.join(f"@font-face{{font-family:Ar;src:url({KY}/yazi/archivo-{s}-standard-normal.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:{u}}}" for s,u in(('latin','U+0000-00FF,U+2000-206F,U+20AC'),('latin-ext','U+0100-02BA')))
css=yz+'''*{margin:0;box-sizing:border-box}body{width:2560px;height:1440px;overflow:hidden;position:relative;font-family:Ar;background:#040906}.a{position:absolute}.f{position:absolute;inset:0}.t{white-space:nowrap;font-weight:900;font-stretch:62%;line-height:.86;letter-spacing:-.008em;word-spacing:.08em}
.gren{position:absolute;inset:0;opacity:.10;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2'/><feColorMatrix type='saturate' values='0'/></filter><rect width='400' height='400' filter='url(%23n)'/></svg>")}'''
h=f'<div class="a" style="inset:-60px;background:url({B}projeler/simeone-15-yil/foto/metropolitano2.jpg) 50% 42%/cover;filter:blur(7px) grayscale(1) brightness(1.02) contrast(1.35)"></div><div class="f" style="background:#0e8a3c;mix-blend-mode:multiply"></div><div class="f" style="background:radial-gradient(42% 46% at 36% 46%,rgba(120,255,120,.20),transparent),linear-gradient(180deg,rgba(4,9,6,.25) 0%,rgba(4,9,6,.05) 32%,rgba(4,9,6,.25) 60%,rgba(4,9,6,.8) 100%)"></div>'
h+='<div class="f" style="background:radial-gradient(26% 24% at 37% 50%,rgba(4,9,6,.72),transparent)"></div>'
h+=open(D+'oyuncular.html').read()
h+='<div class="f" style="background:linear-gradient(180deg,transparent 58%,rgba(4,9,6,.75) 78%,#040906 100%)"></div><div class="gren"></div>'
h+=f'''<img class="a" src="{B}marka/logo.png" style="height:300px;left:540px;top:560px;filter:drop-shadow(0 14px 40px rgba(0,0,0,.8))">
<div class="a" style="left:796px;top:600px;display:flex;flex-direction:column;align-items:flex-start"><div class="t" style="font-size:206px;color:#fff;text-shadow:0 10px 50px rgba(0,0,0,.6)">FAN SPOR</div>
<div style="display:flex;align-items:center;gap:18px;margin-top:14px"><div style="width:64px;height:9px;background:{L}"></div><span style="font-weight:800;font-stretch:100%;font-size:31px;letter-spacing:.045em;color:{L};white-space:nowrap">FUTBOLUN EN ÇILGIN HİKÂYELERİ</span></div></div>'''
open(D+'b.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style><body>{h}</body>')
subprocess.run(['/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--force-device-scale-factor=2','--window-size=2560,1440','--virtual-time-budget=6000',f'--screenshot={D}b.png',f'file://{D}b.html'],capture_output=True)
im=Image.open(D+'b.png').convert('RGB').resize((2560,1440),Image.LANCZOS);im.save(D+'ornek-banner.jpg',quality=95,subsampling=0)
im.crop((0,508,2560,931)).save(D+'pc.jpg');im.crop((507,508,2053,931)).save(D+'tel.jpg')
