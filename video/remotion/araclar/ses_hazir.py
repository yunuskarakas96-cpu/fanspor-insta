import numpy as np,subprocess,json
from scipy.io import wavfile
from scipy.signal import stft,istft,butter,sosfiltfilt
sr,x=wavfile.read('k.wav');m=x[:,1].astype(float)
# hafif gürültü azaltma (oda sesi 0.95-1.35 ve 24.6-24.95'ten)
f,t,Z=stft(m,sr,nperseg=2048,noverlap=1536);n=np.concatenate([np.abs(Z[:,(t>.95)&(t<1.4)]),np.abs(Z[:,(t>24.6)&(t<24.95)])],1).mean(1)[:,None]
g=np.clip(1-1.6*n/np.maximum(np.abs(Z),1e-12),.18,1);g=(np.roll(g,1,1)+g*2+np.roll(g,-1,1))/4;_,y=istft(Z*g,sr,nperseg=2048,noverlap=1536);y=y[:len(m)]
wavfile.write('t.wav',sr,(y/np.abs(y).max()*.7).astype(np.float32))
S=np.abs(Z[:,(t>1.5)&(t<46)])**2;o=S.mean(1);b=[(60,120),(120,200),(200,350),(350,600),(600,1200),(1200,2500),(2500,4500),(4500,7000),(7000,12000)];ref=10*np.log10(o[(f>600)&(f<1200)].mean());print([(k,round(10*np.log10(o[(f>=k[0])&(f<k[1])].mean())-ref,1)) for k in b])
AF="highpass=f=70,equalizer=f=140:t=q:w=1:g=2.5,equalizer=f=300:t=q:w=1.1:g=-2.5,equalizer=f=3500:t=q:w=1:g=2,equalizer=f=9000:t=h:w=4000:g=1.5,deesser=i=0.25,acompressor=threshold=-20dB:ratio=3:attack=8:release=160:makeup=2,acompressor=threshold=-12dB:ratio=2:attack=2:release=80"
subprocess.run(['ffmpeg','-y','-v','error','-i','t.wav','-af',AF,'-ar','48000','-c:a','pcm_f32le','ses.wav'],check=True)
# satırlar: (bas, bit) kaynakta
L=[(1.54,2.80),(3.46,4.50),(5.34,7.74),(8.44,9.32),(9.56,10.18),(11.06,12.58),(12.90,14.02),(14.54,15.04),(15.82,17.10),(17.60,19.36),(19.98,21.10),(21.42,22.84),(23.34,24.52),(25.04,27.12),(27.54,28.44),(28.76,29.20),(29.76,32.50),(33.26,34.02),(34.34,35.68),(36.26,36.80),(37.02,37.52),(37.92,40.16),(42.20,43.84),(44.26,46.34)]
s2,q=wavfile.read('ses.wav');e=lambda a,b:20*np.log10(np.sqrt((q[int(a*s2):int(b*s2)]**2).mean())+1e-9)
for i,(a,b) in enumerate(L,1):print(i,round(b-a,2),round(e(a,b),1),'önce',round(e(a-.10,a-.03),0),'sonra',round(e(b+.05,b+.15),0))
json.dump(L,open('satir.json','w'))
