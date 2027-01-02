"""'Fransızlar durur mu...' yerine kullanıcının cümlesi: ham.wav içinde 21.75-26.95 arası değişir, süre aynı kalır."""
import numpy as np,subprocess,json,os
from scipy.io import wavfile
P=os.path.dirname(os.path.abspath(__file__));SR=44100
def oku(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
h=oku(P+'/ham.mp3');d=oku(P+'/anlatim_duzelt/d_1.mp3');W=json.load(open(P+'/anlatim_duzelt/d_1.json'))['yazi']['words'];W=[w for w in W if w['type']=='word']
def ses(x,a,b):
    x=x[int(a*SR):int(b*SR)];x=x[:len(x)//441*441].reshape(-1,441);e=(x**2).mean(1);return 10*np.log10(np.sort(e)[-len(e)//3:].mean())
def sus(x,a,b): # en sessiz nokta
    n=441;i=np.arange(int(a*SR),int(b*SR)-n,100);return (i[np.argmin([(x[k:k+n]**2).sum() for k in i])]+n//2)/SR
g=10**((ses(h,16.8,21.6)-ses(d,2,7))/20);print('kazanç',g)
c0,c1=sus(h,21.62,21.9),sus(h,26.7,27.1);a0,a1,a2=sus(d,7.1,7.5),sus(d,10.42,10.74),sus(d,11.8,12.28);print(c0,c1,a0,a1,a2)
k1,k2=22.10-7.52,25.52-10.76 # kaydırmalar
o=h.copy();F=int(.012*SR)
i0,i1=int(c0*SR),int(c1*SR);dip=h[i0:i1]*0;o[i0:i1]=dip;r=np.linspace(0,1,F)
o[i0:i0+F]=h[i0:i0+F]*(1-r);o[i1-F:i1]=h[i1-F:i1]*r
for a,b,k in((a0,a1,k1),(a1,a2,k2)):
    x=d[int(a*SR):int(b*SR)].copy()*g;x[:F]*=r;x[-F:]*=r[::-1];j=int((a+k)*SR);o[j:j+len(x)]+=x;print('yer',a+k,b+k)
wavfile.write('/tmp/kp/ham.wav',SR,np.stack([o,o],1).astype(np.float32));subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/kp/ham.wav','-b:a','192k',P+'/ham_v2.mp3'],check=True)
q=P+'/../../remotion/src/prens_kelimeler.json';K=json.load(open(q));K=[x for x in K if not 21.9<x['s']<27]
Y=[x for x in W if 7.5<=x['start']<12];assert len(Y)==12,len(Y)
N=[{'w':t,'s':round(x['start']+(k1 if x['start']<10.5 else k2),2),'e':round(x['end']+(k1 if x['start']<10.5 else k2),2)} for t,x in zip("Ama Fransızlar oyuna devam edip pozisyonu golle bitiriyor, hakem de golü veriyor.".split(),Y)]
K=sorted(K+N,key=lambda x:x['s']);json.dump(K,open(q,'w'),ensure_ascii=False);print(N)
