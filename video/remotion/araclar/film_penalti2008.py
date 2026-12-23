import cv2,numpy as np,subprocess
V='/tmp/claude-0/pen/p.mp4';O='/home/claude/fanspor-insta/video/remotion/public/duello/'
def oku(t0,t1,h):
    n0,n1=round(t0*25),round(t1*25);vf="select='not(eq(mod(n,6),3))',setpts=N/25/TB,trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS"%(n0,n1+2)
    vf+=(f",setpts=PTS/{h},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" if h<1 else ",fps=24")
    b=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout;return np.frombuffer(b,np.uint8).reshape(-1,1080,1920,3)
def yap(ad,P,K):
    """P: [(t0,t1,hız)] parçalar, K: (kaynak sn, cx, cy, genişlik)"""
    F=[];T=[]
    for t0,t1,h in P:
        f=oku(t0,t1,h);n=round((t1-t0)/h*24);f=f[:n];F.append(f);T+=[t0+i/24*h for i in range(len(f))]
    k=np.array(K,float);T=np.array(T);g=np.hanning(15);g/=g.sum();c=[np.convolve(np.pad(np.interp(T,k[:,0],k[:,i]),7,'edge'),g,'valid') for i in(1,2,3)]
    w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x804','-r','24','-i','-','-vf','eq=contrast=1.07:saturation=.93:brightness=-.015,unsharp=5:5:.45,pad=1920:1080:0:138','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',O+ad+'.mp4'],stdin=subprocess.PIPE);i=0
    for f in F:
        for q in f:
            W=c[2][i];H=W*804/1920;x=np.clip(c[0][i]-W/2,0,1920-W);y=np.clip(c[1][i]-H/2,0,1080-H);m=1920/W;w.stdin.write(cv2.warpAffine(q,np.float32([[m,0,-x*m],[0,m,-y*m]]),(1920,804),flags=cv2.INTER_CUBIC).tobytes());i+=1
    w.stdin.close();w.wait();print(ad,i,round(i/24,2))
yap('pn_a',[(.08,2.04,.385),(2.04,3.0,1)],[(0,1520,500,1000),(.6,1500,480,1100),(1.4,1300,420,1450),(2.04,1120,400,1640),(2.4,1000,400,1750),(2.75,980,440,1850),(3,960,470,1900)])
yap('pn_b',[(5.32,7.3,.8)],[(5.3,940,560,1640),(7.3,930,590,1460)])
yap('pn_c',[(7.68,8.38,.52)],[(7.6,1080,330,1640),(8.4,1120,330,1500)])
yap('pn_d',[(13.55,15.35,1)],[(13.5,960,350,1850),(14.2,900,340,1800),(14.7,960,420,1780),(15.4,900,430,1700)])
