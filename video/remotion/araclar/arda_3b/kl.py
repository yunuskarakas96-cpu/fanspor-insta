import cv2,numpy as np
from rembg import remove,new_session
s=new_session('isnet-general-use');P='/home/claude/fanspor-insta/video/projeler/arda-maradona-odulu/foto/'
b=cv2.imread(P+'elche_gol_kaleci.jpg');r=remove(b[950:2400,2150:2850],session=s).copy();a=r[...,3]
n,l,st,_=cv2.connectedComponentsWithStats((a>90).astype('uint8'));k=1+st[1:,4].argmax();m=cv2.dilate((l==k).astype('uint8'),np.ones((5,5)));r[...,3]=a*m;x,y,w,h=cv2.boundingRect(((r[...,3])>90).astype('uint8'));r=r[y:y+h,x:x+w].copy();r[...,3]=cv2.erode(r[...,3],np.ones((3,3)));cv2.imwrite('u3d/kaleci.png',r);print(r.shape)
