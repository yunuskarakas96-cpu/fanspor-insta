"""Uc Kral kurgu motoru (OpenCV). python kurgu.py plan | kare <sn,sn..> <cikti.jpg> | render <bas_kare> <son_kare> <cikti.mp4>"""
import json,os,re,sys,hashlib,subprocess,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageOps
import sahneler as SH
cv2.setNumThreads(1)
W,H,FPS=1920,1080,24;B=os.path.dirname(os.path.abspath(__file__));KOK=os.path.abspath(B+'/../../..');ONB='/tmp/onb/';os.makedirs(ONB,exist_ok=True)
TUR=(255,84,30);BEY=(245,243,238);GRI=(176,178,184)
def fnt(ad,b,w=None):
    ad={'Anton':'Anton-Regular'}.get(ad,ad)
    f=ImageFont.truetype(f'{KOK}/fonts/{ad}.ttf',b)
    if w:
        try:f.set_variation_by_axes([w])
        except Exception:pass
    return f
# ---------- zaman ----------
def norm(t):
    t=t.replace('FIFA','fifa').replace('UNICEF','unicef').replace('Di María','di maría')
    t=t.replace('İ','i').replace('I','ı').lower().replace('i̇','i');t=t.translate(str.maketrans('îâéíãáûñ','iaeiaaun'));return re.sub(r"[^a-zçğıöşü0-9 ]"," ",t).split()
Z=json.load(open(B+'/ses/zaman.json'));SURE=None
def plan():
    tok={z['id']:[(t,w[1]) for c in z['cumle'] for w in c for t in norm(w[0])] for z in Z};bas={z['id']:z['bas'] for z in Z};son={z['id']:z['son'] for z in Z}
    ids=[z['id'] for z in Z];gap=[(son[a],bas[b]) for a,b in zip(ids,ids[1:]) if a[:3]!=b[:3]];ilk={};S=[]
    for p,q,sc in SH.L:
        if p is None: t=0.
        elif p=='KART': t=gap[q][0]+.45
        else:
            n=norm(q);i0=ilk.get(p,0);T=tok[p]
            for i in range(i0,len(T)-len(n)+1):
                if [x[0] for x in T[i:i+len(n)]]==n: break
            else: print('bulunamadi',p,q,file=sys.stderr);t=0
            ilk[p]=i+1;t=T[i][1]-.16
        S.append([t,sc,(p,q)])
    top=Z[-1]['son']+20
    for i,s in enumerate(S):
        if s[1][0]=='film': s.append([next(T[i2][1] for i2 in range(len(tok['b04c'])) if [x[0] for x in tok['b04c'][i2:i2+len(norm(m[4]))]]==norm(m[4])) for m in s[1][1] for T in [tok['b04c']]])
        else: s.append(None)
    return [dict(t0=s[0],t1=(S[i+1][0] if i+1<len(S) else top),sc=s[1],ad=s[2],ek=s[3]) for i,s in enumerate(S)],top
# ---------- goruntu hazirlik ----------
def ton_ver(im,ton):
    x=im.astype(np.float32)/255;l=x@np.array([.114,.587,.299],np.float32)
    if ton=='bw': x=np.repeat((l**1.05)[...,None],3,2)*np.array([.97,.985,1.],np.float32)
    else:
        x=l[...,None]+(x-l[...,None])*.93;x=x+.10*(x-.5)*(1-np.abs(2*x-1))*2   # hafif kontrast
        x*=np.array([1.015,1.,.995],np.float32)
    if ton=='soguk': x*=np.array([1.08,1.,.9],np.float32)
    if ton=='koyu': x*=.62
    return (np.clip(x,0,1)*255).astype(np.uint8)
@lru_cache(8)
def ham(a):
    im=ImageOps.exif_transpose(Image.open(SH.G[a][0]))
    if im.info.get('icc_profile'):
        try:
            from PIL import ImageCms;import io;im=ImageCms.profileToProfile(im.convert('RGB'),ImageCms.ImageCmsProfile(io.BytesIO(im.info['icc_profile'])),ImageCms.createProfile('sRGB'))
        except Exception: pass
    im=im.convert('RGB');im.thumbnail((3600,3600),Image.LANCZOS);return cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
