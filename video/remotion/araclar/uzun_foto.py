import sys,json,cv2,numpy as np,os
from PIL import Image
V='/home/claude/fanspor-insta/video/';sys.path.insert(0,V);import kapak_neon as K
from rembg import new_session,remove
s=new_session('isnet-general-use');O=V+'remotion/public/uzun/';os.makedirs(O,exist_ok=True);P=V+'projeler/';D=P+'duello-uzun/foto/';F=P+'ronaldo-messi-36/foto/';C=P+'ronaldo-messi-ucl/foto/';G=P+'bir-devrin-sonu/foto/';N=P+'ronaldo-messi-54/foto/'
# ad: dosya, kırpma, katman
L=dict(walk=(C+'clasico-ikili.jpg',(0,560,997,1330),1),gencr=(D+'01-ronaldo-united-2008.jpg',(0,0,735,520),0),gencm=(D+'02-messi-2008.jpg',None,0),pen=(D+'03-ronaldo-penalti-sonrasi-2008.jpg',None,0),
roma=(D+'08-messi-roma-kafa-2009.jpg',None,0),romab=(D+'08b-messi-roma-kramponu-opuyor.jpg',(0,0,1080,700),1),tanitim=(F+'tanitim_2009.jpg',None,1),kafa=(F+'ronaldo_kafa_2011.jpg',(0,60,1080,760),0),bern=(F+'messi_bernabeu_2011.jpg',(0,20,1400,900),1),
ikili=(D+'10-ikili-mucadele-elclasico.jpg',(0,20,864,560),0),formam=(D+'21b-messi-forma-genis-2017.jpg',None,0),formay=(D+'21-messi-forma-2017.jpg',None,0),formar=(D+'22-ronaldo-forma-2017.jpg',(0,20,1080,760),1),formarb=(D+'22b-ronaldo-pique-2017.jpg',(0,60,1200,860),0),
camp=(F+'campnou_2020.jpg',(60,0,1200,720),1),port_r=(G+'ronaldo_2026.jpg',(0,20,1280,820),1),port_m=(G+'messi_2026.jpg',(0,20,1280,820),1),monaco=(F+'monaco_2019.jpg',(0,30,1130,745),0),
ucl_r=(C+'ronaldo-ucl-kupa.jpg',(0,20,1122,800),0),bdm=(C+'messi-ballondor.jpg',(0,20,1024,700),0),bdr=(C+'ronaldo-ballondor.jpg',(0,20,615,440),0),kupa08=(D+'07-ronaldo-kupa-2008.jpg',None,0),m91=(D+'14-messi-91-2012.jpg',(0,560,1200,1360),0),
k14=(D+'15-messi-kupa-2014.jpg',None,0),k22=(D+'29-messi-kupa-2022.jpg',None,0),tunel=(D+'28-ronaldo-tunel-2022.png',None,0),nassr=(P+'ronaldo-989/foto/nassr_penalti.jpg',None,0),veda=(D+'27-messi-veda-2021.jpg',None,0),mia=(N+'messi_portre.jpg',(0,200,1717,1300),1),m26=(D+'31d-messi-2026-yakin.jpg',None,1),arda=(P+'arda-ronaldo-rekor/foto/arda-yakin.jpg',None,0),real18=(P+'arda-ronaldo-rekor/foto/real_portre.jpg',(0,40,675,480),0),kucr=(D+'04-ronaldo-cocuk.jpg',None,0))
ol={}
for ad,(p,kr,kat) in L.items():
    if not(os.path.exists(O+ad+'.jpg') and (not kat or os.path.exists(O+ad+'_k.png'))):
        b=cv2.imread(p)
        if kr:b=b[kr[1]:kr[3],kr[0]:kr[2]]
        if b.shape[1]<1900:b=K.buyut(b)
        r=min(1,2300/b.shape[1]);b=cv2.resize(b,None,fx=r,fy=r,interpolation=cv2.INTER_AREA).astype(np.uint8);cv2.imwrite(O+ad+'.jpg',b,[1,94])
        if kat:
            m=np.asarray(remove(Image.fromarray(b[...,::-1]),session=s))[...,3].astype(np.float32);m=np.clip((cv2.GaussianBlur(m,(0,0),1.8)-90)*2,0,255).astype(np.uint8);cv2.imwrite(O+ad+'_k.png',np.dstack([b,m]))
    q=cv2.imread(O+ad+'.jpg');ol[ad]=[q.shape[1],q.shape[0]];print(ad,ol[ad],flush=True)
json.dump(ol,open(V+'remotion/src/uzun_olcu.json','w'))
c=np.full((6*225,6*400,3),40,np.uint8)
for i,ad in enumerate(L):
    t=cv2.imread(O+ad+'.jpg');h=int(390*t.shape[0]/t.shape[1]);t=cv2.resize(t,(390,h))[:215];c[i//6*225:i//6*225+t.shape[0],i%6*400:i%6*400+390]=t;cv2.putText(c,ad,(i%6*400+8,i//6*225+22),0,.7,(0,255,255),2)
cv2.imwrite('/tmp/uz.jpg',c)
