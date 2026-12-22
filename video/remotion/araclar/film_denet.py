# kesme çevresi: her kesmenin hemen öncesi/sonrası + siyah ve donuk kare taraması
import cv2,sys,numpy as np
for n in sys.argv[1:]:
    c=cv2.VideoCapture(f'bolum/{n}.mp4');F=[];
    while 1:
        ok,f=c.read()
        if not ok:break
        F.append(cv2.resize(f[138:942],(320,134)))
    G=np.array([cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32) for f in F]);d=np.abs(G[1:]-G[:-1]).mean((1,2));m=G.mean((1,2))
    cut=[i+1 for i in range(1,len(d)-1) if d[i]>9 and d[i]>2.2*max(d[i-1],.5) and d[i]>2.2*max(d[i+1],.5)]
    flash=[(round((i+1)/24,2)) for i in range(1,len(d)-1) if d[i]>9 and d[i+1]>9]
    dark=[i for i in range(len(m)) if m[i]<2.0]
    print(n,len(F),'kesme',[round(x/24,2) for x in cut]);print('   ardisik sicrama',flash[:20]);
    r=[];
    for i in dark:
        if r and i==r[-1][1]+1:r[-1][1]=i
        else:r.append([i,i])
    print('   siyah',[(round(a/24,2),round(b/24,2)) for a,b in r])
    ks=[0]+cut+[len(F)];T=[]
    for a,b in zip(ks[:-1],ks[1:]):
        for q in (a,(a+b)//2,b-1):T.append(cv2.putText(F[q].copy(),f'{q/24:.2f}',(4,16),0,.5,(0,255,255),1))
    while len(T)%6:T.append(np.zeros_like(T[0]))
    cv2.imwrite(f'den_{n}.jpg',np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T),6)]))
