import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;D=76.5;N=int(SR*D);P='/home/claude/fanspor-insta/video/projeler/ronaldo-messi-36/';rng=np.random.default_rng(3)
def yuk(p,af=None):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
subprocess.run(['bash','/home/claude/fanspor-insta/video/ses_ton.sh',P+'ses.mp3','/home/claude/w/ses_ton_otuz.wav'],check=True);v=yuk('/home/claude/w/ses_ton_otuz.wav')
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
parca(0,75.2,0,1.05,.02,.8)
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

def fis(d=.5):return whoosh(d,900,4200,.7,rng.choice([-.9,.9]),0)
def gec(t,p=.6):ekle(whoosh(.5,250,4800,.6,p*1.5,-p*1.5),t-.25,.42)
def vur(t,g=.5,f=46):ekle(boom(1.3,f,1.),t,g)
def yaz(t,f=930):ekle(metal(f,.9),t,.11);ekle(boom(.5,58,.7),t,.26)
t={'ilk': 5.92, 'ron': 9.36, 'mes': 11.04, 'pen': 12.08, 'kac': 13.44, 'mac0': 14.2, 'roma': 15.73, 'sl': 17.12, 'kafa': 19.12, 'kupa': 20.36, 'yaz': 22.04, 'artik': 24.44, 'c11': 26.04, 'bukez': 28.04, 'r11': 29.12, 'hafta': 29.95, 'iki': 32.0, 'c12': 33.39, 'ikis': 34.96, 'm22': 36.6, 'nis': 38.05, 'son17': 39.76, 'frm': 41.04, 'ay': 43.41, 'ayn': 44.88, 'y20': 46.72, 'bos': 49.28, 'top': 50.8, 'yine': 52.77, 'atti': 53.68, 'hem': 54.61, 'tal': 55.76, 'm16': 57.04, 'r11k': 58.12, 'gol': 59.95, 'yil': 62.12, 'bir': 63.04, 'mon': 64.64, 'soz': 67.88, 'ben': 69.12, 'bel': 69.92, 'buy': 71.32, 'sen': 72.28, 'kaz': 73.16, 'yz': 74.16, 'SURE': 76.5}
def sil(x,p=.6):ekle(whoosh(.7,200,3600,.62,p*1.5,-p*1.5),x-.05,.26);ekle(metal(1560,.8),x+.35,.03,-p)
def yum(x,g=.3):ekle(boom(1.5,44,.35),x,g)
def raylar(x,n):
    for i in range(min(n,12)):ekle(tik(1500+i*70),x+.8*(i/12)**.8,.06)
yum(0,.4);yum(3.68,.4);yaz(4.03,700)
for i,k in enumerate(('ilk','roma','yaz','c12','nis','y20','tal','sen')):sil(t[k]-.35,.6 if i%2 else -.6)
for k,n in(('ilk',1),('sl',2),('bukez',6),('hafta',1),('ikis',10),('son17',12),('ay',1),('y20',3)):raylar(t[k],n)
yum(t['pen']+1.05,.35);yum(t['kac'],.4);yaz(t['mac0']+.2,520)
yum(t['kafa']+.1,.45);yaz(t['kupa'],640);yaz(t['artik'],560)
yum(t['r11'],.45);yum(t['iki'],.4);yaz(t['m22']+.1,600);yum(t['m22']+.1,.3)
yaz(t['son17'],560);yum(t['frm'],.45);yum(t['ayn'],.45)
yum(t['atti'],.5);yum(t['hem'],.4)
for k in('m16','r11k'):yaz(t[k]+.2,620)
yaz(t['gol']+.45,620);yaz(t['gol']+1.05,720);yum(t['bir']+.45,.5)
yaz(t['ben'],520);yaz(t['kaz'],600);yum(t['kaz']+.1,.35);ekle(whoosh(.4,400,3500,.5,0,0),t['yz']-.1,.2)
for i in range(7):ekle(tik(2300+(i%3)*140),t['yz']+.36+i*.08,.1)
trb=yuk('/home/claude/fanspor-insta/video/sfx/tribun.mp3')
for t,g in((0,.4),(19.12,.4),(29.12,.45),(32.0,.45),(41.04,.5),(44.88,.45)):
    b=trb.copy();n=len(b);b*=np.minimum(1,np.minimum(np.arange(n)/(.12*SR),(n-np.arange(n))/(1.2*SR)))[:,None];ekle(b,t,g*.25/np.abs(b).max())
# konuşma altında kısma (sidechain)
e=np.abs(V).max(1);w=int(.03*SR);e=np.convolve(e,np.ones(w)/w,'same');a=np.clip(e/.06,0,1);k=np.exp(-1/(.18*SR));o=np.zeros(N);c=0.
from scipy.signal import lfilter
o=np.maximum(a,lfilter([1-k],[1,-k],a));duck=1-.66*np.clip(o,0,1)[:,None]
M*=.21/np.sqrt((M[int(1*SR):int(5*SR)]**2).mean())*.12
mix=V+M*duck+S*.34*(1-.62*np.clip(o,0,1)[:,None])
son=o>.6
r=lambda x:20*np.log10(np.sqrt((x[son]**2).mean()))
print('konusma-yatak dB',round(r(V)-r(M*duck),1),'konusma-(muzik+sfx)',round(r(V)-r(mix-V),1))
wavfile.write('/home/claude/w/ham.wav',SR,(mix/max(1,np.abs(mix).max())).astype(np.float32))
o_=subprocess.run(['ffmpeg','-hide_banner','-i','/home/claude/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,ebur128','-f','null','-'],capture_output=True,text=True).stderr
vol=-13.8-float(o_.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/w/ham.wav','-af','acompressor=threshold=-12dB:ratio=2:attack=8:release=120,volume=VOLdB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000'.replace('VOL',f'{vol:.2f}'),'-ar',str(SR),'-c:a','pcm_s16le','/home/claude/fanspor-insta/video/remotion/public/otuz/miks.wav'],check=True)

import json
B=M*duck;ys=mix-V;kot=[]
for w in json.load(open(P+'zamanlama.json'))['kelimeler']:
    i,j=int(w['s']*SR),int(w['e']*SR);q=lambda x:20*np.log10(np.sqrt(np.sort((x[i:i+(j-i)//960*960]**2).reshape(-1,960,2).mean((1,2)))[-max(2,(j-i)//2880):].mean())+1e-9);kot.append((round(q(V),0),round(q(V)-q(B),1),round(q(V)-q(ys),1),w['w']))
print([tuple(map(str,z)) for z in sorted(kot,key=lambda z:z[2])[:12]]);print(sorted(float(z[1]) for z in kot)[:6])
