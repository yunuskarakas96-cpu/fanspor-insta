"""Muzik + efekt + anlatim miksi. Cikti ses/miks.wav. Konusmada muzik kisilir; ses her zaman yataktan net onde."""
import json,os,subprocess,sys,numpy as np,soundfile as sf
from scipy.ndimage import gaussian_filter1d,maximum_filter1d
from scipy.signal import butter,sosfilt
import warnings;warnings.filterwarnings('ignore')
B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,B);PR=B+'/..';SR=48000
v,_=sf.read(B+'/ses/anlatim.wav');N=len(v);v=v.astype(np.float32)
Z=json.load(open(B+'/ses/zaman.json'));b={z['id']:z['bas'] for z in Z};s={z['id']:z['son'] for z in Z};TOP=N/SR
def oku(f,ad=''):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',ad] if ad else[])+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy();return x
def gorec(x,h):  # kisa sureli seviyeyi esitle: sakin yer kaybolmasin, patlayan yer bastirmasin
    r=np.sqrt(gaussian_filter1d((x**2).mean(1)[::480],150)+1e-9);g=np.clip(h/r,.25,7)**.75*(h/r.mean())**.0;return x*np.interp(np.arange(len(x)),np.arange(len(g))*480,g)[:,None]
M={k:gorec(oku(f'{PR}/{f}/ses/muzik.mp3'),.07) for k,f in dict(ac='duello-uzun',m1='duello-m1',m2='duello-m2',m3='duello-m3',k1='duello-k1',k2='duello-k2').items()}
yat=np.zeros((N,2),np.float32)
def cal(k,t0,t1,bas=0.,g=1.,fi=2.5,fo=3.):
    """k parcasini t0-t1 arasina koyar; yetmezse 5 sn capraz gecisle basa doner"""
    m=M[k];L=len(m)-int(3*SR);t=t0;c=bas
    while t<t1-1:
        n=int(min((t1-t)*SR,L-c*SR));x=m[int(c*SR):int(c*SR)+n].copy()*g;f0=int((fi if t==t0 else 5)*SR);f1=int((fo if t+n/SR>=t1-.01 else 5)*SR);f0=min(f0,n//2);f1=min(f1,n//2)
        x[:f0]*=np.sin(np.linspace(0,np.pi/2,f0))[:,None];x[-f1:]*=np.cos(np.linspace(0,np.pi/2,f1))[:,None];i=int(t*SR);n=min(n,N-i);yat[i:i+n]+=x[:n];t+=n/SR-5;c=0 if t+5<t1 else c
        if t+5>=t1-.01: break
sn=lambda p:s[p]+.2
cal('ac',0,b['b02a']-1.5,0,1.1,1.0,3.5)
cal('m1',s['b01']+1.2,s['b02b']+1.5)
cal('m2',s['b02b']+.6,s['b03b']+.5,8);cal('k2',s['b03b']-2,s['b03c']+2.5,4)
cal('m3',s['b03c']+1.,s['b04a']+1);cal('k2',s['b04a']-1.5,s['b04b']+1);cal('m2',s['b04b']-1,s['b04c']+2,30)
cal('m1',s['b04c']+.8,s['b05a']+1,5);cal('m3',s['b05a']-1.5,s['b05c']+2,20)
cal('ac',s['b05c']+1,s['b06a']+.5,2);cal('k1',s['b06a']-1.5,s['b06a']+44);cal('m2',s['b06a']+41,s['b06c']+2,20)
cal('m1',s['b06c']+1,s['b07']+1.8);cal('m3',s['b07']+.6,TOP,72,1.05,2.5,5)
# kisma: konusma varken yatak iner
e=np.sqrt(gaussian_filter1d(v[::480]**2,4)+1e-10);var=(e>.012).astype(np.float32);var=maximum_filter1d(var,130);d=gaussian_filter1d(var,22);KIS=10**((-15.0*d)/20);kis=np.interp(np.arange(N),np.arange(len(KIS))*480,KIS).astype(np.float32)
sos=butter(2,[600,3500],'bandstop',fs=SR,output='sos')  # konusma bandini ac
yat=.55*yat+.45*sosfilt(sos,yat,axis=0).astype(np.float32)
yat*=kis[:,None]*1.35
fx=np.zeros((N,2),np.float32)
def ef(f,t,g,ad='',fo=.4,sure=None):
    x=oku(f,ad);x=x/np.abs(x).max();x=x[:int(sure*SR)] if sure else x;k=min(int(fo*SR),len(x)//2);x[-k:]*=np.linspace(1,0,k)[:,None]**2;h=min(480,len(x));x[:h]*=np.linspace(0,1,h)[:,None];i=max(0,int(t*SR));n=min(len(x),N-i);fx[i:i+n]+=x[:n]*g
import kurgu as K
DU=PR+'/duello-uzun/ses/'
for q in K.PL:
    k,t,a=q['sc'][0],q['t0'],q['ad']
    if k=='kart': ef(DU+'darbe.mp3',t+.15,.16,'lowpass=f=900',1.5,4)
    if k=='baslik': ef(DU+'darbe.mp3',t,.20,'lowpass=f=1200',1.5,4)
    if k=='baski': ef(DU+'deklansor.mp3',t+.05,.035,'highpass=f=300',.3,.35)
    if a in(('b03a','uzatmalarda'),('b03b','maç 3 3'),('b03c','portekiz 2 1'),('b04b','di maría'),('b05b','uzatmada müthiş'),('b02b','o da 28')): ef(DU+'patlama.mp3',t+.1,.075,'lowpass=f=3200',3,6)
    if a in(('b03c','maç uzatmaya'),('b05a','dört gün'),('b05b','hırvatlar')): ef(DU+'ah.mp3',t+.6,.06,'lowpass=f=2800',2,4.5)
    if a[1]=='ve hakem': ef(DU+'duduk.mp3',t+.2,.05,'lowpass=f=5000',.6)
    if a[1] in('o duruşu','fifa nın'): ef(DU+'kalp.mp3',t,.16,'lowpass=f=400',1.2,3.6)
    if q['sc'][1] in('k7','k4'): ef(DU+'ugultu.mp3',t,.05,'lowpass=f=1500',1.5,min(15,q['t1']-q['t0']+1))
ef(DU+'ugultu.mp3',0,.12,'lowpass=f=2500',4,11)
bo=[(b['b06a'],7)]
for t,n in bo: ef(PR+'/../sfx/tribun.mp3',t,.05,'lowpass=f=2500',1.5)
fx*=(.55+.45*kis)[:,None]
bed=yat+fx;ev=np.sqrt(gaussian_filter1d(v[::480]**2,38)+1e-10);eb=np.sqrt(gaussian_filter1d((bed.mean(1)**2)[::480],38)+1e-10)
gu=np.where(maximum_filter1d((e>.012).astype(np.float32),50)>0,np.minimum(1,ev*10**(-16.5/20)/eb),1.);from scipy.ndimage import minimum_filter1d
gu=gaussian_filter1d(minimum_filter1d(gu,30),16);gw=np.interp(np.arange(N),np.arange(len(gu))*480,gu).astype(np.float32)[:,None];yat*=gw;fx*=gw
top=np.stack([v,v],1)*1.0+yat+fx
# olcum: konusulan 1 sn'lik pencerelerde ses-yatak farki
n=SR;fark=[];yer=[]
for i in range(0,N-n,n):
    p=v[i:i+n];
    if (np.abs(p)>.02).mean()>.25:
        yer.append((i/SR,));fark.append(20*np.log10(np.sqrt((p**2).mean())/np.sqrt(((yat+fx)[i:i+n].mean(1)**2).mean()+1e-12)))
print('dusuk',[(round(y[0]),round(float(f),1),round(float(20*np.log10(np.abs(fx[int(y[0]*SR):int(y[0]*SR)+n]).max()+1e-9)))) for y,f in zip(yer,fark) if f<14.5])
print('ses-yatak farki dB: en az %.1f  %%5 %.1f  orta %.1f'%(min(fark),np.percentile(fark,5),np.median(fark)))
bosl=[20*np.log10(np.sqrt((yat[int(t*SR):int((t+2.4)*SR)]**2).mean())) for t in(s['b01']+1,s['b02b']+1,s['b03c']+1,s['b04c']+1,s['b05c']+1,s['b06c']+1,s['b07']+1,s['b08']+6)];print('bosluklarda muzik',np.round(bosl,1),'ses rms',round(20*np.log10(np.sqrt((v[np.abs(v)>.01]**2).mean())),1))
sf.write('/tmp/w/miks_ham.wav',top,SR,subtype='FLOAT')
L=float(subprocess.run("ffmpeg -hide_banner -i /tmp/w/miks_ham.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}'",shell=True,capture_output=True,text=True).stdout)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/w/miks_ham.wav','-af',f'volume={-14.5-L}dB,alimiter=limit=0.84:attack=6:release=90:level=0','-c:a','pcm_s16le',B+'/ses/miks.wav'],check=True)
