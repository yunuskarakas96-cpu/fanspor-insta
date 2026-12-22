import cv2,numpy as np,os,json,subprocess
src=open('/tmp/claude-0/w/prep.py').read().split("\nB=(255")[0].replace("video/remotion/public/ucl/","video/remotion/public/duello/").replace("'FSRCNN_x3.pb'","'/tmp/claude-0/w/FSRCNN_x3.pb'")
exec(src);F='/home/claude/fanspor-insta/video/projeler/duello-uzun/foto/'
B=(255,190,90);G=(120,110,255);N=(255,225,200)
cut('k01.png','r08',2,B,sat=.32,con=1.12,rs=.8)
cut('k02.png','m08',1.4,N,sat=.7,rs=.7)
cut('k20.png','m17',1.15,N,sat=.72,rs=.5)
def parca(k,f,name,x0,x1,kk,rim,**kw):
    im=rd(k).copy();im[:,:x0,3]=0;im[:,x1:,3]=0;cv2.imwrite('tmp.png',im);cut('tmp.png',name,kk,rim,**kw)
parca('k03.png',0,'r_yuz',0,830,1.2,N,sat=.7,rs=.35)
parca('k03.png',0,'zam',900,2048,1.2,N,sat=.6,rs=.2)
cut('k21.png','m_forma',2.6,N,sat=.85,rs=.45)
parca('k32.png',0,'m10',0,930,1,G,sat=.8,rs=.6);parca('k32.png',0,'r10',1200,2118,1,B,sat=.8,rs=.6)
cut('k31d.png','m26',1,N,sat=.75,rs=.4)
def tone(b,sat,con,br,t):
    f=b.astype(np.float32)/255;y=f.mean(2,keepdims=True);f=y+(f-y)*sat;f=(f-.45)*con+.45;return ((f*br*np.array(t,np.float32)).clip(0,1)*255).astype('uint8')
def fon(foto,k,name,W,H,s,sat,con,br,t,grow=31):
    ph=cv2.imread(foto);a=rd(k)[...,3];h=cv2.dilate((a>15).astype('uint8')*255,np.ones((grow,grow)))
    q=.2;sm=cv2.resize(ph,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);hs=cv2.resize(h,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_NEAREST)
    fi=cv2.resize(cv2.inpaint(sm,hs,7,cv2.INPAINT_TELEA),(ph.shape[1],ph.shape[0]),interpolation=cv2.INTER_CUBIC);fi=cv2.GaussianBlur(fi,(0,0),14*ph.shape[1]/1400)
    m=cv2.GaussianBlur(h,(0,0),9)[...,None]/255.;b=(ph*(1-m)+fi*m).astype('uint8')
    hh,ww=b.shape[:2];r=max(W/ww,H/hh);b=cv2.resize(b,(round(ww*r),round(hh*r)),interpolation=cv2.INTER_CUBIC);print(name,'olcek',r,b.shape)
    if s:b=cv2.GaussianBlur(b,(0,0),s)
    cv2.imwrite(O+name+'.jpg',tone(b,sat,con,br,t),[1,92])
fon(F+'03-ronaldo-penalti-sonrasi-2008.jpg','k03.png','f03',2458,1382,3,.55,1.1,.7,(1.15,1,.9))
fon(F+'21-messi-forma-2017.jpg','k21.png','f21',2210,1472,2,.6,1.1,.75,(1.12,1,.95))
fon(F+'32-sirt-sirta-2010.jpg','k32.png','f32',2118,2576,7,.5,1.1,.55,(1.15,1,.9))
fon(F+'20-messi-pamuk-2017.jpg','k20.png','f20',2100,1200,16,.5,1.2,.6,(1.15,1,.9))
fon(F+'31d-messi-2026-yakin.jpg','k31d.png','f26',2286,1526,6,.5,1.1,.6,(1.1,1,.95))
# kurgu (montaj) kareleri: 2009-2017
for i,(n,cy,z) in enumerate([('08b-messi-roma-kramponu-opuyor',.3,1),('32-sirt-sirta-2010',.25,1),('10-ikili-mucadele-elclasico',.2,1),('14-messi-91-2012',.52,1.0),('15-messi-kupa-2014',.5,1),('16-messi-boateng-2015',.72,1),('18-messi-copa-2016',.2,1),('20-messi-pamuk-2017',.17,1)]):
    b=cv2.imread([F+n+e for e in('.jpg','.png') if os.path.exists(F+n+e)][0]);h,w=b.shape[:2];ch=int(w*1080/1920);y=int(np.clip(cy*h-ch/2,0,h-ch))
    if h<ch:cw=int(h*16/9);x=(w-cw)//2;b=b[:,x:x+cw]
    else:b=b[y:y+ch]
    cv2.imwrite(O+f'mo{i}.jpg',tone(cv2.resize(b,(1920,1080),interpolation=cv2.INTER_CUBIC),.55,1.15,.85,(1.1,1,.95)),[1,90])
