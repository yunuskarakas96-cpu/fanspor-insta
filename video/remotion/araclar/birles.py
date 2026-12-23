"""parça seslerini görüntünün kare sayısına eşitleyip uç uca ekler, -15 LUFS'e getirir: python birles.py cikti ham1:1998 ham2:1361 ..."""
import sys,subprocess,numpy as np
from scipy.io import wavfile
o,*L=sys.argv[1:];P='/tmp/claude-0/yunus/';X=[]
for l in L:
    a,n=l.split(':');x=wavfile.read(P+a+'.wav')[1];n=int(n)*2000;print(a,'fark kare',(n-len(x))/2000);X.append(np.pad(x,((0,max(0,n-len(x))),(0,0)))[:n])
x=np.concatenate(X);wavfile.write(P+'tum.wav',48000,(x/np.abs(x).max()).astype(np.float32))
z=subprocess.run(['ffmpeg','-hide_banner','-i',P+'tum.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-15-float(z.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i',P+'tum.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:level=0:attack=4:release=90,aresample=48000','-c:a','pcm_s16le',P+o],check=True);print(len(x)/48000,round(g,1))
