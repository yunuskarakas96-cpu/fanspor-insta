# iki seslendirmeyi birleştirir: duraklar uzar, kısık gerçek nefes ve oda tonu eklenir; kelime zamanlarını yazar
import numpy as np,subprocess,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;P='/home/claude/fanspor-insta/video/projeler/';U=P+'ronaldo-messi-uzun/';rng=np.random.default_rng(5)
def oku(f,ton=True):
    if ton:subprocess.run(['bash','/home/claude/fanspor-insta/video/ses_ton.sh',f,'/tmp/t.wav'],check=True);f='/tmp/t.wav'
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
db=lambda x:10*np.log10((x**2).mean()+1e-12)
A=oku(P+'ronaldo-messi-36/ses.mp3');B=oku(U+'anlatim/u_1.mp3')
ka=[]
for x in json.load(open(P+'ronaldo-messi-36/zamanlama.json'))['kelimeler']:
    if x['w'].strip() in ',.!?:' and ka:ka[-1][0]+=x['w'].strip()
    else:ka.append([x['w'].strip(),x['s'],x['e']])
SENCE=next(x[1] for x in ka if x[0]=='Sence');ka=ka[:next(i for i,x in enumerate(ka) if x[0]=='Sence')]
j=json.load(open(U+'anlatim/u_1.json'))['yazi']['words'];kb=[[x['text'],x['start'],x['end']] for x in j if x['type']!='spacing']
kb=kb[:next(i for i,x in enumerate(kb) if x[0]=='peşinde.')+1]
C=oku(U+'anlatim_bitis2/t100_2.mp3');kc=[[x['text'],x['start'],x['end']] for x in json.load(open(U+'anlatim_bitis2/t100_2.json'))['yazi']['words'] if x['type']=='word'];kc=kc[next(i for i,x in enumerate(kc) if x[0].startswith('Yani')):]
def bosluk(a,s,e): # iki kelime arasındaki en sessiz nokta
    i,k=int(s*SR),int(e*SR)
    if k-i<960:return (s+e)/2
    h=240;q=[(a[i+n*h:i+n*h+480]**2).mean() for n in range((k-i)//h)];return s+(np.argmin(q)*h+240)/SR
# nefes bankası (ses kopyasının kendi nefesi)
N=[]
for f,L in(('n1_1',[(.03,.52),(1.56,1.99),(3.02,3.5),(4.72,5.1),(6.22,6.6),(7.88,8.28)]),('n1_2',[(1.52,1.98),(3.06,3.45),(4.74,5.1),(6.2,6.58),(7.74,8.1)])):
    q=oku(U+f'anlatim_nefes/{f}.mp3')
    for a,b in L:
        x=q[int(a*SR):int(b*SR)].copy();x=sosfilt(butter(2,[180,6800],'band',fs=SR,output='sos'),x);n=len(x);f1,f2=int(.12*SR),int(.09*SR);x[:f1]*=np.linspace(0,1,f1)**1.5;x[-f2:]*=np.linspace(1,0,f2)**1.2;N.append(x/np.sqrt((x**2).mean()))
SPK=np.mean([db(A[int(x[1]*SR):int(x[2]*SR)]) for x in ka[10:60]]);print('konusma dB',SPK)
par_a={'İlki,':.35,'Bir':0,'O':.35}
_i=bosluk(A,ka[-1][1]+.38,SENCE-.03);A=A[:int(_i*SR)];ka[-1][2]=min(ka[-1][2],_i-.02);print('kesim',_i)
def kel_oku(f):return [[x['text'].strip('"“”'),x['start'],x['end']] for x in json.load(open(U+f+'.json'))['yazi']['words'] if x['type']=='word']
def parca(a,k,i,j):
    q=[list(x) for x in k[i:j]]
    if j<len(k):
        c=bosluk(a,q[-1][1]+.55*(k[j][1]-q[-1][1]),k[j][1]-.03);a=a[:int(c*SR)];q[-1][2]=min(q[-1][2],c-.02)
    return a,q
def bul(k,*w):return next(i for i in range(len(k)) if [x[0] for x in k[i:i+len(w)]]==list(w))
X=oku(U+'anlatim_duzelt/x_2.mp3');kx=kel_oku('anlatim_duzelt/x_2');Y=oku(U+'anlatim_duzelt/y_1.mp3');ky=kel_oku('anlatim_duzelt/y_1')
i1=bul(ka,'Ronaldo','yirmi');i2=bul(ka,'Ronaldo','maçın');A1=parca(A,ka,0,i1);A2=parca(A,ka,i2,len(ka))
j1=[i for i,x in enumerate(kx) if x[0]=='Ronaldo'];X1=parca(X,kx,j1[0],j1[1])
b1=bul(kb,'El','Clásico');b2=bul(kb,'Bir','gece','Messi,');B1=parca(B,kb,0,b1);B2=parca(B,kb,b2,len(kb))
y1=next(i for i,x in enumerate(ky) if x[0]=='El');y2=bul(ky,'Bir','gece');Y1=parca(Y,ky,y1,y2)
Q=oku(U+'anlatim_yemek/q_2.mp3');kq=kel_oku('anlatim_yemek/q_2');A2=parca(A,ka,i2,bul(ka,'On','iki','yıl,'));Q1=parca(Q,kq,bul(kq,'Topu','topu'),bul(kq,'Bu','sayılara'))
G=oku(U+'anlatim_duz2/d_1.mp3');kg=kel_oku('anlatim_duz2/d_1');G1=parca(G,kg,bul(kg,'Yani','arada'),bul(kg,"2019'da",'bir'));Q1=parca(Q,kq,bul(kq,"2019'da",'bir'),bul(kq,'Bu','sayılara'))
H=oku(U+'anlatim_duz/ct_1.mp3');kh=kel_oku('anlatim_duz/ct_1');Y1=parca(H,kh,next(i for i,x in enumerate(kh) if x[0].startswith('2009')),bul(kh,'Bir','gece'))
cik=[];NEF=[];K=[];BAS=1.4;t=BAS;son=0;ns=[]
def ekle(a,kel,ek,ilk):
    global t,son
    i0=0;bas=max(0,kel[0][1]-.05)
    for i in range(len(kel)):
        bitis=i==len(kel)-1;sonraki=None if bitis else kel[i+1]
        nokta=kel[i][0][-1] in '.?!:'
        if bitis or (nokta and sonraki[1]-kel[i][1]>.3):
            c=min(len(a)/SR,kel[i][2]+.3) if bitis else bosluk(a,min(kel[i][2]+.05,sonraki[1]-.2) if sonraki[1]-kel[i][2]>.2 else kel[i][1]+.55*(sonraki[1]-kel[i][1]),sonraki[1]-.03)
            seg=a[int(bas*SR):int(c*SR)].copy();f=int(.008*SR);seg[:f]*=np.linspace(0,1,f);seg[-f:]*=np.linspace(1,0,f);cik.append((t,seg))
            for q in kel[i0:i+1]:K.append(dict(w=q[0],s=round(q[1]-bas+t,3),e=round(q[2]-bas+t,3)))
            t+=len(seg)/SR;i0=i+1
            if not bitis:
                bas=c;y=sonraki[0];x=ek(kel,i);t+=x
                bs=t+(sonraki[1]-c) # sonraki kelimenin çıktıdaki anı
                if x>=.12 and (bs-son)>4.6:nefes(bs)
def nefes(bs):
    global son
    x=N[int(rng.integers(len(N)))] if not ns else N[(ns[-1][2]+int(rng.integers(1,len(N)-1)))%len(N)];k=[i for i,y in enumerate(N) if y is x][0]
    g=10**((SPK-27.5+rng.uniform(-2,1.5))/20);d=len(x)/SR;NEF.append((bs-.05-d,x*g*10**(-12/20)));ns.append((round(bs-.05-d,2),round(d,2),k));son=bs
def ek_a(kel,i):
    w=kel[i+1][0];n=kel[i+2][0] if i+2<len(kel) else ''
    if (w,n) in(('İlki,','yirmi'),('Bir','yıl'),('O','yaz'),('İki','bin'),('Nisan','iki'),('Son','maç'),('Otuz','altı'),('Ronaldo','yıllar'),('Belki','de')):return .45
    return .16 if rng.random()<.6 else .05
def ek_b(kel,i):
    w=kel[i+1][0];n=kel[i+2][0] if i+2<len(kel) else ''
    if (w,n) in(('Ama','ondan'),('El','Clásico'),('Bir','gece'),('Messi','bir'),('Kaybettikleri','geceler'),('Bir','gün'),('O','yüzden'),('Sizin','aklınızda')):return .55 if w!='Bir' or n!='gece' or kel[i][0].startswith('istemedik') else .3
    return .17 if rng.random()<.65 else .05
def ek_y(kel,i):return .12 if kel[i+1][0] in('Ertesi','Bu') else .04
def ek_c(kel,i):return .42 if kel[i+1][0]=='Hangisi' else .5 if kel[i+1][0]=='Sizin' else .1
nefes(BAS+.05);ekle(*A1,ek_a,True);t+=.12;ekle(*X1,lambda k,i:.05,False);t+=.16;ekle(*A2,ek_a,False);t+=1.5;t-=1.5;t+=.22;ekle(*G1,lambda k,i:.05,False);t+=.4;ekle(*Q1,lambda k,i:.42 if k[i+1][0].startswith('2019') else .3 if k[i+1][0]=='Düşünsene,' else .06,False);t+=1.4
# sonrası eski sürümle kare kare aynı kalsın: kayma tam kare, rastgele akış aynı
import pickle
_e=82.83197916666664;t=_e+np.ceil((t-_e)*30)/30;_s,_n=pickle.load(open('/home/claude/w/uzun_rng.pkl','rb'));rng.bit_generator.state=_s;ns.append(_n);print('kayma kare',(t-_e)*30)
bB=t;son=0;nefes(t+.05);ekle(*B1,ek_b,False);t+=.6;nefes(t+.05);ekle(*Y1,ek_y,False);t+=.45;_e2,_s,_n=pickle.load(open('/home/claude/w/uzun_rng2.pkl','rb'));_x=_e2+np.round((t-_e2)*30)/30;print('kayma2',(_x-_e2)*30);t=_x;rng.bit_generator.state=_s;ns.append(_n);ekle(*B2,ek_b,False);t+=.62;nefes(t+.05);ekle(C,kc,ek_c,False);SON=t
D=SON+5.0;V=np.zeros(int(D*SR),np.float32)
for a,x in cik:
    i=max(0,int(a*SR));V[i:i+len(x)]+=x[:len(V)-i].astype(np.float32)
# kaydın kendi içindeki nefesler: kelime dışı ve konuşmadan belirgin kısık yerler 11 dB iner
e=np.sqrt(np.convolve(V**2,np.ones(1440)/1440,'same'));dis=np.ones(len(V),bool)
for q in K:dis[int((q['s']-.05)*SR):int((q['e']+.07)*SR)]=False
hed=np.where(dis&(20*np.log10(e+1e-9)<SPK-13),10**(-11/20),1.);pn=np.hanning(int(.05*SR));V*=np.convolve(hed,pn/pn.sum(),'same').astype(np.float32)
ic=[(round(a,2)) for a in np.where(np.diff((dis&(20*np.log10(e+1e-9)<SPK-13)&(20*np.log10(e+1e-9)>SPK-38)).astype(int))==1)[0]/SR]
son2=-9;kal=0
for a,x in NEF:
    if a-son2<11 or a<3:continue
    son2=a;kal+=1;i=int(a*SR);V[i:i+len(x)]+=x.astype(np.float32)
print('kalan nefes',kal)
# oda tonu: tam sessizlik yapay durur
r=sosfilt(butter(1,[60,3500],'band',fs=SR,output='sos'),rng.normal(0,1,len(V)));r/=np.sqrt((r**2).mean());V+=(r*10**(-63/20)).astype(np.float32)
wavfile.write('/home/claude/w/uzun_v.wav',SR,V);subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/w/uzun_v.wav','-b:a','192k',U+'ses.mp3'],check=True)
json.dump(K,open('/home/claude/w/uzun_k.json','w'),ensure_ascii=False);json.dump(dict(bB=bB,SON=SON,D=D,BAS=BAS),open('/home/claude/w/uzun_t.json','w'))
print('B bas',bB,'son',SON,'toplam',D,'nefes',len(ns),ns);print(' | '.join(f"{x['w']} {x['s']:.1f}" for x in K))
