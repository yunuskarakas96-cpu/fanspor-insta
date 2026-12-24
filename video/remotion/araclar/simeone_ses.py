import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;D=28.2;N=int(SR*D);P='/home/claude/fanspor-insta/video/projeler/simeone-15-yil/';rng=np.random.default_rng(3)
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
m=np.concatenate([m[int(.5*SR):int(2.9*SR)],m[int(6.9*SR):int(23.5*SR)],m[int(7*SR):]]);M=np.zeros((N,2),np.float32);n=min(N,len(m));M[:n]=m[:n]
M*=env([(0,1),(15.75,1),(15.95,.06),(18.9,.06),(19.7,1.1),(26.9,1),(28.0,0),(D,0)])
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
for i in range(15):ekle(kagit(.1),(i+1)*.066,.22,(i%2*2-1)*.5)
ekle(boom(.8,60,.8),.44,.35)
for i in range(40):ekle(tik(1500+i*45),1.12+i*.024,.05,(i%5-2)/3)
ekle(riser(.95),1.12,.22);ekle(boom(1.8,44,1.0),2.0,.5);ekle(boom(.7,60,.8),2.6,.35)
ekle(whoosh(.5,150,2500,.8,0,0),3.15,.5)
ekle(boom(1.2,46,1.1),4.36,.42);ekle(whoosh(.6,250,4500,.5,-.8,.8),5.62,.45)
ekle(whoosh(.6,200,1500,.5,-.9,.1),5.75,.25);ekle(kagit(.25),6.5,.35)
ekle(whoosh(.4,500,4000,.6,.4,0),8.9,.25)
for i in range(48):ekle(tik(2100+i*12),9.15+1.4*(i/48)**.9,.05,(i%5-2)/3)
ekle(boom(.8,55,.7),10.2,.32)
ekle(whoosh(.5,250,5000,.6,-.9,.9),11.4,.42)
for i in range(2):ekle(metal(780*2**(i*4/12),.7),11.86+i*.14,.16,i*1.0-.5)
ekle(whoosh(.55,300,3500,.5,.9,-.9),12.32,.4);ekle(whoosh(.45,2500,300,.6,0,0),13.42,.4)
for i in range(8):ekle(metal(620*2**(i*2/12),.55),13.62+i*.065+.403,.13,(i%4-1.5)/2);ekle(boom(.2,85,.5),13.62+i*.065+.403,.10)
ekle(boom(2.0,42,1.1),14.06,.45);ekle(whoosh(.5,5000,200,.2,0,0),15.6,.3)
ekle(boom(2.4,36,.4),15.95,.35)
for i in range(2):ekle(boom(.8,52,1.2),18.0+i*.12,.32,i*1.0-.5)
for i,x in enumerate((18.96,19.24,19.6)):ekle(damga(),x-.02,.28);ekle(metal(300,.5),x,.06)
ekle(whoosh(.5,200,3500,.6),20.7,.42)
for i in range(2):ekle(boom(.5,65,1.2),21.66+i*.24,.32,i*1.0-.5)
for x in (21.55,22.05,22.5):ekle(whoosh(.32,400,4000,.5,.8,-.8),x-.02,.28)
ekle(damga(),22.72,.7);ekle(boom(1.6,42,1.),22.68,.45)
ekle(whoosh(.5,250,4500,.6,.9,-.6),23.3,.42);ekle(boom(.9,50,.8),24.76,.32)
ekle(whoosh(.5,1500,600,.5),26.2,.16)
for i in range(6):ekle(tik(3200+rng.uniform(-400,400)),26.65+i*.075,.12)
trb=yuk('/home/claude/fanspor-insta/video/sfx/tribun.mp3')
for t,g in((0,.3),(11.5,.45),(13.8,.4),(19.5,.4),(23.6,.3)):
    b=trb.copy();n=len(b);b*=np.minimum(1,np.minimum(np.arange(n)/(.15*SR),(n-np.arange(n))/(1.2*SR)))[:,None];ekle(b,t,g*.25/np.abs(b).max())
# konuşma altında kısma (sidechain)
e=np.abs(V).max(1);w=int(.03*SR);e=np.convolve(e,np.ones(w)/w,'same');a=np.clip(e/.06,0,1);k=np.exp(-1/(.18*SR));o=np.zeros(N);c=0.
from scipy.signal import lfilter
o=np.maximum(a,lfilter([1-k],[1,-k],a));duck=1-.52*np.clip(o,0,1)[:,None]
M*=.21/np.sqrt((M[int(6*SR):int(12*SR)]**2).mean())*.12
mix=V+M*duck+S*.36*(1-.5*np.clip(o,0,1)[:,None])
son=o>.6
r=lambda x:20*np.log10(np.sqrt((x[son]**2).mean()))
print('konusma-yatak dB',round(r(V)-r(M*duck),1),'konusma-(muzik+sfx)',round(r(V)-r(mix-V),1))
wavfile.write('/tmp/claude-0/w/ham.wav',SR,(mix/max(1,np.abs(mix).max())).astype(np.float32))
o_=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/claude-0/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,ebur128','-f','null','-'],capture_output=True,text=True).stderr
vol=-13.8-float(o_.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/claude-0/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,volume=VOLdB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000'.replace('VOL',f'{vol:.2f}'),'-ar',str(SR),'-c:a','pcm_s16le','/home/claude/fanspor-insta/video/remotion/public/sim/miks.wav'],check=True)

import json
B=M*duck;ys=mix-V;kot=[]
for w in json.load(open(P+'zamanlama.json'))['kelimeler']:
    i,j=int(w['s']*SR),int(w['e']*SR);q=lambda x:20*np.log10(np.sqrt(np.sort((x[i:i+(j-i)//960*960]**2).reshape(-1,960,2).mean((1,2)))[-max(2,(j-i)//2880):].mean())+1e-9);kot.append((round(q(V),0),round(q(V)-q(B),1),round(q(V)-q(ys),1),w['w']))
print([tuple(map(str,z)) for z in sorted(kot,key=lambda z:z[2])[:12]]);print(sorted(float(z[1]) for z in kot)[:6])
