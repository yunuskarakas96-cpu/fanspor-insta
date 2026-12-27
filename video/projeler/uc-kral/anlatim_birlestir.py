"""Anlatım parçalarını yumuşak tonla işler, bölümleri boşluklarla dizer. Çıktı: ses/anlatim.wav + ses/zaman.json.
DUZ: baştaki yönerge cümlesi atılarak düz tonda yeniden okunan parçalar. Kesim yalnız cümle arası sessizliğin ortasından."""
import json,os,re,subprocess,numpy as np,soundfile as sf
B=os.path.dirname(os.path.abspath(__file__));O=B+'/ses/';os.makedirs(O,exist_ok=True);SR=48000
S='b01 b02a b02b b03a b03b b03c b04a b04b b04c b05a b05b b05c b06a b06b b06c b07 b08'.split()
DUZ={'b01','b02a','b02b','b03a','b05a','b08'}
AT={'b05a':[1]}  # atılacak cümle sırası (yönerge cümlesinden sonra): "Onun hikâyesi aslında çok iyi başlamıştı."
def cumle(W):
    o=[];c=[]
    for w in W:
        c.append(w)
        if re.search(r'[.!?]["”]?$',w['text']): o.append(c);c=[]
    return o+([c] if c else [])
def orta(y,a,b):  # a-b sn arasındaki en sessiz yer
    n=int(.02*SR);i0,i1=int((a-.02)*SR),int((b+.02)*SR);e=[np.abs(y[i:i+n]).mean() for i in range(i0,max(i0+1,i1-n),n//4)];return i0+int(np.argmin(e))*(n//4)+n//2
BAS=3.4;ARA=.8;BOLUM=4.2;KUY=20.0
o=[np.zeros(int(BAS*SR))];T=len(o[0]);Z=[]
for n,i in enumerate(S):
    k=B+('/anlatim_duz/' if i in DUZ else '/anlatim/')+i+'_1'
    subprocess.run(['bash',B+'/../../ses_ton.sh',k+'.mp3',f'/tmp/{i}.wav'],check=True);y,_=sf.read(f'/tmp/{i}.wav');y=y if y.ndim==1 else y.mean(1)
    C=cumle([w for w in json.load(open(k+'.json'))['yazi']['words'] if w.get('type')=='word']);at={0}|{1+q for q in AT.get(i,[])} if i in DUZ else set()
    par=[];son=0
    for q,c in enumerate(C):
        a=0 if q==0 else orta(y,C[q-1][-1]['end'],c[0]['start']);b=len(y) if q==len(C)-1 else orta(y,c[-1]['end'],C[q+1][0]['start'])
        if q not in at: par.append((a,b,c))
    if i in DUZ: print(i,'atılan:',[' '.join(w['text'] for w in C[q]) for q in sorted(at)])
    bas=T;cz=[]
    for q,(a,b,c) in enumerate(par):
        x=y[a:b].copy();f=int(.006*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
        cz.append([[w['text'],round((T-a)/SR+w['start'],2),round((T-a)/SR+w['end'],2)] for w in c]);o.append(x);T+=len(x)
    Z.append(dict(id=i,bas=round(bas/SR,2),son=round(T/SR,2),cumle=cz))
    g=KUY if n==len(S)-1 else (ARA if S[n+1][:3]==i[:3] else BOLUM);o.append(np.zeros(int(g*SR)));T+=int(g*SR)
o=np.concatenate(o);sf.write(O+'anlatim.wav',o,SR,subtype='PCM_16');json.dump(Z,open(O+'zaman.json','w'),ensure_ascii=False);print('toplam',round(len(o)/SR/60,2),'dk')
