# Her fotoğraf: <ad>_b.jpg (özne silinmiş zemin) + <ad>_k.webp (özne) aynı koordinatta -> 2.5B derinlik
import sys;sys.path.insert(0,'/tmp/claude-0/duello')
src=open('/tmp/claude-0/duello/hazir.py').read();exec(src[:src.index("F='/home")])
from rembg import remove,new_session
from PIL import Image
F='/home/claude/fanspor-insta/video/projeler/duello-uzun/foto/';U='/home/claude/fanspor-insta/video/projeler/ronaldo-messi-ucl/foto/'
O='/home/claude/fanspor-insta/video/remotion/public/duello/f/';os.makedirs(O,exist_ok=True);S=new_session('isnet-general-use')
L={ # ad:(dosya, kırp(x0,y0,x1,y1) oran, doygunluk, parlaklık)
'rcocuk':(F+'04-ronaldo-cocuk.jpg',None,.62,.8),'mcocuk':(F+'05b-messi-cocuk-top.jpg',None,.6,.85),'mnew':(F+'05-messi-cocuk-newells.jpg',None,.6,.85),'mgenc':(F+'05c-messi-genc-barca.jpg',None,.65,.85),
'pec':(F+'06-pecete-gercek.jpg',None,.6,.9),'kupa08':(F+'07-ronaldo-kupa-2008.jpg',None,.75,.85),'kafa':(F+'08-messi-roma-kafa-2009.jpg',None,.75,.9),'krampon':(F+'08b-messi-roma-kramponu-opuyor.jpg',None,.75,.9),
'tanitim':(F+'09-ronaldo-real-tanitim-2009.jpg',None,.7,.8),'mucadele':(F+'10-ikili-mucadele-elclasico.jpg',(0,0,1,.64),.7,.9),'sirt':(F+'32-sirt-sirta-2010.jpg',None,.75,.9),'tunel':(U+'clasico-ikili.jpg',None,.65,.85),
'm91':(F+'14-messi-91-2012.jpg',(0,.32,1,1),.75,.95),'toren':(F+'17b-odul-koltuk.jpg',None,.75,.85),'sahne':(F+'17-odul-sahnesi.jpg',None,.75,.85),'mbd':(U+'messi-ballondor.jpg',None,.8,.95),'rbd':(U+'ronaldo-ballondor.jpg',None,.8,.95),
'dk14':(F+'15-messi-kupa-2014.jpg',None,.75,.85),'boat1':(F+'16-messi-boateng-2015.jpg',(0,.03,1,.478),.7,.95),'boat2':(F+'16-messi-boateng-2015.jpg',(0,.515,1,.99),.7,.95),'rucl':(U+'ronaldo-ucl-kupa.jpg',None,.75,.85),
'copa':(F+'18-messi-copa-2016.png',None,.7,.85),'euro':(F+'19-ronaldo-euro-2016.jpg',None,.75,.9),'pamuk':(F+'20-messi-pamuk-2017.jpg',None,.7,.9),'forma':(F+'21-messi-forma-2017.jpg',None,.8,.9),'formag':(F+'21b-messi-forma-genis-2017.jpg',None,.75,.78),
'rforma':(F+'22-ronaldo-forma-2017.jpg',None,.8,.95),'juve':(F+'24-ronaldo-juventus-2018.jpg',None,.6,.85),'monaco':(F+'25-monaco-2019.jpg',None,.75,.9),'monaco2':(F+'25b-monaco-yakin-2019.jpg',None,.75,.9),
'selam':(F+'26-selamlasma-2020.jpg',None,.7,.9),'veda':(F+'27-messi-veda-2021.jpg',None,.65,.85),'rtunel':(F+'28-ronaldo-tunel-2022.png',None,.65,.75),'mkupa':(F+'29-messi-kupa-2022.jpg',None,.8,.9),'mkupa2':(F+'29b-messi-kupa-dikey-2022.jpg',None,.8,.9),
'm26':(F+'31-messi-2026-madalya.jpg',None,.7,.85),'m26b':(F+'31b-messi-2026-kupaya-bakis.jpg',None,.75,.85),'m26c':(F+'31c-messi-2026-kupa-arkadan.jpg',None,.75,.85),'m26d':(F+'31d-messi-2026-yakin.jpg',None,.7,.85),'m26e':(F+'31e-messi-2026-genis.jpg',None,.7,.8),
'ryuz':(F+'03-ronaldo-penalti-sonrasi-2008.jpg',None,.6,.9)}
def tone(b,sat,br):
    f=b.astype(np.float32)/255;y=(f@np.array([.114,.587,.299],np.float32))[...,None];f=y+(f-y)*sat;f=(f-.44)*1.12+.42;f=f*br;y=y*br
    f=f*(1+(1-y)*np.array([.10,.02,-.07],np.float32))+(1-y)**4*np.array([.022,.010,.004],np.float32);return (f.clip(0,1)*255).astype('uint8')
SZ={}
for ad,(p,kr,sat,br) in L.items():
    im=cv2.imread(p);h,w=im.shape[:2]
    if kr:im=im[int(kr[1]*h):int(kr[3]*h),int(kr[0]*w):int(kr[2]*w)]
    h,w=im.shape[:2]
    if not os.path.exists(O+ad+'_k.webp'):
        a=np.asarray(remove(Image.fromarray(im[...,::-1]),session=S))[...,3].astype(np.float32)/255
        k=min(3.2,2400/w);k=max(k,1.0) if w<2400 else 2400/w
        big=up(im,k) if k>1.05 else cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
        big=sharp(big,.35,1.5).astype('uint8');H,W_=big.shape[:2];A=cv2.resize(np.clip((a-.1)/.8,0,1),(W_,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
        q=600/W_;sm=cv2.resize(big,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);hs=cv2.dilate((cv2.resize(A,(sm.shape[1],sm.shape[0]))>.06).astype('uint8')*255,np.ones((9,9)))
        fi=cv2.GaussianBlur(cv2.inpaint(sm,hs,5,cv2.INPAINT_TELEA),(0,0),4);fi=cv2.resize(fi,(W_,H),interpolation=cv2.INTER_CUBIC)
        # özne kenarına yakın bölge orijinal kalır: ölçek farkı küçükken dikiş görünmez
        ic=cv2.GaussianBlur(cv2.erode((A>.5).astype(np.float32),np.ones((41,41))),(0,0),14)[...,None];bg=big*(1-ic)+fi*ic
        cv2.imwrite(O+ad+'_b.jpg',tone(bg.astype('uint8'),sat,br*.86),[1,90])
        fg=np.dstack([tone(big,sat,br),(cv2.GaussianBlur(A,(0,0),.8)*255).astype('uint8')]);cv2.imwrite(O+ad+'_k.webp',fg,[cv2.IMWRITE_WEBP_QUALITY,90])
        s2=cv2.GaussianBlur(cv2.resize(tone(fi,sat*.8,br*.6),(640,int(640*H/W_))),(0,0),12);cv2.imwrite(O+ad+'_f.jpg',s2,[1,88])
    o=cv2.imread(O+ad+'_b.jpg');SZ[ad]=[o.shape[1],o.shape[0]];print(ad,(w,h),'->',SZ[ad],flush=True)
json.dump(SZ,open('/home/claude/fanspor-insta/video/remotion/src/film_olcu.json','w'))
