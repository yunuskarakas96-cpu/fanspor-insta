"""parça seslerini aynı seviyede uç uca ekler ve -15 LUFS'e getirir: python birles.py cikti ham1 ham2 ..."""
import sys,subprocess,numpy as np
from scipy.io import wavfile
o,*L=sys.argv[1:];P='/tmp/claude-0/yunus/';x=np.concatenate([wavfile.read(P+l+'.wav')[1] for l in L]);wavfile.write(P+'tum.wav',48000,(x/np.abs(x).max()).astype(np.float32))
z=subprocess.run(['ffmpeg','-hide_banner','-i',P+'tum.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-15-float(z.split('I:')[-1].split('LUFS')[0])
subprocess.run(['ffmpeg','-v','error','-y','-i',P+'tum.wav','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:level=0:attack=4:release=90,aresample=48000','-c:a','pcm_s16le',P+o],check=True);print(len(x)/48000,round(g,1))
