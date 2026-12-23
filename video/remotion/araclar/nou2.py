import sys,glob,json,re;sys.path.insert(0,'/tmp/claude-0/duello')
from olc import *
def f12(x,t0,t1,n=9):
    y=parselmouth.Sound(x,44100).resample(8000);f=y.to_formant_burg(time_step=.005,max_number_of_formants=4,maximum_formant=3500,window_length=.03);it=y.to_intensity(minimum_pitch=75);r=[]
    for t in np.linspace(t0,t1,n):
        a,b=f.get_value_at_time(1,t),f.get_value_at_time(2,t);r.append((int(np.nan_to_num(a)),int(np.nan_to_num(b)),int(np.nan_to_num(it.get_value(t)))))
    return r
if __name__=='__main__':
    D='/home/claude/fanspor-insta/video/projeler/duello-uzun/'
    for f in sorted(glob.glob(D+'anlatim_nou/*.mp3'))+[D+f'anlatim/b{b}_{k}.mp3' for b in('00','03','06','08') for k in(1,2)]:
        j=json.load(open(f[:-3]+'json'));x=yuk(f);a=j['hiza'];s=''.join(a['characters']);m=re.search(r'N\S+(?= Kamp)',s);t0,t1=a['character_start_times_seconds'][m.start()+1],a['character_end_times_seconds'][m.end()-1]
        print(f[-10:-4],m.group(),round(t1-t0,2),f12(x,t0,t1),re.findall(r'\S+ \S+amp\S*',j['yazi']['text']))
    x=yuk(D+'anlatim/b05_1.mp3');j=json.load(open(D+'anlatim/b05_1.json'));a=j['hiza'];s=''.join(a['characters'])
    for w,o in(('sonra',1),('Ronaldo',1),('gol ',1),('oldu',0),('Bu ',1),('buzda',1),('kupa',1),('kurtul',1)):
        for m in list(re.finditer(w,s))[:3]:i=m.start()+o;print('  ref',w,s[i],f12(x,a['character_start_times_seconds'][i],a['character_end_times_seconds'][i],3))