_ses=None
def maske(a):
    p=ONB+a+'_m.png'
    if not os.path.exists(p):
        global _ses
        from rembg import new_session,remove
        _ses=_ses or new_session('isnet-general-use');im=ham(a);k=1400/max(im.shape[:2]);sm=cv2.resize(im,None,fx=min(1,k),fy=min(1,k),interpolation=cv2.INTER_AREA)
        m=np.array(remove(Image.fromarray(sm[...,::-1]),session=_ses,only_mask=True));cv2.imwrite(p,m)
    im=ham(a);return cv2.resize(cv2.imread(p,0),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
def olcek(im,zmax,yuk=H,gen=W):
    h,w=im.shape[:2];s=max(gen/w,yuk/h)*zmax
    if s<1: return cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    if s>1.02:
        r=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(r,(0,0),1.6);return cv2.addWeighted(r,1.35,b,-.35,0)
    return im
@lru_cache(3)
def foto_hazir(a,ton,zmax,d):
    im=ton_ver(ham(a),ton)
    if not d: return olcek(im,zmax),None,None
    m=maske(a);buyuk=olcek(im,zmax);m=cv2.resize(m,(buyuk.shape[1],buyuk.shape[0]),interpolation=cv2.INTER_AREA)
    k=8;sm=cv2.resize(buyuk,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA);mm=cv2.dilate((cv2.resize(m,(sm.shape[1],sm.shape[0]))>25).astype(np.uint8),np.ones((5,5),np.uint8))
    dol=cv2.resize(cv2.inpaint(sm,mm,5,cv2.INPAINT_TELEA),(buyuk.shape[1],buyuk.shape[0]),interpolation=cv2.INTER_CUBIC)
    al=cv2.GaussianBlur(cv2.resize(mm*255,(buyuk.shape[1],buyuk.shape[0])),(0,0),6)
    bg=karis(buyuk,dol,al);m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),1.1);return bg,buyuk,m
def karis(a,b,al):  # a*(1-al)+b*al
    al3=cv2.merge([al,al,al]);return cv2.add(cv2.multiply(a,255-al3,scale=1/255),cv2.multiply(b,al3,scale=1/255))
def warp(im,cx,cy,z,yon=0,gen=W,yuk=H,sinir=cv2.BORDER_REPLICATE):
    """z: cikti pikseli / kaynak pikseli"""
    M=np.float32([[z,0,gen/2-cx*z],[0,z,yuk/2-cy*z]])
    if yon: M=(cv2.getRotationMatrix2D((gen/2,yuk/2),yon,1)@np.vstack([M,[0,0,1]])).astype(np.float32)
    return cv2.warpAffine(im,M,(gen,yuk),flags=cv2.INTER_LINEAR,borderMode=sinir)
