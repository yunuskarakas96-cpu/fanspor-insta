"""İlk dakikanın sesi: Yunus'un kaydı + müzik + efekt. Sessizlik ile patlama arasında gerçek fark."""
import json,numpy as np,subprocess
from scipy.io import wavfile
src=open('/tmp/claude-0/duello/ses.py').read().replace('D=85;','D=85;');exec(src[:src.index('# --- anlatım')].replace("if len(sys.argv)>1:","if 0:"))
R='/home/claude/fanspor-insta/video/projeler/';n1=lambda d,a:nz(yuk(R+f'{d}/ses/{a}.mp3'))
K1=yuk(R+'duello-k1/ses/muzik.mp3');K2=yuk(R+'duello-k2/ses/muzik.mp3');TR,PA,HA,AL,YU=[n1('duello-k1',a) for a in('tribun','patla','hayir','alt','yuksel')];VU,DB,RO=[n1('duello-k2',a) for a in('vurus','darbe2','rol')];AG=n1('duello-m1','ag')
SURE=83.25;SH=lambda t:t+1.25 if t>=20 else t
# --- ses
YER=[1.95,5.4,(9.05,'0_3y'),(11.0,'0_4y'),12.65,18.95,20.7,22.9,26.0,27.35,29.3,31.05,33.3,37.0,38.3,40.95,43.15,44.7,53.35,55.3,(60.7,'6_3'),63.6,70.65,73.5,76.45]
AF="highpass=f=75,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=2:attack=15:release=250"
V=np.zeros((N+8*SR,2));VT=[]
n0=0
for t in YER:
    ad_=None
    if type(t) is tuple:t,ad_=t
    if ad_!='6_3':n0+=1
    ad_=ad_ or f'0_{n0}';n_=ad_;t=SH(t)
    x=yuk(f'/tmp/claude-0/duello/satir/{ad_}.wav',AF);h=480;w=np.sort((x[:len(x)//h*h].reshape(-1,h,2)**2).mean((1,2)));l=10*np.log10(w[-max(5,len(w)//3):].mean());koy(x*10**((-17-l)/20),t,1,V);VT.append((t,t+len(x)/SR));print(n_,t,round(t+len(x)/SR,2),end=' | ')
a=np.abs(V).max(1)>.02;V*=10**(-17/20)/np.sqrt((V[a]**2).mean());V=yanki(V[:N],.03)[:N]
# --- efekt
b=nz(S['darbe']);k=nz(S['kalp']);sh=nz(S['deklansor'])
TT=np.concatenate([TR[int(1*SR):int(6.5*SR)],TR[int(1*SR):int(6.5*SR)][::-1]]*4)
def e(x,t,g,sure=None,gir=.002,cik=.2,yk=0):
    x=x if sure is None else x[:int(sure*SR)];x=fade(x,gir,cik);koy(yanki(x,yk) if yk else x,SH(t),g)
e(TT,0,.26,17.5,1.4,.03);e(AL,5.28,.4);e(AL,12.36,.3)
kk=np.concatenate([k]*5);e(kk,13.3,.75,4.12,.4,.02);e(VU,17.43,1.0,yk=.25);e(b,17.45,.45);e(HA,17.95,.5,4,.05,1.5,.25)
for i in range(7):e(b,26+i*.33,.22+.03*i,.5,.001,.3);e(sh[int(i*.2*SR):],26+i*.33,.3,.2,.003,.08)
e(AL,28.3,.5);e(lp(TT,2600),28.3,.24,4.12,.1,.02)
DAR=32.44;e(DB,DAR-.02,1.0,yk=.3);e(AL,DAR,.75);t_=np.arange(int(5*SR))/SR;c1=np.sin(2*np.pi*3150*t_)*np.exp(-t_*.9)*np.minimum(1,t_/.05);e(np.stack([c1,c1*.8],1),DAR+.05,.06,4.5,.01,1);e(lp(TT,300),32.5,.5,9.6,.4,.5)
e(kk,42.3,.85,2.05,.05,.02);e(lp(TT,3500),44.3,.36,4.35,.05,.03);e(lp(TT,500),48.6,.5,1.8,.1,.02);e(VU,48.72,1.0,yk=.3);e(YU,47.95,.42,2.45,.4,.02);e(kk,48.8,.6,1.55,.05,.02)
G=50.41;e(AG,G-.03,.9);e(AL,G,.7);e(PA,G,1.0,3.0,.01,.22);e(lp(PA,420)[int(1*SR):],53.2,.16,4.2,.05,2.2)
C=57.55;e(AL,C,.95);e(PA,C,.42,7,.01,3.5);e(nz(S['kumas']),C-.35,.5,yk=.2)
for t in(65.8,66.55,67.25,67.9,68.5,69.1,69.6,70.05,70.55,73.1):e(b,t,.38,.5,.001,.3);e(sh[int((t%1)*2*SR):],t,.2,.2,.003,.08)
e(AL,75.75,.6)
# --- müzik
M=np.zeros((N+8*SR,2))
def par(m,a_,z,t,g,x,y):koy(fade(m[int(a_*SR):int(z*SR)],x,y),SH(t),g,M)
par(K1,5.85,9.2,5.15,1.2,.05,.9);par(K1,32.6,42.05,8.0,1.25,.8,.015)
par(K2,2.0,18.03,22.39,1.9,1.2,.03);par(K2,15.0,18.03,38.39,1.9,.03,.03);par(K2,15.0,24.02,41.39,1.9,.03,.015)
par(K2,23.72,29.75,57.47,1.15,.03,.03);par(K2,26.72,45,63.47,1.15,.03,1.5)
def env(p):x,y=zip(*p);return np.interp(np.arange(len(M))/SR,x,y)[:,None]
M*=env([(SH(a_),b_) for a_,b_ in [(0,1),(32.3,1),(32.5,.8),(33.2,.65),(42.3,.75),(48.5,.9),(48.75,.45),(50.3,.95),(83,1)]])
ab=np.clip(np.convolve(np.abs(V).max(1),np.ones(1440)/1440,'same')/.04,0,1);c=np.exp(-1/(.28*SR));o=np.clip(np.maximum(ab,lfilter([1-c],[1,-c],ab)),0,1)[:,None]
Y=M[:N]*.55*(1-.55*o)+F[:N]*.55*(1-.5*o);gd=np.zeros(N//480+1)
for a_,z in VT:
    u,v=int(a_*SR),int(z*SR);d=20*np.log10(np.sqrt((V[u:v]**2).mean())/(np.sqrt((Y[u:v]**2).mean())+1e-9));gd[max(0,u//480-10):v//480+8]=min(0,max(-11,d-9));print(round(a_,1),round(d,1),end=' | ')
gd=np.convolve(gd,np.hanning(34)/np.hanning(34).sum(),'same');Y*=(10**(np.interp(np.arange(N),np.arange(len(gd))*480,gd)/20))[:,None]
X=(V+Y)[:int(SURE*SR)];X=fade(X,.02,.8);wavfile.write('/tmp/claude-0/yunus/ham1.wav',SR,X.astype(np.float32));wavfile.write('/tmp/claude-0/yunus/ham.wav',SR,(X/np.abs(X).max()).astype(np.float32))
r=20*np.log10(np.sqrt((X[:len(X)//SR*SR].reshape(-1,SR,2)**2).mean((1,2)))+1e-6);print('\nseviye',r.round().astype(int).tolist())
z=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/claude-0/yunus/ham.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-15-float(z.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/claude-0/yunus/ham.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:level=0:attack=4:release=90,aresample=48000','-c:a','pcm_s16le','/tmp/claude-0/yunus/miks.wav'],check=True)
z=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/claude-0/yunus/miks.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;print(g,z[z.rfind('Integrated'):][:260])
