# Rashford kesimi: soldaki saç deliğini doldur, omuz yanındaki kalıntıyı sil
import cv2,numpy as np
f='/home/claude/fanspor-insta/video/remotion/public/rashford/sevinc.png';a=cv2.imread(f,-1).astype(np.float32);al=a[...,3]
al[560:690,:99]=0
m=np.zeros(al.shape,np.uint8);b=(al>110).astype(np.uint8);b[210:,:]*=1
roi=np.zeros_like(b);roi[40:205,400:480]=1
k=cv2.morphologyEx(cv2.copyMakeBorder(b,90,90,90,90,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(121,121)))[90:-90,90:-90]*roi
k=cv2.GaussianBlur(k.astype(np.float32),(0,0),2.0)*cv2.GaussianBlur(roi.astype(np.float32),(0,0),3)
yeni=np.maximum(al,255*k);w=np.clip((yeni-al)/255,0,1)[...,None]
sac=np.array([24,22,27],np.float32)+np.random.default_rng(1).normal(0,5,al.shape)[...,None]
a[...,:3]=a[...,:3]*(1-w)+sac*w;a[...,3]=yeni
cv2.imwrite(f,np.clip(a,0,255).astype(np.uint8))
