"""Şeyh Fahad fotoğrafı: gökyüzü koyu yeşil stada, yüz ORİJİNAL fotoğraftan (ESRGAN gözleri bozuyor)."""
import cv2,numpy as np
P='remotion/public/prens/';s=cv2.imread('/tmp/kp/b.jpg')
f=cv2.imread(P+'fb.jpg').astype(np.float32);h,w=f.shape[:2];k0=cv2.resize(s,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32);f=f*.6+k0*.4
C=cv2.GaussianBlur(k0,(0,0),1.9);C=C*1.45-cv2.GaussianBlur(C,(0,0),7)*.45
fm=np.zeros((h,w),np.float32);cv2.fillPoly(fm,[np.int32([(1320,605),(1480,600),(1490,800),(1440,880),(1350,930),(1290,860),(1280,700)])],1);fm=cv2.GaussianBlur(fm,(0,0),12)[...,None];f=f*(1-fm)+C*fm
g=cv2.GaussianBlur(f.mean(2),(0,0),2);b=(g>218).astype(np.uint8);b[int(.55*h):]=0;b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
n,l=cv2.connectedComponents(b);k=np.unique(l[2,::40]);m=np.isin(l,k[k>0]).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));m=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),2.5)
bg=cv2.imread(P+'bg1.jpg');bg=cv2.GaussianBlur(cv2.resize(bg,(w,int(w*bg.shape[0]/bg.shape[1])))[300:300+h],(0,0),6).astype(np.float32)*1.8+np.float32([10,26,6])
gr=f.mean(2,keepdims=True);q=np.clip((gr/255-.07)/.93,0,1)**1.08*248;t=np.dstack([q[...,0]*.95,q[...,0]*.975,q[...,0]])
gn=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(h,w)).astype(np.float32),(0,0),1.1)*13;t+=gn[...,None]
cv2.imwrite(P+'fb2.jpg',(t*(1-m[...,None])+bg*m[...,None]).clip(0,255).astype(np.uint8),[1,94])
