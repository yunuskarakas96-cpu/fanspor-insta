import numpy as np,subprocess,json
from scipy.signal import lfilter,butter,sosfilt
from scipy.io import wavfile
SR=48000;P='/home/claude/fanspor-insta/video/projeler/ronaldo-messi-uzun/';Z=json.load(open('/home/claude/w/uzun_t.json'));D=Z['D'];N=int(D*SR);K=json.load(open('/home/claude/w/uzun_k.json'))
def yuk(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
v=wavfile.read('/home/claude/w/uzun_v.wav')[1];V=np.zeros((N,2),np.float32);V[:min(N,len(v))]=v[:N,None]
m=yuk(P+'muzik.mp3');M=np.zeros((N,2),np.float32);n=min(N,len(m));M[:n]=m[:n];t=np.arange(N)/SR;M*=(np.minimum(1,t/1.5)*np.clip((D-.2-t)/4,0,1))[:,None].astype(np.float32)
# müzik parçaları arasındaki seviye farkını yarıya indir
h=SR//2;L=np.array([10*np.log10((M[i:i+2*SR]**2).mean()+1e-9) for i in range(0,N,h)]);hed=np.median(L);g=np.clip((hed-L)*.45,-3,4);g[L<-35]=0;M*=(10**(np.interp(t,np.arange(len(L))*.5+1,np.convolve(g,np.ones(5)/5,'same'))/20))[:,None].astype(np.float32)
e=np.abs(V).max(1);w=int(.04*SR);e=np.convolve(e,np.ones(w)/w,'same');a=np.clip((e-.01)/.05,0,1);k=np.exp(-1/(.45*SR));o=np.maximum(a,lfilter([1-k],[1,-k],a));o=np.clip(o*1.3,0,1);k2=np.exp(-1/(.08*SR));o=lfilter([1-k2],[1,-k2],o)
s=o>.6;r=lambda x,q:10*np.log10((x[q]**2).mean()+1e-12);M*=10**((r(V,s)-19-r(M,s))/20);duck=(10**(8*(1-np.clip(o,0,1))/20))[:,None] # boşluklarda müzik 8 dB açılır
A=np.zeros((N,2),np.float32);tr=yuk('/home/claude/fanspor-insta/video/sfx/tribun.mp3');q=len(tr);tr*=np.minimum(1,np.minimum(np.arange(q)/(.6*SR),(q-np.arange(q))/(2*SR)))[:,None];tr=sosfilt(butter(1,3500,'low',fs=SR,output='sos'),tr,axis=0);tr/=np.sqrt((tr**2).mean())
W=lambda x,n=0:[c['s'] for c in K if c['w'].strip('.,').lower()==x][n]
for c,d in((W('havalandı'),-31),(W('kalktı'),-29),([c['e'] for c in K if c['w']=='attı.'][-2],-32)):
    i=int(c*SR);A[i:i+q]+=(tr*10**(d/20))[:N-i].astype(np.float32)
mix=V+M*duck.astype(np.float32) # tribün sesi (A) yok: hışırtı gibi duyuluyor
print('konusma-muzik',round(r(V,s)-r(M*duck,s),1));wavfile.write('/home/claude/w/uham.wav',SR,(mix/max(1,np.abs(mix).max())).astype(np.float32))
f='acompressor=threshold=-14dB:ratio=1.6:attack=20:release=200';x=subprocess.run(['ffmpeg','-hide_banner','-i','/home/claude/w/uham.wav','-af',f+',ebur128','-f','null','-'],capture_output=True,text=True).stderr;vol=-14.2-float(x.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/w/uham.wav','-af',f+f',volume={vol:.2f}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=4:release=80,aresample=48000','-ar',str(SR),'-c:a','pcm_s16le','/home/claude/fanspor-insta/video/remotion/public/uzun/miks.wav'],check=True);print('tamam',vol)
