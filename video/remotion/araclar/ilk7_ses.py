"""2. dakikanın sesi: ilk_ses.py ile aynı zincir."""
import json,numpy as np,subprocess
from scipy.io import wavfile
import sys
BOL=int(sys.argv[1]);SURE={7:50.26,8:54.698,9:70.3,10:50.86}[BOL]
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

S.update({n:nz(y_(d,n)) for d,n in(('duello-k1','patla'),('duello-k1','tribun'),('duello-k1','yuksel'),('duello-k2','vurus'),('duello-k2','darbe2'),('duello-m1','alkis'),('duello-m2','bosstat'),('duello-m1','ag'))})
DB=S['darbe2'];AK=S['alkis'];BS=S['bosstat'];PA,TR,YU,VU,AG=[S[n] for n in('patla','tribun','yuksel','vurus','ag')];sh=nz(S['deklansor']);ah=nz(S['ah']);yg=nz(S['yagmur']);kk=np.concatenate([nz(S['kalp'])]*5)
TT=np.concatenate([TR[int(1*SR):int(6.5*SR)],TR[int(1*SR):int(6.5*SR)][::-1]]*4)
def W(n,j):return Z['l'][n-1]['w'][j][1]
def dek(t,g=.2):e(sh[int((t%1)*2*SR):],t,g,.2,.003,.08)
def gol(t,g=1.,s=3.,ses=9000):e(lp(PA,ses),t,g,s,.012,min(2.2,s*.6))
M=np.zeros((N+8*SR,2));par=lambda m,a_,z,t,g,x,y:koy(fade(m[int(a_*SR):int(z*SR)],x,y),t,g,M)
m1,m2,m3,mz,K1,K2=[y_(d,'muzik') for d in('duello-m1','duello-m2','duello-m3','duello-uzun','duello-k1','duello-k2')]
env=lambda p:np.interp(np.arange(len(M))/SR,*zip(*p))[:,None]
KY=6.958333
if BOL==7:
    e(TT,0,.32,8.3,.6,.3);e(lp(TT,340),8.2,.5,2.5,.3,.02);e(kk,7.9,.7,2.84,.6,.02);e(YU,8.3,.4,2.45,.4,.02)
    e(VU,10.72,1.0,yk=.35);e(AL,10.74,.6);gol(10.86,.9,3.6);e(b,13.1,.35)
    e(AK,15.2,.55,9,1.2,3);e(AK,17.4,.4,8.5,2,4);e(b,21.3,.3)
    for x in(21.6,22.2,22.5,23.4,24.4,25.0):dek(x,.22)
    e(AL,26.5,.35);e(AL,30.65,.5);e(AK,32.8,.16,6,.5,2.5);e(b,37.95,.2);e(AK,45.8,.2,4.4,.4,2)
    par(m2,30,40.8,0,1.9,.8,.05);par(m1,26,32,15.2,.75,2,.8);par(m1,40,51.6,21.2,.95,.8,1.2);par(m1,62,81,32.6,.85,1,2.5)
    M*=env([(0,1),(15.2,1),(30.4,.8),(30.6,.35),(32.4,.4),(33,1),(72,1)])
elif BOL==8:
    e(BS,0.2,.35,4.6,.2,.4);e(nz(S['duduk']),.3,.10,yk=.8)
    e(TT,4.7,.5,2.5,.5,.03);e(AL,7.2,.75);e(BS,8.0,.4,5,.05,.8);e(lp(yg,900),7.2,.03,10,.3,1.5)
    e(b,11.9,.25);e(nz(S['duduk']),13.0+KY,.12,yk=.9);e(kk,9.6+KY,.4,8.2,1.5,.02);e(YU,15.4+KY,.4,2.45,.4,.02)
    e(VU,17.85+KY,1.0,yk=.5);e(AG,18.5+KY,.6,yk=.4);e(AL,18.5+KY,.6)
    e(VU,21.55+KY,.8,yk=.5);e(AG,22.2+KY,.5,yk=.4)
    e(b,24.95+KY,.4);e(lp(TT,1400),24.95+KY,.28,3.1,.05,.1);e(VU,25.15+KY,.5,yk=.3);e(b,28.1+KY,.5);e(VU,30.6+KY,.8,yk=.5);e(AG,31.1+KY,.5,yk=.4)
    e(AL,31.75+KY,.5);e(b,36.8+KY,.25)
    for x in(37.4,38.6,38.9,40.6):dek(x+KY,.14)
    e(AL,42.2+KY,.4)
    par(m3,5,11.6,.2,1.4,1,.05);par(K1,33.5,42.05,16.25,1.0,1.2,.015);par(m3,20,33.2,18.55+KY,1.5,.6,.6);par(m3,54,71,31.75+KY,1.5,1,2.4)
    M*=env([(0,1),(4.7,.8),(7.1,.9),(7.25,0),(16,0),(16.3,1),(72,1)])
