import torch,numpy as np,transformers,json
from scipy.signal import resample_poly,butter,sosfiltfilt
from scipy.io import wavfile
from ses2 import ham
torch.set_num_threads(2)
P=transformers.SeamlessM4TFeatureExtractor.from_pretrained("facebook/w2v-bert-2.0")
fe=torch.jit.load('/tmp/sidon/feature_extractor_cpu.pt',map_location='cpu');de=torch.jit.load('/tmp/sidon/decoder_cpu.pt',map_location='cpu')
x=ham/np.abs(ham).max()*.9;x=sosfiltfilt(butter(2,50,'high',fs=44100,output='sos'),x)
out=np.zeros(int(len(x)/44100*48000)+48000,np.float32)
# sessizliklerde bol: [8,54.5] ve [60.5,107]
for a,b in((4.0,21.0),(29.8,54.6),(60.5,77.),(82.2,94.),(94.8,107.4)):
    y=resample_poly(x[int(a*44100):int(b*44100)],160,441).astype(np.float32);y=np.pad(y,(0,24000))
    with torch.inference_mode():
        f=P(np.pad(y,(160,160)),return_tensors='pt',sampling_rate=16000)['input_features'];h=fe(f)['last_hidden_state'];r=de(h.transpose(1,2)).view(-1).numpy()
    n=int((b-a)*48000);r=r[:n];i=int(a*48000);out[i:i+len(r)]=r;print(a,b,len(r)/48000,np.abs(r).max(),flush=True)
wavfile.write('sidon48.wav',48000,out)
# hizalama
h48=resample_poly(ham,160,147);
for a in(10,34,47,63,85,97):
    p=h48[a*48000:(a+3)*48000];q=out[a*48000:(a+3)*48000];e=lambda z:np.sqrt(np.convolve(z**2,np.ones(240)/240,'same'))[::48]
    u,v=e(p),e(q);u-=u.mean();v-=v.mean();c=np.correlate(v,u,'full');k=c.argmax();print(a,'kayma ms',k-len(u)+1,'benzerlik',round(c[k]/np.sqrt((u**2).sum()*(v**2).sum()),3))
