# Tahmin Et 1 katmanları: python3 tahmin_katman.py  -> public/tahmin
import cv2,numpy as np,os,json,shutil,base64
from PIL import ImageFont
K='/home/claude/fanspor-insta/';P=K+'video/projeler/';O=K+'video/remotion/public/tahmin/';os.makedirs(O,exist_ok=True)
for f in('Anton-Regular.ttf','BarlowCondensed-ExtraBoldItalic.ttf'):shutil.copy(K+'fonts/'+f,O)
shutil.copy(K+'video/marka/logo.png',O+'logo.png')
rng=np.random.default_rng(4)
def blur(a,s):
    h,w=a.shape[:2];q=cv2.resize(a,(w//4,h//4),interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(q,(0,0),s/4),(w,h),interpolation=cv2.INTER_CUBIC)
W,H=1500,1950;CX,TOP=750,170   # oyuncu katmanı tuvali
def oyuncu(src,ad,gen,dx=0,sat=.95,con=1.14):
    im=cv2.imread(src,-1);b=im[...,:3].astype(np.float32);a=np.clip((im[...,3].astype(np.float32)/255-.12)/.8,0,1)
    n,l,st,_=cv2.connectedComponentsWithStats((a>.3).astype('uint8'));a*=cv2.dilate((l==1+st[1:,4].argmax()).astype('uint8'),np.ones((9,9)))
    x,y,w,h=cv2.boundingRect((a>.1).astype('uint8'));b=b[y:y+h,x:x+w];a=a[y:y+h,x:x+w]
    core=cv2.erode((a>.95).astype(np.float32),np.ones((3,3)),iterations=2);num=cv2.GaussianBlur(b*core[...,None],(0,0),4);den=cv2.GaussianBlur(core,(0,0),4)[...,None]
    fill=np.where(den>1e-3,num/np.maximum(den,1e-3),b);m=(1-core)[...,None]*np.clip(den*4,0,1)*.85;b=b*(1-m)+fill*m
    k=gen/w;ip=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4;b=cv2.resize(b,None,fx=k,fy=k,interpolation=ip);a=np.clip(cv2.resize(a,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC),0,1)
    # fotoğrafın kenarında kesilen omuz yumuşar
    rm=np.clip(np.arange(a.shape[1])/90,0,1)**1.5
    if (a[:,2]>.5).sum()>25:a=a*rm[None,:].astype(np.float32)
    if (a[:,-3]>.5).sum()>25:a=a*rm[None,::-1].astype(np.float32)
    b=np.clip(b*1.55-cv2.GaussianBlur(b,(0,0),1.6)*.55,0,255)/255
    A=np.zeros((H,W),np.float32);F=np.zeros((H,W,3),np.float32);hh=min(b.shape[0],H-TOP);x0=CX-b.shape[1]//2+dx
    A[TOP:TOP+hh,x0:x0+b.shape[1]]=a[:hh];F[TOP:TOP+hh,x0:x0+b.shape[1]]=b[:hh]
    yy=F@np.array([.114,.587,.299],np.float32);yy=yy[...,None];F=yy+(F-yy)*sat;F=np.clip((F-.5)*con+.49,0,1)+(1-yy)**3*np.array([.06,.025,0],np.float32)
    C=np.array((255,214,92),np.float32)/255
    rim=np.clip((A-blur(A,16))*2,0,1)[...,None]*(.35+.65*yy);R=1-(1-np.clip(F,0,1))*(1-rim*C*.85)
    alt=np.clip((TOP+hh-15-np.arange(H))/min(560,hh*.24),0,1)[:,None].astype(np.float32);alt=alt*alt*(3-2*alt)
    # tuval kenarında kesilen omuzları yumuşat
    g=np.clip(blur(A,26)*.75+blur(A,7)*.55,0,1)*(1-A)
    def yaz(f,n):
        al=(A+g)*alt;col=(f*A[...,None]+C*g[...,None])/np.maximum(A+g,1e-4)[...,None]
        cv2.imwrite(O+n+'.png',(np.dstack([col,al]).clip(0,1)*255).astype('uint8'))
    yaz(R,ad+'_renk');ic=np.clip((A-blur(A,5))*1.6,0,1)[...,None]*C*.55;yaz(np.full((H,W,3),(.05,.03,.02),np.float32)*.35+ic,ad+'_sil')
B=P+'tahmin-et-2/kesim/'  # yeni bölümde burası değişir: genişlik ve yatay kaydırma
# kullanıcının gönderdiği fotoğraflar: ad -> (kesim, genişlik, yatay kaydırma, doygunluk, kontrast). Burada olmayan oyuncuya tahmin_forma.py ile forma yapılır.
FOTO={'ibrahimovic':('tahmin-et-8/kesim/ibrahimovic.png',1130,-10,.95,1.05),'danialves':('tahmin-et-8/kesim/danialves.png',1300,-20,.95,1.05),'salah':('tahmin-et-2/kesim/salah.png',1104,150,.95,1.06),'osimhen':('tahmin-et-2/kesim/osimhen.png',985,0,.95,1.1),'emrecan':('tahmin-et-3/kesim/emrecan.png',1290,-60,.95,1.05),'icardi':('tahmin-et-3/kesim/icardi.png',1420,30,.95,1.05),
 'neymar':('tahmin-et-4/kesim/neymar.png',1130,0,.95,1.05),'cavani':('tahmin-et-4/kesim/cavani.png',1120,20,.95,1.06),'vanpersie':('tahmin-et-5/kesim/vanpersie.png',1200,0,.95,1.06),'tadic':('tahmin-et-5/kesim/tadic.png',1130,0,.95,1.05),
 'debruyne':('tahmin-et-6/kesim/debruyne.png',1000,0,.95,1.08),'gundogan':('tahmin-et-6/kesim/gundogan.png',1130,0,.95,1.05),'haaland':('tahmin-et-7/kesim/haaland.png',1060,0,.95,1.05),'nurisahin':('tahmin-et-7/kesim/nurisahin.png',1200,0,.92,1.04)}
import sys
for _t in ([{'g':x} for x in sys.argv[1:]] or json.load(open(K+'video/remotion/src/tahmin_zaman.json'))['turlar']):
    if _t['g'] in FOTO:_f=FOTO[_t['g']];oyuncu(P+_f[0],_t['g'],_f[1],dx=_f[2],sat=_f[3],con=_f[4])
if len(sys.argv)>1:sys.exit()  # yalnız oyuncu denemesi
# zemin: iki projektör ayrı katman (açılışta tek tek yanar)
s=cv2.imread(P+'cancelo-gozluk/foto/stadyum.jpg');s=cv2.resize(s,(1200,int(1200*s.shape[0]/s.shape[1])),interpolation=cv2.INTER_AREA)[:2120].astype(np.float32)/255
y=s.mean(2,keepdims=True);s=np.clip(y+(s-y)*1.25,0,1);cv2.imwrite(O+'bg.jpg',(np.clip(s*.95,0,1)*255).astype('uint8'),[1,95])
kar=s*np.array([.34,.26,.2])*.55;cv2.imwrite(O+'bg_kapali.jpg',(kar*255).astype('uint8'),[1,95])
# duman / gren
def fr(h,w,o=6,tile=True):
    r=np.zeros((h,w),np.float32)
    for i in range(o):
        n=4*2**i;g=rng.random((n+3,n),dtype=np.float32);g=np.concatenate([g,g[:,:3]],1);q=cv2.resize(g,(int(w*(n+3)/n),int(h*(n+3)/n)),interpolation=cv2.INTER_CUBIC);r+=q[:h,int(w/n):int(w/n)+w]/2**i
    return (r-r.min())/(r.max()-r.min())
d=np.clip((fr(1200,1600)-.45)*2.1,0,1);d*=np.sin(np.linspace(0,np.pi,1200))[:,None]**.8
for n,c in(('duman',(255,215,150)),):cv2.imwrite(O+n+'.png',np.dstack([np.full((1200,1600,3),c,'uint8'),(d*255).astype('uint8')]))
cv2.imwrite(O+'gren.png',np.clip(rng.normal(128,34,(1100,700)),0,255).astype('uint8'))
# top: kesik ikosahedron desenli gerçek küre
D=560;ph=(1+5**.5)/2;V=np.array([(0,a,b*ph) for a in(-1,1) for b in(-1,1)]+[(a,b*ph,0) for a in(-1,1) for b in(-1,1)]+[(b*ph,0,a) for a in(-1,1) for b in(-1,1)],np.float32);V/=np.linalg.norm(V[0])
Fc=[];
for i in range(12):
    for j in range(i):
        for k in range(j):
            if V[i]@V[j]>.4 and V[j]@V[k]>.4 and V[i]@V[k]>.4:q=V[i]+V[j]+V[k];Fc.append(q/np.linalg.norm(q))
Fc=np.array(Fc)
def Rm(a,b,c):
    ca,sa,cb,sb,cc,sc=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c);return np.array([[ca,-sa,0],[sa,ca,0],[0,0,1]])@np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]])@np.array([[1,0,0],[0,cc,-sc],[0,sc,cc]])
