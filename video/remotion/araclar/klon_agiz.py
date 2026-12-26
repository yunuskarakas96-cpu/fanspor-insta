"""Yapay okumayi Yunus'un gercek konusma olculerine yaklastirir: cumle hizi (~18 harf/sn, degisken) ve cumle ici perde (11.8 -> ~8.5 yarim ton)."""
import parselmouth,json,numpy as np,sys
from parselmouth.praat import call
A=sys.argv[1];K='/home/claude/fanspor-insta/video/projeler/barbados-grenada/anlatim_son/'
s=parselmouth.Sound(K+A+'.mp3').convert_to_mono();H=json.load(open(K+A+'.json'))['hiza'];c=''.join(H['characters']);b,e=H['character_start_times_seconds'],H['character_end_times_seconds'];D=s.duration
C=[];i=0
for j,q in enumerate(c):
    if q in '.!?' and (j+1==len(c) or c[j+1] in ' \n'):
        while i<j and not c[i].isalnum():i+=1
        C.append((b[i],e[max(j-1,i)],c[i:j+1]));i=j+1
YAVAS=('İki iki','Barbadoslular','Sence bu','Dört iki','Şaka değil','E iyi de','Bu takım','Dakika','Grenada önce','Sonra uyan','Barbados, Gren')
m=call(s,'To Manipulation',.01,70,350);p=call(m,'Extract pitch tier');d=call('Create DurationTier','d',0,D)
n=call(p,'Get number of points');T=[call(p,'Get time from index',k+1) for k in range(n)];F=[call(p,'Get value at index',k+1) for k in range(n)]
q=call('Create PitchTier','q',0,D);sn=[]
for k,(u,v,t) in enumerate(C):
    hz=sum(z.isalnum() for z in t)/(v-u);hedef=15.8 if t.startswith(YAVAS) else 18.3+(-.9,.7,0,1.1)[k%4];r=float(np.clip(hz/hedef,.85,1.22));sn.append((t[:24],round(hz,1),round(1/r,2)))
    for w,z in((u-.03,1),(u,r),(v,r),(v+.03,1)):call(d,'Add point',max(0,min(D,w)),z)
me={k:np.median([12*np.log2(f/100) for t,f in zip(T,F) if u<=t<=v] or [0]) for k,(u,v,_) in enumerate(C)}
for t,f in zip(T,F):
    k=min(range(len(C)),key=lambda k:max(C[k][0]-t,t-C[k][1],0));z=12*np.log2(f/100);call(q,'Add point',t,100*2**((me[k]+(z-me[k])*.74)/12))
call([q,m],'Replace pitch tier');call([d,m],'Replace duration tier');o=call(m,'Get resynthesis (overlap-add)');o.save(f'{A}_ag.wav','WAV')
gr=np.linspace(0,D,20001);rr=np.ones_like(gr)
rr=np.array([call(d,'Get value at time',x) for x in gr]);ye=np.concatenate([[0],np.cumsum((rr[1:]+rr[:-1])/2*np.diff(gr))])
json.dump(dict(c=[(float(np.interp(u,gr,ye)),float(np.interp(v,gr,ye)),t) for u,v,t in C]),open(A+'_ag.json','w'),ensure_ascii=False);print(A,round(D,1),'->',round(o.duration,1),round(ye[-1],1),sn)
