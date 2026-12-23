"""2. dakikanın sesi: ilk_ses.py ile aynı zincir."""
import json,numpy as np,subprocess
from scipy.io import wavfile
import sys
BOL=int(sys.argv[1]);SURE={2:45.5,3:61.72+187/24}[BOL]
src=open('/tmp/claude-0/duello/ses.py').read().replace('D=83;','D=72;');exec(src[:src.index('# --- anlatım')].replace("if len(sys.argv)>1:","if 0:"))
R='/home/claude/fanspor-insta/video/projeler/';y_=lambda d,a:yuk(R+f'{d}/ses/{a}.mp3')
AL=nz(y_('duello-k1','alt'));DL=nz(y_('duello-m1','dalga'))[int(3*SR):];KL=nz(y_('duello-m1','kalem'));RG=nz(yuk(R+'duello-uzun/ses/ugultu.mp3'));b=nz(S['darbe'])
AF="highpass=f=75,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=2:attack=15:release=250"
Z=json.load(open('/home/claude/fanspor-insta/video/remotion/src/film_zaman.json'))[str(BOL)];V=np.zeros((N+8*SR,2));VT=[]
SL=[(f'{BOL}_{n}',l['t']) for n,l in enumerate(Z['l'],1)]
if BOL==3:SL[9:10]=[('3_10a',39.44),('3_10b',46.4),('3_10c',48.1)]
for ad_,t_ in SL:
    x=yuk(f'/tmp/claude-0/duello/satir/{ad_}.wav',AF);h=480;w=np.sort((x[:len(x)//h*h].reshape(-1,h,2)**2).mean((1,2)));l=10*np.log10(w[-max(5,len(w)//3):].mean());koy(x*10**((-17-l)/20),t_,1,V);VT.append((t_,t_+len(x)/SR))
V=yanki(V[:N],.03)[:N]
def e(x,t,g,sure=None,gir=.002,cik=.2,yk=0):
    x=x if sure is None else x[:int(sure*SR)];x=fade(x,gir,cik);koy(yanki(x,yk) if yk else x,t,g)

S.update({n:nz(y_(d,n)) for d,n in(('duello-k1','patla'),('duello-k1','tribun'),('duello-k1','yuksel'),('duello-k2','vurus'),('duello-m1','ag'))})
PA,TR,YU,VU,AG=[S[n] for n in('patla','tribun','yuksel','vurus','ag')];sh=nz(S['deklansor']);ah=nz(S['ah']);yg=nz(S['yagmur']);kk=np.concatenate([nz(S['kalp'])]*5)
TT=np.concatenate([TR[int(1*SR):int(6.5*SR)],TR[int(1*SR):int(6.5*SR)][::-1]]*4)
def W(n,j):return Z['l'][n-1]['w'][j][1]
def dek(t,g=.2):e(sh[int((t%1)*2*SR):],t,g,.2,.003,.08)
def gol(t,g=1.,s=3.,ses=9000):e(lp(PA,ses),t,g,s,.012,min(2.2,s*.6))
M=np.zeros((N+8*SR,2));par=lambda m,a_,z,t,g,x,y:koy(fade(m[int(a_*SR):int(z*SR)],x,y),t,g,M)
m1,m2,m3,mz,K1,K2=[y_(d,'muzik') for d in('duello-m1','duello-m2','duello-m3','duello-uzun','duello-k1','duello-k2')]
env=lambda p:np.interp(np.arange(len(M))/SR,*zip(*p))[:,None]
if BOL==2:
    e(yg,0,.05,6,1,1.5);e(lp(TT,2200),0,.16,10.9,1.2,1.2);e(AL,0.1,.5)
    for t in(1.0,2.3,3.1,5.4,7.2):dek(t,.16)
    e(b,6.6,.2);e(AL,11.1,.5);e(AL,14.3,.35);e(b,15.45,.55)
    e(TT,15.5,.2,11.4,.8,.03);e(kk,20.4,.7,6.5,1.2,.03);e(YU,24.45,.42,2.48,.4,.02);e(VU,26.9,.9,yk=.35)
    e(AG,27.0,.6);e(AL,26.97,.8);gol(27.0,.95,4.6);e(b,29.9,.4);e(b,33.3,.2)
    for t in(38.05,38.5,39.0,39.9,40.4):dek(t,.24)
    gol(38.0,.26,3.6,2500);e(b,38.0,.3);e(b,41.55,.35);e(AL,41.85,.35);e(AL,42.6,.45)
    par(mz,38,49.5,.2,.85,1.2,1.3);par(K1,25.9,42.05,10.82,1.35,1.2,.015);par(K2,23.72,36.2,26.92,1.1,.03,2.4);par(m2,30,45,37.6,2.3,1.5,2)
    M*=env([(0,1),(26.95,1),(27.0,1),(33.2,1),(33.8,.8),(64,.8)])
else:
    e(lp(TT,1100),.5,.28,12.1,1.5,.1);e(b,3.6,.35);e(b,7.2,.35);e(AL,W(2,3),.75);gol(W(2,3),.3,3.2,1500)
    e(TT,12.7,.34,9.1,.3,.04);e(kk,16.0,.55,5.6,1.,.03);e(YU,19.45,.4,2.45,.4,.02);e(VU,20.15,.55,yk=.3);e(AG,21.85,.6);gol(21.85,1.,3.6);e(AL,21.85,.7)
    e(TT,26.25,.32,7.4,.4,.04);e(VU,33.55,.7,yk=.2);e(AG,33.95,.5);e(AL,33.95,.6);e(ah,34.0,.75,4,.02,2);e(lp(PA,900),34.0,.22,3,.1,1.5)
    e(lp(TT,500),35.9,.16,3.4,.4,.2);e(TT,39.2,.42,6.6,.2,.04);e(VU,45.05,.6,yk=.25);e(YU,43.25,.38,2.45,.4,.02);e(AG,45.7,.6);e(AL,45.7,.7);gol(45.72,.6,2.9);e(ah,45.75,.6,4,.02,2);e(TT,46.75,.36,2.5,.1,.3);e(AL,49.04,.6);e(lp(TT,320),49.0,.55,7.85,.4,.02);e(kk,49.3,.55,7.55,.3,.02);yg_=0
    KY=187/24
    for q in(49.1+KY,W(12,2)-.05,W(12,4)-.05,W(12,6)-.05):e(AL,q,.75);e(b,q,.55);gol(q,.42,1.15)
    e(lp(TT,1300),54.3+KY,.26,7.2,.4,2);e(b,54.3+KY,.35)
    for t in(55.2,56.1,57.3,58.9,59.9):dek(t+KY,.16)
    par(m2,20,41.9,.0,2.3,1.5,.03);par(m2,62,66.4,21.82,.95,.02,.8);par(m2,40,50.2,26.2,2.6,.6,.2);par(m2,75.8,79.4,32.0,.7,1.6,.02)
    par(m2,46,52.6,39.1,2.2,.5,.04);par(m1,22,30,49.0,.5,1.2,.05);par(m2,90,95.3,49.08+KY,.95,.02,.25);par(m1,58,66,54.2+KY,1.1,.8,2)
    M*=env([(0,1),(35.4,1),(35.95,0),(39.0,0),(39.2,1),(45.6,1),(46,.9),(72,1)])
ab=np.clip(np.convolve(np.abs(V).max(1),np.ones(1440)/1440,'same')/.04,0,1);c=np.exp(-1/(.28*SR));o=np.clip(np.maximum(ab,lfilter([1-c],[1,-c],ab)),0,1)[:,None]
Y=M[:N]*.55*(1-.5*o)+F[:N]*.55*(1-.45*o);gd=np.zeros(N//480+1)
for a_,z in VT:
    u,v=int(a_*SR),int(z*SR);d=20*np.log10(np.sqrt((V[u:v]**2).mean())/(np.sqrt((Y[u:v]**2).mean())+1e-9));gd[max(0,u//480-10):v//480+8]=min(0,max(-17,d-9));print(round(a_,1),round(d,1),end=' | ')
gd=np.convolve(gd,np.hanning(34)/np.hanning(34).sum(),'same');Y*=(10**(np.interp(np.arange(N),np.arange(len(gd))*480,gd)/20))[:,None]
X=(V+Y)[:round(SURE*24)*SR//24];X=fade(X,.02,.8);wavfile.write(f'/tmp/claude-0/yunus/ham{BOL+1}.wav',SR,X.astype(np.float32))
r=20*np.log10(np.sqrt((X[:len(X)//SR*SR].reshape(-1,SR,2)**2).mean((1,2)))+1e-6);print('\nseviye',r.round().astype(int).tolist())