u=(np.arange(D)+.5)/D*2-1;X,Y=np.meshgrid(u,u);X=X*1.02;Y=Y*1.02;r2=X*X+Y*Y;Z=np.sqrt(np.clip(1-r2,0,1));N=np.dstack([X,Y,Z])
Lg=np.array([-.45,-.7,.55]);Lg/=np.linalg.norm(Lg)
for f in range(24):  # yuvarlanma: x ekseni etrafında tam tur
    Q=N@Rm(.35,.3,f/24*2*np.pi)
    dp=np.sort((Q@V.T.astype(np.float64)),2)[...,-1];dh=np.sort(Q@Fc.T,2)
    pent=np.clip((dp-.942)*140,0,1);d1=np.degrees(np.arccos(np.clip(dh[...,-1],-1,1)));d2=np.degrees(np.arccos(np.clip(dh[...,-2],-1,1)))
    dik=np.clip(1-(d2-d1)/1.7,0,1)*(1-pent);kn=np.clip(1-np.abs(dp-.942)*160,0,1)
    base=np.array([.97,.95,.93])*(1-pent[...,None])+np.array([.16,.10,.08])*pent[...,None];base*=(1-.55*np.maximum(dik,kn*.5))[...,None]
    li=np.clip(N@Lg,0,1);sp=np.clip((2*li[...,None]*N-Lg)[...,2],0,1)**28;rm=(1-Z)**2.4
    c=base*(.2+.85*li)[...,None]+sp[...,None]*.5+rm[...,None]*np.array([1,.8,.3])*.75
    al=np.clip((1-np.sqrt(r2))*D/2,0,1);cv2.imwrite(O+f'top_{f:02d}.png',(np.dstack([np.clip(c,0,1),al])*255).astype('uint8'))
