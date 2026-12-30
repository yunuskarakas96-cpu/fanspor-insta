import numpy as np,subprocess,cv2
from PIL import Image
D='/home/claude/w/kp/bn/';B='/home/claude/fanspor-insta/video/';KY=B+'kapak_yeni';L='#C8FF00'
src=open(D+'ciz.py').read();ns={};exec('KY=%r;L=%r\n'%(KY,L)+src[src.index("yz=''"):src.index("h=f'")],ns);CSS=ns['css']
class S:
    def __init__(s,k):s.H=cv2.getPerspectiveTransform(np.float32([[0,0],[105,0],[105,68],[0,68]]),np.float32(k));s.o=[]
    def p(s,x,y,z=0):
        v=s.H@np.array([x,y,1.]);q=v[:2]/v[2]
        if z: a=s.H@np.array([x,y+1.,1.]);b=a[:2]/a[2];q=q-np.array([0,z*max(6,abs(b[0]-q[0])+abs(b[1]-q[1]))*1.0])
        return q
    def yol(s,P,z=0):return 'M'+'L'.join('%.1f %.1f'%tuple(s.p(*c)) for c in P)
    def olc(s,x,y):a=s.p(x-.5,y);b=s.p(x+.5,y);return np.linalg.norm(a-b)
    def cim(s):
        for i in range(14):
            c=[(i*7.5,0),(i*7.5+7.5,0),(i*7.5+7.5,68),(i*7.5,68)];s.o.append(f'<path d="{s.yol(c)}Z" fill="{"#0f7a34" if i%2 else "#0b6329"}"/>')
    def cizgi(s,w=6,o=.62):
        d=[[(0,0),(105,0),(105,68),(0,68),(0,0)],[(52.5,0),(52.5,68)]]
        an=np.linspace(0,2*np.pi,80);d.append([(52.5+9.15*np.cos(a),34+9.15*np.sin(a)) for a in an])
        for k in(0,1):
            m=(lambda x:x) if k==0 else (lambda x:105-x)
            d+=[[(m(0),13.85),(m(16.5),13.85),(m(16.5),54.15),(m(0),54.15)],[(m(0),24.85),(m(5.5),24.85),(m(5.5),43.15),(m(0),43.15)]]
            d.append([(m(11+9.15*np.cos(a)),34+9.15*np.sin(a)) for a in np.linspace(-.925,.925,30)])
        s.o.append(f'<g fill="none" stroke="#fff" stroke-width="{w}" opacity="{o}" stroke-linejoin="round">'+''.join(f'<path d="{s.yol(q)}"/>' for q in d)+'</g>')
    def kale(s,sag=True,yk=2.44):
        x=105 if sag else 0;e=2.4 if sag else -2.4;ya,yb=30.34,37.66;k=2.1
        A,Bq,C,Dq=s.p(x,ya),s.p(x,yb),s.p(x,ya,k),s.p(x,yb,k);g=''
        E1,F1,E2,F2=s.p(x+e,ya),s.p(x+e,yb),s.p(x+e,ya,k*.75),s.p(x+e,yb,k*.75)
        ln=lambda a,b,w=2,o=.45:f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="#fff" stroke-width="{w}" opacity="{o}" stroke-linecap="round"/>'
        for i in range(13):
            f=i/12;g+=ln(C+(Dq-C)*f,E2+(F2-E2)*f)+ln(E2+(F2-E2)*f,E1+(F1-E1)*f)
        for i in range(6):f=i/5;g+=ln(E1+(E2-E1)*f,F1+(F2-F1)*f)+ln(A+(C-A)*f,E1+(E2-E1)*f)+ln(Bq+(Dq-Bq)*f,F1+(F2-F1)*f)
        s.o.append(f'<g style="filter:drop-shadow(0 0 10px rgba(255,255,255,.5))">{g}{ln(A,C,11,1)}{ln(Bq,Dq,11,1)}{ln(C,Dq,11,1)}</g>')
    def x(s,x,y,o=1.):
        r=1.5;s.o.append(f'<g stroke="#fff" stroke-width="{max(7,s.olc(x,y)*.55):.1f}" stroke-linecap="round" opacity="{o}" style="filter:drop-shadow(0 6px 10px rgba(0,0,0,.6))"><path d="{s.yol([(x-r,y-r),(x+r,y+r)])}{s.yol([(x+r,y-r),(x-r,y+r)])}"/></g>')
    def d(s,x,y,no=None,r=2.1):
        an=np.linspace(0,2*np.pi,50);c=[(x+r*np.cos(a),y+r*np.sin(a)) for a in an];w=max(7,s.olc(x,y)*.5);q=s.p(x,y)
        s.o.append(f'<path d="{s.yol(c)}Z" fill="#06140a" stroke="{L}" stroke-width="{w:.1f}" style="filter:drop-shadow(0 0 16px {L})"/>'+(f'<text x="{q[0]:.0f}" y="{q[1]+s.olc(x,y)*.75:.0f}" font-family="Ar" font-weight="900" font-size="{s.olc(x,y)*2.3:.0f}" text-anchor="middle" fill="#fff" style="font-stretch:75%">{no}</text>' if no else ''))
    def ok(s,a,b,bk=0,z=0,w=None,kes=True,bas=2.7,son=3.2):
        a,b=np.array(a,float),np.array(b,float);u=b-a;n=np.linalg.norm(u);u/=n;v=np.array([-u[1],u[0]]);T=np.linspace(bas/n,1-son/n,50);P=[a+(b-a)*t+v*bk*4*t*(1-t) for t in T]
        Q=[s.p(*q,z*4*t*(1-t)) for q,t in zip(P,T)];w=w or max(6,s.olc(*b)*.5);yl='M'+'L'.join('%.1f %.1f'%tuple(q) for q in Q)
        if z:s.o.append(f'<path d="{s.yol(P)}" fill="none" stroke="#000" stroke-width="{w}" opacity=".35" style="filter:blur(5px)"/>')
        e=Q[-1]-Q[-4];e/=np.linalg.norm(e);f=np.array([-e[1],e[0]]);t=Q[-1]+e*w*2.4;h=[t,Q[-1]-e*w*.6+f*w*1.9,Q[-1]-e*w*.6-f*w*1.9]
        s.o.append(f'<g style="filter:drop-shadow(0 0 14px {L}bb)"><path d="{yl}" fill="none" stroke="{L}" stroke-width="{w:.1f}" stroke-linecap="round" {"stroke-dasharray=%s%.0f %.0f%s"%(chr(34),w*3,w*2.3,chr(34)) if kes else ""}/><path d="M{h[0][0]:.1f} {h[0][1]:.1f}L{h[1][0]:.1f} {h[1][1]:.1f}L{h[2][0]:.1f} {h[2][1]:.1f}Z" fill="{L}"/></g>')
    def top(s,x,y,z=0,r=22):q=s.p(x,y,z);s.o.append(f'<image href="{B}remotion/public/ornek/topb.png" x="{q[0]-r}" y="{q[1]-r}" width="{2*r}" height="{2*r}" style="filter:drop-shadow(0 0 16px rgba(255,255,255,.7))"/>')
    def svg(s):return f'<svg class="f" width="2560" height="1440" viewBox="0 0 2560 1440">{"".join(s.o)}</svg>'
