"""Ali Dia: Yunus'un anlatımı + müzik kurgusu + kareye bağlı efektler."""
import numpy as np,subprocess,json
from scipy.signal import butter,sosfilt,lfilter
from scipy.io import wavfile
R='/home/claude/fanspor-insta/video/';P=R+'projeler/ali-dia/';SES='/tmp/d/s/ses3.wav'
HAR=json.load(open(R+'remotion/src/dia_harita.json'));Z=lambda t:float(np.interp(t,HAR['e'],HAR['y']))  # kurgu zamani -> yayin zamani
SR=48000;D=HAR['sure'];N=int(SR*D);rng=np.random.default_rng(3);T=np.arange(N)/SR
def yuk(p,af=None):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
v=yuk(SES);V=np.zeros((N,2),np.float32);V[:min(N,len(v))]=v[:N]
# kelime seviyelerini esitle
KEL=json.load(open(R+'remotion/src/dia_kelimeler.json'));gp=[(0,0.)]
for w in KEL:
    i,j=int(w['s']*SR),int(w['e']*SR);x=V[i:j].mean(1);x=x[:len(x)//480*480].reshape(-1,480)
    if len(x)<4:continue
    fr=(x**2).mean(1);l=10*np.log10(np.sort(fr)[-max(4,len(fr)//3):].mean()+1e-9);g=float(np.clip((-15.5-l)*.6,-3,5));gp+=[(w['s']+.01,g),(w['e']-.01,g)]
xs,ys=zip(*sorted(gp));V*=(10**(np.interp(T,xs,ys)/20))[:,None].astype(np.float32)
# muzik: 100 bpm, olcu 2.4 sn; patlama (28.8) tam oyuncu degisikligine (37.17) oturur
m=yuk(P+'muzik.mp3');M=np.zeros((N,2),np.float32)
def koy(a,b,t,gir=.012,cik=.03,g=1.):
    x=m[int(a*SR):int(b*SR)].copy();n=len(x);e=np.minimum(1,np.minimum(np.arange(n)/(gir*SR+1),(n-np.arange(n))/(cik*SR)))[:,None];i=int(t*SR);x=x[:N-i];M[i:i+len(x)]+=(x*e[:len(x)]*g).astype(np.float32)
X=Z(33.52);DR=Z(37.17);koy(0,26.4,0);koy(14.4,14.4+X-26.4,26.4,cik=.12);koy(28.79,28.79+Z(46.8)-DR,DR,gir=.004,cik=.25);koy(50.39,50.39+min(1.81,D-Z(50.76)),Z(50.76),gir=.004,cik=.12)
S=np.zeros((N,2),np.float32)
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x,axis=0)
def ekle(x,t,g,pan=0):
    i=int(Z(t)*SR);x=x[:max(0,N-i)]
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

def kagit(d=.12):
    n=int(d*SR);t=np.arange(n)/SR;x=bp(rng.normal(0,1,n),700,6000)*np.exp(-t*45);return x/np.abs(x).max()
def damga():
    x=boom(.5,70,1.4);k=int(.03*SR);x[:k]+=bp(rng.normal(0,1,k),300,5000)*1.5;return x/np.abs(x).max()
def zil(d):
    n=int(d*SR);t=np.arange(n)/SR;vur=(t*22)%1;e=np.exp(-vur*3.2);x=0
    for f,a in((1040,1),(1310,.9),(2630,.45),(3270,.4),(5200,.2)):x=x+a*np.sin(2*np.pi*f*t+rng.uniform(0,6))
    x=x*(.35+.65*e)+.15*bp(rng.normal(0,1,n),2000,7000)*e;x*=np.minimum(1,np.minimum(t/.006,(d-t)/.05));tail=int(.5*SR);y=np.zeros(n+tail);y[:n]=x;y[n:]+=.35*sum(a*np.sin(2*np.pi*f*np.arange(tail)/SR) for f,a in((1040,1),(1310,.9)))*np.exp(-np.arange(tail)/SR*11);return y/np.abs(y).max()
def ton(d,f=425):
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t/.01,(d-t)/.01))
def kalp():
    a=boom(.35,46,.1);x=np.zeros(int(.6*SR));x[:len(a)]+=a;k=int(.2*SR);x[k:k+len(a)]+=a*.6;return x
def bip(f):
    t=np.arange(int(.13*SR))/SR;x=np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t);return x*np.minimum(1,np.minimum(t/.004,(.13-t)/.03))/1.4
