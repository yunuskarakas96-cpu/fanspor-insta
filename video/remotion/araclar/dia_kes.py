import numpy as np,json,subprocess
from scipy.io import wavfile
from scipy.signal import resample_poly
from ses2 import S,sinir,ham
SR=48000;KAY=.007
sid=wavfile.read('sidon48.wav')[1].astype(np.float64);raw=resample_poly(ham,160,147)
B=[]
for a,b,g,t in S:
    p=sinir(a,b);p=[q for q in p if q[1]-q[0]>.1];B.append([float(p[0][0]),float(p[-1][1]),g,t])
i=[k for k,q in enumerate(B) if q[3].startswith('Kim')][0];B[i][0]=97.45  # oncesi 'sorusturuyorlardi'nin sonu
B[0][0]=8.515  # 'Ve' disarida
B[0][3]="Bu adam tek bir telefon sayesinde Premier Lig'de sahaya çıkıyor, maç yapıyor."
def kur(x,kay):
    o=np.zeros(int(70*SR));T=.05;seg=[]
    for i,(a,b,g,t) in enumerate(B):
        on=min(.07,(a-B[i-1][1])/2 if i and 0<a-B[i-1][1]<1 else .07)
        if t.startswith('Kim'):on=.02
        if t.startswith('Bu adam'):on=-.002
        arka=min(.20,(B[i+1][0]-b)/2 if i+1<len(B) and 0<B[i+1][0]-b<1 else .20)  # kelime sonu payi
        s=x[int((a-on+kay)*SR):int((b+arka+kay)*SR)].copy();f=int((.012 if t.startswith(('Kim','Bu adam')) else .02)*SR);k=int(min(.09,arka*.6)*SR);s[:f]*=np.linspace(0,1,f);s[-k:]*=np.cos(np.linspace(0,np.pi/2,k))
        j=int((T-on)*SR);j=max(j,0);o[j:j+len(s)]+=s;seg.append([round(T,3),round(T+b-a,3),t]);T+=b-a+max(g+.06,.22)
    return o[:int((T+.25)*SR)],seg
if __name__=='__main__':
    for ad,x,k in(('ham3',raw,0),('sid3',sid,KAY)):
        o,seg=kur(x,k);wavfile.write(ad+'.wav',SR,(o/np.abs(o).max()*.9).astype(np.float32))
    json.dump(seg,open('seg3.json','w'),ensure_ascii=False)
    for s in seg:print(*s)
    print(len(o)/SR)