ST=f'<div class="a" style="inset:-60px;background:url({B}projeler/simeone-15-yil/foto/metropolitano2.jpg) 50% 42%/cover;filter:blur(19px) grayscale(1) brightness(1.02) contrast(1.35)"></div><div class="f" style="background:#0e8a3c;mix-blend-mode:multiply"></div>'
def yazi(x=796,y=600,lx=540):return f'''<img class="a" src="{B}marka/logo.png" style="height:300px;left:{lx}px;top:560px;filter:drop-shadow(0 14px 40px rgba(0,0,0,.9))"><div class="a" style="left:{x}px;top:{y}px;display:flex;flex-direction:column;align-items:flex-start"><div class="t" style="font-size:206px;color:#fff;text-shadow:0 10px 50px rgba(0,0,0,.8)">FAN SPOR</div><div style="display:flex;align-items:center;gap:18px;margin-top:14px"><div style="width:64px;height:9px;background:{L}"></div><span style="font-weight:800;font-stretch:100%;font-size:31px;letter-spacing:.045em;color:{L};white-space:nowrap;text-shadow:0 2px 16px #000">TABELA SUSAR, BİZ ANLATIRIZ</span></div></div>'''
KR='<div class="gren"></div>'
def a():  # gol pozisyonu: bütün sahne saha, atak kaleye gider
    s=S([(150,560),(2160,500),(2470,1010),(-900,1300)]);s.cim();s.cizgi(7);alt=s.svg();s.o=[];s.kale()
    s.ok((74,47),(79,18),-3);s.ok((79,18),(90,44),6,z=4);s.ok((90,44),(105,34),-2,kes=False,w=15,son=.3)
    for q in((80,39),(84.5,28),(92,22),(94,33),(97,48)):s.x(*q)
    s.d(74,47);s.d(79,18);s.d(90,44)
    M='-webkit-mask-image:linear-gradient(180deg,transparent 33%,#000 40%)'
    return ST+f'<div class="f" style="{M}">{alt}</div><div class="f" style="background:linear-gradient(90deg,rgba(4,9,6,.93) 0%,rgba(4,9,6,.86) 46%,rgba(4,9,6,.45) 62%,rgba(4,9,6,.3) 100%),linear-gradient(180deg,transparent 62%,rgba(4,9,6,.88) 100%)"></div>{s.svg()}'+yazi()+KR
