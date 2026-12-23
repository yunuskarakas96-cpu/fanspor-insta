import cv2,numpy as np,subprocess
V='/tmp/claude-0/calma/c.mp4';O='/home/claude/fanspor-insta/video/remotion/public/duello/'
def oku(t0,t1,h):
    n0,n1=round(t0*25),round(t1*25)
    vf="select='eq(mod(n,12),2)+eq(mod(n,12),4)+eq(mod(n,12),6)+eq(mod(n,12),8)+eq(mod(n,12),10)',setpts=N/25/TB,trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS"%(n0,n1+2)
    vf+=(f",setpts=PTS/{h},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" if h<1 else ",fps=24")
    b=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout;return np.frombuffer(b,np.uint8).reshape(-1,720,1290,3)
def sil(f):
    """skor tabelası: çimde alttaki satırlardan doku + yumuşak geçiş"""
    g=f.copy();x0,x1,y0,y1=118,388,26,68;h=y1-y0;src=f[y1+6:y1+6+h,x0:x1][::-1].astype(np.float32)
    ust=f[y0-8:y0-2,x0:x1].mean((0),keepdims=True).astype(np.float32);alt=f[y1+2:y1+8,x0:x1].mean((0),keepdims=True).astype(np.float32);ust,alt=[cv2.GaussianBlur(q,(61,1),0).reshape(1,-1,3) for q in(ust,alt)]
    a=np.linspace(0,1,h)[:,None,None];bas=ust*(1-a)+alt*a;d=src-cv2.GaussianBlur(src,(0,0),7);m=np.zeros((h,x1-x0),np.float32);m[4:-4,6:-6]=1;m=cv2.GaussianBlur(m,(0,0),2.5)[...,None]
    g[y0:y1,x0:x1]=np.clip(f[y0:y1,x0:x1]*(1-m)+(bas+d)*m,0,255).astype(np.uint8);return g
def yap(ad,P,K,temiz=False,ymin=0,gr='eq=contrast=1.05:saturation=.95'):
    F=[];T=[]
    for t0,t1,h in P:
        f=oku(t0,t1,h);n=round((t1-t0)/h*24);f=f[:n];F.append(f);T+=[t0+i/24*h for i in range(len(f))]
    k=np.array(K,float);T=np.array(T);g=np.hanning(21);g/=g.sum();c=[np.convolve(np.pad(np.interp(T,k[:,0],k[:,i]),10,'edge'),g,'valid') for i in(1,2,3)]
    w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x804','-r','24','-i','-','-vf',gr+',unsharp=5:5:.55,pad=1920:1080:0:138','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',O+ad+'.mp4'],stdin=subprocess.PIPE);i=0
    for f in F:
        for q in f:
            if temiz:q=sil(q)
            W=c[2][i];H=W*804/1920;x=np.clip(c[0][i]-W/2,0,1290-W);y=np.clip(c[1][i]-H/2,ymin,720-H);m=1920/W;w.stdin.write(cv2.warpAffine(q,np.float32([[m,0,-x*m],[0,m,-y*m]]),(1920,804),flags=cv2.INTER_CUBIC).tobytes());i+=1
    w.stdin.close();w.wait();print(ad,i,round(i/24,3))
yap('cl_gol',[(1.1,3.3,1),(3.3,4.62,.55),(4.62,5.44,1)],[(1.1,880,430,1200),(1.6,920,400,1150),(2.4,930,360,1050),(3.0,900,350,920),(3.7,960,345,820),(4.2,1000,325,820),(4.6,1010,290,880),(5.4,1010,310,1000)],ymin=70)
yap('cl_kos',[(5.76,7.72,.85)],[(5.7,680,330,1200),(7.8,690,340,1080)],ymin=70)
yap('cl_calma',[(7.84,12.64,.6)],[(7.8,645,318,1284),(9,650,312,1270),(10,645,312,1260),(11,660,312,1250),(12.6,660,312,1215)],temiz=True)
