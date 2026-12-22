import numpy as np,subprocess,sys
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
from scipy.io import wavfile
SR=48000;D=83;N=SR*D;P='/home/claude/fanspor-insta/video/projeler/duello-uzun/';rng=np.random.default_rng(5);T=np.arange(N)/SR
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
# --- anlatım: (dosya, bas, bit, film zamanı)
X=15.4
A=[('b',0,3.06,2.4),('b',3.08,6.2,6.3),('a',6.36,7.8,9.7),('a',7.88,9.1,11.6),('a',9.09,12.98,14.0),('a',13.02,13.72,22.4),('a',13.88,15.35,25.6),('a',15.56,17.95,27.3),('a',18.28,19.25,30.7),('a',19.48,20.62,34.5),('a',20.76,21.75,35.9),
('b',10.2,11.58,38.3),('b',11.64,15.05,40.0),('b',15.16,16.45,44.1),('b',16.46,19.14,45.8),('b',19.16,20.6,49.0),('a',21.88,23.1,51.8),('a',23.16,25.55,53.0),
('a',25.56,26.9,42.8+X),('a',26.9,29.0,45.4+X),('a',29.08,31.45,50.7+X),('a',31.64,34.2,53.8+X),('a',34.28,35.95,57.5+X),('a',36.04,38.55,60.6+X)]
AF="highpass=f=75,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=2.2:attack=15:release=180"
VK={'a':yuk(P+'bolum00/ses.mp3',AF),'b':yuk(P+'bolum00b/ses.mp3',AF)}
V=np.zeros((N+8*SR,2))
for k0,a,b,t in A:
    x=fade(VK[k0][int(a*SR):int(b*SR)],.012,.03);h=480;e=np.sort((x[:len(x)//h*h].reshape(-1,h,2)**2).mean((1,2)));l=10*np.log10(e[-max(5,len(e)//3):].mean());koy(x*10**(np.clip(-17-l,-6,9)/20),t,1,V)
V=yanki(V[:N],.045)[:N]
# --- efektler
u=lp(S['ugultu'],1500);u=np.concatenate([u,u[::-1]]);koy(fade(nz(u)[:int(13*SR)],2.5,1.5),.4,.20)
for t,g in((1.25,.5),(1.75,.4),(2.1,.36)):koy(yanki(nz(S['isik'])[:int(2.4*SR)],.5),t-.06,g)
koy(fade(nz(S['yagmur']),1,2),4,.05)
TC=19.72
koy(fade(nz(u)[int(5*SR):int(11.5*SR)],.8,.02),13.2,.22)
k=nz(S['kalp']);koy(fade(np.concatenate([k,k])[:int(4.0*SR)],.5,.02),15.72,.8)
koy(fade(nz(S['nefes'])[int(2.4*SR):int(4*SR)],.15,.2),17.95,.16)
koy(yanki(nz(S['sut']),.35),TC-.03,.95);b=nz(S['darbe']);koy(b,TC+.02,.34)
koy(fade(nz(lp(S['ah'],3800)),.05,2.2),20.85,.24)
koy(yanki(nz(S['duduk']),.6),24.9,.11);koy(b,25.62,.22)
sh=nz(S['deklansor'])
for i in range(9):
    t=31.9+i*.25;koy(fade(b[:int(.55*SR)],.001,.35),t-.02,.20+.028*i);koy(fade(sh[int(i*.2*SR):int((i*.2+.22)*SR)],.003,.08),t,.24)
koy(fade(nz(u)[:int(5.1*SR)],.8,.02),34.2,.24)
# dirsek: vuruş, kulak çınlaması, dünya suyun altında
TD=39.3;t_=np.arange(int(6*SR))/SR
g1=np.sin(2*np.pi*np.cumsum(55+160*np.exp(-t_*30))/SR)*np.exp(-t_*7)+.6*rng.normal(0,1,len(t_))*np.exp(-t_*45);koy(yanki(nz(lp(np.stack([g1,g1],1),2600)),.25),TD,.95)
c1=(np.sin(2*np.pi*3150*t_)+.4*np.sin(2*np.pi*3171*t_))*np.exp(-t_*.75)*np.minimum(1,t_/.08);koy(fade(nz(np.stack([c1,c1*.85],1)),.01,1),TD+.05,.085)
koy(fade(lp(nz(u),320)[:int(11*SR)],.6,2),39.5,.5);koy(fade(np.concatenate([k,k])[:int(8*SR)],.6,1.5),40.6,.5)
koy(fade(nz(S['nefes'])[int(2.4*SR):int(4*SR)],.15,.2),43.4,.16)
koy(fade(nz(S['yagmur'])[:int(3.2*SR)],.6,1),48.4,.10)
koy(fade(np.concatenate([k,k])[:int(3.5*SR)],.4,.05),51.6,.5);koy(fade(nz(u)[int(6*SR):int(9.6*SR)],1,.02),51.5,.2)
p=nz(S['patlama']);koy(fade(nz(S['sut']),.001,.05),54.93,.5);koy(fade(nz(yuk('/home/claude/fanspor-insta/video/projeler/duello-m1/ses/ag.mp3')),.001,.3),55.0,.55)
koy(fade(p[:int(2.75*SR)],.03,.25),55.04,.55);koy(fade(nz(S['ah']),.03,1.6),55.78,.42)
koy(fade(lp(p,900)[int(1.2*SR):int(7.5*SR)],.12,3),57.6,.34);koy(yanki(nz(S['kumas']),.2),57.75,.5);koy(b,62.0,.45)
sh2=nz(S['deklansor']);koy(fade(sh2[:int(3.2*SR)],.05,1.2),62.05,.10);koy(fade(p[int(1*SR):int(7*SR)],1.2,3),61.7,.2);koy(b,57.3+X,.12);koy(b,63.1+X,.6)
# --- müzik
M=np.zeros((N+8*SR,2));m=S['muzik'];exec(open('/tmp/claude-0/duello/muzik_plan.py').read())
def env(pts):x,y=zip(*pts);return np.interp(np.arange(len(M))/SR,x,y)[:,None]
M*=env(OTO)
# karışım
a=np.clip(np.convolve(np.abs(V).max(1),np.ones(1440)/1440,'same')/.04,0,1);kk=np.exp(-1/(.35*SR));o=np.clip(np.maximum(a,lfilter([1-kk],[1,-kk],a)),0,1)[:,None]
mm=M[:N];mm*=MG/np.sqrt((mm[int(61.4*SR):int(65.4*SR)]**2).mean())
Y=mm*(1-.66*o)+F[:N]*.55*(1-.62*o);
gd=np.zeros(N//480+1)
for k0,a0,b0,t in A:
    u,v=int(t*SR),int((t+b0-a0)*SR);q=20*np.log10(np.sqrt((V[u:v]**2).mean())/np.sqrt((Y[u:v]**2).mean()));gd[max(0,u//480-12):v//480+10]=min(0,max(-7,q-9))
gd=np.convolve(gd,np.hanning(40)/np.hanning(40).sum(),'same');Y=Y*(10**(np.interp(np.arange(N),np.arange(len(gd))*480,gd)/20))[:,None]
X=V+Y;s=a>.6;r=lambda x:20*np.log10(np.sqrt((x[s]**2).mean()))
print('konusma-muzik',round(r(V)-r(mm*(1-.66*o)),1),'konusma-hepsi',round(r(V)-r(Y),1))
for k0,a0,b0,t in A:
    i,j=int(t*SR),int((t+b0-a0)*SR);print(t,round(20*np.log10(np.sqrt((V[i:j]**2).mean())/np.sqrt((Y[i:j]**2).mean())),1),end=' | ')
X=fade(X,.02,.6);wavfile.write('ham.wav',SR,(X/max(1,np.abs(X).max())).astype(np.float32))
z=subprocess.run(['ffmpeg','-hide_banner','-i','ham.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-15-float(z.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','ham.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=4:release=90,aresample=48000','-c:a','pcm_s16le','miks.wav'],check=True);print('\nkazanc',round(g,1))
