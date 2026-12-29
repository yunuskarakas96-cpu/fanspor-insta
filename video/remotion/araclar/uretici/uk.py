import cv2,numpy as np
from rembg import remove,new_session
s=new_session('isnet-general-use');P='/home/claude/fanspor-insta/video/projeler/';W='/home/claude/w/c_'
def k(p,o,box=None):
    b=cv2.imread(P+p)
    if box:x0,y0,x1,y1=box;b=b[y0:y1,x0:x1]
    r=remove(b,session=s);cv2.imwrite(W+o+'.png',r);print(o,r.shape,flush=True)
for n in('kayma','yakin','yumruk'):k(f'kislyak-galatasaray/foto/kislyak_{n}.jpg','k_'+n)
k('fenerbahce-golcu/foto/emre_kenar.jpg','emre')
for n in('forest_sevinc','everton_2024','villa','barcelona'):k(f'rashford-756/foto/rashford_{n}.jpg','r_'+n)
