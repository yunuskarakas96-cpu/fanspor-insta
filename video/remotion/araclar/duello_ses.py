import numpy as np,subprocess,sys
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
from scipy.io import wavfile
SR=48000;D=68;N=SR*D;P='/home/claude/fanspor-insta/video/projeler/duello-uzun/';rng=np.random.default_rng(5);T=np.arange(N)/SR
def yuk(p,af=None):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
S={n:yuk(P+f'ses/{n}.mp3') for n in('isik','ugultu','kalp','sut','ah','patlama','kumas','yagmur','darbe','nefes','duduk','deklansor','muzik')}
def rms(x,h=4800):return np.sqrt((x[:len(x)//h*h].reshape(-1,h,2)**2).mean((1,2)))
if len(sys.argv)>1:
    for k,x in S.items():
        r=rms(x,SR if k=='muzik' else 4800);print(k,round(len(x)/SR,1),'tepe',round(float(np.abs(x).max()),2),(r*100).round(0).astype(int).tolist()[:75])
    sys.exit()
def lp(x,f):return sosfilt(butter(2,f,fs=SR,output='sos'),x,axis=0)
def hp(x,f):return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x,axis=0)
n=int(2.8*SR);ir=rng.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR*2.3)[:,None];ir=lp(hp(ir,180),4200);ir/=np.sqrt((ir**2).sum(0))
def yanki(x,k):y=np.stack([fftconvolve(x[:,i],ir[:,i]) for i in(0,1)],1);y[:len(x)]*=1;o=y*k;o[:len(x)]+=x;return o
def fade(x,a,b):
    x=x.copy();n=len(x);x*=np.minimum(1,np.minimum(np.arange(n)/max(1,a*SR),(n-np.arange(n))/max(1,b*SR)))[:,None];return x
def nz(x):return x/np.abs(x).max()
F=np.zeros((N+8*SR,2));
def koy(x,t,g,H=None):
    H=F if H is None else H;i=int(t*SR);x=x[:len(H)-i];H[i:i+len(x)]+=x*g
# --- anlatım: sessizliklerle yeniden dizildi
A=[(0,2.95,2.4),(3.08,6.2,6.2),(6.36,7.8,9.7),(7.88,9.1,11.6),(9.09,12.98,14.0),(13.02,13.72,21.4),(13.88,15.35,24.6),(15.56,17.95,26.3),(18.28,19.25,29.7),(19.48,20.62,33.5),(20.76,21.75,34.9),(21.88,23.1,37.2),(23.16,25.55,38.9),(25.56,26.9,42.8),(26.9,29.0,45.4),(29.08,31.45,50.7),(31.64,34.2,53.8),(34.28,35.95,57.5),(36.04,38.55,60.6)]
v=yuk(P+'bolum00/ses.mp3',"highpass=f=75,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=2.2:attack=15:release=180")
V=np.zeros((N+8*SR,2))
for a,b,t in A:
    x=fade(v[int(a*SR):int(b*SR)],.012,.03);h=480;e=np.sort((x[:len(x)//h*h].reshape(-1,h,2)**2).mean((1,2)));l=10*np.log10(e[-max(5,len(e)//3):].mean());koy(x*10**(np.clip(-17-l,-6,9)/20),t,1,V)
V=yanki(V[:N],.045)[:N]
# --- efektler
u=lp(S['ugultu'],1500);u=np.concatenate([u,u[::-1]]);koy(fade(nz(u)[:int(13*SR)],2.5,1.5),.4,.20)
for t,g in((1.25,.5),(1.75,.4),(2.1,.36)):koy(yanki(nz(S['isik'])[:int(2.4*SR)],.5),t-.06,g)
koy(fade(nz(S['yagmur']),1,2),4,.05)
koy(fade(nz(u)[int(5*SR):int(11.4*SR)],.8,.02),13.2,.22)
k=nz(S['kalp']);koy(fade(np.concatenate([k,k])[:int(3.9*SR)],.5,.02),15.72,.8)
koy(fade(nz(S['nefes'])[int(2.4*SR):int(4*SR)],.15,.2),17.95,.16)
koy(yanki(nz(S['sut']),.35),19.6-.03,.95);b=nz(S['darbe']);koy(b,19.62,.34)
koy(fade(nz(lp(S['ah'],3800)),.05,2.2),20.0,.24)
koy(yanki(nz(S['duduk']),.6),23.9,.11);koy(b,24.62,.22)
sh=nz(S['deklansor'])
for i in range(9):
    t=30.9+i*.25;koy(fade(b[:int(.55*SR)],.001,.35),t-.02,.20+.028*i);koy(fade(sh[int(i*.2*SR):int((i*.2+.22)*SR)],.003,.08),t,.24)
koy(fade(nz(u)[:int(7.4*SR)],.8,.05),33.2,.15);koy(fade(np.concatenate([k,k])[:int(3.4*SR)],.4,.05),37.2,.42)
p=nz(S['patlama']);koy(fade(p[:int(2.0*SR)],.05,.10),40.68,.62)          # patlar, sonra bıçak gibi kesilir
koy(fade(lp(p,420)[int(1.5*SR):int(7.5*SR)],.05,3),42.7,.30)             # suyun altından tribün
koy(yanki(nz(S['kumas']),.2),42.75,.5);koy(b,47.5,.42)
koy(fade(p[int(1*SR):int(7*SR)],1.6,3),47.3,.2);koy(b,57.3,.12);koy(b,63.1,.6)
# --- müzik
M=np.zeros((N+8*SR,2));m=S['muzik'];exec(open('/tmp/claude-0/duello/muzik_plan.py').read())
def env(pts):x,y=zip(*pts);return np.interp(np.arange(len(M))/SR,x,y)[:,None]
M*=env(OTO)
# karışım
a=np.clip(np.convolve(np.abs(V).max(1),np.ones(1440)/1440,'same')/.04,0,1);kk=np.exp(-1/(.35*SR));o=np.clip(np.maximum(a,lfilter([1-kk],[1,-kk],a)),0,1)[:,None]
mm=M[:N];mm*=MG/np.sqrt((mm[int(46*SR):int(50*SR)]**2).mean())
Y=mm*(1-.66*o)+F[:N]*.55*(1-.62*o);X=V+Y;s=a>.6;r=lambda x:20*np.log10(np.sqrt((x[s]**2).mean()))
print('konusma-muzik',round(r(V)-r(mm*(1-.66*o)),1),'konusma-hepsi',round(r(V)-r(Y),1))
for a0,b0,t in A:
    i,j=int(t*SR),int((t+b0-a0)*SR);print(t,round(20*np.log10(np.sqrt((V[i:j]**2).mean())/np.sqrt((Y[i:j]**2).mean())),1),end=' | ')
X=fade(X,.02,.6);wavfile.write('ham.wav',SR,(X/max(1,np.abs(X).max())).astype(np.float32))
z=subprocess.run(['ffmpeg','-hide_banner','-i','ham.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-15-float(z.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','ham.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=4:release=90,aresample=48000','-c:a','pcm_s16le','miks.wav'],check=True);print('\nkazanc',round(g,1))
