import cv2,numpy as np,os
P='/home/claude/fanspor-insta/video/projeler/';U=P+'ronaldo-messi-ucl/';O='/home/claude/fanspor-insta/video/remotion/public/ucl/';os.makedirs(O,exist_ok=True)
rng=np.random.default_rng(7)
def rd(p):return cv2.imread(p,-1)
SZ={}
sr=None
try:
    sr=cv2.dnn_superres.DnnSuperResImpl_create();sr.readModel('FSRCNN_x3.pb');sr.setModel('fsrcnn',3)
except Exception as e: print('sr yok',e);sr=None
def up(im,k):   # rgb'yi büyüt
    if sr is not None and k>=2:
        h,w=im.shape[:2];T=256;p=8;q=cv2.copyMakeBorder(im,p,p+T,p,p+T,cv2.BORDER_REFLECT);o=np.zeros((h*3,w*3,3),'uint8')
        for y in range(0,h,T):
            for x in range(0,w,T):
                t=sr.upsample(np.ascontiguousarray(q[y:y+T+2*p,x:x+T+2*p]))[p*3:(p+T)*3,p*3:(p+T)*3]
                hh,ww=min(T*3,h*3-y*3),min(T*3,w*3-x*3);o[y*3:y*3+hh,x*3:x*3+ww]=t[:hh,:ww]
        o=cv2.resize(o,(int(w*k),int(h*k)),interpolation=cv2.INTER_AREA if k<3 else cv2.INTER_CUBIC)
    else:o=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4)
    return o
def sharp(b,a=.5,s=1.6):
    return np.clip(b.astype(np.float32)*(1+a)-cv2.GaussianBlur(b,(0,0),s).astype(np.float32)*a,0,255)
def cut(src,name,k=1,rim=(255,170,60),rimw=14,rs=.9,sat=.95,con=1.12,gdec=0,erode=1):
    im=rd(src);b=im[...,:3];a=im[...,3].astype(np.float32)/255
    a=np.clip((a-.12)/.8,0,1)
    a[a<.04]=0
    # büyük parça dışındaki kırıntıları at
    n,l,st,_=cv2.connectedComponentsWithStats((a>.3).astype('uint8'))
    if n>1:
        keep=np.isin(l,[i for i in range(1,n) if st[i,4]>.02*st[1:,4].max()]);a*=cv2.dilate(keep.astype('uint8'),np.ones((9,9)))
    # kenar renk sızıntısı: içerideki rengi dışarı yay
    core=(a>.95).astype(np.float32);core=cv2.erode(core,np.ones((3,3)),iterations=2)
    num=cv2.GaussianBlur(b.astype(np.float32)*core[...,None],(0,0),4);den=cv2.GaussianBlur(core,(0,0),4)[...,None]
    fill=np.where(den>1e-3,num/np.maximum(den,1e-3),b);m=(1-core)[...,None]*np.clip(den*4,0,1)
    b=(b*(1-m*.8)+fill*m*.8).astype('uint8')
    if k!=1:b=up(b,k);a=cv2.resize(a,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
    if erode:a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3)),iterations=erode),(0,0),.8)
    f=sharp(b)/255
    if gdec: # çim yansımasını nötrle
        g=np.clip(f[...,1]-np.maximum(f[...,0],f[...,2]),0,1);f[...,1]-=g*gdec
    y=(f@np.array([.114,.587,.299],np.float32))[...,None];f=y+(f-y)*sat
    f=np.clip((f-.5)*con+.49,0,1)
    f+=(1-y)**3*np.array([.05,.02,.0],np.float32)  # gölgeler soğuk
    # rim light: kenardan içe, üst-yan ağırlıklı
    pad=cv2.copyMakeBorder(a,0,60,0,0,cv2.BORDER_REPLICATE)
    ins=pad-cv2.GaussianBlur(pad,(0,0),rimw);gy=cv2.Sobel(cv2.GaussianBlur(pad,(0,0),rimw/2),cv2.CV_32F,0,1);gx=cv2.Sobel(cv2.GaussianBlur(pad,(0,0),rimw/2),cv2.CV_32F,1,0)
    mg=np.sqrt(gx*gx+gy*gy)+1e-5
    r=(np.clip(ins*2,0,1)*np.clip(.55+.45*gy/mg+.25*np.abs(gx/mg),0,1))[:a.shape[0]]
    r=r[...,None]*(.35+.65*y)*rs
    f=1-(1-np.clip(f,0,1))*(1-r*np.array(rim,np.float32)/255)
    o=np.dstack([(f*255).clip(0,255),a*255]).astype('uint8');x,y,w,h=cv2.boundingRect((a>.1).astype('uint8'));cv2.imwrite(O+name+'.png',o[y:y+h,x:x+w]);SZ[name]=[x,y,w,h,k];print(name,SZ[name])
