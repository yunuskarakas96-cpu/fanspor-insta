import json,difflib
import numpy as np
W=json.load(open('w5.json'));S=json.load(open('seg3.json'));OF=.115;K=[]
n=lambda z:''.join(c for c in z.lower().replace('i̇','i') if c.isalnum())
for w,(a,b,t) in zip(W,S):
    if t.startswith('Bu adam'):w=w[1:]
    cs=[];ct=[]
    for p,r,z,_ in w:
        z=n(z)
        for k,c in enumerate(z):cs.append(c);ct.append((p+(r-p)*k/len(z)-OF,p+(r-p)*(k+1)/len(z)-OF))
    tk=t.replace('Ali Dia','Ali_Dia').replace('Le Tissier','Le_Tissier').split();ts='';pos=[]
    for q in tk:pos.append(len(ts));ts+=n(q)
    pos.append(len(ts));X=[0];Y=[max(a,ct[0][0])]
    for i,j,l in difflib.SequenceMatcher(None,ts,''.join(cs),autojunk=False).get_matching_blocks():
        for k in range(l):
            if i+k>X[-1] and ct[j+k][0]>=Y[-1]:X.append(i+k);Y.append(ct[j+k][0])
    X.append(len(ts));Y.append(max(Y[-1]+.05,min(b,ct[-1][1])))
    st=np.interp(pos,X,Y)
    for q,p,r in zip(tk,st[:-1],st[1:]):K.append(dict(w=q.replace('_',' '),s=round(float(p),3),e=round(float(r),3)))
json.dump(K,open('kel3.json','w'),ensure_ascii=False)
# eski -> yeni zaman haritasi: cumle bas/son + ozel duraklar
E=json.load(open('zaman_eski.json'))['seg'];P=[(0,0)];y={k['w']:k for k in K[:12]}
for (oa,ob,t),(na,nb,_) in zip(E,S):
    if t.startswith('Bu adam'):P+=[(2.0,nb-.42),(2.42,nb+.06)];continue
    if t.startswith('Kim'):P+=[(oa,na),(ob-.12,nb)];continue
    P+=[(oa,na),(ob-.05,nb)]
SURE=round(S[-1][1]+.40,2);P.append((E[-1][1]-.05+.40*.93,SURE));Q=[P[0]]
for p in P[1:]:
    if p[0]>Q[-1][0]+.05 and p[1]>Q[-1][1]+.05:Q.append(p)
from scipy.interpolate import PchipInterpolator
f=PchipInterpolator(*zip(*Q));t=np.append(np.arange(0,P[-1][0],.05),P[-1][0]);v=f(t)
json.dump(dict(sure=SURE,e=[round(float(q),3) for q in t],y=[round(float(q),4) for q in v]),open('harita.json','w'))
r=np.diff(t)/np.diff(v);print('sure',SURE,'hiz araligi',r.min().round(2),r.max().round(2),'yavas yerler',[(round(float(t[i]),1),round(float(r[i]),2)) for i in np.flatnonzero((r<.6)|(r>1.35))][::3])
print([(k['w'],k['s']) for k in K])
