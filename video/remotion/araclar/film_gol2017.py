import cv2,numpy as np,subprocess
V='/tmp/claude-0/gol/g.mp4';O='/home/claude/fanspor-insta/video/remotion/public/duello/'
def oku(t0,t1):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',V,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);i=0
    while 1:
        b=p.stdout.read(3840*2160*3)
        if len(b)<3840*2160*3:break
        yield i,np.frombuffer(b,np.uint8).reshape(2160,3840,3);i+=1
def yap(ad,T,K,gr="eq=brightness=0.035:contrast=1.3:saturation=1.22:gamma=1.22"):
    """T: her çıktı karesinin kaynak saniyesi; K: (kaynak sn, merkez x, merkez y, genişlik) 4K piksel"""
    k=np.array(K,float);t0=T[0];need=[int(round((t-t0)*60)) for t in T];c=[np.interp(T,k[:,0],k[:,i]) for i in(1,2,3)];g=np.hanning(23);g/=g.sum();c=[np.convolve(np.pad(q,11,'edge'),g,'valid') for q in c]
    w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x804','-r','24','-i','-','-vf',gr+',unsharp=5:5:.3,pad=1920:1080:0:138','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',O+ad+'.mp4'],stdin=subprocess.PIPE);n=0
    for i,f in oku(t0,T[-1]+.1):
        while n<len(T) and need[n]==i:
            W=c[2][n];H=W*804/1920;x=np.clip(c[0][n]-W/2,0,3840-W);y=np.clip(c[1][n]-H/2,0,2160-H);m=1920/W
            w.stdin.write(cv2.warpAffine(f,np.float32([[m,0,-x*m],[0,m,-y*m]]),(1920,804),flags=cv2.INTER_AREA if m<.7 else cv2.INTER_LINEAR).tobytes());n+=1
        if n>=len(T):break
    w.stdin.close();w.wait();print(ad,n,len(T),round(n/24,2))
duz=lambda a,sure,h=1:np.array([a+i/24*h for i in range(int(round(sure*24)))])
# gol: 44.3 -> 51.0, top ağda 50.41
hiz=lambda t:1 if t<6.75 else .38 if t>7.15 else 1-.62*(t-6.75)/.4
b=[8.58];
while len(b)<=int(round((50.41-44.3)*24)):b.append(b[-1]-hiz(b[-1])/24)
s=[8.58+i/24*.38 for i in range(1,18)]
T=np.array(b[::-1]+s)[:int(round((51.0-44.3)*24))+4];print('gol bas',T[0],'sut film',44.3+np.argmin(abs(T-7.95))/24)
yap('g_gol',T,[(4.5,1920,1050,3500),(5.5,1900,1080,3300),(6.7,1300,1200,2400),(7.3,1150,1260,1750),(7.9,1180,1240,1650),(8.05,1400,1200,1700),(8.2,1850,1130,1850),(8.4,2450,1090,2000),(8.58,2850,1080,2000),(9.0,2900,1080,1950)])
yap('g_taraftar',duz(25.7,1.75,.8),[(25.6,1950,800,3830),(27.2,1950,860,3500)])
yap('g_cikar',duz(12.95,2.6),[(12.9,2000,900,3500),(15.6,1950,800,3500)])
yap('g_kaldir',duz(37.85,2.5,.62),[(37.8,1850,850,3700),(39.4,1700,760,3300)])
yap('g_carva',duz(23.0,1.5),[(23,1900,900,3400),(24.5,1950,850,3100)])