W=whoosh
ekle(boom(1.6,44,.3),0,.3);ekle(W(.55,200,5000,.85,0,0),1.98,.5);ekle(boom(1.2,40,.7),2.44,.45)
ekle(damga(),3.43,.3)
ekle(boom(1.,50,.9),4.68,.42);ekle(W(.65,250,6000,.8,-.4,.4),5.65,.5);ekle(boom(.8,52,.6),6.2,.28)
ekle(bp(rng.normal(0,1,int(.9*SR)),150,1400)*np.sin(np.linspace(0,np.pi,int(.9*SR)))**1.4*.35,7.58,.6,-.2);ekle(W(.8,150,1800,.5,-.9,.9),7.6,.6)
ekle(damga(),10.8,.45);ekle(metal(240,.6),10.8,.1)
ekle(zil(Z(12.5)-Z(12.02)),12.02,.55);ekle(zil(Z(13.36)-Z(12.72)),12.72,.55)
ekle(kagit(.09),13.42,.6);ekle(metal(520,.25),13.44,.12);ekle(W(.4,300,1800,.4),13.42,.22);ekle(W(.42,200,3500,.9),14.8,.5)
ekle(boom(1.3,46,.8),15.2,.42)
for i in range(7):ekle(metal(1500*2**([0,2,4,7,9,12,16][i]/12),.5),15.3+i*.055,.07,(i-3)/4)
ekle(W(.45,250,6000,.9),16.6,.5);ekle(boom(.8,55,.6),17.0,.3);ekle(damga(),17.76,.28)
ekle(W(.45,250,3200,.6,-.6,.6),18.12,.42);ekle(boom(.8,52,.9),18.36,.32);ekle(W(.5,180,2000,.5),18.95,.26);ekle(W(.36,400,5000,.55,.9,-.9),20.18,.45)
ekle(damga(),21.75,.3);ekle(damga(),22.08,.3)
ekle(W(.35,300,4000,.7),22.92,.42);ekle(damga(),23.22,.5);ekle(kagit(.2),23.2,.4)
for i in range(6):ekle(kagit(.09),23.62+i*.06,.16,(i%3-1)*.4)
ekle(W(.5,200,2600,.5),24.6,.36);ekle(kagit(.2),24.95,.3)
# yagmur + gok gurultusu
YS=Z(29.65)-Z(26.15);n=int(YS*SR);y=np.stack([bp(rng.normal(0,1,n),500,9000) for _ in(0,1)],1);u=np.arange(n)/SR;y*=np.minimum(1,np.minimum(u/.5,(YS-u)/.35))[:,None];ekle(y/np.abs(y).max(),26.15,.42)
g=np.cumsum(rng.normal(0,1,int(1.8*SR)));g=bp(g,28,170);t=np.arange(len(g))/SR;g*=np.minimum(1,t/.05)*np.exp(-t*2.2);ekle(g/np.abs(g).max(),26.4,.5)
ekle(damga(),27.22,.5);ekle(boom(1.2,42,.9),27.24,.4)
ekle(boom(1.6,36,.5),28.05,.42);ekle(W(.45,250,5500,.6,-.9,.9),29.35,.48)
for i in range(32):ekle(tik(1700+i*25),30.55+.6*(i/32)**.9,.07,(i%5-2)/3)
ekle(boom(.8,54,.9),31.15,.4);ekle(W(.45,300,5000,.5,.9,-.9),31.66,.45)
for i in range(4):ekle(metal(1300*2**(i*4/12),.5),31.98+i*.06,.07)
ekle(damga(),33.5,.65);x=W(1.0,3500,90,.12,0,0);ekle(x,33.45,.5);ekle(boom(2.4,34,.3),33.5,.5)
# sessizlik: alcak drone + kalp
DS=DR-Z(33.67);t=np.arange(int(DS*SR))/SR;dr=(np.sin(2*np.pi*41*t)+.6*np.sin(2*np.pi*61.5*t+np.sin(t*2)))*np.minimum(1,np.minimum(t/.8,(DS-t)/.05));ekle(dr/1.6,33.67,.16)
for a,gg in((34.55,.4),(35.45,.5),(36.3,.75),(36.75,.9)):ekle(kalp(),a,gg)
ekle(riser(DR-Z(36.32)),36.32,.42)
ekle(boom(2.2,42,1.3),37.17,.9);ekle(bip(1180),37.2,.2);ekle(bip(1570),37.33,.2);ekle(W(.4,250,3000,.5),37.72,.35);ekle(W(.4,400,5000,.55,.9,-.9),38.42,.45)
ekle(damga(),39.33,.25)
for i in range(9):ekle(metal(1250*2**([0,4,7,12,16,19,24,19,24][i]/12),.5),40.84+i*.05,.085,(i-4)/5)
ekle(W(.5,200,2500,.4),40.72,.35);ekle(boom(.7,58,.7),41.05,.28);ekle(W(.4,2500,250,.5),43.5,.35)
for i in range(53):ekle(tik(1500+i*22),44.0+.95*(i/53)**.9,.065,(i%5-2)/3)
ekle(boom(1.,50,1.),44.95,.45);ekle(bip(620),46.0,.28);ekle(bip(440),46.15,.28);ekle(damga(),46.02,.5)
ekle(boom(1.8,38,.5),47.1,.45)
for a in(47.12,47.52,47.92):ekle(ton(.22),a,.1)
ekle(damga(),48.45,.65);ekle(W(.4,2500,150,.3),48.55,.3)
t=np.arange(int(1.9*SR))/SR;ekle(np.sin(2*np.pi*43*t)*np.minimum(1,np.minimum(t/.2,(1.9-t)/.1)),48.9,.16)
for a in(49.0,49.6,50.2):ekle(tik(2300),a,.16);ekle(tik(1700),a+.3,.13)
ekle(boom(1.2,44,.7),49.12,.4);ekle(riser(.55),50.21,.3);ekle(boom(1.5,46,1.1),50.77,.6)
trb=yuk(R+'sfx/tribun.mp3')
def trib(t,d,g):
    b=np.concatenate([trb,trb[::-1]])[:int(d*SR)].copy();n=len(b);b*=np.minimum(1,np.minimum(np.arange(n)/(.12*SR),(n-np.arange(n))/(.5*SR)))[:,None];ekle(b/np.abs(b).max(),t,g)