B=(255,190,70);G=(110,70,255);Y=(90,190,255)  # BGR: buz, bordo, altın
cut(U+'kesim/ronaldo-ucl-kupa.png','r_kupa',1.35,B)
cut(U+'kesim/messi-ucl-kupa.png','m_kupa',2.8,G,gdec=.9,sat=1.0)
cut(U+'kesim/messi-ballondor.png','m_top',1.35,Y,rs=.7)
cut(U+'kesim/ronaldo-ballondor.png','r_top',2.2,Y,rs=.7)
cut(P+'ronaldo-messi-54/kesim/messi_portre.png','m_portre',.75,G,sat=.45,con=1.2,rimw=20)
cut(P+'ronaldo-989/kesim/real_portre.png','r_portre',2,B,sat=.7,con=1.15,rimw=18)
# clasico: Ronaldo'yu ayır, arkasını doldur
c=rd(U+'kesim/clasico-ikili.png');al=c[...,3].copy();mask=np.zeros_like(al)
n,l,st,_=cv2.connectedComponentsWithStats((al>128).astype('uint8'));
al[:, :250]=0
poly=np.array([[600,690],[820,680],[997,850],[997,1772],[590,1772],[700,1470],[655,1400],[560,1450],[480,1440],[480,1370],[690,1180],[600,950]]);cv2.fillPoly(mask,[poly],255)
cv2.fillPoly(mask,[np.array([[925,1540],[997,1480],[997,1680],[925,1680]])],0);cv2.fillPoly(mask,[np.array([[600,1330],[712,1300],[712,1400],[690,1500],[600,1500]])],0);al=np.where(mask>0,al,0).astype('uint8');c[...,3]=al;cv2.imwrite('c_r.png',c)
cut('c_r.png','c_ronaldo',2,B,rs=.5)
ph=cv2.imread(U+'foto/clasico-ikili.jpg');hole=cv2.dilate((al>20).astype('uint8')*255,np.ones((25,25)))
sm=cv2.resize(ph,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);hs=cv2.resize(hole,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_NEAREST)
fi=cv2.inpaint(sm,hs,9,cv2.INPAINT_TELEA);fi=cv2.resize(fi,(ph.shape[1],ph.shape[0]),interpolation=cv2.INTER_CUBIC)
hm=cv2.GaussianBlur(hole,(0,0),8)[...,None]/255.;bg=(ph*(1-hm)+fi*hm).astype('uint8')
def grade(b,sat=.75,con=1.1,br=.8,tint=(1.08,1,.94)):
    f=b.astype(np.float32)/255;y=f.mean(2,keepdims=True);f=(y+(f-y)*sat);f=((f-.5)*con+.5)*br*np.array(tint,np.float32);return (f.clip(0,1)*255).astype('uint8')
