"""Anlatimi dizer: paragraf baslari anlatim_bas_b / anlatim_bas_b2'den (duz ayar), geri kalan cumleler eski kayitlardan.
Kesimler yalniz cumle arasi sessizligin en sessiz yerinden. Cikti: ses/anlatim.wav + ses/zaman.json"""
import json,os,re,subprocess,sys,numpy as np,soundfile as sf
B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B,B+'/../..'];O=B+'/ses/';os.makedirs(O,exist_ok=True);SR=48000
from paragraf_basi import Y,B1
from okunus import duzelt
M=json.load(open(B+'/metin_son.json'));DUZ={'b01','b02a','b02b','b03a','b05a','b08'};ATLA={('b07',2,0)}
BAS=3.4;ARA=.62;BOLUM=4.2;KUY=20.0
class Kayit:
    def __init__(s,yol):
        J=json.load(open(yol+'.json'));H=J['hiza'];s.c=''.join(H['characters']);s.b,s.e=H['character_start_times_seconds'],H['character_end_times_seconds'];s.f=0
        w='/tmp/k_'+yol.split('/')[-2]+yol.split('/')[-1]+'.wav';subprocess.run(['bash',B+'/../../ses_ton.sh',yol+'.mp3',w],check=True);y,_=sf.read(w);s.y=y if y.ndim==1 else y.mean(1)
        s.W=[x for x in J['yazi']['words'] if x.get('type')=='word']
    def orta(s,a,b):
        n=int(.02*SR);i0,i1=max(0,int((a-.03)*SR)),int((b+.03)*SR);e=[np.abs(s.y[i:i+n]).mean() for i in range(i0,max(i0+1,i1-n),n//4)];return i0+int(np.argmin(e))*(n//4)+n//2
    def bul(s,t,ilerle=True):
        k=s.c.find(t,s.f)
        if k<0: t=t.replace('Nou Kampta','Nou Kampda');k=s.c.find(t,s.f)
        if k<0: raise SystemExit('metin yok: '+t[:60])
        z=k+len(t)
        if ilerle: s.f=z
        j=k-1
        while j>=0 and not s.c[j].isalnum(): j-=1
        q=z-1
        while not s.c[q].isalnum(): q-=1
        r=z
        while r<len(s.c) and not s.c[r].isalnum(): r+=1
        ta,te=s.b[k],s.e[q];a=max(0,int((ta-.12)*SR)) if j<0 else s.orta(s.e[j],ta);b=min(len(s.y),int((te+.45)*SR)) if r>=len(s.c) else s.orta(te,s.b[r]);return a,b,ta,te
    def kel(s,ta,te): return [w for w in s.W if ta-.12<=(w['start']+w['end'])/2<=te+.12]
Kb={n:Kayit(B+f'/anlatim_bas_{n}/bas_1') for n in('b','b2')};YB={}
for y in Y:
    k=Kb['b' if y[:2] in B1 else 'b2'];YB[y[:2]]=(k,)+k.bul(duzelt(y[3]))
o=[np.zeros(int(BAS*SR))];T=len(o[0]);Z=[]
def ekle(k,a,b,ta,te,cz):
    global T
    x=k.y[a:b].copy();f=int(.008*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);W=[w for w in k.kel(ta,te) if a/SR-.02<=(w['start']+w['end'])/2<=b/SR];cz.append([[w['text'],round((T-a)/SR+w['start'],2),round((T-a)/SR+w['end'],2)] for w in W]);o.append(x);T+=len(x)
def bos(s):
    global T
    n=int(s*SR);o.append(np.zeros(n));T+=n
S=list(M)
for n,i in enumerate(S):
    k=Kayit(B+('/anlatim_duz/' if i in DUZ else '/anlatim/')+i+'_1');bas=T;cz=[]
    for p,t in enumerate(M[i].split('\n\n')):
        c=[x for x in re.split(r'(?<=[.!?])\s+',t.strip()) if x];u=next((y for y in Y if y[:2]==(i,p)),None)
        if p and not (i,p-0,0) in ATLA: bos(.28)
        if u: ekle(*YB[(i,p)],cz)
        # kalan cumleler tek parca halinde (aralari kesilmeden)
        kal=[x for q,x in enumerate(c) if q>=(u[2] if u else 0) and (i,p,q) not in ATLA]
        for x in c[:len(c)-len(kal)]: k.bul(duzelt(x))
        if kal:
            if u: bos(.12)
            r=[k.bul(duzelt(x)) for x in kal];ekle(k,r[0][0],r[-1][1],r[0][2],r[-1][3],cz)
    Z.append(dict(id=i,bas=round(bas/SR,2),son=round(T/SR,2),cumle=cz));bos(KUY if n==len(S)-1 else (ARA if S[n+1][:3]==i[:3] else BOLUM))
o=np.concatenate(o);sf.write(O+'anlatim.wav',o,SR,subtype='PCM_16');json.dump(Z,open(O+'zaman.json','w'),ensure_ascii=False);print('toplam',round(len(o)/SR/60,2),'dk')
