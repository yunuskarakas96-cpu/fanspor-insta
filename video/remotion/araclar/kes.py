"""Anlatım kesimi: her cümleyi yalnızca gerçek sessizlikten keser; nefes ve komşu cümlenin sesi içeri girmez."""
import json,sys,subprocess,re,numpy as np
sys.path.insert(0,'/tmp/claude-0/duello')
from anlatim_plan import B,oku,ekran
from olc import yuk,s_sure
from scipy.signal import butter,sosfiltfilt
P='/home/claude/fanspor-insta/video/projeler/duello-uzun/anlatim/';SR=44100;EK={2:'y',4:'y',10:'y'};H=int(.005*SR)
def zarf(x):
    y=sosfiltfilt(butter(4,90,'high',fs=SR,output='sos'),x);n=len(y)//H;e=np.sqrt((y[:n*H].reshape(-1,H)**2).mean(1))+1e-7;return 20*np.log10(np.convolve(e,np.ones(3)/3,'same')+1e-7)
def analiz(b,k):
    x=yuk(P+f'b{b:02d}{EK.get(b,'')}_{k}.mp3');j=json.load(open(P+f'b{b:02d}{EK.get(b,'')}_{k}.json'));a=j['hiza'];s=''.join(a['characters']);cs=a['character_start_times_seconds'];ce=a['character_end_times_seconds'];z=zarf(x);out=[];i=0
    L=s.split('\n\n');assert len(L)==len(B[b]);sp=[]
    for l in L:
        u=s.index(l,i);i=u+len(l);sp.append((u,i))
    ref=np.percentile(z,90)
    # sınırlar: iki cümle arasındaki en sessiz 60 ms
    sin=[0]
    for (u,v),(p,q) in zip(sp[:-1],sp[1:]):
        t0,t1=cs[v-2]+.03,cs[p]+.10;m=np.convolve(z,np.ones(12)/12,'same');i0,i1=int(t0/.005),max(int(t0/.005)+4,int(t1/.005));c=i0+int(np.argmin(m[i0:i1]));sin.append(c)
        out.append((round(c*.005,2),round(m[c]-ref,1)))
    sin.append(len(z)-1);R=[]
    for n,(u,v) in enumerate(sp):
        A,Bi=sin[n],sin[n+1];w=z[A:Bi];pk=np.percentile(w,92);sess=w>pk-26   # kesin konuşma
        d=np.flatnonzero(sess);on,of=d[0],d[-1]
        # ilk/son küçük kopuk parçayı (nefes, komşu harf) at: 90 ms'den kısa ve 70 ms+ boşlukla ayrılmış
        g=[];st=d[0];pr=d[0]
        for q in d[1:]:
            if q-pr>14:g.append((st,pr));st=q
            pr=q
        g.append((st,pr));at=[]
        # yazıdaki ilk/son harfin zamanı esas: ondan sonra gelen ayrık parça nefestir, önceki ise hecedir ("at-tı")
        sh=max(q for q in range(u,v) if s[q].isalnum());ilk,sonu=(cs[u])/.005-A,(ce[sh])/.005-A
        while len(g)>1 and g[-1][0]>sonu+6:at.append(('son',g[-1]));g=g[:-1]
        while len(g)>1 and g[0][1]<ilk-6:at.append(('bas',g[0]));g=g[1:]
        zayif=np.flatnonzero(w>pk-34);zayif=zayif[zayif<=sonu+10]
        if len(zayif):g[-1]=(g[-1][0],max(g[-1][1],int(zayif[-1])))
        on,of=g[0][0],g[-1][1]
        while on>0 and w[on]>pk-40 and g[0][0]-on<14 and w[on-1]<=w[on]+1.5:on-=1
        while of<len(w)-1 and w[of]>pk-42 and of-g[-1][1]<30 and w[of+1]<=w[of]+1.5:of+=1
        R.append(dict(t0=(A+on)*.005,t1=(A+of)*.005,at=at,sin=(A*.005,Bi*.005),pk=pk,u=u,v=v))
    return x,z,s,cs,ce,R,out,j
if __name__=='__main__':
    import parselmouth
    for b in range(11):
        for k in(1,2):
            x,z,s,cs,ce,R,out,j=analiz(b,k);D=[o[1] for o in out]
            print(f'== {b}/{k} sure {len(x)/SR:.1f} sınır derinliği en kötü {max(D):.0f}',[ (i+1,o) for i,o in enumerate(out) if o[1]>-32])
            ms=[]
            for m in re.finditer('Mes-si',s):ms.append(s_sure(x,cs[m.start()],ce[m.end()-1]+.05)[0])
            pe=[]
            for r in R:
                q=parselmouth.Sound(x[int(r['t0']*SR):int(r['t1']*SR)],SR).to_pitch().selected_array['frequency'];q=q[q>0];pe.append(int(np.percentile(q,90)) if len(q) else 0)
            print('   s:',ms,'perde90:',pe);print('   süre:',[round(r['t1']-r['t0'],2) for r in R],'atılan',[(i+1,[a[0] for a in r['at']]) for i,r in enumerate(R) if r['at']])
            y=j.get('yazi') or {};print('   ',y.get('text','')[:900]);ev=[w['text'] for w in y.get('words',[]) if w['type']=='audio_event'];print('   olay',ev) if ev else 0