cv2.imwrite(O+'c_bg.jpg',grade(cv2.resize(bg,None,fx=1.4,fy=1.4,interpolation=cv2.INTER_CUBIC)),[1,90])
# ikili arka: ayrı katman
cut(U+'kesim/ikili-arka.png','ikili',2,(140,120,255),rs=.6)
ph=cv2.imread(U+'foto/ikili-arka.jpg');a=rd(U+'kesim/ikili-arka.png')[...,3];hole=cv2.dilate((a>20).astype('uint8')*255,np.ones((21,21)))
fi=cv2.inpaint(cv2.resize(ph,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.resize(hole,(180,320),interpolation=cv2.INTER_NEAREST),7,cv2.INPAINT_TELEA);fi=cv2.GaussianBlur(cv2.resize(fi,(720,1280),interpolation=cv2.INTER_CUBIC),(0,0),6)
hm=cv2.GaussianBlur(hole,(0,0),10)[...,None]/255.
cv2.imwrite(O+'ikili_bg.jpg',cv2.resize(grade((ph*(1-hm)+fi*hm).astype('uint8'),1.0,1.15,.72,(1,.95,1)),(1440,2560),interpolation=cv2.INTER_CUBIC),[1,88])
# bulanık gerçek stadyum fonları
def bgblur(p,name,s,tint,br,crop=None):
    b=cv2.imread(p)
    if crop:y0,y1,x0,x1=crop;b=b[y0:y1,x0:x1]
    h,w=b.shape[:2];t=1180/2080
    if w/h>t:x=(w-int(h*t))//2;b=b[:,x:x+int(h*t)]
    else:b=b[:int(w/t)]
    b=cv2.resize(b,(590,1040),interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(b,(0,0),s)
    b=grade(b,.6,1.35,br,tint);b=cv2.resize(b,(1180,2080),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    b+=rng.normal(0,1.6,b.shape);cv2.imwrite(O+name+'.jpg',b.clip(0,255).astype('uint8'),[1,90])
bgblur(U+'foto/ronaldo-ucl-kupa.jpg','bg_mavi',9,(1.5,1.0,.62),.62,(0,400,640,1122))
bgblur(P+'ronaldo-messi-54/foto/messi_arjantin.jpg','bg_bordo',9,(.75,.45,1.45),.55,(75,300,60,330))
bgblur(U+'foto/ronaldo-ucl-kupa.jpg','bg_altin',11,(.5,.85,1.4),.5,(0,400,640,1122))
# altın top
b=cv2.imread(U+'foto/messi-ballondor.jpg');cx,cy,r=558,790,139
q=up(b[cy-150:cy+150,cx-150:cx+150],2);h=300;yy,xx=np.mgrid[:600,:600];d=np.hypot(xx-h,yy-h)/(r*2)
f=sharp(q)/255;yy_=f.max(2,keepdims=True);gold=np.array([.28,.68,1.0],np.float32)*yy_;hi=np.clip((f.min(2,keepdims=True)-.5)*2,0,1);f=(f*.3+gold*.7)*(1-hi)+f*hi;f=((f-.5)*1.25+.6);sh=1-.55*np.clip((yy-h)/(r*2),0,1)**2;f*=sh[...,None]
rimb=np.clip((d-.86)/.14,0,1)*np.clip(-(yy-h)/(r*2)+.2,0,1);f+=rimb[...,None]*np.array([.4,.75,1])*.8
al=np.clip((1-d)*r*2/2,0,1);cv2.imwrite(O+'top.png',np.dstack([(f*255).clip(0,255),al*255]).astype('uint8'))
# duman ve gren
def fbm(w,h,o=6,base=3):
    out=np.zeros((h,w),np.float32);amp=1
    for i in range(o):
        n=base*2**i;g=rng.random((n*h//w+1,n)).astype(np.float32);g=np.hstack([g,g[:,:1]]);z=cv2.resize(g,(w+w//n,h),interpolation=cv2.INTER_CUBIC)[:,:w];out+=z*amp;amp*=.52
    out-=out.min();return out/out.max()
s=fbm(1600,1200);s=np.clip((s-.42)*2.2,0,1)**1.4*np.sin(np.linspace(0,np.pi,1200))[:,None]
cv2.imwrite(O+'duman.png',np.dstack([np.full((1200,1600,3),255,'uint8'),(s*255).astype('uint8')]))
g=rng.normal(128,44,(512,512)).clip(0,255).astype('uint8');cv2.imwrite(O+'gren.png',cv2.GaussianBlur(g,(0,0),.7))

import json;json.dump(SZ,open('/home/claude/fanspor-insta/video/remotion/src/ucl_olcu.json','w'))
from PIL import Image,ImageDraw,ImageFont
def dots(txt,n):
    F=ImageFont.truetype('/home/claude/fanspor-insta/fonts/Anton-Regular.ttf',600);b=F.getbbox(txt);im=Image.new('L',(b[2]-b[0],b[3]-b[1]));ImageDraw.Draw(im).text((-b[0],-b[1]),txt,font=F,fill=255)
    p=np.argwhere(np.asarray(im)>128).astype(np.float32)[::7];r=np.random.default_rng(1);c=p[r.choice(len(p),n,replace=False)]
    for _ in range(40):
        l=np.argmin(((p[:,None]-c[None])**2).sum(2),1);c=np.array([p[l==i].mean(0) if (l==i).any() else c[i] for i in range(n)])
    return [[round(float(x-im.width/2),1),round(float(y-im.height/2),1)] for y,x in c]
json.dump(dots('140',140),open('/home/claude/fanspor-insta/video/remotion/src/ucl_nokta.json','w'))