trib(0,2.5,.3);trib(8.0,3.9,.16);trib(29.55,4.0,.3);trib(37.17,1.7,.5);trib(43.8,3.2,.22);trib(50.76,1.74,.4)
# konusma altinda kisma
e=np.abs(V).max(1);w=int(.03*SR);e=np.convolve(e,np.ones(w)/w,'same');a=np.clip(e/.06,0,1);k=np.exp(-1/(.16*SR));o=np.clip(np.maximum(a,lfilter([1-k],[1,-k],a)),0,1)
M*=.098/np.sqrt((M[int(Z(38)*SR):int(Z(46)*SR)]**2).mean())
on=np.where((T<Z(33.6)),1.35,1.)[:,None];M*=on  # patlama oncesi bolum daha kisik kaydedilmis
duckM=1-.72*o[:,None];duckS=1-.68*o[:,None]
mix=V+M*duckM+S*.38*duckS
son=o>.6;r=lambda x:20*np.log10(np.sqrt((x[son]**2).mean()));print('konusma-muzik dB',round(r(V)-r(M*duckM),1),'konusma-hepsi',round(r(V)-r(mix-V),1))
kot=[]
for w in KEL:
    i,j=int(w['s']*SR),int(w['e']*SR);q=lambda x:10*np.log10((x[i:j]**2).mean()+1e-9);kot.append((round(float(q(V)-q(mix-V)),1),w['w'],w['s']))
print(sorted(kot)[:14])
H='/tmp/d/s/miks_ham.wav';wavfile.write(H,SR,(mix/max(1,np.abs(mix).max())).astype(np.float32))
C='acompressor=threshold=-12dB:ratio=2:attack=8:release=120'
o_=subprocess.run(['ffmpeg','-hide_banner','-i',H,'-af',C+',ebur128','-f','null','-'],capture_output=True,text=True).stderr;vol=-13.8-float(o_.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i',H,'-af',C+f',volume={vol:.2f}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000','-ar',str(SR),'-c:a','pcm_s16le',R+'remotion/public/dia/miks.wav'],check=True)