def b():  # santra: logo orta yuvarlakta, FAN | SPOR, iki yanda atak
    s=S([(-90,212),(2650,212),(2650,1228),(-90,1228)]);s.cim();s.cizgi(7,.6)
    o1=s.o;s.o=[]
    s.ok((27,23),(15,23.5),3);s.ok((15,23.5),(8.5,41.5),-4);s.ok((8.5,41.5),(0.6,36),0,kes=False,w=15,son=.5,bas=2.8)
    for q in((21,31),(11,31.5),(4.5,31),(17,41)):s.x(*q)
    s.d(27,23,7);s.d(15,23.5,10);s.d(8.5,41.5,9)
    s.ok((78,45),(90,44.5),3);s.ok((90,44.5),(96.5,26.5),-4);s.ok((96.5,26.5),(104.4,32),0,kes=False,w=15,son=.5,bas=2.8)
    for q in((84,37),(94,36.5),(100.5,37),(88,27)):s.x(*q)
    s.d(78,45,11);s.d(90,44.5,8);s.d(96.5,26.5,9)
    o2=s.o
    bas='<svg class="f" width="2560" height="1440" viewBox="0 0 2560 1440">'
    return f'<div class="f" style="background:#06200f"></div>{bas}{"".join(o1)}</svg><div class="f" style="background:radial-gradient(34% 40% at 50% 50%,rgba(4,9,6,.35),rgba(4,9,6,.72)),linear-gradient(90deg,rgba(4,9,6,.35),rgba(4,9,6,.45) 22%,rgba(4,9,6,.45) 78%,rgba(4,9,6,.35)),linear-gradient(180deg,rgba(4,9,6,.7),transparent 30%,transparent 70%,rgba(4,9,6,.7))"></div>{bas}{"".join(o2)}<circle cx="1280" cy="720" r="196" fill="#040906" stroke="{L}" stroke-width="9" style="filter:drop-shadow(0 0 34px {L}aa)"/></svg><img class="a" src="{B}marka/logo.png" style="height:304px;left:1280px;top:556px;transform:translateX(-50%)">'\
     +f'<div class="t a" style="font-size:226px;color:#fff;right:1510px;top:596px;text-shadow:0 10px 50px #000">FAN</div><div class="t a" style="font-size:226px;color:#fff;left:1510px;top:596px;text-shadow:0 10px 50px #000">SPOR</div><div class="a" style="left:540px;top:836px;width:510px;text-align:right;font-weight:800;font-stretch:100%;font-size:34px;letter-spacing:.05em;color:{L};text-shadow:0 2px 14px #000">TABELA SUSAR,</div><div class="a" style="left:1512px;top:836px;font-weight:800;font-stretch:100%;font-size:34px;letter-spacing:.05em;color:{L};text-shadow:0 2px 14px #000">BİZ ANLATIRIZ</div>'+KR