# armalar + soru işareti: tarayıcıda çizilir
b64=lambda p:'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
from playwright.sync_api import sync_playwright
arma=sorted({a for q in json.load(open(K+'video/remotion/src/tahmin_zaman.json'))['turlar'] for a,_ in q['t']})
fnt='data:font/ttf;base64,'+base64.b64encode(open(O+'Anton-Regular.ttf','rb').read()).decode()
with sync_playwright() as p:
    g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':300,'height':300},device_scale_factor=1.5)
    for a in arma:
        for ek,c in(('',"92,214,255"),('_t',"255,110,40")):
            g.set_content(f'<body style="margin:0;background:transparent"><div style="position:absolute;left:52px;top:52px;width:196px;height:196px;border-radius:50%;box-sizing:border-box;background:radial-gradient(circle at 35% 25%,#2b4a68,#0a1424 72%);border:4px solid rgba({c},.95);box-shadow:0 0 40px rgba({c},.7),inset 0 0 30px rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center"><img src="{b64(K+"logolar/"+a+".png")}" style="width:128px;height:128px;object-fit:contain;filter:drop-shadow(0 6px 10px rgba(0,0,0,.6))">');g.wait_for_timeout(60);g.screenshot(path=O+a+ek+'.png',omit_background=True)
    g.set_viewport_size({'width':900,'height':1300})
    for ek,f,c in(('','#070c16','#5CD6FF'),('_t','#2a0d05','#FF6A30')):
        g.set_content(f'<style>@font-face{{font-family:A;src:url({fnt})}}</style><body style="margin:0;background:transparent"><div style="position:absolute;left:0;width:900px;text-align:center;top:150px;font:900px/1.1 A;color:{f};-webkit-text-stroke:7px {c};text-shadow:0 0 60px {c}">?');g.evaluate('document.fonts.ready');g.wait_for_timeout(500);g.screenshot(path=O+'soru'+ek+'.png',omit_background=True)
im=cv2.imread(O+'soru.png',-1);s_=(im[...,:3].max(2)>=0)&(im[...,3]>250);ys=np.where(s_.any(1))[0];br=np.where(np.diff(ys)>12)[0];ust=(ys[0],ys[br[0]]);nk=(ys[br[0]+1],ys[-1]);xs=np.where(s_[nk[0]:nk[1]].any(0))[0]
kes=(ust[1]+nk[0])//2
for ek in('','_t'):
    i=cv2.imread(O+'soru'+ek+'.png',-1).astype(np.float32);i[...,3]*=np.clip((kes+30-np.arange(i.shape[0]))/60,0,1)[:,None];cv2.imwrite(O+'soru'+ek+'.png',i.astype('uint8'))
F=lambda s,b:ImageFont.truetype(O+'Anton-Regular.ttf',b).getlength(s)
json.dump({'soru':{'w':900*1.5 if im.shape[1]>1000 else 900,'im':[im.shape[1],im.shape[0]],'nokta':[float(xs.mean()),float(np.mean(nk))]},'t1':F('FUTBOLCUYU',100),'t2':F('TAHMİN ET',100),'bos':F(' ',100),'t3':F('KAÇINI',100),'t4':F('BİLİRSİN?',100)},open(K+'video/remotion/src/tahmin_olcu.json','w'));print(open(K+'video/remotion/src/tahmin_olcu.json').read())
