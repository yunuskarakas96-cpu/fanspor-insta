# Fotoğrafsız cevap: arkadan forma (kulüp rengi, isim, numara; arma ve marka yok). python3 tahmin_forma.py ad İSİM NO tür renk1 renk2 yazı kenar
import cv2,numpy as np,sys,base64
from playwright.sync_api import sync_playwright
O='/home/claude/fanspor-insta/video/remotion/public/tahmin/';W,H=1500,1950
def blur(a,s):
    q=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(q,(0,0),s/4),(W,H),interpolation=cv2.INTER_CUBIC)
YOL="M618 322 C672 372 828 372 882 322 L1012 366 C1122 402 1184 446 1218 530 L1338 905 C1296 946 1216 972 1150 974 L1084 772 C1070 1000 1078 1300 1098 1760 L402 1760 C422 1300 430 1000 416 772 L350 974 C284 972 204 946 162 905 L282 530 C316 446 378 402 488 366 Z"
def forma(ad,isim,no,tur,r1,r2,yz,kn):
    f=base64.b64encode(open(O+'Anton-Regular.ttf','rb').read()).decode()
    zem={'yarim':f'<rect width=750 height=1950 fill="{r1}"/><rect x=750 width=750 height=1950 fill="{r2}"/>','duz':f'<rect width=1500 height=1950 fill="{r1}"/>','cubuk':f'<rect width=1500 height=1950 fill="{r1}"/>'+''.join(f'<rect x={x} width=100 height=1950 fill="{r2}"/>' for x in range(100,1500,200))}[tur]
    sv=lambda ic:f'<style>@font-face{{font-family:A;src:url(data:font/ttf;base64,{f})}}body{{margin:0;background:transparent}}</style><svg width={W} height={H} style="display:block">{ic}</svg>'
    b=min(150,int(150*7.2/max(len(isim),5)))
    renk=f'<defs><clipPath id=c><path d="{YOL}"/></clipPath></defs><g clip-path="url(#c)">{zem}<path d="M162 905 C204 946 284 972 350 974 M1338 905 C1296 946 1216 972 1150 974" stroke="{kn}" stroke-width=56 fill=none /><path d="M618 322 C672 372 828 372 882 322" stroke="{kn}" stroke-width=52 fill=none /><path d="M416 772 C440 640 400 480 488 366 M1084 772 C1060 640 1100 480 1012 366" stroke="#000" stroke-opacity=.28 stroke-width=5 fill=none /></g>'
    yazi=f'<g font-family=A text-anchor=middle fill="{yz}" stroke="#000" stroke-opacity=.18 stroke-width=5 paint-order=stroke><text x=750 y=575 font-size={b} letter-spacing=6>{isim}</text><text x=750 y=1010 font-size=460 letter-spacing=4>{no}</text></g>'
    with sync_playwright() as p:
        g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':W,'height':H});L=[]
        for s in(renk,yazi):
            g.set_content(sv(s));g.evaluate('document.fonts.ready');g.wait_for_timeout(300);L.append(cv2.imdecode(np.frombuffer(g.screenshot(omit_background=True),np.uint8),-1).astype(np.float32)/255)
    C,Y=L;A=C[...,3];rng=np.random.default_rng(len(isim)*7+int(no))
    X,V=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    def gur(sx,sy,k):
        n=rng.random((int(H/sy)+4,int(W/sx)+4),dtype=np.float32);return cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)-.5
    def don(a,ang,cx,cy):return cv2.warpAffine(a,cv2.getRotationMatrix2D((cx,cy),ang,1.35),(W,H),borderMode=cv2.BORDER_REFLECT)
    # hacim: gövde silindiri + kol
    dt=cv2.distanceTransform((A>.5).astype('uint8'),cv2.DIST_L2,5);hac=np.sqrt(np.clip(dt/230,0,1)*(2-np.clip(dt/230,0,1)))*150;m_=(A>.5).astype(np.float32);hac=blur(hac*m_,26)/np.maximum(blur(m_,26),.25)
    # kırışıklar: koltuk altından merkeze çapraz, altta dikey dalga
    sol=don(gur(420,64,1),-34,416,772);sag=don(gur(420,64,1),34,1084,772)
    ws=np.exp(-(((X-400)/330)**2+((V-820)/300)**2));wg=np.exp(-(((X-1100)/330)**2+((V-820)/300)**2));al=np.clip((V-900)/700,0,1)
    dik=gur(95,900,1);kol=gur(150,70,1)*np.clip((np.abs(X-750)-330)/90,0,1)*np.clip((1000-V)/200,0,1)
    k=sol*ws*62+sag*wg*62+dik*al*58+kol*20+gur(330,240,1)*34;k=np.sign(k)*np.abs(k)**1.08;k=cv2.GaussianBlur(k,(0,0),5)
    h=hac+k;gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=5)/128*2.1;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=5)/128*2.1
    n=np.sqrt(gx*gx+gy*gy+1);nx,ny,nz=-gx/n,-gy/n,1/n
    # baskı kumaşla birlikte kıvrılır
    Y=cv2.remap(Y,X+cv2.GaussianBlur(gx,(0,0),4)*9,V+cv2.GaussianBlur(gy,(0,0),4)*9,cv2.INTER_LANCZOS4)
    ya=np.clip(Y[...,3:],0,1);col=np.where(A[...,None]>0,C[...,:3]/np.maximum(A[...,None],1e-3),0)*(1-ya)+np.clip(Y[...,:3],0,1)*ya
    l=np.array([-.42,-.62,.66]);dif=np.clip(nx*l[0]+ny*l[1]+nz*l[2],0,1);hv=np.array([-.24,-.36,.9]);sp=np.clip(nx*hv[0]+ny*hv[1]+nz*hv[2],0,1)
    # örgü dokusu
    org=(np.sin(X*np.pi/2.5)*np.sin(V*np.pi/2.5))*.035*(1-ya[...,0]*.7)
    col=col**2.0;isik=(.26+1.06*dif**1.15)[...,None];R=col*isik*(1+org[...,None])+(sp**22)[...,None]*.10+(sp**60)[...,None]*(.05+.10*ya)
    R=np.clip(R,0,1)**(1/2.0);R=np.clip((R-.5)*1.10+.5,0,1)
    B=np.array((255,214,92),np.float32)/255;rim=np.clip((A-blur(A,14))*2,0,1)[...,None]*np.clip(.55-ny*.6+np.abs(nx)*.4,0,1)[...,None];R=1-(1-R)*(1-rim*B*.8)
    alt=np.clip((1735-V)/560,0,1);alt=(alt*alt*(3-2*alt))
    # yaka içi koyu
    g=np.clip(blur(A,26)*.75+blur(A,7)*.55,0,1)*(1-A);gl=lambda f,s:cv2.imwrite(O+f'{ad}_{s}.png',(np.dstack([(f*A[...,None]+B*g[...,None])/np.maximum(A+g,1e-4)[...,None],(A+g)*alt]).clip(0,1)*255).astype('uint8'))
    gl(R,'renk');gl(np.array([.05,.03,.02])*.35+col*0+(np.clip(dif-.62,0,1)[...,None]*.10*B)+np.clip((A-blur(A,5))*1.6,0,1)[...,None]*B*.55,'sil')
if __name__=='__main__':forma(*sys.argv[1:9])
