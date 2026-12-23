import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;D=27.6;N=int(SR*D);P='/home/claude/fanspor-insta/video/projeler/sane-gol-basina/';rng=np.random.default_rng(3)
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
M=np.zeros((N,2),np.float32);n=min(N,len(m));M[:n]=m[:n]
M*=env([(0,1),(17.3,1),(17.62,.12),(20.1,.12),(20.35,1.1),(26.6,1),(27.5,0),(D,0)])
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
def kagit(d=.12):
    n=int(d*SR);t=np.arange(n)/SR;x=bp(rng.normal(0,1,n),700,6000)*np.exp(-t*45);return x/np.abs(x).max()
def damga():
    x=boom(.5,70,1.4);n=len(x);x[:int(.03*SR)]+=bp(rng.normal(0,1,int(.03*SR)),300,5000)*1.5;return x/np.abs(x).max()
Tb=np.sqrt(2*1500/16000);Tc=np.sqrt(2*700/16000);Td=np.sqrt(2*900/16000)
for i in range(18):
    tt=0.05+i*.05+Tb;ekle(boom(.25,80,.6),tt,.16,(i%3-1)*.4);ekle(kagit(),tt,.12,(i%3-1)*.4)
for i in range(7):ekle(metal(700*2**(i*2/12),.45),1.36+i*.07+.02,.10,(i-3)/4)
ekle(whoosh(.45,300,5000,.7),1.95,.45);ekle(boom(1.1,45,.5),2.32,.45)
ekle(whoosh(.8,180,1800,.5,.7,-.8),5.0,.5);ekle(boom(.7,55,.3),5.45,.25)
ekle(whoosh(.7,250,4500,.7),8.3,.42);ekle(kagit(.25),8.95,.4)
DUS=lambda i: 9.64+i*.06 if i<9 else (11.28+(i-9)*.08 if i<12 else 12.66+(i-12)*.2)
ekle(damga(),9.64,.55);ekle(damga(),11.28,.55)
for i in range(18):
    if i>=0: tt=DUS(i)+Td;ekle(boom(.25,80,.6),tt,.14,(i%3-1)*.4);ekle(kagit(),tt,.10,(i%3-1)*.4)
ekle(metal(1200,.5),12.0,.12);ekle(whoosh(.45,500,4000,.5,0,0),12.36,.32)
ekle(riser(1.3),12.86,.32);ekle(boom(2.0,42,1.1),14.04,.5);ekle(whoosh(.9,7000,400,.05,0,0),14.04,.15)
ekle(whoosh(.6,200,3000,.5,-.9,.9),14.95,.4);ekle(whoosh(.6,200,3000,.5,.9,-.9),14.97,.3)
for i in range(7):ekle(metal(900*2**(i*2/12),.4),16.08+i*.05+.03,.09,(i-3)/4)
for i in range(5):ekle(tik(2200),16.68+i*.06,.06,(i-2)/3)
for i in range(7):ekle(metal(1400*2**(-i*2/12),.35),17.62+i*.045+.25,.07,(i-3)/4)
yg=bp(rng.normal(0,1,int(2.9*SR)),900,9000);yg*=np.minimum(1,np.minimum(np.arange(len(yg))/(.3*SR),(len(yg)-np.arange(len(yg)))/(.3*SR)));ekle(np.stack([yg,np.roll(yg,999)],1)/np.abs(yg).max(),17.55,.09)
ekle(boom(2.2,38,1.0),18.36,.5);ekle(tik(900),19.24,.25);ekle(boom(.6,60,.4),19.24,.25)
ekle(whoosh(.5,200,6000,.7),19.95,.5)
for i in range(7):ekle(metal(800*2**(i*2/12),.4),20.48+i*.05+.03,.09,(i-3)/4)
for k in range(0,18,3):ekle(whoosh(.5,600,4000,.6,-.4,.4),20.9+k*.035,.08)
for i in range(7):ekle(tik(1800),21.62+i*.04,.08,(i-3)/4)
ekle(riser(1.0),21.4,.25);ekle(boom(1.8,44,1.0),22.28,.48)
for i in range(7):ekle(tik(2600),22.4+i*.04,.035,(i-3)/4)
ekle(whoosh(1.1,120,1200,.5,-.3,.3),23.6,.42)
ekle(whoosh(.5,1500,600,.5),25.2,.16)
for i in range(6):ekle(tik(3200+rng.uniform(-400,400)),25.7+i*.075,.12)
trb=yuk('/home/claude/fanspor-insta/video/sfx/tribun.mp3')
for t,g in((2.32,.35),(15.2,.45),(23.8,.35)):
    b=trb.copy();n=len(b);b*=np.minimum(1,np.minimum(np.arange(n)/(.15*SR),(n-np.arange(n))/(1.2*SR)))[:,None];ekle(b,t,g*.25/np.abs(b).max())
# konuşma altında kısma (sidechain)
e=np.abs(V).max(1);w=int(.03*SR);e=np.convolve(e,np.ones(w)/w,'same');a=np.clip(e/.06,0,1);k=np.exp(-1/(.18*SR));o=np.zeros(N);c=0.
from scipy.signal import lfilter
o=np.maximum(a,lfilter([1-k],[1,-k],a));duck=1-.52*np.clip(o,0,1)[:,None]
M*=.21/np.sqrt((M[int(9*SR):int(14*SR)]**2).mean())*.12
mix=V+M*duck+S*.36*(1-.5*np.clip(o,0,1)[:,None])
son=o>.6
r=lambda x:20*np.log10(np.sqrt((x[son]**2).mean()))
print('konusma-yatak dB',round(r(V)-r(M*duck),1),'konusma-(muzik+sfx)',round(r(V)-r(mix-V),1))
wavfile.write('/tmp/claude-0/w/ham.wav',SR,(mix/max(1,np.abs(mix).max())).astype(np.float32))
o_=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/claude-0/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,ebur128','-f','null','-'],capture_output=True,text=True).stderr
vol=-13.8-float(o_.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/claude-0/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,volume=VOLdB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000'.replace('VOL',f'{vol:.2f}'),'-ar',str(SR),'-c:a','pcm_s16le','/home/claude/fanspor-insta/video/remotion/public/sane/miks.wav'],check=True)

import json
B=M*duck;ys=mix-V;kot=[]
for w in json.load(open(P+'zamanlama.json'))['kelimeler']:
    i,j=int(w['s']*SR),int(w['e']*SR);q=lambda x:20*np.log10(np.sqrt(np.sort((x[i:i+(j-i)//960*960]**2).reshape(-1,960,2).mean((1,2)))[-max(2,(j-i)//2880):].mean())+1e-9);kot.append((round(q(V),0),round(q(V)-q(B),1),round(q(V)-q(ys),1),w['w']))
print([tuple(map(str,z)) for z in sorted(kot,key=lambda z:z[2])[:12]]);print(sorted(float(z[1]) for z in kot)[:6])
