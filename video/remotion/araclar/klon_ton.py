import torch,numpy as np,transformers,sys,json
from scipy.io import wavfile
torch.set_num_threads(2);K='/home/claude/fanspor-insta/video/projeler/barbados-grenada/anlatim/'
P=transformers.SeamlessM4TFeatureExtractor.from_pretrained("facebook/w2v-bert-2.0")
fe=torch.jit.load('/tmp/sidon/feature_extractor_cpu.pt',map_location='cpu');de=torch.jit.load('/tmp/sidon/decoder_cpu.pt',map_location='cpu')
for a in('a_1','a_2'):
    x=np.load(f'/tmp/d/s/{a}_16.npy');SR=16000;H=json.load(open(K+a+'.json'))['hiza'];c=''.join(H['characters']);b,e=H['character_start_times_seconds'],H['character_end_times_seconds']
    # paragraf sinirlari: sessizligin ortasi
    r=lambda t:float((x[int(t*SR):int((t+.02)*SR)]**2).mean())
    def es(u,v):
        t=np.arange(max(0,u-.15),v+.15,.01);d=np.array([r(q) for q in t]);z=d<np.max(x**2)*10**(-4.6)*.5;best=(0,None);i=0
        while i<len(z):
            if z[i]:
                j=i
                while j<len(z) and z[j]:j+=1
                if j-i>best[0]:best=(j-i,(t[i]+t[j-1]+.02)/2)
                i=j
            else:i+=1
        return best
    kes=[];i=0
    while (i:=c.find('\n\n',i))>=0:
        q=es(e[i-1]-.05,b[i+2]+.05);kes.append((q[1],.22 if 'İki iki.' not in c[i-9:i] else .55));print(a,'es',round(q[0]/100,2),repr(c[i-12:i]),q[1]);i+=2
    i=c.find('bitireceksin?');
    S=[0]+[k[0] for k in kes]+[len(x)/SR];cik=[]
    for n,(u,v) in enumerate(zip(S[:-1],S[1:])):
        y=x[int(u*SR):int(v*SR)].astype(np.float32);L=len(y);y=np.pad(y,(0,24000))
        with torch.inference_mode():
            f=P(np.pad(y,(160,160)),return_tensors='pt',sampling_rate=16000)['input_features'];o=de(fe(f)['last_hidden_state'].transpose(1,2)).view(-1).numpy()[:L*3]
        assert len(o)>=L*3-960,(len(o),L*3)
        g=int(.008*48000);o=o.copy();o[:g]*=np.linspace(0,1,g);o[-g:]*=np.linspace(1,0,g);cik+=[o,np.zeros(int((kes[n][1] if n<len(kes) else .2)*48000),np.float32)]
        u2=np.sqrt((y[:L]**2).mean());print('  par',n,'ham/onarim enerji dB',round(20*np.log10(np.sqrt((o**2).mean())/u2),1),flush=True)
    o=np.concatenate(cik);wavfile.write(f'{a}_s.wav',48000,o/np.abs(o).max()*.9)
