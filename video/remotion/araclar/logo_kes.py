# Tarayıcıda açılan 700x700 logo görselinin ekran görüntüsünden şeffaf logo: python3 logo_kes.py ekran.jpg kulup-adi
import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1]);h,w=im.shape[:2];y,x=(h-700)//2,(w-700)//2;im=im[y:y+700,x:x+700].astype(np.float32)
bg=np.median(im[4:14,4:14].reshape(-1,3),0);d=np.abs(im-bg).max(2)
c,l,st,_=cv2.connectedComponentsWithStats((d<9).astype('uint8'));m=np.isin(l,[j for j in range(1,c) if st[j,4]>60]).astype('uint8')
ic=cv2.erode(1-m,np.ones((5,5)),borderValue=1);k=ic.astype(np.float32);num=cv2.GaussianBlur(im*k[...,None],(0,0),2.2);den=cv2.GaussianBlur(k,(0,0),2.2)[...,None]
f=np.where(ic[...,None]>0,im,np.where(den>1e-3,num/np.maximum(den,1e-3),im));a=cv2.GaussianBlur(cv2.erode(1-m,np.ones((3,3)),borderValue=1).astype(np.float32),(0,0),.8)
cv2.imwrite(f'/home/claude/fanspor-insta/logolar/{sys.argv[2]}.png',np.dstack([f,a*255]).clip(0,255).astype('uint8'))