def yum(x): return x*x*(3-2*x)
def kis(c,yari,boy): return boy/2 if 2*yari>=boy else min(max(c,yari),boy-yari)
def foto(a,h,o,u):
    z0,z1,dx,dy=h;zmax=max(z0,z1)*(1.05 if o.get('d') and a not in('nilk','rulu','r19u','m22','nhir') else 1);bg,fg,m=foto_hazir(a,o.get('ton'),round(zmax,3),bool(o.get('d')) and a not in('nilk','rulu','r19u','m22','nhir'))
    hh,ww=bg.shape[:2];_,fx,fy=SH.G[a];fx=o.get('ox',fx);fy=o.get('oy',fy);e=.55*u+.45*yum(u)
    z=(z0+(z1-z0)*e)/zmax;s0=1.0*z;q=(e-.5)*2
    def kad(z):  # odak karenin ust-orta bolumunde
        def ek(c,d,yari,boy):  # kaydirma payi: kenara dayanip durmasin
            if not d: return kis(c,yari,boy)
            r=max(0,boy/2-yari);g=min(abs(d)*boy,r);m=min(max(c,boy/2-r+g),boy/2+r-g);return m+np.sign(d)*g*q
        return ek(fx*ww,dx,W/2/z,ww),ek(fy*hh-.012*H/z,dy,H/2/z,hh)
    if fg is None: return warp(bg,*kad(s0),s0)
    cx,cy=kad(s0);r=warp(bg,cx,cy,s0*1.0);zf=s0*(1.0+.045*e);px,py=fx*ww,min(hh,fy*hh+.5*hh)
    # on katman ayak/govde alt noktasina gore buyur
    ox=(px-cx)*s0+W/2;oy=(py-cy)*s0+H/2;cx2=px-(ox-W/2)/zf;cy2=py-(oy-H/2)/zf
    return karis(r,warp(fg,cx2,cy2,zf),warp(m,cx2,cy2,zf,sinir=cv2.BORDER_CONSTANT))
@lru_cache(4)
def zemin(a,k=.36,bl=26):
    im=olcek(ton_ver(ham(a),None),1.12);sm=cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);sm=cv2.GaussianBlur(sm,(0,0),bl/4);return (cv2.resize(sm,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)*k).astype(np.uint8)
@lru_cache(3)
def baski_hazir(a,yakin):
    im=ton_ver(ham(a),None);hh,ww=im.shape[:2]
    if yakin: _,fx,fy=SH.G[a];y0=int(max(0,min(hh-hh*.6,fy*hh-hh*.33)));im=im[y0:y0+int(hh*.6)];hh=im.shape[0]
    s=min(860/hh,1420/ww);im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(im,(0,0),1.3);im=cv2.addWeighted(im,1.35,b,-.35,0)
    im=cv2.copyMakeBorder(im,16,16,16,16,cv2.BORDER_CONSTANT,value=(228,234,236));p=90;im=cv2.copyMakeBorder(im,p,p,p,p,cv2.BORDER_CONSTANT);al=np.zeros(im.shape[:2],np.uint8);al[p:-p,p:-p]=255
    go=cv2.GaussianBlur(np.roll(al,(18,10),(0,1)),(0,0),24);return im,al,(go*.75).astype(np.uint8)
def baski(a,o,u):
    z=zemin(a);r=warp(z,z.shape[1]/2+30*(u-.5),z.shape[0]/2,1.0-.03*u+.0);im,al,go=baski_hazir(a,o.get('yakin'));s=.965+.055*(.6*u+.4*yum(u));yon=(-1.3+.9*u)*(1 if hash(a)%2 else -1)
    K=dict(gen=W,yuk=H,sinir=cv2.BORDER_CONSTANT);c=(im.shape[1]/2,im.shape[0]/2,s,yon);r=karis(r,np.zeros_like(r),warp(go,*c,**K));return karis(r,warp(im,*c,**K),warp(al,*c,**K))
