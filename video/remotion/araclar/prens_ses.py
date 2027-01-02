"""Kuveytli prens: onaylı standart ses + müzik (Ali Dia parçası, vuruş 28.79 -> Şeyh Fahad 42.22 ve iptal 53.5) + kareye bağlı efektler."""
import numpy as np,subprocess,json
from scipy.signal import butter,sosfilt,lfilter
from scipy.io import wavfile
SR=48000;D=76.0;N=int(SR*D);R='/home/claude/fanspor-insta/video/';rng=np.random.default_rng(3);T=np.arange(N)/SR
def yuk(p,af=None):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
subprocess.run(['bash',R+'ses_ton.sh','/tmp/kp/ham.wav','/tmp/kp/ses.wav'],check=True);v=yuk('/tmp/kp/ses.wav');V=np.zeros((N,2),np.float32);V[:len(v)]=v[:N]
KEL=json.load(open(R+'remotion/src/prens_kelimeler.json'));gp=[(0,0.)]
for q in KEL:
    i,j=int(q['s']*SR),int(q['e']*SR);x=V[i:j].mean(1);x=x[:len(x)//480*480].reshape(-1,480);fr=(x**2).mean(1);l=10*np.log10(np.sort(fr)[-max(4,len(fr)//3):].mean()+1e-9);g=float(np.clip(-17-l,0,6));gp+=[(q['s'],g),(q['e'],g)]
xs,ys=zip(*sorted(gp));V*=(10**(np.interp(T,xs,ys)/20))[:,None].astype(np.float32)
m=yuk(R+'projeler/ali-dia/muzik.mp3');M=np.zeros((N,2),np.float32)
def koy(a,b,t,gir=.012,cik=.1,g=1.):
    x=m[int(a*SR):int(b*SR)].copy();n=len(x);e=np.minimum(1,np.minimum(np.arange(n)/(gir*SR+1),(n-np.arange(n))/(cik*SR)))[:,None];i=int(t*SR);x=x[:N-i];M[i:i+len(x)]+=(x*e[:len(x)]*g).astype(np.float32)
koy(0,26.4,0);koy(14.4,14.4+7.9,26.4,cik=.25);koy(4.8,11.6,34.4,gir=.3,cik=.3);koy(28.79,37.9,42.22,gir=.004,cik=.5);koy(28.79,38.1,53.5,gir=.004,cik=.5);koy(14.4,24.0,62.8,gir=.2,cik=.5);koy(50.39,52.2,73.8,gir=.004,cik=.12)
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
def duduk(d=.85): # hakem düdüğü: iki yakın perde + bilye titreşimi
    n=int(d*SR);u=np.arange(n)/SR;tr=.5+.5*np.sign(np.sin(2*np.pi*34*u))*.8;x=(np.sin(2*np.pi*2900*u+2*np.sin(2*np.pi*34*u))+.7*np.sin(2*np.pi*3080*u))*(.45+.55*tr)+.18*bp(rng.normal(0,1,n),2200,6000);x*=np.minimum(1,np.minimum(u/.02,(d-u)/.08));return x/np.abs(x).max()
def para():
    x=np.zeros(int(.7*SR))
    for i in range(6):
        m_=metal(3200+rng.integers(0,1800),.3);k=int(i*.07*SR);x[k:k+len(m_)]+=m_[:len(x)-k]*(1-.1*i)
    return x/np.abs(x).max()
vur(0,.5);ekle(para(),.5,.3);sil(1.5)
for a in(1.66,1.94):ekle(damga(),a,.35)
for i in range(10):ekle(tik(1700+i*80),2.3+i*.065,.12)
ekle(para(),2.95,.32);sil(3.43,-.6);yaz(4.0);ekle(whoosh(.45,300,3200,.6),4.6,.3);ekle(damga(),5.4,.3);yaz(6.45);ekle(riser(.9),6.75,.22);vur(7.62,.75,42);sil(9.0);yaz(9.4);ekle(boom(.4,75,.9),12.55,.26);ekle(damga(),13.92,.3)
sil(14.87,-.6);yaz(15.72);ekle(duduk(.5),17.36,.5,.35);yaz(19.68);ekle(whoosh(.5,2600,160,.35,0,0),20.7,.4);vur(20.95,.6,40)
sil(21.9);ekle(boom(.3,90,1.3),24.95,.35);vur(25.3,.65);ekle(metal(1240,1.2),25.31,.14);yaz(26.1);sil(27.07,-.6);yaz(29.36);ekle(damga(),31.05,.12);sil(31.97);yaz(33.1)
sil(34.65,-.6)
for a,g in((35.1,.35),(35.9,.45),(36.7,.55)):ekle(kalp(),a,g)
vur(36.64,.5,40);sil(37.4);ekle(damga(),38.95,.28);ekle(damga(),40.85,.32);ekle(riser(1.2),41.05,.25);vur(42.2,.45,40)
sil(43.33)
for i in range(6):ekle(boom(.22,80,1.),43.8+i*.42,.2)
ekle(whoosh(.45,300,3200,.6),46.4,.3);vur(47.48,.55,42);yaz(48.3);vur(48.75,.55,38);sil(50.3,-.6)
for a,g in((50.45,.2),(51.4,.55),(52.2,.65),(52.8,.75)):ekle(kalp(),a,g)
ekle(riser(1.3),52.2,.25);ekle(damga(),53.5,.95);vur(53.5,.85,38);sil(54.23);yaz(55.4);sil(56.23,-.6);yaz(57.1);vur(60.4,.3);ekle(metal(1240,1.2),60.42,.1);ekle(whoosh(.45,300,3200,.6),61.0,.3);ekle(whoosh(.7,1400,160,.3,0,0),62.0,.3)
sil(62.77);ekle(damga(),64.55,.35);ekle(para(),66.88,.4);ekle(damga(),68.5,.5);vur(70.83,.5,40);sil(71.63,-.6);yaz(72.4);vur(73.08,.45);ekle(whoosh(.4,400,3500,.5,0,0),73.85,.28)
for i in range(9):ekle(tik(2300+(i%3)*140),74.36+i*.08,.12)
trb=yuk(R+'sfx/tribun.mp3')
def trib(t,d,g):
    b=np.concatenate([trb,trb[::-1]])[:int(d*SR)].copy();n=len(b);b*=np.minimum(1,np.minimum(np.arange(n)/(.15*SR),(n-np.arange(n))/(.8*SR)))[:,None];ekle(b/np.abs(b).max(),t,g)
trib(0,1.8,.3);trib(8.9,6,.25);trib(14.9,4.5,.25);trib(21.9,3.4,.2);trib(25.2,3.,.5);trib(32.,2.9,.35);trib(43.3,7,.3);trib(53.5,3,.5);trib(60.4,2.6,.18);trib(71.6,4,.25)
e=np.abs(V).max(1);w=int(.03*SR);e=np.convolve(e,np.ones(w)/w,'same');a=np.clip(e/.06,0,1);k=np.exp(-1/(.18*SR));o=np.clip(np.maximum(a,lfilter([1-k],[1,-k],a)),0,1)
M*=.09/np.sqrt((M[int(43*SR):int(50*SR)]**2).mean());M*=np.where(T<42.2,1.3,1.)[:,None]
mix=V+M*(1-.79*o[:,None])+S*.36*(1-.82*o[:,None]);son=o>.6;r=lambda x:20*np.log10(np.sqrt((x[son]**2).mean()));print('konusma-hepsi dB',round(r(V)-r(mix-V),1))
kot=[]
for q in KEL:
    i,j=int(q['s']*SR),int(q['e']*SR);z=lambda x:10*np.log10((x[i:j]**2).mean()+1e-9);kot.append((round(float(z(V)-z(mix-V)),1),q['w'],q['s']))
print(sorted(kot)[:12])
H='/tmp/kp/ham_mix.wav';wavfile.write(H,SR,(mix/max(1,np.abs(mix).max())).astype(np.float32));C='acompressor=threshold=-12dB:ratio=2:attack=8:release=120'
o_=subprocess.run(['ffmpeg','-hide_banner','-i',H,'-af',C+',ebur128','-f','null','-'],capture_output=True,text=True).stderr;vol=-13.8-float(o_.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i',H,'-af',C+f',volume={vol:.2f}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000','-ar',str(SR),'-c:a','pcm_s16le',R+'remotion/public/prens/miks.wav'],check=True)
