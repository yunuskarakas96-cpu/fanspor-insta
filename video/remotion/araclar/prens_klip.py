"""1982 film kaydı (sağ üstteki kanal yazıları kırpılır: kaynakta x<458): parçaları kırp, kaset halesi için önce küçült, Real-ESRGAN x4v3 ile büyüt, orijinalle harmanla -> public/prens/<ad>/NNN.jpg (1080x1240, 25 fps)"""
import torch,cv2,numpy as np,subprocess,os,time,sys
from spandrel import ModelLoader
torch.set_num_threads(1);M=ModelLoader('cpu').load_from_file('/tmp/d/m/realesr-general-x4v3.pth').eval()
O='/home/claude/fanspor-insta/video/remotion/public/prens/';SRC='/tmp/kp/src.mp4';W,H=369,424
K=[('vip',4.4,6.1,30,60),('tabela',19.25,20.2,76,80),('destek',20.36,22.1,20,50),('beyaz',22.3,24.9,40,70),('gol',25.8,28.9,84,72),('sevinc',31.7,33.4,20,60),('itiraz',35.0,37.0,30,60),('dur',40.05,43.0,84,84),('cevir',47.1,50.9,50,40),('seyh1',37.2,39.85,28,24),
('seyh2',43.3,46.9,50,80),('inis',54.4,59.6,84,84),('yuz',60.16,61.2,24,50),('kalab',63.3,64.95,66,66),('hakem',67.45,71.5,60,40),('isaret',10.98,11.65,84,84),('fransiz',72.6,75.4,30,30),('itis',81.75,85.1,40,60),('donus',85.5,88.9,60,60),('yan',76.0,78.0,84,84)]
n0,n1=int(sys.argv[1]),int(sys.argv[2])
for ad,a,b,x0,x1 in K[n0::n1]:
    d=O+ad;os.makedirs(d,exist_ok=True);N=round((b-a)*25);t=time.time()
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a+.1),'-i',SRC,'-vf','hqdn3d=2:2:4:4','-r','25','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout
    F=np.frombuffer(p,np.uint8).reshape(-1,480,640,3)[:N]
    q=F[::10,40:440,20:450].reshape(-1,3);lo,hi=np.percentile(q,1,0),np.percentile(q,99.3,0);lo=.65*lo+.35*lo.mean();hi=.55*hi+.45*hi.mean() # soluk yeşil film rengini aç
    for i,f in enumerate(F):
        assert max(x0,x1)+W<=456
        x=x0+(x1-x0)*i/max(1,len(F)-1);c=cv2.warpAffine(f,np.float32([[1,0,-x],[0,1,-28]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        g=cv2.resize(c,None,fx=.68,fy=.68,interpolation=cv2.INTER_AREA)
        with torch.inference_mode():y=M(torch.from_numpy(g).permute(2,0,1)[None].float()/255).clamp(0,1)[0].permute(1,2,0).numpy()
        y=cv2.resize(y*255,(1080,1240),interpolation=cv2.INTER_CUBIC);k=cv2.GaussianBlur(cv2.resize(c,(1080,1240),interpolation=cv2.INTER_CUBIC),(0,0),1.6).astype(np.float32)
        y=np.clip(y*.72+k*.28,0,255);y=np.clip((y-lo)/(hi-lo),0,1)**.92;l=y.mean(2,keepdims=True);y=np.clip(l+(y-l)*1.0,0,1)
        cv2.imwrite(f'{d}/{i:03d}.jpg',(y*255).astype(np.uint8)[...,::-1],[1,92])
    print(ad,len(F),round((time.time()-t)/len(F),2),flush=True)