class Klip:
    def __init__(s): s.v={}
    def al(s,a,t):
        if a not in s.v:
            y=ONB+a+'.mp4'
            if not os.path.exists(y):
                subprocess.run(['ffmpeg','-v','error','-y','-i',SH.K[a],'-an','-vf',f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}','-c:v','libx264','-crf','12','-g','1','-pix_fmt','yuv420p',y+f'.{os.getpid()}.mp4'],check=True);os.replace(y+f'.{os.getpid()}.mp4',y)
            c=cv2.VideoCapture(y);s.v[a]=[c,int(c.get(7)),-1,None]
        v=s.v[a];n=v[1];i=int(t*FPS)
        if i>=n: i=max(0,2*n-2-i)   # klip biterse geri sar (yumusak)
        if i!=v[2]:
            if i!=v[2]+1: v[0].set(1,i)
            ok,f=v[0].read();v[2]=i
            if ok: v[3]=f
        return v[3]
KL=Klip();LUTS={'soguk':[1.1,1.,.88],'koyu':[.6]*3}
def klip(a,o,t,sure):
    n=5.0 if a[0]=='k' and a[1:].isdigit() else 7.4;hiz=min(1.,(n-o.get('bas',0)-.05)/max(sure,.1)) ;hiz=max(hiz,.62);f=KL.al(a,o.get('bas',0)+t*hiz).copy()
    if a in('cocuk','okyanus','aksam','taraftar'): f=ton_ver_hizli(f)
    if o.get('ton'): f=cv2.merge([cv2.convertScaleAbs(q,alpha=g) for q,g in zip(cv2.split(f),LUTS[o['ton']])])
    return f
def ton_ver_hizli(f): g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);return cv2.addWeighted(f,.82,g,.12,0)
@lru_cache(4)
def sutun_hazir(l):
    n=len(l);gw=W//n+1;o=[]
    for a in l:
        im=olcek(ton_ver(ham(a),None),1.12,H,gw);o.append(im)
    return gw,o
