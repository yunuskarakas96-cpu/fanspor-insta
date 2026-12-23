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
yap('t_rov4',20.62,21.75,.47,[(20.62,190,128,398),(20.85,190,126,396),(21.1,170,126,394),(21.35,190,128,390),(21.75,212,130,385)],2.4)
yap('t_rov5',17.72,19.1,.5,[(17.7,170,86,398),(19.2,190,86,370)],2.75)
yap('t_rov6',22.86,24.12,.38,[(22.86,228,150,385),(23.15,204,146,380),(23.4,226,146,372),(23.65,244,140,365),(24.12,262,138,360)],3.3)
