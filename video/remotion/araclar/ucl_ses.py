import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;D=27.7;N=int(SR*D);P='/home/claude/fanspor-insta/video/projeler/ronaldo-messi-ucl/';rng=np.random.default_rng(3)
def yuk(p,af=None):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
v=yuk(P+'ses.mp3',"highpass=f=110,equalizer=f=200:t=q:w=1:g=-3,equalizer=f=3000:t=q:w=1.2:g=1.5,acompressor=threshold=-20dB:ratio=2:attack=20:release=200,dynaudnorm=f=250:g=15:p=0.9:m=3,aecho=0.85:0.6:28|47:0.14|0.08,loudnorm=I=-16:TP=-2")
m=yuk(P+'muzik.mp3')
V=np.zeros((N,2),np.float32);V[:min(N,len(v))]=v[:N]
T=np.arange(N)/SR
import json
gp=[(0,0.)]
for w in json.load(open(P+'zamanlama.json'))['kelimeler']:
    i,j=int(w['s']*SR),int(w['e']*SR);x=V[i:j].mean(1);x=x[:len(x)//480*480].reshape(-1,480);fr=(x**2).mean(1);l=10*np.log10(np.sort(fr)[-max(4,len(fr)//3):].mean()+1e-9)
    g=float(np.clip(-15.5-l,-3,14));act=np.where(10*np.log10(fr+1e-9)>l-14)[0];b=w['s']+(act[-1]+1)*.01
    if g>8:print(w,round(l),round(g))
    gp+=[(w['s']+.01,g),(max(b,w['s']+.05),g)]
xs,ys=zip(*sorted(gp));gg=np.interp(T,xs,ys);V*=(10**(gg/20))[:,None].astype(np.float32);V=np.tanh(V*1.0).astype(np.float32)
def env(pts):x,y=zip(*pts);return np.interp(T,x,y)[:,None].astype(np.float32)
# müzik: açılışta parçanın ilk vuruşu, sonra ana patlama 15.50'ye gelecek şekilde kaydırılır
M=np.zeros((N,2),np.float32)
def koy(src,t,fr,to,g):
    a=src[int(fr*SR):int(to*SR)];i=int(t*SR);a=a[:N-i];M[i:i+len(a)]+=a*g[i:i+len(a)]
koy(m,0,.47,5.6,env([(0,1),(4.6,1),(5.1,0),(D,0)]))
of=15.50-14.22
koy(m,3.3+of,3.3,29.6,env([(0,0),(4.6,0),(5.1,1),(D,1)]))
# otomasyon: karanlıkta sus, 140'tan önce nefes, sonda çöz
M*=env([(0,1),(10.55,1),(10.62,.0),(10.9,.0),(11.8,.35),(13.2,1.0),(15.2,1.3),(15.24,.03),(15.47,.03),(15.49,1.15),(26.6,1),(27.6,0),(D,0)])
S=np.zeros((N,2),np.float32)
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x,axis=0)
def ekle(x,t,g,pan=0):
    i=int(t*SR);x=x[:max(0,N-i)]
    if x.ndim==1:x=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)
    if i<0:x=x[-i:];i=0
    S[i:i+len(x)]+=(x*g).astype(np.float32)
def whoosh(d,f0,f1,tepe=.6,p0=-.6,p1=.6):
    n=int(d*SR);u=np.linspace(0,1,n);x=rng.normal(0,1,n);o=np.zeros(n);B=24
    for k in range(B): # zamanla kayan bant
        c=f0*(f1/f0)**((k+.5)/B);w=np.exp(-((u-(k+.5)/B)*B/1.2)**2);o+=sosfilt(butter(2,[c*.6,min(c*1.7,22000)],'band',fs=SR,output='sos'),x)*w
    e=np.where(u<tepe,(u/tepe)**2.2,((1-u)/(1-tepe))**1.6);o*=e;o/=np.abs(o).max();pa=p0+(p1-p0)*u
    return np.stack([o*np.sqrt((1-pa)/2),o*np.sqrt((1+pa)/2)],1)
def boom(d=1.4,f=48,sert=1.):
    n=int(d*SR);t=np.arange(n)/SR;ph=2*np.pi*np.cumsum(f+110*np.exp(-t*28))/SR;x=np.sin(ph)*np.exp(-t*3.4)
    x+=sert*.5*bp(rng.normal(0,1,n),150,3500)*np.exp(-t*34);x=np.tanh(x*1.8);return x/np.abs(x).max()
def metal(f,d=.5):
    t=np.arange(int(d*SR))/SR;x=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,1,14),(2.76,.6,20),(5.4,.35,30),(8.9,.2,45)));x+=.4*rng.normal(0,1,len(t))*np.exp(-t*220);return x/np.abs(x).max()
def tik(f=2600):
    t=np.arange(int(.05*SR))/SR;x=np.sin(2*np.pi*f*t)*np.exp(-t*130)+.5*rng.normal(0,1,len(t))*np.exp(-t*300);return x/np.abs(x).max()
def riser(d):
    n=int(d*SR);u=np.linspace(0,1,n);x=np.sin(2*np.pi*np.cumsum(90*2**(u*2.6))/SR)*.35+whoosh(d,300,9000,.985)[:,0]*1.2;x*=u**2;return x/np.abs(x).max()
