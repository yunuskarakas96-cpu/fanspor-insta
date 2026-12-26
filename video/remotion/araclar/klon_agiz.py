"""klon_agiz v3: ayni okuma/ton/hiz, robotlasmasiz. Perdenin yalniz yavas egrisi yumusatilir (mikro titresim aynen kalir), oktav hatalari temizlenir,
hiz PSOLA ile degil WSOLA ile ve cumle ici sabit degisir."""
import parselmouth,json,numpy as np
from parselmouth.praat import call
from scipy.ndimage import gaussian_filter1d,median_filter
K='/home/claude/fanspor-insta/video/projeler/barbados-grenada/anlatim_son/';A='m_1'
s=parselmouth.Sound(K+A+'.mp3').convert_to_mono();sr=int(s.sampling_frequency);H=json.load(open(K+A+'.json'))['hiza'];c=''.join(H['characters']);b,e=H['character_start_times_seconds'],H['character_end_times_seconds'];D=s.duration
C=[];i=0
for j,q in enumerate(c):
    if q in '.!?' and (j+1==len(c) or c[j+1] in ' \n'):
        while i<j and not c[i].isalnum():i+=1
        C.append((b[i],e[max(j-1,i)],c[i:j+1]));i=j+1
YAVAS=('İki iki','Barbadoslular','Sence bu','Dört iki','Şaka değil','E iyi de','Bu takım','Dakika','Grenada önce','Sonra uyan','Barbados, Gren')
P=s.to_pitch_ac(time_step=.005,pitch_floor=75,pitch_ceiling=330,octave_jump_cost=.9,octave_cost=.02,voicing_threshold=.4,very_accurate=True)
t=P.xs();f=P.selected_array['frequency'];v=f>0;z=np.where(v,12*np.log2(np.maximum(f,1)/100),0)
zi=np.interp(t,t[v],z[v]);med=median_filter(zi,61);okt=v&(np.abs(zi-med)>7);print('oktav hatasi karesi',int(okt.sum()),'/',int(v.sum()));zi[okt]=med[okt]
hedef=zi.copy()
for u,w,_ in C:
    k=(t>=u-.05)&(t<=w+.05);m=np.median(zi[k&v]);yv=gaussian_filter1d(zi[k],12);hedef[k]=zi[k]-(yv-m)*.26
fark=gaussian_filter1d(hedef-zi,4)
def yaz(kat,ad):
    m=call(s,'To Manipulation',.005,75,330);q=call('Create PitchTier','q',0,D)
    for x,y,o,g in zip(t,zi+fark*kat,v,okt):
        if o and not g:call(q,'Add point',float(x),float(100*2**(y/12)))
    call([q,m],'Replace pitch tier');call(m,'Get resynthesis (overlap-add)').save(ad,'WAV')
yaz(1,'m1_yeni.wav');json.dump(C,open('m1_c.json','w'),ensure_ascii=False)

# --- yeniden uretim YOK: perde = yavas degisken okuma hizi (bant gibi), sure = WSOLA (orijinal dalga parcalari) ---
from scipy.io import wavfile
from scipy.signal import resample_poly
x=np.asarray(s.values[0]);N=len(x);tt=np.arange(N)/sr
fk=np.interp(tt,t,gaussian_filter1d(np.where(np.isfinite(fark),fark,0),10));fk=np.clip(fk,-2.2,2.2);print('perde kaydirma en cok',np.abs(fk).max().round(2),'yt, ort',np.abs(fk).mean().round(2))
oran=2**(fk/12);giris=[0.]                       # cikis orneginin girdideki yeri: hiz=oran
yr=np.concatenate([[0],np.cumsum(1/oran)[:-1]])   # girdi -> kaydirilmis zaman (ornek)
M=int(yr[-1]);up=4;xu=resample_poly(x,up,1);pos=np.interp(np.arange(M),yr,np.arange(N))*up;k=pos.astype(int);k=np.minimum(k,len(xu)-2);w=xu[k]*(1-(pos-k))+xu[k+1]*(pos-k)
AG=json.load(open('m_1_ag.json'))['c'];HX=[0];HY=[0]
for (u,q_,_),(a0,a1,_) in zip(C,AG):
    for p_,r_ in((u,a0),(q_,a1)):HX.append(p_*sr);HY.append(r_*sr)
son=AG[-1][1]*sr+(N-C[-1][1]*sr);HX.append(N);HY.append(son)
kay=np.interp(HX,np.arange(N),yr)
def wsola(w,HY,kay,cik,L=1536,ara=420):
    H=L//2;win=np.hanning(L+1)[:L];o=np.zeros(int(cik)+2*L);nrm=np.zeros_like(o);wp=np.pad(w,(L,3*L));on=None
    for n in range(0,int(cik),H):
        p=int(np.interp(n,HY,kay))+L-H
        if on is not None:
            dog=wp[on+H:on+H+L];seg=wp[max(p-ara,0):p+ara+L]
            cc=np.correlate(seg,dog,'valid');en=np.sqrt(np.convolve(seg**2,np.ones(L),'valid')+1e-9);p=max(p-ara,0)+int(np.argmax(cc/en))
        o[n:n+L]+=wp[p:p+L]*win;nrm[n:n+L]+=win;on=p
    return o[H:int(cik)+H]/np.maximum(nrm[H:int(cik)+H],1e-3)
y=wsola(w,np.array(HY),kay,son);wavfile.write('m1_wsola.wav',sr,(y/np.abs(y).max()*.9).astype(np.float32));print('sure',len(y)/sr)
