"""Rojas: onaylı standart ses + müzik (Ali Dia parçası, vuruş 28.79 -> deklanşör 40.08) + kareye bağlı efektler."""
import numpy as np,subprocess,json
from scipy.signal import butter,sosfilt,lfilter
from scipy.io import wavfile
SR=48000;D=73.4;N=int(SR*D);R='/home/claude/fanspor-insta/video/';rng=np.random.default_rng(3);T=np.arange(N)/SR
def yuk(p,af=None):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
subprocess.run(['bash',R+'ses_ton.sh',R+'projeler/rojas-jilet/anlatim/r_1.mp3','/tmp/rj/ses.wav'],check=True);v=yuk('/tmp/rj/ses.wav');V=np.zeros((N,2),np.float32);V[:len(v)]=v[:N]
KEL=json.load(open(R+'remotion/src/rojas_kelimeler.json'));gp=[(0,0.)]
for q in KEL:
    i,j=int(q['s']*SR),int(q['e']*SR);x=V[i:j].mean(1);x=x[:len(x)//480*480].reshape(-1,480);fr=(x**2).mean(1);l=10*np.log10(np.sort(fr)[-max(4,len(fr)//3):].mean()+1e-9);g=float(np.clip(-17-l,0,6));gp+=[(q['s'],g),(q['e'],g)]
xs,ys=zip(*sorted(gp));V*=(10**(np.interp(T,xs,ys)/20))[:,None].astype(np.float32)
m=yuk(R+'projeler/ali-dia/muzik.mp3');M=np.zeros((N,2),np.float32)
def koy(a,b,t,gir=.012,cik=.1,g=1.):
    x=m[int(a*SR):int(b*SR)].copy();n=len(x);e=np.minimum(1,np.minimum(np.arange(n)/(gir*SR+1),(n-np.arange(n))/(cik*SR)))[:,None];i=int(t*SR);x=x[:N-i];M[i:i+len(x)]+=(x*e[:len(x)]*g).astype(np.float32)
koy(0,26.4,0);koy(14.4,14.4+10.35,26.4,cik=.5);koy(28.79,52.0,40.08,gir=.004,cik=.6);koy(4.8,11.6,63.1,gir=.3,cik=.4);koy(50.39,52.2,71.3,gir=.004,cik=.12)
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


def sil(t,p=.6):ekle(whoosh(.6,220,5200,.62,p*1.5,-p*1.5),t-.08,.4)
def vur(t,g=.45,f=46):ekle(boom(1.3,f,1.),t,g)
def yaz(t):ekle(boom(.5,58,.7),t,.24)
def kalp():
    a=boom(.35,46,.1);x=np.zeros(int(.6*SR));x[:len(a)]+=a;k=int(.2*SR);x[k:k+len(a)]+=a*.6;return x
def hisirti(d): # yanan meşale
    n=int(d*SR);u=np.arange(n)/SR;x=np.stack([bp(rng.normal(0,1,n),1800,9000) for _ in(0,1)],1);c=(rng.random(n)<55/SR)*rng.random(n);x+=bp(lfilter([1],[1,-.985],c),900,7000)[:,None]*22;x*=np.minimum(1,np.minimum(u/.08,(d-u)/.5))[:,None];return x/np.abs(x).max()
def deklansor():
    x=np.zeros(int(.28*SR))
    for a,g in((0,1),(.085,.75)):
        k=int(a*SR);n=int(.05*SR);x[k:k+n]+=g*bp(rng.normal(0,1,n),900,7000)*np.exp(-np.arange(n)/SR*110)
    return x/np.abs(x).max()
vur(0,.5);yaz(2.42)
ekle(whoosh(.4,1500,9000,.55,-.9,.9),2.98,.6);ekle(metal(2100,1.3),3.14,.3);ekle(metal(3150,.9),3.16,.16);vur(3.3,.5,42);ekle(whoosh(.55,200,3000,.5),4.0,.4)
sil(6.75);vur(7.24,.4);yaz(8.72);sil(9.85,-.6);ekle(boom(.4,75,.9),10.1,.26);ekle(boom(.4,75,.9),10.5,.26);yaz(11.88);ekle(damga(),12.28,.35)
sil(13.0);ekle(boom(.3,90,1.3),14.7,.35);vur(15.05,.6);ekle(metal(1240,1.2),15.06,.14);sil(17.43,-.6);vur(18.1,.45,50)
x=whoosh(1.55,3800,260,.93,.6,-.3);ekle(x,19.28,.6);vur(20.8,.85,38);ekle(hisirti(2.6),20.75,.42);ekle(whoosh(1.1,900,150,.2,0,0),21.46,.35)
yaz(23.68);vur(25.08,.5,40);sil(26.1);yaz(28.1);yaz(29.15);sil(30.1,-.6);ekle(boom(1.6,36,.5),32.76,.45);ekle(hisirti(2.8),34.36,.3);yaz(35.5)
sil(36.77)
for a,g in((37.2,.4),(38.0,.5),(38.8,.6),(39.4,.75)):ekle(kalp(),a,g)
ekle(riser(1.2),38.86,.25);ekle(deklansor(),40.04,.95);vur(40.1,.7,42)
for a in(40.02,40.84,41.48):ekle(kagit(.16),a+.1,.4);ekle(boom(.25,95,1.),a+.14,.22)
ekle(whoosh(.5,250,3000,.6),42.0,.3);yaz(43.12);ekle(damga(),43.6,.3)
for i in range(10):ekle(tik(1700+i*70),44.06+i*.05,.12)
ekle(metal(1240,1.),44.6,.16);sil(45.5,-.6);ekle(damga(),47.2,.3);ekle(metal(1560,.8),48.2,.13);ekle(boom(.4,75,.9),48.2,.25)
sil(48.75);vur(49.7,.4);ekle(whoosh(.8,200,2600,.7,0,0),50.75,.35);ekle(metal(2100,1.4),51.6,.3);vur(51.6,.5,42);ekle(whoosh(.4,1500,9000,.55,-.9,.9),53.35,.5);ekle(metal(2500,1.),53.6,.2);vur(53.8,.5,40)
sil(54.8,-.6)
for a in(55.4,57.1):ekle(damga(),a,.35)
ekle(damga(),60.3,.55);vur(61.68,.6,40);sil(63.0);yaz(65.05);yaz(67.3);ekle(whoosh(.5,300,3200,.6),68.15,.3);vur(68.45,.6);ekle(metal(1040,1.2),68.45,.14);sil(69.65,-.6);yaz(70.1);vur(70.69,.45);ekle(whoosh(.4,400,3500,.5,0,0),71.35,.28)
for i in range(9):ekle(tik(2300+(i%3)*140),71.86+i*.08,.12)
trb=yuk(R+'sfx/tribun.mp3')
def trib(t,d,g):
    b=np.concatenate([trb,trb[::-1]])[:int(d*SR)].copy();n=len(b);b*=np.minimum(1,np.minimum(np.arange(n)/(.15*SR),(n-np.arange(n))/(.8*SR)))[:,None];ekle(b/np.abs(b).max(),t,g)
trib(0,2.6,.3);trib(6.8,3.4,.2);trib(13.0,1.9,.2);trib(14.95,3.2,.5);trib(28.0,3.2,.22);trib(69.6,3.6,.25)
e=np.abs(V).max(1);w=int(.03*SR);e=np.convolve(e,np.ones(w)/w,'same');a=np.clip(e/.06,0,1);k=np.exp(-1/(.18*SR));o=np.clip(np.maximum(a,lfilter([1-k],[1,-k],a)),0,1)
M*=.09/np.sqrt((M[int(42*SR):int(54*SR)]**2).mean());M*=np.where(T<36.8,1.35,1.)[:,None]
mix=V+M*(1-.79*o[:,None])+S*.36*(1-.82*o[:,None]);son=o>.6;r=lambda x:20*np.log10(np.sqrt((x[son]**2).mean()));print('konusma-hepsi dB',round(r(V)-r(mix-V),1))
kot=[]
for q in KEL:
    i,j=int(q['s']*SR),int(q['e']*SR);z=lambda x:10*np.log10((x[i:j]**2).mean()+1e-9);kot.append((round(float(z(V)-z(mix-V)),1),q['w'],q['s']))
print(sorted(kot)[:12])
H='/tmp/rj/ham.wav';wavfile.write(H,SR,(mix/max(1,np.abs(mix).max())).astype(np.float32));C='acompressor=threshold=-12dB:ratio=2:attack=8:release=120'
o_=subprocess.run(['ffmpeg','-hide_banner','-i',H,'-af',C+',ebur128','-f','null','-'],capture_output=True,text=True).stderr;vol=-13.8-float(o_.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i',H,'-af',C+f',volume={vol:.2f}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000','-ar',str(SR),'-c:a','pcm_s16le',R+'remotion/public/rojas/miks.wav'],check=True)
