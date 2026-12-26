"""Eski mac goruntusunu netlestir: hafif zamansal gurultu temizleme (ffmpeg) + Real-ESRGAN x4v3; plastik durmasin diye orijinalle harman."""
import torch,cv2,numpy as np,subprocess,sys,time
from spandrel import ModelLoader
torch.set_num_threads(2);M=ModelLoader('cpu').load_from_file('/tmp/d/m/realesr-general-x4v3.pth').eval()
V,a,b,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4];W,H=592,332
p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',V,'-vf',f'crop={W}:{H}:14:2,hqdn3d=1.5:1.5:5:5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
OW,OH=1920,1076
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r','25','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
n=0;t=time.time()
while True:
    r=p.stdout.read(W*H*3)
    if len(r)<W*H*3:break
    f=np.frombuffer(r,np.uint8).reshape(H,W,3)
    with torch.inference_mode():y=M(torch.from_numpy(f.copy()).permute(2,0,1)[None].float()/255).clamp(0,1)[0].permute(1,2,0).numpy()
    y=cv2.resize((y*255).astype(np.uint8),(OW,OH),interpolation=cv2.INTER_AREA);o=cv2.resize(f,(OW,OH),interpolation=cv2.INTER_CUBIC)
    q.stdin.write(cv2.addWeighted(y,.78,o,.22,0).tobytes());n+=1
q.stdin.close();q.wait();print(out,n,'kare',round((time.time()-t)/max(n,1),2),'sn/kare',flush=True)
