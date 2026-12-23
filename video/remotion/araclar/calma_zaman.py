"""3. bölüme 'sakin olun' golü ve cümlesi: film_zaman.json'u kaydırır (birlestir.py'den SONRA bir kez çalıştır), ses parçalarını yazar."""
import json,sys,numpy as np;sys.path.insert(0,'/tmp/claude-0/duello')
from scipy.io import wavfile
import birlestir as Q
R='/home/claude/fanspor-insta/video/remotion/src/film_zaman.json';C='/tmp/claude-0/duello/satir/';K=187/24;Z=json.load(open(R));B=Z['3'];L=B['l']
if 'Bekleyin' not in L[10]['x']:
    x,z,s,cs,ce,RR,o,j=Q.mini('anlatim_calma/ca_1');r=RR[1];y=Q.nefes(x,z,s,cs,ce,r);wavfile.write(C+'3_11.wav',44100,y.astype(np.float32));T=50.75;m="O an, doksan dokuz bin kişiye şunu söylüyordu: Sakin olun. Bekleyin. Ben buradayım.";t=s[r['u']:r['v']];i=0;w=[]
    for k in m.split():i=t.index(k,i);w.append([k,round(T+max(0,cs[r['u']+i]-r['t0']),3)]);i+=len(k)
    L[10]={'t':T,'d':round(len(y)/44100,3),'x':m,'w':w}
    for l in L[11:]:l['t']=round(l['t']+K,3);l['w']=[[k,round(v+K,3)] for k,v in l['w']]
    B['sure']=round(B['sure']+K,3);json.dump(Z,open(R,'w'),ensure_ascii=False)
sr,x=wavfile.read(C+'3_10.wav');f=int(.02*sr)
for n,(a,b) in zip('abc',((0,1.9),(1.9,3.3),(3.3,99))):
    y=x[int(a*sr):int(min(b*sr,len(x)))].copy();y[-f:]*=np.linspace(1,0,f);
    if a:y[:f]*=np.linspace(0,1,f)
    wavfile.write(C+f'3_10{n}.wav',sr,y);print(n,len(y)/sr)
print(B['sure'],[(l['t'],l['d'],l['x'][:30]) for l in L[9:]])
