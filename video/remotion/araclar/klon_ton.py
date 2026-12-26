import torch,numpy as np,transformers,json,sys
from scipy.io import wavfile
torch.set_num_threads(2);P=transformers.SeamlessM4TFeatureExtractor.from_pretrained("facebook/w2v-bert-2.0")
fe=torch.jit.load('/tmp/sidon/feature_extractor_cpu.pt',map_location='cpu');de=torch.jit.load('/tmp/sidon/decoder_cpu.pt',map_location='cpu')
EK={'İki iki.':.5,'bitireceksin?':.28,'kim var?':.22,'yapmamışlar.':.25,'süre de bitiyor.':.12,'millî maç bu.':.12,'tur onların.':.12}
for a in('m_1',):
    x=np.load(a+'_16.npy');B=json.load(open(a+'_es.json'));C=json.load(open(a+'_ag.json'))['c'];k=[]
    for (s,m,_),(u,v,t) in zip(B,C):
        for w,g in EK.items():
            if t.endswith(w) and 'üç iki' not in t:k.append((m,g))
    S=[0]+[q[0] for q in k]+[len(x)/16000];o=[];T=0;Z=[]
    for n,(u,v) in enumerate(zip(S[:-1],S[1:])):
        BG=3.0;u0=max(0,u-BG);v0=min(len(x)/16000,v+BG);y=x[int(u0*16000):int(v0*16000)].astype(np.float32);L=int(v*16000)-int(u*16000);sol=int(u*16000)-int(u0*16000);y=np.pad(y,(8000,24000))  # iki yanda 3 sn baglam: sinirda bozulma olmasin
        with torch.inference_mode():r=de(fe(P(np.pad(y,(160,160)),return_tensors='pt',sampling_rate=16000)['input_features'])['last_hidden_state'].transpose(1,2)).view(-1).numpy()[(sol+8000)*3:(sol+8000+L)*3].copy()
        g=int(.008*48000);r[:g]*=np.linspace(0,1,g);r[-g:]*=np.linspace(1,0,g);bos=k[n][1] if n<len(k) else .25;Z.append((u,T));o+=[r,np.zeros(int(bos*48000),np.float32)];T+=len(r)/48000+int(bos*48000)/48000
    o=np.concatenate(o);wavfile.write(a+'_s.wav',48000,o/np.abs(o).max()*.9)
    f=lambda t:t-[z for z in Z if z[0]<=t+1e-6][-1][0]+[z for z in Z if z[0]<=t+1e-6][-1][1]
    json.dump([(f(u),f(v),t) for u,v,t in C],open(a+'_son.json','w'),ensure_ascii=False);print(a,round(len(o)/48000,1),len(k))