def c():  # efsane golün haritası: Maradona 1986
    s=S([(1150,560),(2200,560),(2480,930),(790,930)]);s.cizgi(5,.5);s.kale()
    Y=[(50,46),(56,50),(63,52),(71,50.5),(79,46),(86,44),(92,40.5),(97,39),(100.5,40.5),(104.6,37)]
    from scipy.interpolate import splprep,splev
    tk,_=splprep(np.array(Y).T,s=0);P=np.array(splev(np.linspace(0,1,160),tk)).T
    for i in range(159):
        f=i/159;s.o.append(f'<path d="{s.yol([P[i],P[i+1]])}" stroke="{L}" stroke-width="{5+16*f:.1f}" stroke-linecap="round" opacity="{.35+.65*f:.2f}"/>')
    yo=''.join(s.o[-159:]);s.o=s.o[:-159];s.o.append(f'<g style="filter:drop-shadow(0 0 20px {L})">{yo}</g>')
    for q in((55,45),(60,55.5),(76,53),(88,49),(99.5,35.5)):s.x(*q)
    s.d(50,46,None,2.3);s.top(104.4,37,.5,20)
    return ST+f'<div class="f" style="background:rgba(4,9,6,.45)"></div>{s.svg()}<div class="f" style="background:linear-gradient(90deg,rgba(4,9,6,.94) 0%,rgba(4,9,6,.88) 48%,rgba(4,9,6,.12) 62%,rgba(4,9,6,0) 80%),linear-gradient(180deg,transparent 74%,rgba(4,9,6,.85) 100%)"></div>'+yazi()+f'<div class="a" style="left:1660px;top:574px;display:flex;align-items:center;gap:16px"><span style="font-weight:900;font-stretch:62%;font-size:74px;line-height:1;color:#fff;text-shadow:0 4px 24px #000">1986</span><span style="font-weight:800;font-stretch:100%;font-size:25px;line-height:1.3;letter-spacing:.05em;color:{L};text-shadow:0 2px 14px #000">60 METRE<br>10 SANİYE</span></div>'+KR
# siyah-beyaz top
im=np.asarray(Image.open(B+'remotion/public/ornek/top.png').convert('RGBA').resize((240,240))).astype(float);g=im[...,:3].mean(2);g=np.clip((g-40)*1.45,12,255);Image.fromarray(np.dstack([g,g,g,im[...,3]]).astype('uint8')).save(B+'remotion/public/ornek/topb.png')
for ad,f in(('taktik-1-atak',a),('taktik-2-santra',b),('taktik-3-efsane-gol',c)):
    open(D+'t.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{f()}</body>')
    subprocess.run(['/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--force-device-scale-factor=2','--window-size=2560,1440','--virtual-time-budget=6000',f'--screenshot={D}t.png',f'file://{D}t.html'],capture_output=True)
    i=Image.open(D+'t.png').convert('RGB').resize((2560,1440),Image.LANCZOS);i.save(D+f'banner-{ad}.jpg',quality=95,subsampling=0);i.crop((0,508,2560,931)).save('/tmp/p.png');i.crop((507,508,2053,931)).save('/tmp/q.png')
    W=Image.new('RGB',(1300,731+215+356),(255,255,255));W.paste(i.resize((1300,731)),(0,0));W.paste(Image.open('/tmp/p.png').resize((1300,215)),(0,731));W.paste(Image.open('/tmp/q.png').resize((1300,356)),(0,946));W.save(f'/tmp/v_{ad[7]}.png')
