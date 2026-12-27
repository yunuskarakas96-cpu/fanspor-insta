"""Uzun video kapagi 1920x1080: uc gercek fotograf + SON DANS"""
import sys,os,numpy as np,cv2
sys.path.insert(0,'.')
from sahneler import G
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from rembg import remove,new_session
S=None;W,H=1920,1080
def kes(ad,kutu):
    global S
    p=f'/tmp/kap_{ad}.png'
    if os.path.exists(p): return Image.open(p)
    S=S or new_session('isnet-general-use')
    im=Image.open(G[ad][0]).convert('RGB');w,h=im.size;im=im.crop((int(kutu[0]*w),int(kutu[1]*h),int(kutu[2]*w),int(kutu[3]*h)));im.thumbnail((2000,2000),Image.LANCZOS)
    a=np.array(remove(im,session=S,only_mask=True,post_process_mask=False)).astype(np.float32)/255
    a=np.clip((a-.25)/.6,0,1);m=(a>.5).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(m)
    if n>1:
        k=1+st[1:,4].argmax();a*=cv2.dilate((l==k).astype(np.uint8),np.ones((9,9)))
    o=im.convert('RGBA');o.putalpha(Image.fromarray((a*255).astype(np.uint8)));o.save(p);return o
def ton(o,kont=1.12,doy=1.08):
    a=np.array(o).astype(np.float32);c=a[...,:3]/255;c=np.clip((c-.47)*kont+.47,0,1);g=c.mean(2,keepdims=True);c=np.clip(g+(c-g)*doy,0,1);a[...,:3]=c*255;return Image.fromarray(a.astype(np.uint8))
def koy(T,o,gen,x,y,renk):
    o=ton(o.resize((gen,int(o.height*gen/o.width)),Image.LANCZOS));al=o.getchannel('A')
    for r,ren,gz in((60,renk,.4),(10,(0,0,0),.75)):   # arkadan isik + ayirici golge
        b=Image.new('L',T.size,0);b.paste(al,(x,y));b=b.filter(ImageFilter.GaussianBlur(r)).point(lambda v,g=gz:int(v*g));T.paste(Image.new('RGB',T.size,ren),(0,0),b)
    T.paste(o,(x,y),o)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot((xx-W/2)/1100,(yy-420)/720);g=np.clip(1-r,0,1)[...,None]
bg=np.array([10,11,16])*(1-g)+np.array([86,34,22])*g;T=Image.fromarray(bg.astype(np.uint8))
st=Image.open(G['metl'][0]).convert('L').resize((W,H)).filter(ImageFilter.GaussianBlur(7));T=Image.blend(T,Image.merge('RGB',[st.point(lambda v:int(v*.8)),st.point(lambda v:int(v*.5)),st.point(lambda v:int(v*.45))]),.38)
KN=(255,110,40)
P=eval(open('kapak_yer.txt').read())
for ad,kutu,gen,x,y in P: koy(T,kes(ad,kutu),gen,x,y,KN)
# alt karartma
g=np.clip((yy-600)/420,0,1)**1.3*.93;A=np.array(T).astype(np.float32)*(1-g[...,None])+np.array([6,6,9])*g[...,None];T=Image.fromarray(A.astype(np.uint8));d=ImageDraw.Draw(T)
F='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf';f=ImageFont.truetype(F,330);t='SON DANS';b=d.textbbox((0,0),t,font=f);x=(W-(b[2]-b[0]))//2-b[0];y=H-52-b[3]
s=Image.new('L',T.size,0);ImageDraw.Draw(s).text((x,y+8),t,font=f,fill=255);s=s.filter(ImageFilter.GaussianBlur(16));T.paste((0,0,0),(0,0),s);d=ImageDraw.Draw(T)
w1=d.textlength('SON ',font=f);d.text((x,y),'SON ',font=f,fill='white');d.text((x+w1,y),'DANS',font=f,fill=(255,122,26))
lo=Image.open('../../marka/logo.png').convert('RGBA');lo.thumbnail((110,110));T.paste(lo,(W-lo.width-40,36),lo)
T.save('kapak.jpg',quality=93);k=T.resize((320,180),Image.LANCZOS);o=Image.new('RGB',(1300,731));o.paste(T.resize((1300,731)));o2=Image.new('RGB',(1300,920));o2.paste(o,(0,0));o2.paste(k,(20,736));o2.save('/tmp/kapak_on.jpg')
