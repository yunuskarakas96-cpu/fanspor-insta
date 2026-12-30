"""1989 kaset kaydı: parçaları kırp, kaset halesi için önce küçült, Real-ESRGAN x4v3 ile büyüt, orijinalle harmanla -> public/rojas/<ad>/NNN.jpg (1080x1240, 30 fps)"""
import torch,cv2,numpy as np,subprocess,os,time,sys
from spandrel import ModelLoader
torch.set_num_threads(1);M=ModelLoader('cpu').load_from_file('/tmp/d/m/realesr-general-x4v3.pth').eval()
O='/home/claude/fanspor-insta/video/remotion/public/rojas/';SRC='/tmp/rj/src.mp4';W,H=404,464
K=[('yuz',54.35,57.2,208,206),('duman',270.95,275.7,70,88),('itiraf',55.7,59.9,206,232),('gol',228.2,230.15,110,200),('sevinc',215.7,217.8,120,130),('oyun',264.6,266.4,120,150),('arkadas',279.3,281.5,110,60),
('grup',294.2,296.4,100,130),('bekle',341.4,344.0,205,215),('mesale',299.6,302.4,185,180),('foto',316.2,318.2,215,228),('yara',308.6,312.0,110,120),('hakem',334.2,338.6,150,215),('sira',32.5,35.8,30,210),('sili',47.6,50.9,150,180),('stad',346.4,348.6,120,110)]
n0,n1=int(sys.argv[1]),int(sys.argv[2])
for ad,a,b,x0,x1 in K[n0::n1]:
    d=O+ad;os.makedirs(d,exist_ok=True);N=round((b-a)*30);t=time.time()
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a+.1),'-i',SRC,'-vf','hqdn3d=2:2:4:4','-r','30','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout
    F=np.frombuffer(p,np.uint8).reshape(-1,480,640,3)[:N]
    for i,f in enumerate(F):
        x=x0+(x1-x0)*i/max(1,len(F)-1);c=cv2.warpAffine(f,np.float32([[1,0,-x],[0,1,-5]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        g=cv2.resize(c,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA)
        with torch.inference_mode():y=M(torch.from_numpy(g).permute(2,0,1)[None].float()/255).clamp(0,1)[0].permute(1,2,0).numpy()
        y=cv2.resize(y*255,(1080,1240),interpolation=cv2.INTER_CUBIC);k=cv2.GaussianBlur(cv2.resize(c,(1080,1240),interpolation=cv2.INTER_CUBIC),(0,0),1.6).astype(np.float32)
        y=np.clip(y*.72+k*.28,0,255)/255;y=y**.88;l=y.mean(2,keepdims=True);y=np.clip(l+(y-l)*.86,0,1)
        cv2.imwrite(f'{d}/{i:03d}.jpg',(y*255).astype(np.uint8)[...,::-1],[1,92])
    print(ad,len(F),round((time.time()-t)/len(F),2),flush=True)
