"""Icardi iddiası katmanları."""
import cv2,numpy as np,os,shutil,subprocess,sys
sys.path.insert(0,'/home/claude/w');from up import up
R='/home/claude/fanspor-insta/';F=R+'video/projeler/icardi-gaziantep/foto/';O=R+'video/remotion/public/icardi/';W='/home/claude/w/';rng=np.random.default_rng(5)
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

SR=(60,150,255);KR=(70,70,255);SL=(60,220,255)
for n in('kulak','kollar','salla','volkan'):
    im=cv2.imread(W+'i_'+n+'.png',-1).copy()
    if n=='volkan':im[430:,600:,3]=0;im[:,812:,3]=0
    k,rim,rs,srr=dict(kulak=(.95,SR,.7,0),kollar=(.52,SR,.7,0),salla=(1.35,SR,.6,1),volkan=(2.1,SL,.8,1))[n]
    cut(im,n,k,rim,rs,.98,1.1,1,sr=bool(srr))
b=cv2.imread(F+'gaziantep_stadi.jpg');u=up(b,(3200,2134),mix=.5);jpg('stat',grade(usm(u),.95,1.15,.85))
bulanik(b[0:1067,500:1100],'bg_kirmizi',9,(.6,.7,1.5),.7);bulanik(b[0:1067,500:1100],'bg_mavi',9,(1.6,1,.55),.6)
# bg_tribun: arşiv fotoğrafının tribününden ayrıca üretildi
m=cv2.imread(F+'muslum_ozmen_kolaj.jpg')[0:592];jpg('baskan',grade(usm(up(m,(2400,round(2400*592/1066)),mix=.5)),.9,1.1,.95))
import json;from PIL import Image,ImageOps;import glob
for n in('gaziantep','galatasaray','fenerbahce'):Image.open(R+'logolar/'+n+'.png').convert('RGBA').save(O+'l_'+n+'.png')
for n in('duman.png','gren.png','top.png'):shutil.copy(R+'video/remotion/public/arda/'+n,O+n)
json.dump({os.path.basename(f)[:-4]:Image.open(f).size for f in glob.glob(O+'*.png')},open(R+'video/remotion/src/icardi_olcu.json','w'))
