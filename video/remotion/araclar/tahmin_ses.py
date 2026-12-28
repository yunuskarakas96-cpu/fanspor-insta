# Dış ses yok: tüm sesler animasyondan (tahmin_zaman.json) üretilir. python3 tahmin_ses.py -> /tmp/w/miks.wav
import numpy as np,subprocess,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
K='/home/claude/fanspor-insta/';Z=json.load(open(K+'video/remotion/src/tahmin_zaman.json'));SR=48000;D=Z['sure'];N=int(SR*D);rng=np.random.default_rng(3);T=np.arange(N)/SR
def yuk(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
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

def saat(yuksek):  # mekanik saat: tik / tak
    n=int(.09*SR);t=np.arange(n)/SR;f0=2900 if yuksek else 2050
    x=bp(rng.normal(0,1,n),1500,9000)*np.exp(-t*420)*1.1+np.sin(2*np.pi*f0*t)*np.exp(-t*95)+.55*np.sin(2*np.pi*f0*1.51*t)*np.exp(-t*130)+.5*np.sin(2*np.pi*430*t)*np.exp(-t*70);return x/np.abs(x).max()
def zil(f=1318,d=1.6):
    t=np.arange(int(d*SR))/SR;x=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,1,3.2),(2,.5,4.5),(3.01,.3,7),(4.2,.2,10)));return x/np.abs(x).max()
def korna(d=.75):  # süre doldu
    t=np.arange(int(d*SR))/SR;x=sum(np.sign(np.sin(2*np.pi*f*t))*a for f,a in((146,.5),(155,.5),(292,.25)));x=sosfilt(butter(3,1500,fs=SR,output='sos'),x);x*=np.minimum(1,t/.01)*np.minimum(1,(d-t)/.12);return x/np.abs(x).max()
def lamba():
    n=int(.5*SR);t=np.arange(n)/SR;x=boom(.5,62,1.6)[:n]+.12*np.sin(2*np.pi*100*t)*np.exp(-t*5)+.4*bp(rng.normal(0,1,n),2500,8000)*np.exp(-t*60);return x/np.abs(x).max()
def kalp():
    x=np.zeros(int(.5*SR))
    for a,g in((0,1),(.17,.7)):i=int(a*SR);b=boom(.3,46,.05)*g;x[i:i+len(b)]+=b[:len(x)-i]
    return x
def sek():return metal(330,.25)*.4+boom(.25,95,.5)
R2=[0,3,5,7,10,12,15,17,19,22]   # armalar yükselen notayla gelir
# açılış
ekle(lamba(),.03,.75,-.6);ekle(lamba(),.27,.75,.6)
ekle(boom(.7,70,1.1),.34,.6);ekle(whoosh(.4,300,5000,.8,0,0),.28,.35);ekle(boom(1.5,44,1.3),.66,.95);ekle(metal(660,.7),.68,.25)
ekle(whoosh(.7,250,4200,.55,0,0),1.2,.5)
trb=yuk(K+'video/sfx/tribun.mp3')
def tribun(t,g,cik=1.6):
    b=trb.copy();n=len(b);b*=np.minimum(1,np.minimum(np.arange(n)/(.08*SR),(n-np.arange(n))/(cik*SR)))[:,None];ekle(b,t,g/np.abs(b).max())
