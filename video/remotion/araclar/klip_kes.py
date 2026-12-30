import cv2,numpy as np,os,subprocess
S='/home/claude/fanspor-insta/video/projeler/duello-uzun/klip/';O='/home/claude/fanspor-insta/video/remotion/public/otuz/'
# ad: dosya, başlangıç, süre, üst kesinti(px), [(oran t, merkez x oranı)]
K=dict(pen08=('03-ronaldo-penalti-2008.mp4',1.0,2.7,0,[(0,.74),(.36,.80),(.55,.45),(1,.40)]),yuz08=('03-ronaldo-penalti-2008.mp4',13.4,2.5,0,[(0,.47),(.5,.45),(1,.55)]),kosu11=('11-ronaldo-kafa-2011.mov',6.25,1.6,0,[(0,.38),(1,.5)]),
messi11=('12-messi-solo-2011.mp4',13.9,3.4,0,[(0,.5),(.2,.36),(.5,.48),(1,.62)]),forma17=('21-messi-500-gol-2017.mp4',37.0,3.2,0,[(0,.36),(1,.36)]),pen20=('26-penalti-2020-a.mov',.5,3.3,0,[(0,.47),(1,.5)]),gol20=('26-penalti-2020-b.mov',9.7,1.5,64,[(0,.33),(1,.36)]))
for ad,(f,a,d,ust,kx) in K.items():
    if os.path.exists(f'/tmp/kk/z_{ad}.jpg'):continue
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',S+f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
    sc=(',scale=2160:-2' if w>3000 else '');w,h=(2160,1216) if w>3000 else (w,h)
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',S+f,'-vf','fps=30'+sc,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    F=np.frombuffer(p,np.uint8).reshape(-1,h,w,3);n=len(F);H=h-ust-(8 if h<1000 else 0);W=H*1080/1200
    for i,q in enumerate(F):
        cx=np.interp(i/max(1,n-1),*zip(*kx))*w;x=int(np.clip(cx-W/2,4,w-W-4));c=cv2.resize(q[ust:ust+H,x:x+int(W)],(1080,1200),interpolation=cv2.INTER_LANCZOS4 if H<1200 else cv2.INTER_AREA)
        if H<1200:c=cv2.addWeighted(c,1.45,cv2.GaussianBlur(c,(0,0),2.2),-.45,0)
        cv2.imwrite(f'{O}{ad}_{i:03d}.jpg',c,[1,92])
    print(ad,n,w,h)
    r=[cv2.resize(cv2.imread(f'{O}{ad}_{int(j*(n-1)/5):03d}.jpg'),(216,240)) for j in range(6)];cv2.imwrite(f'/tmp/kk/z_{ad}.jpg',np.hstack(r))
cv2.imwrite('/tmp/kes.jpg',np.vstack([cv2.imread(f'/tmp/kk/z_{a}.jpg') for a in K]))
