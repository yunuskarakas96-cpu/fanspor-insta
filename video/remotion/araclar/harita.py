import json,cv2,numpy as np
K=json.load(open('kara.json'));T=cv2.imread('node_modules/three-globe/example/img/earth-blue-marble.jpg').astype(np.float32);TP=cv2.imread('node_modules/three-globe/example/img/earth-topology.png',0).astype(np.float32)
P='/home/claude/fanspor-insta/video/remotion/public/duello/'
def yap(ad,l0,l1,b0,b1,q):
    c=np.cos(np.radians((b0+b1)/2)) if ad in('h_iber','h_roma') else np.cos(np.radians(25));W=int((l1-l0)*q*c);H=int((b1-b0)*q)
    X,Y=np.meshgrid(np.linspace(l0,l1,W),np.linspace(b1,b0,H));mx=((X+180)/360*4096-.5).astype(np.float32);my=((90-Y)/180*2048-.5).astype(np.float32)
    im=cv2.remap(T,mx,my,cv2.INTER_CUBIC);im=np.clip(im,0,255);tp=cv2.remap(TP,mx/2,my/2,cv2.INTER_CUBIC);tp=cv2.GaussianBlur(tp,(0,0),q/22)
    S=4;m=np.zeros((H,W),np.uint8)
    for p in K:
        a=np.array(p[0]);
        if a[:,0].max()-a[:,0].min()>300 and a[:,1].max()-a[:,1].min()<10:continue
        if a[:,0].max()<l0 or a[:,0].min()>l1 or a[:,1].max()<b0 or a[:,1].min()>b1:continue
        for i,r in enumerate(p):
            r=np.array(r);pt=np.stack([(r[:,0]-l0)/(l1-l0)*W,(b1-r[:,1])/(b1-b0)*H],1);t=np.zeros((H,W),np.uint8) if i else m;cv2.fillPoly(t,[np.round(pt*16).astype(np.int32)],255,cv2.LINE_AA,4)
            if i:m=cv2.subtract(m,t)
    M=m[...,None]/255.
    # kara: uydu dokusu (kıyıda deniz rengi sızmasın), hafif kabartma ışığı; deniz: derin mavi
    kernel=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(q/4)|1,)*2);er=cv2.erode(m,kernel);land=im.copy();w=(er>200).astype(np.float32);b=cv2.GaussianBlur(land*w[...,None],(0,0),q/5);bw=cv2.GaussianBlur(w,(0,0),q/5)[...,None];fill=b/np.maximum(bw,.02);land=np.where(w[...,None]>0,land,np.where(bw>.02,fill,np.array([60,95,110],np.float32)))
    gx=cv2.Sobel(tp,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(tp,cv2.CV_32F,0,1,ksize=5);sh=(gx+gy);sh=np.clip(1+sh/(np.abs(sh).std()*5+1e-3)*.35,.6,1.45)[...,None]
    rng=np.random.default_rng(3);n=sum(cv2.resize(rng.normal(0,1,(H//s+2,W//s+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*a for s,a in((3,.35),(9,.5),(30,.6)))[...,None]
    land=land*sh*(1.12+n*.05);d=cv2.distanceTransform(255-m,cv2.DIST_L2,5)[...,None];sea=np.array([58,34,14],np.float32)*(1+.035*n)+np.array([46,38,12],np.float32)*np.exp(-d/(q*.35))
    o=land*M+sea*(1-M);k=cv2.GaussianBlur(m,(0,0),1.2);e=np.clip(cv2.absdiff(k,cv2.GaussianBlur(m,(0,0),3.5)).astype(np.float32)/255,0,1)[...,None];o=o+e*np.array([150,140,110],np.float32)*.55
    cv2.imwrite(P+ad+'.jpg',np.clip(o,0,255).astype(np.uint8),[1,93]);print(ad,W,H,'x=(lon-%g)/%g'%(l0,l1-l0),'y=(%g-lat)/%g'%(b1,b1-b0))
yap('h_iber',-24,8,27,47,130)
yap('h_atl',-78,22,-46,56,34)
yap('h_roma',2,26,34,49,170)
