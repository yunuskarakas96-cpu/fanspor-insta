import json,sys,subprocess,numpy as np,parselmouth
def yuk(p):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','44100','-f','f64le','-'],capture_output=True).stdout,np.float64)
def harf(j,kelime,n=0):
    a=j['hiza'];s=''.join(a['characters']);i=-1
    for _ in range(n+1):i=s.find(kelime,i+1)
    return [(c,round(a['character_start_times_seconds'][i+k],2),round(a['character_end_times_seconds'][i+k],2)) for k,c in enumerate(kelime)]
def s_sure(x,t0,t1,sr=44100):
    h=int(.005*sr);o=[]
    for t in np.arange(t0,t1,.005):
        w=x[int(t*sr):int(t*sr)+1024];
        if len(w)<1024:break
        S=np.abs(np.fft.rfft(w*np.hanning(1024)))**2;f=np.fft.rfftfreq(1024,1/sr);o.append((t,S[f>4000].sum()/(S.sum()+1e-12),S.sum()))
    o=np.array(o);m=(o[:,1]>.45)&(o[:,2]>o[:,2].max()*.0008)
    best=(0,0);i=0
    while i<len(m):
        if m[i]:
            k=i
            while k<len(m) and m[k]:k+=1
            if k-i>best[0]:best=(k-i,o[i,0])
            i=k
        i+=1
    return round(best[0]*.005,3),round(best[1],2)
def formant(x,t0,t1,n=8):
    s=parselmouth.Sound(x,44100);f=s.to_formant_burg(maximum_formant=5000);return [(round(t,2),int(np.nan_to_num(f.get_value_at_time(1,t))),int(np.nan_to_num(f.get_value_at_time(2,t)))) for t in np.linspace(t0,t1,n)]
if __name__=='__main__':
    for i,w in(('m1','Messi'),('m2','Messsi'),('m3','Mes-si'),('m4','Mesi')):
        j=json.load(open(i+'_1.json'));x=yuk(i+'_1.mp3');c=harf(j,w);print(i,s_sure(x,c[0][1],c[-1][2]+.1),c)
    for i,w in(('n1','Nou'),('n2','Nou'),('n3','No-u'),('n4','Nu'),('n5','Noğu')):
        j=json.load(open(i+'_1.json'));x=yuk(i+'_1.mp3');c=harf(j,w);print(i,c[0][1],c[-1][2],formant(x,c[0][1]+.03,c[-1][2]+.02))
    for i,w in(('k1','Mençıstır'),('k2','Manchester'),('k3','Mençister')):
        j=json.load(open(i+'_1.json'));x=yuk(i+'_1.mp3');c=harf(j,w);print(i,c[:4],formant(x,c[0][1]+.02,c[2][2],7))
    for i in('g1','g2','g3'):
        x=yuk(i+'_1.mp3');s=parselmouth.Sound(x,44100);p=s.to_pitch().selected_array['frequency'];p=p[p>0];print(i,'perde',int(np.median(p)),int(np.percentile(p,95)),'rms tepe',round(20*np.log10(np.sqrt((x**2).mean())),1))
    for f in('../bolum02/ses.mp3',):
        x=yuk(f);z=json.load(open('../bolum02/zamanlama.json'))['kelimeler']
        for a,b in((0,17),(37,40),(40,60)):
            print([k['w'] for k in z[a:b]][:4]);y=x[int(z[a]['s']*44100):int(z[b-1]['e']*44100)];s=parselmouth.Sound(y,44100);p=s.to_pitch().selected_array['frequency'];p=p[p>0];print('   perde',int(np.median(p)),int(np.percentile(p,95)),round(20*np.log10(np.sqrt((y**2).mean())),1))