def uclu(l,u,t,sure):
    gw,o=sutun_hazir(tuple(l));r=np.zeros((H,W,3),np.uint8);n=len(l);e=.6*u+.4*yum(u)
    for i,(a,im) in enumerate(zip(l,o)):
        p=np.clip((t-.13*i)/.55,0,1);p=1-(1-p)**3
        if p<=0: continue
        _,fx,fy=SH.G[a];z=(1.0+.10*(e if i%2==0 else 1-e))/1.12;hh,ww=im.shape[:2];k=warp(im,kis(fx*ww,gw/2/z,ww),kis(fy*hh+.1*H,H/2/z,hh),z,gen=gw,yuk=H);x=i*(W//n);y=int((1-p)*(H if i%2==0 else -H)*.18)
        k=cv2.convertScaleAbs(k,alpha=float(p));s=np.zeros_like(k);
        if y>0:s[y:]=k[:H-y]
        elif y<0:s[:y]=k[-y:]
        else:s=k
        g=min(gw,W-x);r[:,x:x+g]=s[:,:g]
    for i in range(1,n): r[:,i*(W//n)-3:i*(W//n)+3]=(10,10,10)
    return r
# ---------- yazi ----------
@lru_cache(256)
def yz(t,ad,b,renk,ara=0,w=None):
    f=fnt(ad,b,w);x0,y0,x1,y1=f.getbbox(t);g=int(sum(f.getlength(c) for c in t)+ara*len(t)) if ara else int(f.getlength(t));im=Image.new('RGBA',(g+40,int(b*1.5)),(renk+(0,)) if len(renk)==3 else renk);al=Image.new('L',im.size);d=ImageDraw.Draw(al)
    if ara:
        x=20
        for c in t: d.text((x,b*.12),c,font=f,fill=255);x+=f.getlength(c)+ara
    else: d.text((20,b*.12),t,font=f,fill=255)
    al=np.array(al);rgb=np.empty(al.shape+(3,),np.uint8);rgb[:]=renk[::-1];return rgb,al
def koy(r,kat,x,y,op=1.,golge=True):
    rgb,al=kat;h,w=al.shape;x=int(round(x));y=int(round(y));X0,Y0=max(0,x),max(0,y);X1,Y1=min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0 or op<=0.004: return
    a=al[Y0-y:Y1-y,X0-x:X1-x];a=cv2.convertScaleAbs(a,alpha=float(min(op,1)));R=r[Y0:Y1,X0:X1]
    if golge:
        g=cv2.convertScaleAbs(cv2.GaussianBlur(a,(0,0),5),alpha=.6);R[:]=cv2.multiply(R,255-cv2.merge([g]*3),scale=1/255)
    R[:]=karis(R,rgb[Y0-y:Y1-y,X0-x:X1-x],a)
def gc(t,sure,g=.5,c=.4): return float(np.clip(min(t/g,(sure-t)/c),0,1))
def altyazi(r,yazi,t,sure):
    s=min(sure,5.2);q=gc(t-.35,s-.35,.55,.45)
    if q<=0: return
    e=1-(1-min(1,(t-.35)/.7))**3;x=104;y=H-212;g=H-330
    r[g:]=cv2.multiply(r[g:],cv2.merge([_kar(q)]*3),scale=1/255)
    n=int(74*e);r[y+16:y+16+n,x:x+5]=TUR[::-1]
    koy(r,yz(yazi[0],'Montserrat',44,BEY,0,700),x+14+(1-e)*-26,y+2,q);koy(r,yz(yazi[1],'Montserrat',27,(214,214,216),1,500),x+14+(1-e)*-40,y+60,q)
@lru_cache(128)
def _kar0(q): a=np.linspace(0,1,330)**1.4*.62*q/20;return np.repeat(((1-a)*255).astype(np.uint8)[:,None],W,1)
def _kar(q): return _kar0(int(q*20))
def orta(r,k,y,op,dx=0,**o): koy(r,k,W/2-k[1].shape[1]/2+dx,y,op,**o)
def skorciz(r,ust,a,b,x,y_,alt,t,sure,gizli=0,t2=None):
    q=gc(t,sure+9,.45);e=1-(1-min(1,t/.8))**3;t2=t if t2 is None else t2
    orta(r,yz(ust,'Montserrat',32,GRI,2,500),300,q);cy=430
    A=yz(a,'Oswald',92,BEY,2,500);D=yz(b,'Oswald',92,BEY,2,500);p=150 if not gizli else 70
    koy(r,A,W/2-p-A[1].shape[1]-(1-e)*60,cy+18,q);koy(r,D,W/2+p+(1-e)*60,cy+18,q)
    if gizli: orta(r,yz('-','Oswald',92,TUR,0,500),cy+14,q)
    else:
        o2=min(1,t2/.25);S=yz(x+' - '+y_,'Anton',138,BEY,4);orta(r,S,cy-26,o2 if t2<t else q)
        r[cy+178:cy+182,int(W/2-90*e):int(W/2+90*e)]=TUR[::-1]
    if alt: orta(r,yz(alt,'Montserrat',36,(222,222,224),1,600),cy+214,gc(t-.5,sure+9,.5))
_sis=None
def sis(r,t,k=.16):
    f=KL_sis(t);f=cv2.convertScaleAbs(f,alpha=k);return cv2.add(r,f)
def KL_sis(t):
    if 'sis' not in SH.K: SH.K['sis']=B+'/../duello-uzun/klip/S3-sis.mp4'
    return KL.al('sis',2+(t%5.5))
def kart(sc,u,t,sure):
    a=sc[3]['bg'];r=(cv2.convertScaleAbs(cv2.GaussianBlur(KL.al(a,t*.7),(0,0),14),alpha=.26) if a in SH.K else warp(zemin(a,.26,34),zemin(a,.26,34).shape[1]/2,zemin(a,.26,34).shape[0]/2,1.0-.04*(1-u)));r=sis(r,t)
    q=gc(t-.25,sure-.25,.6,.5);e=1-(1-np.clip((t-.25)/1.1,0,1))**3;orta(r,yz(sc[1][0],'Montserrat',30,TUR,10,600),420,q);orta(r,yz(sc[1][1],'PlayfairDisplay',128,BEY,0,600),470+(1-e)*24,q);n=int(150*e);r[668:671,W//2-n:W//2+n]=TUR[::-1];return r
def baslik(t,sure):
    r=cv2.convertScaleAbs(cv2.GaussianBlur(KL.al('k0',1+t*.8),(0,0),9),alpha=.34);r=sis(r,t,.14);q=gc(t-.1,sure,.5,.35);e=1-(1-np.clip(t/1.4,0,1))**3
    orta(r,yz('ÜÇ KRALIN','Anton',190,BEY,10),290,q);orta(r,yz('SON DANSI','Anton',190,TUR,10),500,q);orta(r,yz('RONALDO   MESSI   NEYMAR','Montserrat',34,(226,226,228),9,600),760,gc(t-.6,sure-.6,.5,.35));return r
def rakam(sc,u,t,sure):
    b,k,a=sc[1];z=zemin(sc[3]['bg'],.30,30);r=sis(warp(z,z.shape[1]/2,z.shape[0]/2,1.0-.05*(1-u)),t,.12);q=gc(t,sure+9,.35);e=1-(1-min(1,t/.9))**3
    orta(r,yz(b,'Anton',330 if len(b)<4 else 240,BEY,6),(230 if len(b)<4 else 290)+(1-e)*30,q);orta(r,yz(k,'Montserrat',58,TUR,16,700),(690 if len(b)<4 else 660),gc(t-.25,sure+9,.4));orta(r,yz(a,'Montserrat',34,(222,222,224),1,500),(790 if len(b)<4 else 760),gc(t-.5,sure+9,.5));return r
def film(s,t,sure):
    o=s['sc'][3];z=zemin(o['bg'],.32,24);u=t/sure;r=warp(z,z.shape[1]/2,z.shape[0]/2,1-.05*(1-u));T=s['t0']+t;i=max([j for j,x in enumerate(s['ek']) if x<=T+.05] or [0]);m=s['sc'][1][i];skorciz(r,o['ust'],m[0],m[1],m[2],m[3],None,t,sure,0,min(t,T-s['ek'][i]+.12) if i else None)
    g=['Messi 23’ (P)   Di Maria 36’','Mbappe 80’ (P)   81’','Messi 108’','Mbappe 118’ (P)'][i];orta(r,yz(g,'Montserrat',38,(224,224,226),1,600),644,min(1,(T-s['ek'][i]+.1)/.3) if i else gc(t-.4,99));return r
LOGO=None
def logo():
    global LOGO
    if LOGO is None:
        l=Image.open(KOK+'/video/marka/logo.png').convert('RGBA');bb=l.getbbox();l=l.crop(bb);l.thumbnail((400,86),Image.LANCZOS);l=np.array(l);LOGO=(l[...,2::-1].copy(),(l[...,3]*.8).astype(np.uint8))
    return LOGO
def son(t,sure):
    r=cv2.convertScaleAbs(cv2.GaussianBlur(KL.al('k0',(t*.25)),(0,0),16),alpha=.30);r=sis(r,t,.10);q=gc(t,sure,.6,1.5)
    orta(r,yz('HANGİ VEDA İÇİNE OTURDU?','Anton',84,BEY,4),92,q);orta(r,yz('Yorumlara yaz','Montserrat',38,TUR,2,600),220,q)
    q2=gc(t-2.2,sure-2.2,.8,1.5)
    if q2>0:
        for x in(150,1010): cv2.rectangle(r,(x,400),(x+760,400+428),tuple(int(60*q2+v*(1-q2)) for v in(20,20,20)),2)
        koy(r,yz('SIRADAKİ VİDEO','Montserrat',28,GRI,6,600),140,846,q2);koy(r,yz('ABONE OL','Montserrat',28,GRI,6,600),1000,846,q2)
    return r
# ---------- kare ----------
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);_v=1-.34*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.7)*1.9,0,1)**1.3;VIN=cv2.merge([(_v*255).astype(np.uint8)]*3);del yy,xx,_v
rng=np.random.default_rng(5);GR=[cv2.merge([cv2.GaussianBlur(rng.normal(0,1,(H+64,W+64)).astype(np.float32),(0,0),.7)]*3) for _ in range(2)];GP=[np.clip(g*3.1,0,255).astype(np.uint8) for g in GR];GN=[np.clip(-g*3.1,0,255).astype(np.uint8) for g in GR];del GR
PL,TOP=plan()
def sahne(i,T):
    s=PL[i];sc=s['sc'];t=T-s['t0'];sure=s['t1']-s['t0'];u=float(np.clip(t/(sure+.35),0,1));k=sc[0];o=sc[3]
    if k=='foto': r=foto(sc[1],sc[2],o,u)
    elif k=='baski': r=baski(sc[1],o,u)
    elif k=='klip': r=klip(sc[1],o,max(t,0),sure+.35)
    elif k in('uclu','ikili'): r=uclu(sc[1],u,max(t,0),sure)
    elif k=='skor':
        z=zemin(o['bg'],.34,24);r=warp(z,z.shape[1]/2+24*(u-.5),z.shape[0]/2,1-.05*(1-u));a=sc[1];skorciz(r,a[0],a[1],a[2],a[3],a[4],o.get('alt'),t,sure,o.get('gizli',0))
    elif k=='kart': r=kart(sc,u,max(t,0),sure)
    elif k=='baslik': r=baslik(max(t,0),sure)
    elif k=='rakam': r=rakam(sc,u,max(t,0),sure)
    elif k=='film': r=film(s,max(t,0),sure)
    elif k=='son': r=son(max(t,0),sure)
    if o and o.get('yazi') and (o['yazi'][0]): altyazi(r,o['yazi'],max(t,0),sure)
    return r
def gecis(i):  # sahne girisi kac sn erime
    if i==0: return 0
    a,b=PL[i-1]['sc'][0],PL[i]['sc'][0]
    if 'kart' in(a,b) or b in('baslik','son') or a=='baslik' or PL[i]['ad'][0]=='KART': return .7
    if PL[i]['sc'][0]=='foto' and PL[i-1]['sc'][0]=='foto' and PL[i]['sc'][1]==PL[i-1]['sc'][1]: return .5
    if b in('skor','rakam','film') or a in('skor','rakam','film'): return .3
    return .34 if i%3 else 0
def kare(n):
    T=n/FPS;i=max(j for j,s in enumerate(PL) if s['t0']<=T+1e-6);r=sahne(i,T);g=gecis(i);d=T-PL[i]['t0']
    if g and d<g: r=cv2.addWeighted(r,yum(d/g),sahne(i-1,T),1-yum(d/g),0)
    r=cv2.multiply(r,VIN,scale=1/255);j=n%2;a=(n*37)%64;b=(n*53)%64;r=cv2.subtract(cv2.add(r,GP[j][a:a+H,b:b+W]),GN[j][a:a+H,b:b+W])
    if PL[i]['sc'][0] not in('kart','baslik') : koy(r,logo(),W-60-logo()[1].shape[1],46,1,golge=False)
    k=min(1,T/1.2,(TOP-T)/1.2)
    return cv2.convertScaleAbs(r,alpha=max(0,k)) if k<1 else r
if __name__=='__main__':
    m=sys.argv[1]
    if m=='plan':
        for i,s in enumerate(PL): print(i,round(s['t0'],2),round(s['t1']-s['t0'],2),s['sc'][0],s['sc'][1] if isinstance(s['sc'][1],str) else '',s['ad'])
        print('toplam',TOP)
    elif m=='maske':
        for s in PL:
            if s['sc'][0]=='foto' and s['sc'][3].get('d'): maske(s['sc'][1])
    elif m=='kare':
        ts=[float(x) for x in sys.argv[2].split(',')];n=int(sys.argv[4]) if len(sys.argv)>4 else 4;g=int(sys.argv[5]) if len(sys.argv)>5 else 480;R=[]
        for t in ts: f=cv2.resize(kare(int(t*FPS)),(g,g*9//16),interpolation=cv2.INTER_AREA);cv2.putText(f,f'{t:.1f}',(8,22),0,.6,(0,255,255),2);R.append(f)
        while len(R)%n: R.append(np.zeros_like(R[0]))
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]),[1,86])
    elif m=='render':
        a,b=int(sys.argv[2]),int(sys.argv[3]);b=min(b,int(TOP*FPS));p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(cv2.cvtColor(kare(n),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();sys.exit(p.wait())
