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

yap('g6_giris',duz(.95,5.5,.69),[(.9,1500,1050,3500),(2.5,1800,1050,3000),(4.8,2000,1080,2500)])
yap('g6_sut',duz(7.35,2.55,.56),[(7.3,1150,1260,1750),(7.9,1180,1240,1650),(8.05,1400,1200,1700),(8.2,1850,1130,1850),(8.4,2450,1090,2000),(8.58,2850,1080,2000),(9.0,2900,1080,1950)])
yap('g6_sevinc',duz(15.05,3.25,.87),[(15,2100,820,3700),(17.9,1950,880,3300)])
yap('g6_tek',duz(43.12,2.5,.56),[(43.1,2000,800,2700),(44.6,1980,760,2300)],isik=62)
yap('g6_kroos',duz(27.72,1.2,.9),[(27.7,2000,800,3300),(29,2000,760,3100)])
yap('g6_iniesta',duz(36.2,1.1,.42),[(36.2,2650,700,2600),(36.7,2300,650,2500)])
