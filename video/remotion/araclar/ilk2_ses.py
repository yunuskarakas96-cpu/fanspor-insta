"""2. dakikanın sesi: ilk_ses.py ile aynı zincir."""
import json,numpy as np,subprocess
from scipy.io import wavfile
src=open('/tmp/claude-0/duello/ses.py').read().replace('D=83;','D=58;');exec(src[:src.index('# --- anlatım')].replace("if len(sys.argv)>1:","if 0:"))
R='/home/claude/fanspor-insta/video/projeler/';y_=lambda d,a:yuk(R+f'{d}/ses/{a}.mp3');SURE=56.7
AL=nz(y_('duello-k1','alt'));DL=nz(y_('duello-m1','dalga'))[int(3*SR):];KL=nz(y_('duello-m1','kalem'));RG=nz(yuk(R+'duello-uzun/ses/ugultu.mp3'));b=nz(S['darbe'])
AF="highpass=f=75,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=2:attack=15:release=250"
Z=json.load(open('/home/claude/fanspor-insta/video/remotion/src/film_zaman.json'))['1'];V=np.zeros((N+8*SR,2));VT=[]
for n_,l_ in enumerate(Z['l'],1):
    x=yuk(f'/tmp/claude-0/duello/satir/1_{n_}.wav',AF);h=480;w=np.sort((x[:len(x)//h*h].reshape(-1,h,2)**2).mean((1,2)));l=10*np.log10(w[-max(5,len(w)//3):].mean());koy(x*10**((-17-l)/20),l_['t'],1,V);VT.append((l_['t'],l_['t']+len(x)/SR))
V=yanki(V[:N],.03)[:N]
def e(x,t,g,sure=None,gir=.002,cik=.2,yk=0):
    x=x if sure is None else x[:int(sure*SR)];x=fade(x,gir,cik);koy(yanki(x,yk) if yk else x,t,g)
e(lp(DL,900),0,.5,4.3,1.2,.2);e(DL,4.1,1.0,1.7,.03,.25);e(lp(DL,700),5.6,.35,4,.1,1.5);e(DL,9.95,.45,2.3,.2,.3)
e(AL,2.2,.3);e(b,5.65,.25);e(AL,12.15,.45);e(b,15.1,.18);e(lp(RG,1800),15.1,.2,4.3,.3,.4)
k=np.concatenate([fade(KL[:int(3.4*SR)],.03,.05)]*2);e(k,31.9,.8,5.1,.05,.1);e(b,31.5,.25);e(b,37.35,.2);e(fade(KL[:int(1.5*SR)],.02,.1),39.15,.35,1.5);e(AL,39.15,.55)
e(DL,46.9,.55,3.6,.4,.6);e(AL,47.27,.4);e(AL,49.0,.4);e(b,50.55,.5);e(AL,50.55,.7)
M=np.zeros((N+8*SR,2));m1=y_('duello-m1','muzik');par=lambda m,a_,z,t,g,x,y:koy(fade(m[int(a_*SR):int(z*SR)],x,y),t,g,M)
par(m1,0,12.6,0,1.0,1.0,.5);par(m1,12.6,31.6,15.0,.95,.8,.6);par(m1,31.6,41.0,31.4,.75,.8,.8);par(m1,50.0,57.0,41.4,1.05,.6,.8);par(m1,57.0,66.5,47.4,1.35,.8,2)
env=lambda p:np.interp(np.arange(len(M))/SR,*zip(*p))[:,None]
M*=env([(0,1),(11.9,1),(12.15,.12),(14.6,.12),(15.2,1),(31.3,1),(31.8,.55),(37.3,.6),(39.0,.45),(39.2,.9),(46.6,1),(50.4,1.1),(50.6,1.35),(58,1.35)])
ab=np.clip(np.convolve(np.abs(V).max(1),np.ones(1440)/1440,'same')/.04,0,1);c=np.exp(-1/(.28*SR));o=np.clip(np.maximum(ab,lfilter([1-c],[1,-c],ab)),0,1)[:,None]
Y=M[:N]*.55*(1-.5*o)+F[:N]*.55*(1-.45*o);gd=np.zeros(N//480+1)
for a_,z in VT:
    u,v=int(a_*SR),int(z*SR);d=20*np.log10(np.sqrt((V[u:v]**2).mean())/(np.sqrt((Y[u:v]**2).mean())+1e-9));gd[max(0,u//480-10):v//480+8]=min(0,max(-11,d-9));print(round(a_,1),round(d,1),end=' | ')
gd=np.convolve(gd,np.hanning(34)/np.hanning(34).sum(),'same');Y*=(10**(np.interp(np.arange(N),np.arange(len(gd))*480,gd)/20))[:,None]
X=(V+Y)[:int(SURE*24)*SR//24];X=fade(X,.02,.8);wavfile.write('/tmp/claude-0/yunus/ham2.wav',SR,X.astype(np.float32))
r=20*np.log10(np.sqrt((X[:len(X)//SR*SR].reshape(-1,SR,2)**2).mean((1,2)))+1e-6);print('\nseviye',r.round().astype(int).tolist())
