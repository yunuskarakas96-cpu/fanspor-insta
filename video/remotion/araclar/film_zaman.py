import sys,json;sys.path.insert(0,'/tmp/claude-0/duello')
from metin import B
import re
P='/home/claude/fanspor-insta/video/projeler/duello-uzun/';GIR={1:2.2,2:1.6,3:1.4,4:1.6,5:1.6,6:1.4,7:1.6,8:1.6,9:1.8,10:1.6};R={};top=0
for b,L in B.items():
    z=json.load(open(P+f'bolum{b:02d}/zamanlama.json'))['kelimeler'];i=0;T=GIR[b];o=[]
    for x,g in L:
        n=len(re.sub(r'\{[^|]*\|([^}]*)\}',r'\1',x).split());w=z[i:i+n];s=max(0,w[0]['s']-.04);nx=z[i+n]['s'] if i+n<len(z) else 1e9;e=min(w[-1]['e']+.12,nx-.02)
        assert w[0]['w']==re.sub(r'\{[^|]*\|([^}]*)\}',r'\1',x).split()[0],(b,x,w[0])
        o.append({'t':round(T,3),'d':round(e-s,3),'s':round(s,3),'x':re.sub(r'\{[^|]*\|([^}]*)\}',r'\1',x),'w':[[k['w'],round(T+k['s']-s,3)] for k in w]});T+=e-s+g;i+=n
    assert i==len(z),(b,i,len(z));R[b]={'sure':round(T,2),'l':o};top+=T
    print(b,round(T,1));[print('  ',k+1,l['t'],round(l['t']+l['d'],1),l['x'][:60]) for k,l in enumerate(o)]
json.dump(R,open('/home/claude/fanspor-insta/video/remotion/src/film_zaman.json','w'),ensure_ascii=False);print('toplam',top)
