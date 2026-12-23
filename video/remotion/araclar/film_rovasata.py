import cv2,numpy as np,subprocess
V='/home/claude/fanspor-insta/video/projeler/duello-uzun/klip/23-rovasata-2018.mov';O='/home/claude/fanspor-insta/video/remotion/public/duello/'
sr=cv2.dnn_superres.DnnSuperResImpl_create();sr.readModel('/tmp/claude-0/w/FSRCNN_x3.pb');sr.setModel('fsrcnn',3)
def yap(ad,t0,t1,hiz,K,sure):
    # K: (kaynak sn, cx, cy, genislik) 400'lük ızgarada; konu hep kadrajın ortasında
    if hiz<1:
        r=24/hiz;vf=f"crop=1080:1080:0:420,scale=540:540:flags=area,minterpolate=fps={r:.4f}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"
    else:vf="crop=1080:1080:0:420,scale=540:540:flags=area,fps=24"
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',V,'-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    F=np.frombuffer(p,np.uint8).reshape(-1,540,540,3);n=min(len(F),int(sure*24)+2);print(ad,len(F),n)
    k=np.array(K,float);tt=t0+np.arange(n)/24*(hiz if hiz<1 else 1);c=[np.interp(tt,k[:,0],k[:,i]) for i in(1,2,3)]
    g=np.exp(-np.linspace(-2,2,19)**2);g/=g.sum();c=[np.convolve(np.pad(q,9,'edge'),g,'valid') for q in c]
    w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x804','-r','24','-i','-','-vf','unsharp=5:5:.4,pad=1920:1080:0:138','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',O+ad+'.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        im=sr.upsample(F[i]);s=1620/400;W=c[2][i]*s;H=W*804/1920;x=np.clip(c[0][i]*s-W/2,0,1620-W);y=np.clip(c[1][i]*s-H/2,0,1620-H);m=1920/W
        w.stdin.write(cv2.warpAffine(im,np.float32([[m,0,-x*m],[0,m,-y*m]]),(1920,804),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
    w.stdin.close();w.wait()
yap('t_rov1',7.8,16.1,1,[(7.8,120,185,350),(8.0,120,190,350),(8.8,230,190,350),(9.2,235,195,345),(9.6,250,200,340),(10.0,250,205,340),(10.4,250,210,340),(11.2,240,200,340),(11.6,240,185,340),(12,240,175,340),(12.4,240,172,335),(12.8,240,168,330),(13.2,228,162,320),(13.6,235,158,310),(14,245,158,300),(14.4,240,156,290),(14.8,230,156,285),(15.2,215,148,285),(15.5,205,140,285),(16.1,185,135,285)],8.35)
yap('t_rov2',16.24,17.72,.27,[(16.24,195,192,330),(16.4,208,186,322),(16.53,222,178,312),(16.67,244,170,300),(16.8,254,165,288),(16.93,262,162,275),(17.07,268,165,275),(17.2,278,180,280),(17.33,285,195,285),(17.72,300,225,290)],5.2)
yap('t_rov3',22.88,23.88,.42,[(22.88,228,158,385),(23.15,204,150,375),(23.4,226,150,365),(23.65,244,142,355),(23.9,250,142,350)],2.35)