elif BOL==9:
    e(AL,.1,.4);e(AL,6.0,.45);e(lp(TT,360),6,.35,7.7,.6,1)
    e(AL,13.88,.9);gol(13.88,1.0,5.6);e(b,16.5,.35)
    for x in(14.4,14.9,15.6,17.0,17.8):dek(x,.18)
    e(TT,22.9,.26,11.5,.4,.3);e(b,22.9,.35);e(b,26.65,.35);e(b,29.1,.4);e(AL,33.0,.5)
    e(lp(TT,320),34.4,.45,4.7,.3,.8);e(kk,34.5,.35,4.5,.4,.6);e(lp(TT,1500),39.2,.24,6.2,.4,.4);e(AL,42.95,.5)
    e(b,45.4,.35);e(b,49.25,.3);e(AL,53.15,.65)
    for x in(58.2,W(12,4)-.05,W(12,9)-.05):e(b,x,.45);e(AL,x,.35)
    e(AL,65.6,.8)
    par(m3,5.5,20,.2,1.6,1,.8);par(K2,23.72,33.4,13.82,1.0,.03,.9);par(m2,20,38,22.6,2.2,1,1);par(m3,21,36,38.8,1.6,1,1);par(m3,76,95.2,52.6,1.25,1.2,1.2)
    M*=env([(0,1),(19.2,1),(21.2,.55),(21.4,0),(22.5,0),(22.7,1),(34.4,1),(34.8,.6),(38.6,.6),(39,1),(65.5,1.1),(65.7,.7),(72,.6)])
else:
    e(AL,.1,.4);e(lp(TT,700),0,.14,4.2,.6,.6);e(b,4.3,.35);e(b,W(2,3),.3);e(b,W(2,7),.3)
    for x in(9.1,W(3,4)-.05,W(3,7)-.05):e(b,x,.5);e(AL,x,.4);dek(x,.2)
    e(b,14.85,.35);e(AL,18.7,.35);e(b,22.05,.35);e(b,W(6,3)-.05,.4);e(b,W(6,7)-.05,.5);e(AL,W(6,7)-.05,.6);gol(W(6,7)-.05,.3,3,1800)
    e(AL,28.2,.6);e(AL,33.0,.5);e(b,37.7,.2);e(AL,45.5,.55)
    par(m3,72.9,101.3,.0,1.15,1.2,.6);par(m3,124.5,148.5,27.6,1.7,.3,3)
    M*=env([(0,.9),(18,.9),(21,1),(28.2,1.05),(72,1)])
ab=np.clip(np.convolve(np.abs(V).max(1),np.ones(1440)/1440,'same')/.04,0,1);c=np.exp(-1/(.28*SR));o=np.clip(np.maximum(ab,lfilter([1-c],[1,-c],ab)),0,1)[:,None]
Y=M[:N]*.55*(1-.5*o)+F[:N]*.55*(1-.45*o);gd=np.zeros(N//480+1)
for a_,z in VT:
    u,v=int(a_*SR),int(z*SR);d=20*np.log10(np.sqrt((V[u:v]**2).mean())/(np.sqrt((Y[u:v]**2).mean())+1e-9));gd[max(0,u//480-10):v//480+8]=min(0,max(-17,d-9));print(round(a_,1),round(d,1),end=' | ')
gd=np.convolve(gd,np.hanning(34)/np.hanning(34).sum(),'same');Y*=(10**(np.interp(np.arange(N),np.arange(len(gd))*480,gd)/20))[:,None]
X=(V+Y)[:round(SURE*24)*SR//24];X=fade(X,.02,.8);wavfile.write(f'/tmp/claude-0/yunus/ham{BOL+1}.wav',SR,X.astype(np.float32))
r=20*np.log10(np.sqrt((X[:len(X)//SR*SR].reshape(-1,SR,2)**2).mean((1,2)))+1e-6);print('\nseviye',r.round().astype(int).tolist())