# çim: 14'ün alt kısmı
b=cv2.imread(F+'14-messi-91-2012.jpg')[1290:1461];b=cv2.resize(b,(2400,520),interpolation=cv2.INTER_CUBIC);cv2.imwrite(O+'cim.jpg',tone(sharp(b,.8,2).astype('uint8'),.35,1.1,.6,(1.25,1.05,.8)),[1,92])
# klasik top: ışın izleme, 32 yüz
ph=(1+5**.5)/2;ico=[(0,s,t*ph) for s in(1,-1) for t in(1,-1)];V=np.array([p[i:]+p[:i] for p in [tuple(x) for x in ico] for i in range(3)],float);V/=np.linalg.norm(V[0])
C=[]
for i in range(12):
    for j in range(i):
        for k in range(j):
            if V[i]@V[j]>.4 and V[j]@V[k]>.4 and V[i]@V[k]>.4:c=V[i]+V[j]+V[k];C.append(c/np.linalg.norm(c))
C=np.array(C);S=640;yy,xx=np.mgrid[:S,:S];x=(xx-S/2+.5)/(S/2-6);y=(yy-S/2+.5)/(S/2-6);r2=x*x+y*y;z=np.sqrt(np.clip(1-r2,0,1));nn=np.stack([x,y,z],-1)
def rot(a,b):ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b);return np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]])@np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]])
kir=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(S,S)).astype(np.float32),(0,0),9);kir/=kir.std()
def topla(R):
    p=nn@R;dp=(p@V.T);dc=(p@C.T)*1.0;p5=np.sort(dp,-1)[...,::-1];h6=np.sort(dc,-1)[...,::-1]
    pen=p5[...,0]-.9393*1;isp=(p5[...,0]>.9425);
    e=np.minimum(np.abs(p5[...,0]-.9425)*3.2,np.where(isp,9,np.abs(h6[...,0]-h6[...,1])*1.0));dik=1-.75*np.exp(-(e/.012)**2)
    al=np.where(isp,.05,.86)*dik*(1-.05*np.clip(kir,0,2))
    L=np.array([-.45,-.75,.48]);L/=np.linalg.norm(L);d=np.clip(nn@L,0,1);bk=np.clip(nn@np.array([.8,-.45,-.35]),0,1)**2
    spec=np.clip(nn@((L+np.array([0,0,1]))/np.linalg.norm(L+np.array([0,0,1]))),0,1)**40
    c=al[...,None]*(d[...,None]*np.array([1.0,.97,.93])*1.0+np.array([.10,.075,.05])*(.6-.4*y)[...,None])+spec[...,None]*.22+bk[...,None]*np.array([1,.75,.45])*.55
    a=np.clip((1-np.sqrt(r2))*(S/2)/1.5,0,1);return np.dstack([(c.clip(0,1)**.9)*255,a*255]).astype('uint8')
for i in range(16):cv2.imwrite(O+f'top{i:02d}.png',topla(rot(.35+i*.14,.5+i*.05)))
for n in('duman','gren'):cv2.imwrite(O+n+'.png',cv2.imread(O.replace('duello','ucl')+n+'.png',-1))
json.dump(SZ,open('/home/claude/fanspor-insta/video/remotion/src/duello_olcu.json','w'))