for no,q in enumerate(Z['turlar']):
    n=len(q['t']);say=q['say'];SN=Z['sayim'];z=say+SN;sb=q['ilk']+(n-1)*q['ara']+.3
    ekle(whoosh(.3,300,2500,.8,0,0),sb-.25,.3);ekle(boom(.8,55,.9),sb,.6);z=say+SN;vur=z+.2
    ekle(whoosh(.35,400,3000,.6,-.7,.3),q['ilk']-.4,.22)
    for i in range(n):
        a=q['ilk']+i*q['ara'];pan=-.55 if i%2==0 else .55
        if i:ekle(whoosh(.32,700,7000,.85,-pan,pan),a-.32,.34)          # ok çizilir
        ekle(boom(.5,64,1.0),a-.005,.62,pan*.5);ekle(metal(440*2**(R2[i]/12),.55),a,.36,pan);ekle(tik(2400),a+.1,.22,pan)
    ekle(whoosh(.45,300,2600,.6,.4,-.6),say-.42,.4);ekle(sek(),say-.02,.4,-.5)
    for i in range(SN*4):                                                    # saat: son saniye iki kat hızlı
        dt=i*.25
        if dt<SN-1 and i%2:continue
        g=.6+.35*dt/SN;ekle(saat((i//(2 if dt<SN-1 else 1))%2==0),say+dt,g,-.15 if i%4 else .15)
    for i in range(SN):ekle(boom(.6,52,.35),say+i,.45+.3*i/SN)
    for i in range(SN*2):ekle(kalp(),say+i*.5+.02,.16+.25*i/(SN*2))
    for i in range(1,n):ekle(metal(600*2**(R2[min(i,6)]/12),.3),say+SN*i/(n-1),.16,-.5 if i%2==0 else .5)
    ekle(riser(1.5),z-1.3,.42);ekle(whoosh(.24,500,8000,.9,0,0),z-.02,.5)
    if no<2:
        ekle(boom(2.4,40,1.5),vur,1.05);ekle(zil(1318),vur+.02,.3);ekle(zil(1976,1.3),vur+.12,.2);ekle(whoosh(1.0,8000,500,.04,0,0),vur,.3);tribun(vur+.05,.62)
        for i in range(n):ekle(tik(1500+180*i),vur+.6+i*.045,.22,(i-n/2)/n)
        ekle(boom(1.0,54,1.3),vur+.42,.7)
    else:
        ekle(boom(1.8,38,1.2),vur,.95);ekle(korna(),vur+.03,.42)
        for k in range(1,4):ekle(sek(),vur+k*np.pi/9,.42*.6**k)
        for k in range(5):ekle(bp(rng.normal(0,1,int(.05*SR)),1800,9000)*.3,vur+k/16,.22)
        b=vur+.55;ekle(whoosh(.5,300,2500,.6,0,0),b-.1,.38);ekle(boom(.4,75,.5),b+.12,.35)
        for i in range(17):ekle(tik(3000+rng.uniform(-500,500)),b+.45+i*.055,.3,rng.uniform(-.3,.3))
        g=b+.45+17*.055+.15
        for x in(g,g+.9):ekle(zil(1568,.8),x,.26);ekle(tik(1100),x,.3)
        for k in range(1,4):ekle(kalp(),vur+k*.9,.4)
# geçişler
X=Z['turlar'][0]['son'];Y=Z['turlar'][2]['bas']
ekle(whoosh(.62,200,3500,.85,0,0),X-.63,.6);ekle(boom(.8,58,.9),X-.13,.55);ekle(whoosh(.5,5000,500,.2,-.8,.8),X-.13,.5)
ekle(whoosh(.62,150,6000,.93,.9,0),Y-.58,.75);ekle(boom(1.0,50,1.0),Y,.75);ekle(whoosh(.5,4000,400,.1,0,-.2),Y+.02,.4);ekle(sek(),Y+.44,.4)
# müzik: geride; geri sayımda neredeyse susar, saat duyulur
m=yuk(K+'video/projeler/tahmin-et-1/muzik.mp3');m=np.concatenate([m,m[int(8*SR):]]);M=np.zeros((N,2),np.float32);i0=int(1.0*SR);M[:min(N,len(m)-i0)]=m[i0:i0+N]
p=[(0,0),(.7,1)]
for no,q in enumerate(Z['turlar']):p+=[(q['say']-.3,1),(q['say'],.16),(q['say']+Z['sayim']+.15,.10),(q['say']+Z['sayim']+.25,1.25)]
p+=[(D-1,.9),(D,0)];M*=np.interp(T,*zip(*p))[:,None].astype(np.float32);M*=.11/np.sqrt((M[int(1.5*SR):int(4*SR)]**2).mean())
e=np.convolve(np.abs(S).max(1),np.ones(960)/960,'same');M*=(1-.5*np.clip(e/.25,0,1))[:,None].astype(np.float32)
mix=np.tanh((S*.62+M)*1.05);mix[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))[:,None]
wavfile.write('/tmp/w/ham.wav',SR,mix.astype(np.float32))
o=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/w/ham.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;v=-14.5-float(o.split('I:')[-1].split('LUFS')[0]);print('kazanç',v)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/w/ham.wav','-af',f'bass=g=-5:f=110,treble=g=3:f=2500,acompressor=threshold=-16dB:ratio=2.5:attack=6:release=120,volume={v+6.5:.2f}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=2:release=60,aresample=48000','-c:a','pcm_s16le','/tmp/w/miks.wav'],check=True)
r=lambda a,b,x:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('saat bölümü: efekt',round(r(4.4,7.2,S*.62),1),'müzik',round(r(4.4,7.2,M),1),'| takımlar: efekt',round(r(2.2,3.9,S*.62),1),'müzik',round(r(2.2,3.9,M),1))
