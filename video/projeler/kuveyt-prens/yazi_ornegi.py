import subprocess,glob
V='/home/claude/fanspor-insta/video/';R=V+'remotion/public/prens/';K=glob.glob('/opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell')[0];L='#C8FF00'
F=''.join(f'@font-face{{font-family:{n};src:url({R}{f}-latin.ttf);unicode-range:U+0000-00FF,U+0131}}@font-face{{font-family:{n};src:url({R}{f}-latin-ext.ttf);unicode-range:U+0100-0130,U+0132-02BA}}' for n,f in(('D','dar'),('G','genis')))
img=R+'seyh2/039.jpg'
def tel(ic):return f'''<div class=t><img src="{img}" style="position:absolute;height:1760px;left:-225px;top:0"><div class=f style="background:linear-gradient(180deg,rgba(4,9,6,.45) 0,transparent 13%,transparent 52%,rgba(4,9,6,.62) 72%,#040906 86%)"></div><img src="{V}marka/logo.png" style="position:absolute;height:88px;left:56px;top:96px;opacity:.92">{ic}<div style="position:absolute;left:0;bottom:0;height:6px;width:52%;background:{L}"></div></div>'''
alt=f'<div style="position:absolute;left:90px;right:90px;top:1392px;text-align:center;font:400 58px/1.28 G;color:#fff;letter-spacing:-.01em;text-shadow:0 2px 14px rgba(0,0,0,.85)">Kuveyt emirinin<br><span style="color:{L}">kardeşi</span></div>'
etk=f'<div style="position:absolute;left:60px;top:1236px;display:flex;align-items:center;gap:18px"><div style="width:6px;height:52px;background:{L};border-radius:3px"></div><div style="font:400 34px/1 G;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.9)">Şeyh Fahad · Federasyon başkanı</div></div>'
h=f'''<!doctype html><meta charset=utf-8><style>{F}*{{margin:0;box-sizing:border-box}}body{{width:3480px;height:2130px;background:#15181a;display:flex;gap:60px;padding:0 60px;align-items:flex-start}}.k{{padding-top:38px}}.b{{font:400 52px/1 G;color:#fff;height:92px}}.t{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#040906;border-radius:26px}}.f{{position:absolute;inset:0}}</style>
<div class=k><div class=b style="color:#9aa39d">ŞİMDİKİ HALİ</div><div class=t><img src="simdi.png" style="width:1080px"></div></div>
<div class=k><div class=b>ÖRNEK 1</div>{tel(alt)}</div><div class=k><div class=b>ÖRNEK 2</div>{tel(etk+alt)}</div>'''
open('m.html','w').write(h)
subprocess.run([K,'--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--window-size=3480,2130','--virtual-time-budget=5000','--screenshot=m.png','file:///tmp/kp/m/m.html'],capture_output=True,check=True)
from PIL import Image
Image.open('m.png').convert('RGB').save('/home/claude/Shorts yazi ornegi.jpg',quality=93)