# --- kareye bağlı efektler ---
ekle(boom(1.0),0,.42);ekle(boom(1.2),.76,.5);ekle(whoosh(.5,900,3500,.75),.3,.22)
ekle(whoosh(.6,350,5000,.55),1.72,.34)                       # yarılar açılır
ekle(whoosh(1.0,180,1600,.5,.8,-.9),4.58,.55)                # Ronaldo kameranın önünden geçer
ekle(boom(.8,55,.4),5.5,.32)
for i in range(8):ekle(metal(900*2**(i/12*1.0)),5.56+i*.085+.05,.085,(-.5 if i<4 else .5))
ekle(whoosh(1.0,200,6500,.5,0,0),6.82,.5)                     # topun içine dalış
ekle(boom(.8,55,.4),7.66,.32)
for i in range(5):ekle(metal(900*2**(i/12)),7.72+i*.075+.05,.085,(-.5 if i<3 else .5))
ekle(whoosh(.5,2500,500,.5),8.28,.28)
D2=134
for n,b,a,pn in((8,8.03,.07,-.35),(5,8.12,.09,.35)):
    for i in range(n):
        h=1490-D2/2-i*(D2-5)+500;ekle(metal(520*2**(i*2/12),.4),b+i*a+np.sqrt(2*h/9500),.13,pn);
for i in range(3):ekle(metal(1300*2**(i*4/12),.6),9.42+i*.07,.1,-.2)
ekle(boom(1.6,38,.2),10.62,.5)                                # ışık söner
ekle(whoosh(.8,150,900,.6),11.66,.3)
ekle(whoosh(1.9,120,700,.8,.2,.7),11.9,.12)
ekle(riser(1.9),13.33,.4)
ekle(boom(2.2,42,1.2),15.5,1.0);ekle(whoosh(.9,7000,400,.05,0,0),15.5,.35)
ekle(whoosh(.5,500,4000,.5,-.7,.7),16.05,.4);ekle(boom(.9,60,.5),16.3,.38);ekle(boom(1,50,.8),16.76,.45)
ekle(whoosh(.5,600,3000,.6),17.55,.25)
for i in range(0,129,2):ekle(tik(1500+i*9),17.72+(i/140)**.75*.72+.17,.05,rng.uniform(-.6,.6))
ekle(boom(1.4,46,.8),18.68,.62)
for i in range(11):ekle(metal(1100*2**(i/12),.4),18.66+i*.018,.05)
ekle(whoosh(.6,350,5000,.55),19.5,.36)
for i in range(5):ekle(tik(900),19.9+i*.13,.16,-.4)
for i in range(4):ekle(tik(1100),19.98+i*.13,.13,.4)
ekle(boom(1,50,.8),21.08,.5);ekle(boom(1,58,.8),21.4,.5)
ekle(whoosh(1.1,120,1200,.5,-.3,.3),21.7,.42)
ekle(whoosh(.45,400,4500,.6,-.8,.1),23.68,.34);ekle(boom(.7,60,.5),23.96,.3)
ekle(whoosh(.45,400,4500,.6,.8,-.1),24.44,.34);ekle(boom(.7,52,.5),24.72,.3)
ekle(whoosh(.5,1500,600,.5),25.74,.16)
for i in range(7):ekle(tik(3200+rng.uniform(-400,400)),26.27+i*.075,.12)
trb=yuk('/home/claude/fanspor-insta/video/sfx/tribun.mp3')
for t,g in((1.95,.35),(15.62,.4),(21.9,.35)):
    b=trb.copy();n=len(b);b*=np.minimum(1,np.minimum(np.arange(n)/(.15*SR),(n-np.arange(n))/(1.2*SR)))[:,None];ekle(b,t,g*.25/np.abs(b).max())
# konuşma altında kısma (sidechain)
e=np.abs(V).max(1);w=int(.03*SR);e=np.convolve(e,np.ones(w)/w,'same');a=np.clip(e/.06,0,1);k=np.exp(-1/(.18*SR));o=np.zeros(N);c=0.
from scipy.signal import lfilter
o=np.maximum(a,lfilter([1-k],[1,-k],a));duck=1-.52*np.clip(o,0,1)[:,None]
M*=.21/np.sqrt((M[int(16*SR):int(20*SR)]**2).mean())*.19
mix=V+M*duck+S*.36*(1-.5*np.clip(o,0,1)[:,None])
son=o>.6
r=lambda x:20*np.log10(np.sqrt((x[son]**2).mean()))
print('konusma-yatak dB',round(r(V)-r(M*duck),1),'konusma-(muzik+sfx)',round(r(V)-r(mix-V),1))
wavfile.write('/tmp/claude-0/w/ham.wav',SR,(mix/max(1,np.abs(mix).max())).astype(np.float32))
o_=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/claude-0/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,ebur128','-f','null','-'],capture_output=True,text=True).stderr
vol=-13.8-float(o_.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/claude-0/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,volume=VOLdB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000'.replace('VOL',f'{vol:.2f}'),'-ar',str(SR),'-c:a','pcm_s16le','/home/claude/fanspor-insta/video/remotion/public/ucl/miks.wav'],check=True)

import json
B=M*duck;ys=mix-V;kot=[]
for w in json.load(open(P+'zamanlama.json'))['kelimeler']:
    i,j=int(w['s']*SR),int(w['e']*SR);q=lambda x:20*np.log10(np.sqrt(np.sort((x[i:i+(j-i)//960*960]**2).reshape(-1,960,2).mean((1,2)))[-max(2,(j-i)//2880):].mean())+1e-9);kot.append((round(q(V),0),round(q(V)-q(B),1),round(q(V)-q(ys),1),w['w']))
print([tuple(map(str,z)) for z in sorted(kot,key=lambda z:z[2])[:12]]);print(sorted(float(z[1]) for z in kot)[:6])
