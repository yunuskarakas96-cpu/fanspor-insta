"""İlk dakikanın sesi: Yunus'un kaydı + müzik + efekt. Sessizlik ile patlama arasında gerçek fark."""
import json,numpy as np,subprocess
from scipy.io import wavfile
src=open('/tmp/claude-0/duello/ses.py').read().replace('D=83;','D=72;');exec(src[:src.index('# --- anlatım')].replace("if len(sys.argv)>1:","if 0:"))
R='/home/claude/fanspor-insta/video/projeler/';n1=lambda d,a:nz(yuk(R+f'{d}/ses/{a}.mp3'))
K1=yuk(R+'duello-k1/ses/muzik.mp3');K2=yuk(R+'duello-k2/ses/muzik.mp3');TR,PA,HA,AL,YU=[n1('duello-k1',a) for a in('tribun','patla','hayir','alt','yuksel')];VU,DB,RO=[n1('duello-k2',a) for a in('vurus','darbe2','rol')];AG=n1('duello-m1','ag')
SURE=71.5
# --- ses
_,q=wavfile.read('/tmp/claude-0/yunus/ses.wav');q=q.astype(float);h=240;en=20*np.log10(np.sqrt((q[:len(q)//h*h].reshape(-1,h)**2).mean(1))+1e-9);L=json.load(open('/tmp/claude-0/yunus/satir.json'))
YER=[1.95,3.95,5.75,8.7,9.9,11.35,13.45,18.95,20.7,22.85,26.0,27.55,29.3,31.04,33.95,36.02,36.95,40.75,42.3,48.35,49.2,50.15,55.55,66.05]
V=np.zeros((N+8*SR,2));VT=[]
for (a,b),t in zip(L,YER):
    i=int(a*200);k=0
    while k<50 and en[i-k]>-46 and (en[i-k-1]<en[i-k]+3 or en[i-k]>-34):k+=1
    a2=a-k*.005;j=int(b*200);k=0
    while k<44 and en[j+k]>-50:k+=1
    b2=b+k*.005;x=q[int(a2*SR):int(b2*SR)].copy();f=int(.008*SR);x[:f]*=np.linspace(0,1,f);f=int(.05*SR);x[-f:]*=np.linspace(1,0,f)
    koy(np.stack([x,x],1),t-(a-a2),1,V);VT.append((t-(a-a2),t+b2-a));print(round(t-(a-a2),2),round(t+b2-a,2),'pay',round(a-a2,2),round(b2-b,2))
a=np.abs(V).max(1)>.02;V*=10**(-17/20)/np.sqrt((V[a]**2).mean());V=yanki(V[:N],.03)[:N]
# --- efekt
b=nz(S['darbe']);k=nz(S['kalp']);sh=nz(S['deklansor'])
TT=np.concatenate([TR[int(1*SR):int(6.5*SR)],TR[int(1*SR):int(6.5*SR)][::-1]]*4)
def e(x,t,g,sure=None,gir=.002,cik=.2,yk=0):
    x=x if sure is None else x[:int(sure*SR)];x=fade(x,gir,cik);koy(yanki(x,yk) if yk else x,t,g)
e(TT,0,.26,17.5,1.4,.03);e(AL,5.28,.4);e(AL,11.0,.22)
kk=np.concatenate([k]*5);e(kk,13.3,.75,4.12,.4,.02);e(VU,17.43,1.0,yk=.25);e(b,17.45,.45);e(HA,18.0,.5,4,.05,1.5,.25)
for i in range(7):e(b,26+i*.33,.22+.03*i,.5,.001,.3);e(sh[int(i*.2*SR):],26+i*.33,.3,.2,.003,.08)
e(AL,28.3,.5);e(lp(TT,2600),28.3,.24,4.12,.1,.02)
DAR=32.44;e(DB,DAR-.02,1.0,yk=.3);e(AL,DAR,.75);t_=np.arange(int(5*SR))/SR;c1=np.sin(2*np.pi*3150*t_)*np.exp(-t_*.9)*np.minimum(1,t_/.05);e(np.stack([c1,c1*.8],1),DAR+.05,.06,4.5,.01,1);e(lp(TT,300),32.5,.55,7.3,.4,.5)
e(kk,39.9,.85,2.1,.05,.02);e(lp(TT,900),40.0,.3,2.0,.5,.02);e(VU,42.42,1.0,yk=.2);e(YU,42.05,.42,2.32,.4,.02)
G=44.42;e(AG,G-.03,.9);e(AL,G,.7);e(PA,G,1.0,3.2,.01,.22);e(lp(PA,420)[int(1*SR):],47.55,.16,4.6,.05,2.5)
C=52.55;e(AL,C,.95);e(PA,C,.42,7,.01,3.5);e(nz(S['kumas']),C-.35,.5,yk=.2)
for t in(57.75,58.5,59.2,59.85,60.45,61.05,61.55,62.0,62.5,64.05):e(b,t,.38,.5,.001,.3);e(sh[int((t%1)*2*SR):],t,.2,.2,.003,.08)
e(AL,65.55,.6)
# --- müzik
M=np.zeros((N+8*SR,2))
def par(m,a_,z,t,g,x,y):koy(fade(m[int(a_*SR):int(z*SR)],x,y),t,g,M)
par(K1,5.85,9.2,5.15,1.2,.05,.9);par(K1,32.6,42.05,8.0,1.25,.8,.015)
par(K2,2.0,24.02,22.39,1.9,1.2,.015)
par(K2,23.72,45,52.47,1.15,.03,1.5)
def env(p):x,y=zip(*p);return np.interp(np.arange(len(M))/SR,x,y)[:,None]
M*=env([(0,1),(32.3,1),(32.5,.8),(33.2,.65),(39.9,.75),(44,.9),(65.6,1),(67.4,1),(67.6,.45),(72,.45)])
ab=np.clip(np.convolve(np.abs(V).max(1),np.ones(1440)/1440,'same')/.04,0,1);c=np.exp(-1/(.28*SR));o=np.clip(np.maximum(ab,lfilter([1-c],[1,-c],ab)),0,1)[:,None]
Y=M[:N]*.55*(1-.55*o)+F[:N]*.55*(1-.5*o);gd=np.zeros(N//480+1)
for a_,z in VT:
    u,v=int(a_*SR),int(z*SR);d=20*np.log10(np.sqrt((V[u:v]**2).mean())/(np.sqrt((Y[u:v]**2).mean())+1e-9));gd[max(0,u//480-10):v//480+8]=min(0,max(-11,d-9));print(round(a_,1),round(d,1),end=' | ')
gd=np.convolve(gd,np.hanning(34)/np.hanning(34).sum(),'same');Y*=(10**(np.interp(np.arange(N),np.arange(len(gd))*480,gd)/20))[:,None]
X=(V+Y)[:int(SURE*SR)];X=fade(X,.02,.8);wavfile.write('/tmp/claude-0/yunus/ham.wav',SR,(X/np.abs(X).max()).astype(np.float32))
r=20*np.log10(np.sqrt((X[:len(X)//SR*SR].reshape(-1,SR,2)**2).mean((1,2)))+1e-6);print('\nseviye',r.round().astype(int).tolist())
z=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/claude-0/yunus/ham.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-15-float(z.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/claude-0/yunus/ham.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:level=0:attack=4:release=90,aresample=48000','-c:a','pcm_s16le','/tmp/claude-0/yunus/miks.wav'],check=True)
z=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/claude-0/yunus/miks.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;print(g,z[z.rfind('Integrated'):][:260])
