"""2. dakikanın sesi: ilk_ses.py ile aynı zincir."""
import json,numpy as np,subprocess
from scipy.io import wavfile
import sys
BOL=int(sys.argv[1]);SURE={4:27.32,5:62.4,6:40.1}[BOL]
src=open('/tmp/claude-0/duello/ses.py').read().replace('D=83;','D=72;');exec(src[:src.index('# --- anlatım')].replace("if len(sys.argv)>1:","if 0:"))
R='/home/claude/fanspor-insta/video/projeler/';y_=lambda d,a:yuk(R+f'{d}/ses/{a}.mp3')
AL=nz(y_('duello-k1','alt'));DL=nz(y_('duello-m1','dalga'))[int(3*SR):];KL=nz(y_('duello-m1','kalem'));RG=nz(yuk(R+'duello-uzun/ses/ugultu.mp3'));b=nz(S['darbe'])
AF="highpass=f=75,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=2:attack=15:release=250"
Z=json.load(open('/home/claude/fanspor-insta/video/remotion/src/film_zaman.json'))[str(BOL)];V=np.zeros((N+8*SR,2));VT=[]
SL=[(f'{BOL}_{n}',l['t']) for n,l in enumerate(Z['l'],1)]
if BOL==6:del SL[2]  # 500. gol cümlesi açılışta geçiyor
for ad_,t_ in SL:
    x=yuk(f'/tmp/claude-0/duello/satir/{ad_}.wav',AF);h=480;w=np.sort((x[:len(x)//h*h].reshape(-1,h,2)**2).mean((1,2)));l=10*np.log10(w[-max(5,len(w)//3):].mean());koy(x*10**((-17-l)/20),t_,1,V);VT.append((t_,t_+len(x)/SR))
V=yanki(V[:N],.03)[:N]
def e(x,t,g,sure=None,gir=.002,cik=.2,yk=0):
    x=x if sure is None else x[:int(sure*SR)];x=fade(x,gir,cik);koy(yanki(x,yk) if yk else x,t,g)

S.update({n:nz(y_(d,n)) for d,n in(('duello-k1','patla'),('duello-k1','tribun'),('duello-k1','yuksel'),('duello-k2','vurus'),('duello-k2','darbe2'),('duello-m1','ag'))})
DB=S['darbe2'];PA,TR,YU,VU,AG=[S[n] for n in('patla','tribun','yuksel','vurus','ag')];sh=nz(S['deklansor']);ah=nz(S['ah']);yg=nz(S['yagmur']);kk=np.concatenate([nz(S['kalp'])]*5)
TT=np.concatenate([TR[int(1*SR):int(6.5*SR)],TR[int(1*SR):int(6.5*SR)][::-1]]*4)
def W(n,j):return Z['l'][n-1]['w'][j][1]
def dek(t,g=.2):e(sh[int((t%1)*2*SR):],t,g,.2,.003,.08)
def gol(t,g=1.,s=3.,ses=9000):e(lp(PA,ses),t,g,s,.012,min(2.2,s*.6))
M=np.zeros((N+8*SR,2));par=lambda m,a_,z,t,g,x,y:koy(fade(m[int(a_*SR):int(z*SR)],x,y),t,g,M)
m1,m2,m3,mz,K1,K2=[y_(d,'muzik') for d in('duello-m1','duello-m2','duello-m3','duello-uzun','duello-k1','duello-k2')]
env=lambda p:np.interp(np.arange(len(M))/SR,*zip(*p))[:,None]
if BOL==4:
    e(lp(TT,1500),0,.22,9.6,1,.4);e(AL,4.75,.45);gol(4.8,.4,4,4000);e(AL,9.62,.7);e(b,9.6,.5)
    A0=13.1
    for i in range(10):e(b,A0+i*.417,.26+.02*i,.4,.001,.25);dek(A0+i*.417,.22)
    e(AL,W(4,10)-.05,.55);e(AL,W(4,12)-.05,.65);e(b,19.6,.3);e(b,20.75,.3);e(b,21.75,.3);e(b,22.6,.4)
    par(m2,79.4,92.5,0,.95,.8,.05);par(m2,92.5,99.1,13.08,.95,.02,.03);par(m1,40,49.5,19.6,1.0,.05,1.6)
    M*=env([(0,.75),(9.5,.8),(9.62,.12),(12.6,.2),(13.0,.3),(13.08,1),(72,1)])
elif BOL==5:
    e(AL,0,.4);e(AL,1.5,.3);e(lp(TT,900),3.35,.22,8.2,.6,1);e(kk,6.9,.5,4.9,.6,.02);e(AL,11.6,.55)
    e(TT,14.6,.34,9.4,.3,.3);e(b,14.6,.35);e(ah,22.3,.5,3.5,.02,1.8);e(AL,22.35,.5);gol(24.2,.85,3.6);e(AL,24.2,.5)
    gol(27.7,.4,4,3500);e(b,27.7,.35)
    for w in(0,1,2):e(AL,W(8,w)-.05,.7);e(b,W(8,w)-.05,.6);dek(W(8,w)-.05,.25)
    e(b,37.0,.4);e(b,W(9,2),.3);e(b,W(9,7),.3)
    e(AL,42.6,.6);e(lp(TT,340),42.6,.4,9.6,.8,1);e(kk,46.2,.32,5.9,.8,1);gol(52.3,.55,4,5000);e(b,52.3,.45)
    for x in(52.7,53.4,54.5,55.3):dek(x,.18)
    e(AL,56.45,.5)
    par(m3,6,20.6,.3,1.7,1.2,.8);par(mz,24.5,47.2,14.5,1.0,.4,1.4);par(m3,21,40.2,42.7,1.8,1.0,2.4)
    M*=env([(0,1),(6.8,.9),(11.5,.9),(11.7,.25),(14.3,.3),(14.6,1),(36.8,1),(42.4,.9),(42.7,1),(72,1)])
else:
    dv=W(2,2)-.03;sn=W(2,4)-.05;net=sn+2.24
    e(TT,0,.34,5.45,.6,.05);e(b,5.45,.4);e(DB,dv,.95,yk=.3);e(AL,dv,.6);e(lp(TT,320),5.5,.4,sn-5.5,.1,.03);e(b,W(2,3)-.05,.45)
    e(TT,sn,.3,2.2,.05,.03);e(VU,sn+1.17,1.0,yk=.25);e(YU,net-2.46,.35,2.45,.4,.02);e(AG,net-.03,.7);e(AL,net,.8);gol(net,1.0,3.5)
    e(lp(PA,420)[int(1*SR):],14.3,.15,4.5,.2,2.4);e(AL,16.75,.8);e(nz(S['kumas']),16.6,.45,yk=.2)
    e(b,20.4,.4);gol(25.9,.6,3.8,6000);e(b,25.9,.5);e(nz(S['kumas']),29.6,.45,yk=.2);e(AL,29.85,.7)
    for x in(26.4,27.1,28.0,30.4,31.2):dek(x,.2)
    e(AL,34.1,.5)
    par(m2,20,28.4,0,2.3,.8,.05);par(K2,23.72,36.4,16.68,1.1,.03,1.6);par(mz,38,43.6,25.0,1.0,1.2,.6);par(K2,0,9.5,31.0,2.6,1.5,3)
    M*=env([(0,1),(16.6,1),(24.6,1),(25.8,1),(72,1)])
ab=np.clip(np.convolve(np.abs(V).max(1),np.ones(1440)/1440,'same')/.04,0,1);c=np.exp(-1/(.28*SR));o=np.clip(np.maximum(ab,lfilter([1-c],[1,-c],ab)),0,1)[:,None]
Y=M[:N]*.55*(1-.5*o)+F[:N]*.55*(1-.45*o);gd=np.zeros(N//480+1)
for a_,z in VT:
    u,v=int(a_*SR),int(z*SR);d=20*np.log10(np.sqrt((V[u:v]**2).mean())/(np.sqrt((Y[u:v]**2).mean())+1e-9));gd[max(0,u//480-10):v//480+8]=min(0,max(-17,d-9));print(round(a_,1),round(d,1),end=' | ')
gd=np.convolve(gd,np.hanning(34)/np.hanning(34).sum(),'same');Y*=(10**(np.interp(np.arange(N),np.arange(len(gd))*480,gd)/20))[:,None]
X=(V+Y)[:round(SURE*24)*SR//24];X=fade(X,.02,.8);wavfile.write(f'/tmp/claude-0/yunus/ham{BOL+1}.wav',SR,X.astype(np.float32))
r=20*np.log10(np.sqrt((X[:len(X)//SR*SR].reshape(-1,SR,2)**2).mean((1,2)))+1e-6);print('\nseviye',r.round().astype(int).tolist())
