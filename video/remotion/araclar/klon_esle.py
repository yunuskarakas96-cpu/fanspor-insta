"""Netlestirme modeli YOK: begenilen tonun (m_1_eski) frekans dengesi, dogal okumaya yalniz EQ ile verilir."""
import numpy as np,librosa,json
from scipy.signal import welch,firwin2,fftconvolve
from scipy.ndimage import gaussian_filter1d
from scipy.io import wavfile
SR=48000;x=librosa.load('m1_wsola.wav',sr=SR)[0];h=librosa.load('m_1_eski.wav',sr=SR)[0]
def lt(z):
    n=len(z)//2400;r=(z[:n*2400].reshape(n,2400)**2).mean(1);k=np.repeat(r>np.percentile(r,45),2400);return welch(z[:n*2400][k],SR,nperseg=4096)
f,a=lt(x);f,b=lt(h);g=10*np.log10((b+1e-14)/(a+1e-14));lf=np.linspace(np.log2(50),np.log2(24000),400);gl=gaussian_filter1d(np.interp(lf,np.log2(np.maximum(f,20)),g),9)
gl-=np.interp(np.log2(1000),lf,gl);gl=np.clip(gl,-14,15);gl[lf>np.log2(11000)]=np.minimum(gl[lf>np.log2(11000)],6);gl[lf<np.log2(70)]=-20
print({int(q):round(float(np.interp(np.log2(q),lf,gl)),1) for q in(80,125,200,400,1000,2000,3500,5000,7000,9000,12000)})
fr=np.linspace(0,SR/2,2049);G=10**(np.interp(np.log2(np.maximum(fr,50)),lf,gl)/20);G[0]=0
y=fftconvolve(x,firwin2(4097,fr/(SR/2),G),'same')
EK={'İki iki.':.5,'bitireceksin?':.28,'kim var?':.22,'yapmamışlar.':.25,'süre de bitiyor.':.12,'millî maç bu.':.12,'tur onların.':.12}
B=json.load(open('m_1_es.json'));C=json.load(open('m_1_ag.json'))['c'];o=[];s0=0
for (_,m,_2),(u,v,t) in zip(B,C):
    for w,d in EK.items():
        if t.endswith(w) and 'üç iki' not in t:
            i=int(m*SR);p=y[s0:i].copy();n=int(.03*SR);p[-n:]*=np.linspace(1,0,n)**.5
            if s0:p[:n]*=np.linspace(0,1,n)**.5
            o+=[p,np.zeros(int(d*SR))];s0=i
p=y[s0:].copy();p[:1440]*=np.linspace(0,1,1440)**.5;o+=[p,np.zeros(int(.25*SR))];o=np.concatenate(o);wavfile.write('eq_h.wav',SR,(o/np.abs(o).max()*.9).astype(np.float32));print(len(o)/SR)
