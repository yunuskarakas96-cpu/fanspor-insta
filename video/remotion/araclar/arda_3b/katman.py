"""Arda Maradona Ödülü katmanları."""
import cv2,numpy as np,os,shutil,subprocess,sys
sys.path.insert(0,'/home/claude/w');from up import up
R='/home/claude/fanspor-insta/';F=R+'video/projeler/arda-maradona-odulu/foto/';O=R+'video/remotion/public/arda/';W='/home/claude/w/';rng=np.random.default_rng(5)
def usm(b,a=.35,s=1.4):f=b.astype(np.float32);return f*(1+a)-cv2.GaussianBlur(f,(0,0),s)*a
def grade(b,sat=.95,con=1.12,br=.95,tint=(1.02,1,.99)):
    f=b.astype(np.float32)/255;y=(f@np.array([.114,.587,.299],np.float32))[...,None];f=y+(f-y)*sat;f=((f-.5)*con+.49)*br*np.array(tint,np.float32)+(1-y)**3*np.array([.035,.012,0],np.float32);return(f.clip(0,1)*255)
def jpg(n,f):cv2.imwrite(O+n+'.jpg',f.clip(0,255).astype('uint8'),[1,93]);print(n,f.shape,flush=True)
def cut(im,name,k=1.,rim=(80,190,255),rs=.75,sat=.97,con=1.1,erode=1,alt=0,sr=False):
    b=im[...,:3];a=im[...,3].astype(np.float32)/255;a=np.clip((a-.12)/.8,0,1);n,l,st,_=cv2.connectedComponentsWithStats((a>.3).astype('uint8'))
    if n>2:a*=cv2.dilate((l==1+st[1:,4].argmax()).astype('uint8'),np.ones((9,9)))
    core=cv2.erode((a>.95).astype(np.float32),np.ones((3,3)),iterations=2);num=cv2.GaussianBlur(b.astype(np.float32)*core[...,None],(0,0),4);den=cv2.GaussianBlur(core,(0,0),4)[...,None];fl=np.where(den>1e-3,num/np.maximum(den,1e-3),b);mm=(1-core)[...,None]*np.clip(den*4,0,1);b=(b*(1-mm*.8)+fl*mm*.8).astype('uint8')
    if k!=1:
        sz=(round(b.shape[1]*k),round(b.shape[0]*k));b=up(b,sz,mix=.5) if sr else cv2.resize(b,sz,interpolation=cv2.INTER_LANCZOS4);a=cv2.resize(a,sz,interpolation=cv2.INTER_CUBIC).clip(0,1)
    a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3)),iterations=erode),(0,0),.9);f=grade(usm(b).clip(0,255),sat,con,1.0)/255;y=(f@np.array([.114,.587,.299],np.float32))[...,None]
    pad=cv2.copyMakeBorder(a,0,60,60,60,cv2.BORDER_REPLICATE);ins=(pad-cv2.GaussianBlur(pad,(0,0),14))[:-60,60:-60];r=(np.clip(ins*2,0,1))[...,None]*(.35+.65*y)*rs;f=1-(1-f.clip(0,1))*(1-r*np.array(rim,np.float32)/255)
    if alt:a[-alt:]*=np.linspace(1,0,alt)[:,None]
    x,y0,w,h=cv2.boundingRect((a>.1).astype('uint8'));cv2.imwrite(O+name+'.png',np.dstack([f*255,a*255]).clip(0,255).astype('uint8')[y0:y0+h,x:x+w]);print(name,w,h,flush=True)
def bulanik(b,n,s,tint,br,sat=.7):
    b=cv2.resize(b,(590,1050),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(b,(0,0),s);f=cv2.resize(grade(b,sat,1.3,br,tint).astype(np.float32),(1180,2100),interpolation=cv2.INTER_CUBIC);jpg(n,f+rng.normal(0,1.6,f.shape))
for n in('ronaldo_odul','bellingham_odul','yamal_odul'):
    b=cv2.imread(F+n+'.jpg');jpg(n[:3],grade(usm(up(b,(3000,round(3000*b.shape[0]/b.shape[1])),mix=.5)),1.0,1.1,1.0))
h=cv2.imread(W+'heykel.png',-1);h[int(h.shape[0]*.70):,:int(h.shape[1]*.22),3]=0;h=h[:round(h.shape[0]*.735)];cut(h,'heykel',.62,(120,210,255),.3,1.0,1.1,2)
cut(cv2.imread(W+'smokin2.png',-1),'smokin',1.75,(90,150,255),.4,sat=.86,sr=True)
i=cv2.imread(F+'arda_iki_odul.jpg');jpg('iki',grade(usm(up(i,(2048,round(2048*i.shape[0]/i.shape[1])),mix=.5)),1.0,1.08,1.05))
e=cv2.imread(F+'arda_elche_sevinc.jpg');k=2020/e.shape[0];E2=cv2.resize(e,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);jpg('elche',grade(usm(E2),.92,1.12,.95))
g=cv2.imread(F+'elche_gol_kaleci.jpg');jpg('gol',grade(usm(cv2.resize(g,None,fx=.9,fy=.9,interpolation=cv2.INTER_AREA)),.95,1.12,.98))
cut(cv2.imread(W+'bakis.png',-1),'bakis',1.35,(80,190,255),.7,sr=True)
q=cv2.imread(F+'arda_beyaz_bakis.jpg')[45:1275,1250:1940];bulanik(q,'bg_gece',9,(1.35,1.0,.75),.62);bulanik(q,'bg_altin',11,(.45,.8,1.45),.7)
s=cv2.imread(F+'arda_smokin.jpg')[0:1080,0:607];bulanik(s,'bg_mavi',10,(1.3,1,.85),.9,.95)
P=R+'video/projeler/arda-gulerinho/kesim/';cut(cv2.imread(P+'arda_portre.png',-1),'portre',1,(80,190,255),.6);a=cv2.imread(P+'arda_2032.png',-1);a=a[:1450];cut(a,'isaret',1,(80,190,255),.6)
for n in('duman','gren'):
    pass
def fbm(w,h,o=6,base=3):
    out=np.zeros((h,w),np.float32);amp=1
    for i in range(o):
        n=base*2**i;g=rng.random((n*h//w+1,n)).astype(np.float32);g=np.hstack([g,g[:,:1]]);z=cv2.resize(g,(w+w//n,h),interpolation=cv2.INTER_CUBIC)[:,:w];out+=z*amp;amp*=.52
    out-=out.min();return out/out.max()
s=fbm(1600,1200);s=np.clip((s-.42)*2.2,0,1)**1.4*np.sin(np.linspace(0,np.pi,1200))[:,None];s=np.hstack([s,s[:,::-1]]);cv2.imwrite(O+'duman.png',np.dstack([np.full((1200,3200,3),255,'uint8'),(s*255).astype('uint8')]))
g=rng.normal(128,44,(512,512)).clip(0,255).astype('uint8');cv2.imwrite(O+'gren.png',cv2.GaussianBlur(g,(0,0),.7))
for f in('Anton-Regular.ttf','BarlowCondensed-ExtraBoldItalic.ttf'):shutil.copy(R+'fonts/'+f,R+'video/remotion/public/'+f)
shutil.copy(R+'video/marka/logo.png',R+'video/remotion/public/logo.png')
