"""Anlatım parçalarını yumuşak tonla işler, kesmeden arka arkaya dizer. Çıktı: ses/anlatim.wav + ses/zaman.json (kelime zamanları)."""
import json,os,subprocess,numpy as np,soundfile as sf
B=os.path.dirname(os.path.abspath(__file__));A=B+'/anlatim/';O=B+'/ses/';os.makedirs(O,exist_ok=True)
S=[x['id'] for x in json.load(open(A+'plan.json'))['parcalar']];SR=48000;o=[np.zeros(int(.6*SR))];T=.6;Z=[]
for n,i in enumerate(S):
    subprocess.run(['bash',B+'/../../ses_ton.sh',A+i+'_1.mp3','/tmp/'+i+'.wav'],check=True);y,sr=sf.read('/tmp/'+i+'.wav');assert sr==SR
    y=y if y.ndim==1 else y.mean(1);k=int(.008*SR);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k)
    W=[w for w in json.load(open(A+i+'_1.json'))['yazi']['words'] if w.get('type')=='word']
    Z.append(dict(id=i,bas=round(T,3),son=round(T+len(y)/SR,3),kelime=[[w['text'],round(T+w['start'],2),round(T+w['end'],2)] for w in W]))
    g=.0 if n==len(S)-1 else (.45 if S[n+1][:3]==i[:3] else 1.5);o+=[y,np.zeros(int(g*SR))];T+=len(y)/SR+int(g*SR)/SR
o=np.concatenate(o);sf.write(O+'anlatim.wav',o,SR,subtype='PCM_16');json.dump(Z,open(O+'zaman.json','w'),ensure_ascii=False)
for z in Z:print(z['id'],int(z['bas']//60),':',round(z['bas']%60),sep=' ')
print('toplam',round(len(o)/SR/60,2),'dk')
