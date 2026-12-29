import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;D=31.9;N=int(SR*D);P='/home/claude/fanspor-insta/video/projeler/arda-maradona-odulu/';rng=np.random.default_rng(3)
def yuk(p,af=None):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
subprocess.run(['bash','/home/claude/fanspor-insta/video/ses_ton.sh',P+'ses.mp3','/home/claude/w/ses_ton.wav'],check=True);v=yuk('/home/claude/w/ses_ton.wav')
m=yuk(P+'muzik.mp3')
V=np.zeros((N,2),np.float32);V[:min(N,len(v))]=v[:N]
T=np.arange(N)/SR
import json
gp=[(0,0.)]
for q in json.load(open(P+'zamanlama.json'))['kelimeler']: # yalnız çok kısık kelimeler en fazla 6 dB açılır
    i,j=int(q['s']*SR),int(q['e']*SR);x=V[i:j].mean(1);x=x[:len(x)//480*480].reshape(-1,480);fr=(x**2).mean(1);l=10*np.log10(np.sort(fr)[-max(4,len(fr)//3):].mean()+1e-9);g=float(np.clip(-17-l,0,6));gp+=[(q['s'],g),(q['e'],g)]
xs,ys=zip(*sorted(gp));V*=(10**(np.interp(T,xs,ys)/20))[:,None].astype(np.float32)
def env(pts):x,y=zip(*pts);return np.interp(T,x,y)[:,None].astype(np.float32)
M=np.zeros((N,2),np.float32)
def parca(t0,t1,m0,g=1.,fi=.03,fo=.12): # müzik bölümünü vuruşa hizala
    a=int(t0*SR);n=min(int((t1-t0+fo)*SR),N-a,len(m)-int(m0*SR));x=m[int(m0*SR):int(m0*SR)+n].copy();u=np.arange(n)/SR;x*=(np.minimum(1,u/fi)*np.clip((n/SR-u)/fo,0,1))[:,None];M[a:a+n]+=x*g
parca(0,3.74,.2);parca(4.5,5.6,3.63,.8);parca(5.6,13.05,19.93);parca(13.05,17.05,10.93,.9);parca(17.05,20.05,7.08,.75);parca(21.98,31.6,16.48,1.12,.01,.3)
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

ekle(boom(1.2,50,1.),0.0,.5);ekle(metal(780,.9),.02,.12)
for t in(1.6,2.68):ekle(whoosh(.42,300,5500,.35,.9,-.9),t-.1,.45);ekle(boom(.6,62,.9),t+.02,.32);ekle(metal(780*(1.12 if t<2 else 1.26),.8),t+.04,.1)
ekle(whoosh(.5,5000,200,.25,0,0),3.55,.4);ekle(boom(2.2,36,.4),3.78,.42);ekle(boom(1.6,44,1.2),4.5,.6)
for x in(5.6,5.78):ekle(damga(),x-.01,.3);ekle(metal(300,.5),x,.07)
ekle(boom(1.4,46,1.),7.62,.5);ekle(metal(1040,1.),7.66,.1);ekle(whoosh(.5,200,3800,.7,0,0),8.42,.45)
ekle(boom(.8,58,.9),9.48,.4);ekle(metal(930,.9),9.5,.12);ekle(whoosh(.5,300,4500,.5,.9,-.9),10.55,.45);ekle(whoosh(.9,200,1600,.5,-.7,.4),10.85,.25);ekle(boom(.8,54,.8),11.84,.35)
ekle(whoosh(.5,250,4500,.75,0,0),12.7,.45);ekle(whoosh(2.4,160,900,.4,-.6,.6),13.1,.3);ekle(boom(1.,48,.9),14.32,.42);ekle(metal(660,1.),15.25,.11);ekle(whoosh(1.,250,3000,.75,0,0),16.1,.4)
ekle(damga(),17.62,.5)
for x in np.arange(18.7,20.0,.44):ekle(boom(.32,46,.25),x,.5);ekle(boom(.28,42,.2),x+.15,.32) # kalp atışı
ekle(whoosh(.5,400,6000,.7,0,0),18.45,.35);ekle(damga(),19.02,.35)
def sut():
    n=int(.5*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*np.cumsum(75+190*np.exp(-t*45))/SR)*np.exp(-t*13)+.8*bp(rng.normal(0,1,n),500,5200)*np.exp(-t*60);x=np.tanh(x*2.4);return x/np.abs(x).max()
ekle(sut(),20.29,1.);ekle(whoosh(1.7,500,1500,.25,0,0),20.32,.5);ekle(riser(1.62),20.34,.2)
def ag():
    n=int(.7*SR);t=np.arange(n)/SR;x=bp(rng.normal(0,1,n),1400,8000)*(np.exp(-t*9)*(1+.7*np.sin(2*np.pi*31*t)));return x/np.abs(x).max()
ekle(ag(),21.97,.55);ekle(boom(1.5,40,1.2),21.9,.6)
ekle(whoosh(.5,250,4500,.6,.9,-.9),22.98,.4)
for i in range(15):ekle(tik(1500+i*70),23.98+i*.055,.16,(i/14-.5)*1.4);ekle(boom(.12,110,.5),23.98+i*.055,.10)
ekle(metal(1040,1.2),24.95,.16);ekle(boom(1.4,44,1.),24.92,.5);ekle(whoosh(.6,250,3500,.7,.6,0),25.85,.5);ekle(boom(.8,52,.8),26.3,.4)
for i in range(21):ekle(tik(1700+i*45),26.6+.5*(i/21)**1.6,.1)
ekle(boom(.9,50,.9),27.14,.42);ekle(whoosh(.45,300,4200,.5,0,0),27.85,.42);ekle(metal(780,1.2),29.32,.15);ekle(boom(1.2,46,.9),29.3,.42);ekle(whoosh(.4,400,3500,.5,0,0),30.25,.3)
for i in range(6):ekle(tik(2300+(i%3)*140),30.72+i*.07,.13)
trb=yuk('/home/claude/fanspor-insta/video/sfx/tribun.mp3')
for t,g in((0,.3),(13.1,.4),(17.2,.35),(21.95,1.0),(22.75,1.2)):
    b=trb.copy();n=len(b);b*=np.minimum(1,np.minimum(np.arange(n)/(.12*SR),(n-np.arange(n))/(1.2*SR)))[:,None];ekle(b,t,g*.25/np.abs(b).max())
# konuşma altında kısma (sidechain)
e=np.abs(V).max(1);w=int(.03*SR);e=np.convolve(e,np.ones(w)/w,'same');a=np.clip(e/.06,0,1);k=np.exp(-1/(.18*SR));o=np.zeros(N);c=0.
from scipy.signal import lfilter
o=np.maximum(a,lfilter([1-k],[1,-k],a));duck=1-.66*np.clip(o,0,1)[:,None]
M*=.21/np.sqrt((M[int(6*SR):int(12*SR)]**2).mean())*.12
mix=V+M*duck+S*.34*(1-.62*np.clip(o,0,1)[:,None])
son=o>.6
r=lambda x:20*np.log10(np.sqrt((x[son]**2).mean()))
print('konusma-yatak dB',round(r(V)-r(M*duck),1),'konusma-(muzik+sfx)',round(r(V)-r(mix-V),1))
wavfile.write('/home/claude/w/ham.wav',SR,(mix/max(1,np.abs(mix).max())).astype(np.float32))
o_=subprocess.run(['ffmpeg','-hide_banner','-i','/home/claude/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,ebur128','-f','null','-'],capture_output=True,text=True).stderr
vol=-13.8-float(o_.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,volume=VOLdB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000'.replace('VOL',f'{vol:.2f}'),'-ar',str(SR),'-c:a','pcm_s16le','/home/claude/fanspor-insta/video/remotion/public/arda/miks.wav'],check=True)

import json
B=M*duck;ys=mix-V;kot=[]
for w in json.load(open(P+'zamanlama.json'))['kelimeler']:
    i,j=int(w['s']*SR),int(w['e']*SR);q=lambda x:20*np.log10(np.sqrt(np.sort((x[i:i+(j-i)//960*960]**2).reshape(-1,960,2).mean((1,2)))[-max(2,(j-i)//2880):].mean())+1e-9);kot.append((round(q(V),0),round(q(V)-q(B),1),round(q(V)-q(ys),1),w['w']))
print([tuple(map(str,z)) for z in sorted(kot,key=lambda z:z[2])[:12]]);print(sorted(float(z[1]) for z in kot)[:6])
