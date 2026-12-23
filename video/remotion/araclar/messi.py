import sys,re,glob,json;sys.path.insert(0,'/tmp/claude-0/duello')
from olc import *
D='/home/claude/fanspor-insta/video/projeler/duello-uzun/'
def bak(f,desen='Mess?-?si',satir=None):
    j=json.load(open(f+'.json'));x=yuk(f+'.mp3');a=j['hiza'];s=''.join(a['characters']);cs,ce=a['character_start_times_seconds'],a['character_end_times_seconds'];snd=parselmouth.Sound(x,44100);p=snd.to_pitch(time_step=.01);it=snd.to_intensity(minimum_pitch=75);o=[]
    for m in re.finditer(desen,s):
        if satir and not(satir[0]<=m.start()<satir[1]):continue
        t0,t1=cs[m.start()],ce[m.end()-1];S,ts=s_sure(x,t0,t1+.05)
        def pm(a_,b_):
            v=[p.get_value_at_time(t) for t in np.arange(a_,b_,.01)];v=[q for q in v if q==q];return v
        L0=s.rfind('\n\n',0,m.start())+2 if '\n\n' in s[:m.start()] else 0;L1=s.find('\n\n',m.end());L1=len(s) if L1<0 else L1
        w,l=pm(t0,t1),pm(cs[L0],ce[L1-1]);iw=max(it.get_value(t) for t in np.arange(t0,t1,.01));il=np.percentile([it.get_value(t) for t in np.arange(cs[L0]+.05,ce[L1-1]-.05,.01)],90)
        o.append((S,round(t1-t0,2),round(max(w)/np.median(l),2) if w else 0,round(iw-il,1)))
    return o
if __name__=='__main__':
    print('KULLANILAN (s, kelime, perde orani, siddet)')
    for b,k in((0,2),(1,1),(3,1),(4,1),(5,2),(7,2),(8,1),(9,1),(10,1)):print(b,bak(D+f"anlatim/b{b:02d}{'y' if b in(4,10) else ''}_{k}"))
    print('YENI')
    for f in sorted(glob.glob(D+'anlatim_messi/*.mp3')):print(f[-12:-4],bak(f[:-4]),json.load(open(f[:-3]+'json')).get('yazi',{}).get('text','')[-60:])
