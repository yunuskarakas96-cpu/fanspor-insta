"""Seçilen seslendirmelerden cümleleri temiz keser, nefesleri kısar, film_zaman.json'u yazar."""
import sys,json,re,os,numpy as np;sys.path.insert(0,'/tmp/claude-0/duello')
import kes;from kes import *
from scipy.io import wavfile
K='/home/claude/fanspor-insta/video/projeler/duello-uzun/';R0='/home/claude/fanspor-insta/video/remotion/src/film_zaman.json';C='/tmp/claude-0/duello/satir/';os.makedirs(C,exist_ok=True)
TAKE={0:2,1:1,2:2,3:1,4:1,5:2,6:2,7:2,8:1,9:1,10:1}
OZEL={(0,2):('anlatim_gel/gb_3',1),(2,7):('anlatim_kafa/c_1',1),(3,10):('anlatim_nou/n3a_2',1),(6,7):('anlatim_nou/n6b_2',1),(8,1):('anlatim_nou/n8b_1',0),
(0, 13): ('anlatim_messi/m00x13_3', 1), (0, 18): ('anlatim_messi/v00x18_1', 1), (0, 24): ('anlatim_messi/m00x24_1', 1), (1, 6): ('anlatim_messi/m01x06_3', 1), (3, 8): ('anlatim_messi/m03x08_2', 1), (4, 2): ('anlatim_messi/v04x02_2', 1), (5, 2): ('anlatim_messi/v05x02_3', 1), (5, 6): ('anlatim_messi/m05x06_4', 1), (5, 9): ('anlatim_messi/m05x09_1', 1), (5, 11): ('anlatim_messi/v05x11_1', 1), (7, 11): ('anlatim_messi/m07x11_1', 1), (8, 9): ('anlatim_messi/v08x09_1', 1), (9, 3): ('anlatim_messi/v09x03_3', 1), (9, 12): ('anlatim_messi/m09x12_1', 1), (10, 2): ('anlatim_messi/m10x02_1', 1), (10, 3): ('anlatim_messi/m10x03_3', 1), (10, 7): ('anlatim_messi/m10x07_3', 1), (10, 8): ('anlatim_messi/m10x08_1', 1)}
def dosya(yol):
    """bağımsız mini kayıt: satırlar metinden (boş satırla ayrık)"""
    d=os.path.dirname(yol);ad=os.path.basename(yol);p=json.load(open(K+d+'/plan.json')) if 0 else None
    j=json.load(open(K+yol+'.json'));s=''.join(j['hiza']['characters']);return s.split('\n\n')
def mini(yol):
    L=dosya(yol);eB,eo,eP,eE=kes.B,kes.oku,kes.P,kes.EK
    kes.B={99:[(l,0) for l in L]};kes.oku=lambda x:x;kes.EK={}
    d,ad=yol.split('/');n,k=ad.rsplit('_',1);y=f'{K}{d}/';kes.P=y;import shutil
    for u in('mp3','json'):
        if not os.path.exists('/tmp/claude-0/duello/mini'):os.makedirs('/tmp/claude-0/duello/mini')
        shutil.copy(f'{K}{yol}.{u}',f'/tmp/claude-0/duello/mini/b99_1.{u}')
    kes.P='/tmp/claude-0/duello/mini/';r=kes.analiz(99,1);kes.B,kes.oku,kes.P,kes.EK=eB,eo,eP,eE;return r
def nefes(x,z,s,cs,ce,r):
    """cümle içi duraklardaki nefesi kısar"""
    a,b=int(r['t0']*SR),int(r['t1']*SR);g=np.zeros(b-a)
    for m in re.finditer(r'[.,!?:]+\s+',s[r['u']:r['v']]):
        i=r['u']+m.start()-1;q=r['u']+m.end()
        if q>=len(cs):continue
        t0,t1=int((ce[i]-.02)/.005),int((cs[q]+.10)/.005);w=z[t0:t1];sess=w<r['pk']-21;k=0
        while k<len(sess):
            if sess[k]:
                e=k
                while e<len(sess) and sess[e]:e+=1
                if e-k>=20:g[max(0,int((t0+k+5)*.005*SR)-a):max(0,int((t0+e-6)*.005*SR)-a)]=-22
                k=e
            k+=1
    h=int(.035*SR);g=np.convolve(g,np.hanning(h)/np.hanning(h).sum(),'same');y=x[a:b].copy()*10**(g/20)
    f=int(.010*SR);h2=int(.07*SR);y[:f]*=np.linspace(0,1,f);y[-h2:]*=np.cos(np.linspace(0,np.pi/2,h2))**1.5;return y
if __name__=='__main__':
    eski=json.load(open('/tmp/claude-0/duello/film_zaman_eski.json'));yeni={};acilis=[]
    for b in range(11):
        x,z,s,cs,ce,R,o,j=kes.analiz(b,TAKE[b]);l=[];kay=0
        for n,(r,(m,_)) in enumerate(zip(R,B[b]),1):
            X,ZZ,S_,Cs,Ce,r_=x,z,s,cs,ce,r
            if (b,n) in OZEL:
                yol,i=OZEL[(b,n)];X,ZZ,S_,Cs,Ce,RR,_,_=mini(yol);r_=RR[i]
            y=nefes(X,ZZ,S_,Cs,Ce,r_);wavfile.write(C+f'{b}_{n}.wav',SR,y.astype(np.float32));d=len(y)/SR
            t=S_[r_['u']:r_['v']];ws=[r_['u']+q.start() for q in re.finditer(r'\S+',t)];ek=ekran(m).split();assert len(ws)==len(ek),(b,n,t,ek)
            if b==0:acilis.append([n,round(d,3),ekran(m)]);continue
            E=eski[str(b)]['l'][n-1];T=E['t']+kay+{(9,12):-.27,(10,3):.2}.get((b,n),0);l.append({'t':round(T,3),'d':round(d,3),'x':ekran(m),'w':[[k,round(T+max(0,Cs[i]-r_['t0']),3)] for k,i in zip(ek,ws)]})
            son=eski[str(b)]['l'][n]['t']+kay if n<len(R) else eski[str(b)]['sure']+kay;bos=son-(T+d)
            if b==8 and n==2:kay=round((T+d+.95-son)*24)/24;bos+=kay
            if bos<.3:print('DAR',b,n,round(bos,2),ekran(m))
        if b:yeni[str(b)]={'sure':round(eski[str(b)]['sure']+kay,3),'l':l};
        if kay:print('kayma',b,kay)
    json.dump(yeni,open(R0,'w'),ensure_ascii=False);json.dump(acilis,open(C+'acilis.json','w'),ensure_ascii=False);print(acilis)
