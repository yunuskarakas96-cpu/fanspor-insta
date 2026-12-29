import cv2,numpy as np,sys
from rembg import remove,new_session
from up import up
s=new_session('isnet-general-use')
P='/home/claude/fanspor-insta/video/projeler/arda-maradona-odulu/foto/'
def k(b,out):
    r=remove(b,session=s,post_process_mask=False);cv2.imwrite(out,r);print(out,r.shape,flush=True)
b=cv2.imread(P+'ronaldo_odul.jpg')[440:690,340:640];k(up(b,mix=.6),'heykel.png')
b=cv2.imread(P+'arda_smokin.jpg');k(b[0:1080,700:1650],'smokin.png')
b=cv2.imread(P+'arda_beyaz_bakis.jpeg' if 0 else P+'arda_beyaz_bakis.jpg');k(b[45:1275,45:1935],'bakis.png')
b=cv2.imread(P+'arda_elche_sevinc.jpg');print(b.shape);k(b,'sevinc.png')
