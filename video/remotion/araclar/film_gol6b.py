import cv2,numpy as np,subprocess
V='/tmp/claude-0/gol/g.mp4';O='/home/claude/fanspor-insta/video/remotion/public/duello/'
def oku(t0,t1):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',V,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);i=0
    while 1:
        b=p.stdout.read(3840*2160*3)
        if len(b)<3840*2160*3:break
        yield i,np.frombuffer(b,np.uint8).reshape(2160,3840,3);i+=1
def yap(ad,T,K,gr="eq=brightness=0.035:contrast=1.3:saturation=1.22:gamma=1.22",isik=0):
    """T: her çıktı karesinin kaynak saniyesi; K: (kaynak sn, merkez x, merkez y, genişlik) 4K piksel"""
    k=np.array(K,float);t0=T[0];need=[int(round((t-t0)*60)) for t in T];c=[np.interp(T,k[:,0],k[:,i]) for i in(1,2,3)];g=np.hanning(23);g/=g.sum();c=[np.convolve(np.pad(q,11,'edge'),g,'valid') for q in c]
    w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x804','-r','24','-i','-','-vf',gr+',unsharp=5:5:.3,pad=1920:1080:0:138','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',O+ad+'.mp4'],stdin=subprocess.PIPE);n=0
    for i,f in oku(t0,T[-1]+.1):
        while n<len(T) and need[n]==i:
            if isik:f=np.clip(f.astype(np.float32)*min(6,isik/max(1,f[200:1900:8,::8].mean())),0,255).astype(np.uint8)
            W=c[2][n];H=W*804/1920;x=np.clip(c[0][n]-W/2,0,3840-W);y=np.clip(c[1][n]-H/2,0,2160-H);m=1920/W
            w.stdin.write(cv2.warpAffine(f,np.float32([[m,0,-x*m],[0,m,-y*m]]),(1920,804),flags=cv2.INTER_AREA if m<.7 else cv2.INTER_LINEAR).tobytes());n+=1
        if n>=len(T):break
    w.stdin.close();w.wait();print(ad,n,len(T),round(n/24,2))
duz=lambda a,sure,h=1:np.array([a+i/24*h for i in range(int(round(sure*24)))])

yap('g6_tek',duz(43.12,2.5,.56),[(43.1,2000,640,2700),(44.6,1980,620,2350)],isik=54)
yap('g6_iniesta',duz(36.33,1.1,.38),[(36.2,2650,640,2600),(36.8,2300,600,2500)])
