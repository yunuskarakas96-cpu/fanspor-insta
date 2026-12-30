import sys,json,cv2,numpy as np,os
from PIL import Image
V='/home/claude/fanspor-insta/video/';sys.path.insert(0,V);import kapak_neon as K
from rembg import new_session,remove
s=new_session('isnet-general-use');O=V+'remotion/public/otuz/';os.makedirs(O,exist_ok=True);P=V+'projeler/';D=P+'duello-uzun/foto/';F=P+'ronaldo-messi-36/foto/';ol={}
# ad: dosya, kırpma (x0,y0,x1,y1 kaynak pikseli), katman çıkar mı
L=dict(walk=(P+'ronaldo-messi-ucl/foto/clasico-ikili.jpg',None,1),gencr=(D+'01-ronaldo-united-2008.jpg',None,0),gencm=(D+'02-messi-2008.jpg',(560,0,1250,822),0),
roma=(D+'08-messi-roma-kafa-2009.jpg',(0,0,760,772),0),romab=(D+'08b-messi-roma-kramponu-opuyor.jpg',None,1),tanitim=(F+'tanitim_2009.jpg',(170,40,680,472),1),kafa=(F+'ronaldo_kafa_2011.jpg',(0,60,1080,1080),0),
bern=(F+'messi_bernabeu_2011.jpg',(150,0,1330,1330),1),ikili=(D+'10-ikili-mucadele-elclasico.jpg',(0,0,864,725),0),formam=(D+'21-messi-forma-2017.jpg',None,0),formar=(D+'22-ronaldo-forma-2017.jpg',None,1),
camp=(F+'campnou_2020.jpg',(330,0,1010,899),1),port_r=(P+'bir-devrin-sonu/foto/ronaldo_2026.jpg',None,1),port_m=(P+'bir-devrin-sonu/foto/messi_2026.jpg',None,1),monaco=(F+'monaco_2019.jpg',(0,20,880,760),0))
for ad,(p,kr,kat) in L.items():
    if os.path.exists(O+ad+'.jpg') and (not kat or os.path.exists(O+ad+'_k.png')):
        q=cv2.imread(O+ad+'.jpg');ol[ad]=[q.shape[1],q.shape[0]];continue
    b=cv2.imread(p)
    if kr:b=b[kr[1]:kr[3],kr[0]:kr[2]]
    if b.shape[1]<1500:b=K.buyut(b)
    r=min(1,1700/b.shape[1]);b=cv2.resize(b,None,fx=r,fy=r,interpolation=cv2.INTER_AREA);b=b.astype(np.uint8)
    cv2.imwrite(O+ad+'.jpg',b,[1,93]);ol[ad]=[b.shape[1],b.shape[0]]
    if kat:
        m=np.asarray(remove(Image.fromarray(b[...,::-1]),session=s))[...,3].astype(np.float32);m=np.clip((cv2.GaussianBlur(m,(0,0),1.6)-90)*2,0,255).astype(np.uint8);cv2.imwrite(O+ad+'_k.png',np.dstack([b,m]))
    print(ad,ol[ad],flush=True)
json.dump(ol,open(V+'remotion/src/otuz_olcu.json','w'))
n=0;c=np.full((900,8*300,3),40,np.uint8)
for i,ad in enumerate(L):
    t=cv2.imread(O+ad+'.jpg');h=290;t=cv2.resize(t,(min(296,int(290*t.shape[1]/t.shape[0])),290));c[i//8*300:i//8*300+290,i%8*300:i%8*300+t.shape[1]]=t
    if L[ad][2]:n+=1
j=0
for ad in L:
    if L[ad][2]:
        a=cv2.imread(O+ad+'_k.png',-1);g=a[...,3:]/255.;t=(a[...,:3]*g+np.array([60,160,60])*(1-g)).astype(np.uint8);t=cv2.resize(t,(min(296,int(290*t.shape[1]/t.shape[0])),290));c[600:890,j*300:j*300+t.shape[1]]=t;j+=1
cv2.imwrite('/tmp/otuz.jpg',c)
