import json,re
src=open('/tmp/claude-0/duello/ses.py').read();src=src.replace('D=83;','D=520;')
exec(src[:src.index('# --- anlatım')].replace("if len(sys.argv)>1:","if 0:"))
R='/home/claude/fanspor-insta/video/';Z=json.load(open(R+'remotion/src/film_zaman.json'));B={};c=0
for i in range(1,11):B[i]=c;c+=round(Z[str(i)]['sure']*24)/24
TOP=c;print('film',TOP)
for n,k in(('m1','muzik'),('m2','muzik'),('m3','muzik'),('m1','ag'),('m1','alkis'),('m1','dalga'),('m1','kalem'),('m2','bosstat'),('m2','fluor')):S[n if k=='muzik' else k]=yuk(R+f'projeler/duello-{n}/ses/{k}.mp3')
AF="highpass=f=75,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=2.2:attack=15:release=180"
V=np.zeros((N+8*SR,2));A=[]
for i in range(1,11):
    v=yuk(P+f'bolum{i:02d}/ses.mp3',AF)
    for l in Z[str(i)]['l']:
        a,b=l['s'],l['s']+l['d'];x=fade(v[int(max(0,a-.01)*SR):int((b+.03)*SR)],.012,.03);h=480;e=np.sort((x[:len(x)//h*h].reshape(-1,h,2)**2).mean((1,2)));q=10*np.log10(e[-max(5,len(e)//3):].mean())
        koy(x*10**(np.clip(-17-q,-6,9)/20),B[i]+l['t'],1,V);A.append((i,l['t'],b-a,l['x'][:26]))
V=yanki(V[:N],.045)[:N]
# --- efekt yardımcıları
ug=nz(S['ugultu']);p=nz(S['patlama']);b=nz(S['darbe']);k=nz(S['kalp']);st=nz(S['sut']);ah=nz(S['ah']);sh=nz(S['deklansor']);al=nz(S['alkis'])
UZ=np.concatenate([ug[2*SR:12*SR],ug[2*SR:12*SR][::-1]]*3)
def kal(i,a,z,g,f=6000,x=.5,y=.6):koy(fade(lp(UZ,f)[int((a*3.7%7)*SR):][:int((z-a)*SR)],x,y),B[i]+a,g)
def e(i,t,s,g,yk=0,ses=None,x=.002,y=.15):
    s=fade(s if ses is None else s[:int(ses*SR)],x,y);koy(yanki(s,yk) if yk else s,B[i]+t,g)
def gol(i,t,g=.5,f=9000,sure=7,kis=3):e(i,t,lp(p,f),g,0,sure,.03,kis)
def nabiz(i,a,z,g):koy(fade(np.concatenate([k]*4)[:int((z-a)*SR)],.6,.05),B[i]+a,g)
def W(i,n,j):return Z[str(i)]['l'][n-1]['w'][j][1]
nf=nz(S['nefes'])[int(2.4*SR):int(4*SR)];yg=nz(S['yagmur']);yg=np.concatenate([yg,yg[::-1]])
# 1
e(1,0,nz(S['dalga'])[int(1.5*SR):],.34,0,7.6,1.2,2);e(1,7.4,nz(S['dalga'])[int(1.5*SR):],.4,0,7,1,2.4);e(1,31.5,nz(S['kalem']),.30,.12,4,.1,.4);e(1,35.3,nz(S['kalem']),.24,.12,2,.05,.4);e(1,46.7,b,.16)
# 2
e(2,0,yg,.05,0,11,.6,1);kal(2,.3,11,.10,1400);kal(2,11.2,27,.20,2200,3,.02);nabiz(2,21.9,26.93,.7);e(2,26.9,st,.85,.3);gol(2,27.0,.5,9000,7.5,4);e(2,30.0,b,.3)
for q in(38.0,38.4,38.9,39.7,40.2):e(2,q,sh[int((q%1)*2*SR):],.16,0,.3,.003,.1)
gol(2,38.05,.18,1500,6,3);e(2,41.55,b,.28)
# 3
kal(3,.5,12.7,.16,1200,1.5);e(3,W(3,2,3),b,.38);gol(3,W(3,2,3),.16,1300,6,3)
kal(3,12.7,21.9,.26,5000,.3,.05);e(3,20.0,st,.4,.3);gol(3,21.85,.5,9000,7,3.5);e(3,23.05,b,.28)
kal(3,26.3,33.8,.22,4000,.4,.05);e(3,33.6,st,.45,.3);e(3,33.95,ah,.34,.1,4.5,.03,2);gol(3,34.0,.14,1800,5,3);e(3,36,b,.25)
kal(3,39.2,45.4,.30,6000,.3,.35);kal(3,45.4,49.1,.14,380,.3,.02);gol(3,42.3,.22,2500,4,2);nabiz(3,45.4,49.1,.45)
for q in(49.1,W(3,12,2)-.05,W(3,12,4)-.05,W(3,12,6)-.05):e(3,q,b,.40);gol(3,q,.16,3500,1.3,.3)
kal(3,54.3,61.6,.14,900,.4,2);[e(3,q,sh[int((q%1)*2*SR):],.10,0,.3,.003,.1) for q in(55.2,56.1,58.9,59.9)]
# 4
e(4,1.65,nz(S['isik']),.22,.4,2.2);e(4,4.75,b,.2);gol(4,4.8,.22,3000,5,2.5);e(4,9.6,b,.55,.2)
for q in range(10):e(4,13.35+q*.38,b,.13+.012*q,.3,.6)
# 5
kal(5,0,11.6,.15,700,1,1.5);e(5,11.6,b,.16);kal(5,14.6,19.4,.24,4500,.3,.05);e(5,19.4,ah,.2,.1,3,.03,1.5);gol(5,20.6,.42,8000,7,3)
gol(5,27.75,.26,4000,4,2);[e(5,W(5,8,q)-.05,b,.42+.06*q,.15) for q in(0,1,2)];e(5,W(5,9,2),b,.3);e(5,W(5,9,7),b,.3)
kal(5,42.6,52.2,.11,420,.8,1);e(5,46.15,b,.14);gol(5,52.3,.28,3500,4.4,1.2);kal(5,56.5,62.2,.06,300,.4,2)
# 6
kal(6,0,5.4,.24,3000,.6,.02);e(6,5.35,b,.5);koy(fade(lp(b,500),.001,.2),B[6]+5.35,.4);e(6,W(6,2,3)-.05,b,.35);e(6,W(6,2,4)-.05,nz(S['ag']),.5,.1);gol(6,W(6,2,4)-.05,.4,9000,2.0,.15)
kal(6,10.7,20.3,.12,500,.2,1);e(6,10.8,nz(S['kumas']),.4,.2);e(6,16.75,b,.4);e(6,16.8,sh,.09,0,2.5,.05,1)
e(6,20.4,b,.2);gol(6,25.9,.34,5000,7,3);e(6,29.8,nz(S['kumas']),.42,.2);e(6,29.85,b,.42);e(6,29.9,sh,.09,0,2.5,.05,1);e(6,34.1,b,.25)
# 7
kal(7,0,7.0,.24,5000,.5,.3);kal(7,7.0,10.9,.16,420,.3,.02);nabiz(7,7.0,10.88,.75);e(7,10.87,st,.95,.4);gol(7,11.0,.5,9000,4.6,2);e(7,13.0,al,.34,0,8.5,1.6,2);e(7,17.0,al,.22,0,8,1.5,4)
[e(7,q,sh[int((q%1)*2*SR):],.13,0,.3,.003,.1) for q in(21.5,22.1,22.4,23.3,24.4)];e(7,W(7,6,2),nf,.2,.3);e(7,32.8,al,.10,0,5,.8,2.5);kal(7,33,50,.035,1200,1,2)
# 8
bs=np.concatenate([nz(lp(UZ,240))]);koy(fade(bs[:int(21*SR)],1,1),B[8],.10);e(8,.2,nz(S['duduk']),.12,.8);e(8,9.4,b,.2);e(8,13.0,nz(S['duduk']),.13,.9)
nabiz(8,13.5,17.85,.7);e(8,17.85,st,.95,.55);e(8,18.5,nz(S['ag']),.4,.4);e(8,21.55,st,.75,.5);e(8,22.2,nz(S['ag']),.3,.4);e(8,24.95,b,.22);e(8,30.6,st,.6,.5);e(8,31.75,b,.2);[e(8,q,sh[int((q%1)*2*SR):],.08,0,.3,.003,.1) for q in(37.3,38.6,38.9,40.6)]
# 9
kal(9,6,13.6,.14,380,.8,1.2);e(9,6.0,b,.2);gol(9,13.9,.5,9000,8,4.5);e(9,13.9,b,.45);kal(9,22.9,34.4,.17,2500,.6,.8);e(9,29.1,b,.2);kal(9,34.5,39.1,.09,420,.3,1);kal(9,39.2,45.3,.16,1800,.5,.8);e(9,45.4,b,.2);e(9,53.15,b,.45,.2)
for q in(58.4,W(9,12,3)-.05,W(9,12,7)-.05):e(9,q,b,.24)
kal(9,65.8,70,.13,900,.4,2)
# 10
e(10,4.4,nz(S['isik']),.2,.4,2.2);[e(10,q,b,.32,.15) for q in(8.9,W(10,3,4)-.05,W(10,3,7)-.05)];e(10,14.85,b,.2);e(10,28.6,nf,.2,.3);e(10,33.4,nf,.2,.3);e(10,37.6,yg,.055,0,9,1,2);e(10,45.6,b,.5,.3)
# --- müzik
M=np.zeros((N+8*SR,2))
def agc(x):
    h=SR//2;r=np.sqrt((x[:len(x)//h*h].reshape(-1,h,2)**2).mean((1,2)))+1e-4;r=np.convolve(np.pad(r,8,'edge'),np.ones(9)/9,'same')[8:-8];g=np.clip((.13/r)**.5,.6,3);return x*np.interp(np.arange(len(x))/h,np.arange(len(g))+.5,g)[:,None]
MU={n:agc(S[n]) for n in('m1','m2','m3','muzik')}
def parca(n,a,z,t,g,x=1,y=1.5):koy(fade(MU[n][int(a*SR):int(z*SR)],x,y),t,g,M)
f=lambda i,t:B[i]+t
parca('m1',0,79.5,.4,1,1.2,2.5)                       # iki çocuk -> Roma
parca('muzik',38,58,f(2,27.0),1.05,.05,3.5)           # gol
parca('m2',12,102,f(3,0),1.05,2,2.8)                  # el clasico -> rakamlar
parca('m3',6,22.6,f(5,.4),1.1,1.5,2)                  # 2014
parca('muzik',26,55.5,f(5,14.4),.95,.8,1.2)           # Bayern, üç kupa, 140-129
parca('m3',22,42,f(5,42.7),1.15,1.2,3)                # o yaz
parca('m2',14,22,f(6,0),.8,.5,2);parca('muzik',2,32,f(6,10.7),1.0,1.5,2.2)
parca('m2',28,38.5,f(7,0),.9,.8,.15)
parca('m1',22,53,f(7,20.3),.9,2,2.5)
parca('m3',5,146,f(9,53.15)-91.2,1.05,2,3)            # final: yükseliş "bu kez, bir kere kaldırmış biri olarak"
parca('muzik',56.5,71.5,TOP-14.6,1.3,1.5,2)
def env(q):x,y=zip(*q);return np.interp(np.arange(len(M))/SR,x,y)[:,None]
def cukur(a,z,g,h=.4):return[(a-h,1),(a,g),(z,g),(z+h,1)]
M*=env([(0,1)]+cukur(f(3,45.4),f(3,49.0),.22)+cukur(f(8,13.4),f(8,17.9),.35)+cukur(f(9,19.8),f(9,22.6),.7)+[(D,1)])
a=np.clip(np.convolve(np.abs(V).max(1),np.ones(1440)/1440,'same')/.04,0,1);kk=np.exp(-1/(.35*SR));o=np.clip(np.maximum(a,lfilter([1-kk],[1,-kk],a)),0,1)[:,None]
mm=M[:N]*(.085/.13)*.82;Y=mm*(1-.70*o)+F[:N]*.55*(1-.66*o)
gd=np.zeros(N//480+1)
for i,t,d,x in A:
    u,v=int((B[i]+t)*SR),int((B[i]+t+d)*SR);q=20*np.log10(np.sqrt((V[u:v]**2).mean())/np.sqrt((Y[u:v]**2).mean()));gd[max(0,u//480-12):v//480+10]=min(0,max(-7,q-9.5))
gd=np.convolve(gd,np.hanning(40)/np.hanning(40).sum(),'same');Y=Y*(10**(np.interp(np.arange(N),np.arange(len(gd))*480,gd)/20))[:,None]
X=V+Y;s=a>.6;r=lambda x:20*np.log10(np.sqrt((x[s]**2).mean())+1e-9)
print('konusma-muzik',round(r(V)-r(mm*(1-.70*o)),1),'konusma-hepsi',round(r(V)-r(Y),1))
for i,t,d,x in A:
    u,v=int((B[i]+t)*SR),int((B[i]+t+d)*SR);q=20*np.log10(np.sqrt((V[u:v]**2).mean())/np.sqrt((Y[u:v]**2).mean()))
    if q<7 or q>26:print('  !',i,t,round(q,1),x)
X=X[:int(TOP*SR)];X=fade(X,.02,1.0);wavfile.write('film_ham.wav',SR,(X/max(1,np.abs(X).max())).astype(np.float32))
h=SR*2;rr=20*np.log10(np.sqrt((X[:len(X)//h*h].reshape(-1,h,2)**2).mean((1,2)))+1e-6)
for i in range(1,11):print(i,rr[int(B[i]/2):int((B[i]+Z[str(i)]['sure'])/2)].round().astype(int).tolist())
def son(gir,cik):
    z=subprocess.run(['ffmpeg','-hide_banner','-i',gir,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-15-float(z.split('I:')[-1].split('LUFS')[0]);print('kazanc',round(g,1))
    subprocess.run(['ffmpeg','-v','error','-y','-i',gir,'-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=4:release=90,aresample=48000','-c:a','pcm_s16le',cik],check=True)
son('film_ham.wav','film_miks.wav')
