t=open('/home/claude/w/katman.py').read();i=t.index("for n in('ronaldo");bas=t[:i]
import json,os,glob,shutil,cv2,numpy as np
from PIL import Image
R='/home/claude/fanspor-insta/'
def proje(ad,klas,isler,bgs,logolar):
    g={};exec(bas.replace('arda-maradona-odulu',ad).replace('public/arda/','public/'+klas+'/'),g);O=g['O'];os.makedirs(O,exist_ok=True)
    for src,n,h,rim,rs,box in isler:
        im=cv2.imread(src if src.startswith('/') else '/home/claude/w/c_'+src+'.png',-1).copy()
        if box:x0,y0,x1,y1=box;im=im[y0:y1,x0:x1].copy()
        a=(im[...,3]>90).astype('uint8');c,l,st,_=cv2.connectedComponentsWithStats(a);k=1+st[1:,4].argmax();im[...,3]=im[...,3]*cv2.dilate((l==k).astype('uint8'),np.ones((5,5)));x,y,w,hh=cv2.boundingRect((l==k).astype('uint8'));im=im[max(0,y-4):y+hh,max(0,x-4):x+w+4].copy()
        s=h/im.shape[0];g['cut'](im,n,s,rim,rs,.97,1.1,1,sr=s>1.15)
    for src,n,box,sg,tint,br,sat in bgs:
        b=cv2.imread(R+'video/projeler/'+src)
        x0,y0,x1,y1=box;g['bulanik'](b[y0:y1,x0:x1],n,sg,tint,br,sat)
    for n in logolar:Image.open(R+'logolar/'+n+'.png').convert('RGBA').save(O+'l_'+n+'.png')
    for n in('duman.png','gren.png','top.png'):shutil.copy(R+'video/remotion/public/arda/'+n,O+n)
    json.dump({os.path.basename(f)[:-4]:Image.open(f).size for f in glob.glob(O+'*.png')},open(R+f'video/remotion/src/{klas}_olcu.json','w'))
SR=(60,150,255);KR=(80,90,255);SL=(60,220,255);BU=(255,190,110);BE=(230,230,230)
K='kislyak-galatasaray/foto/';F='fenerbahce-golcu/foto/';A='rashford-756/foto/'
proje('kislyak-galatasaray','kislyak',[('k_yumruk','yumruk',1750,SR,.5,None),('k_yakin','yakin',1300,SR,.6,None),('k_kayma','kayma',1250,SR,.6,None),(R+'video/projeler/gs-ilk8/kesim/okan.png','okan',1300,SR,.5,None)],
 [(K+'kislyak_yakin.jpg','bg_koyu',(1300,0,1900,1080),8,(.8,.85,1.3),.8,.8),(K+'kislyak_yumruk.jpg','bg_tribun',(560,0,1460,500),9,(.7,.8,1.4),.7,.7),('icardi-gaziantep/foto/icardi_arsiv_2023_24.jpg','bg_gs',(0,0,618,1100),7,(.75,.9,1.25),.7,.8)],['galatasaray','cska-moskova'])
proje('fenerbahce-golcu','canuzun',[(R+'video/projeler/'+F+'can_uzun_portre.png','can',1900,SL,.6,None),('emre','emre',1600,SL,.6,None)],
 [('fenerbahce-39-gol/foto/kadikoy.jpg','bg_fb',tuple([0,0]+list(Image.open(R+'video/projeler/fenerbahce-39-gol/foto/kadikoy.jpg').size)),5,(1.35,1.0,.75),.75,.9),(F+'emre_kenar.jpg','bg_emre',(100,0,1000,1200),9,(1.5,1,.6),.6,.6),('icardi-gaziantep/foto/icardi_arsiv_2023_24.jpg','bg_gs',(0,0,618,1100),7,(.75,.9,1.25),.7,.8)],['galatasaray','fenerbahce','eintracht-frankfurt'])
proje('rashford-756','rashford',[('r_forest_sevinc','sevinc',1500,KR,.5,None),('r_everton_2024','everton',1700,BE,.3,None),('r_villa','villa',1500,BU,.5,None),('r_barcelona','barca',1300,SR,.5,None)],
 [(A+'rashford_forest_sevinc.jpg','bg_gece',(820,0,1200,560),7,(1.1,.95,.95),.9,.6),(A+'rashford_everton_2024.jpg','bg_ot',(1400,0,2560,1000),8,(.8,.8,1.35),.6,.5),(A+'rashford_barcelona.jpg','bg_yesil',(1200,0,2048,900),8,(.8,1,1.1),.6,.7)],['manchester-united','aston-villa','barcelona'])
