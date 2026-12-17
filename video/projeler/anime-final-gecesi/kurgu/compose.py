import json,subprocess,numpy as np,cv2,glob,os,sys
os.chdir(os.path.join(sys.argv[1],'kurgu'))
TOTAL=38.4;FPS=30;W,H=1080,1920
segs=sorted(glob.glob('seg/*.mp4'))
ov=[(cv2.imread(f,cv2.IMREAD_UNCHANGED),a,b) for f,a,b in json.load(open('ov.json'))]
ov=[(im[:,:,:3].astype(np.float32),im[:,:,3:4].astype(np.float32)/255,a,b) for im,a,b in ov]
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','mix.m4a',
 '-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-c:a','copy','-shortest','-movflags','+faststart','../video.mp4'],stdin=subprocess.PIPE)
fi=0;last=None
def emit(fr):
  global fi
  t=fi/FPS; f=fr.astype(np.float32)
  for c,a,s,e in ov:
    if s<=t<e:
      fa=min(1,(t-s)/0.15,(e-t)/0.15)
      f=f*(1-a*fa)+c*a*fa
  enc.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes()); fi+=1
for sp in segs:
  raw=subprocess.run(['ffmpeg','-v','error','-i',sp,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
  frs=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
  for k,fr in enumerate(frs):
    if k<7:
      a=k/7; s=1.14-0.14*(1-(1-a)**3)
      M=cv2.getRotationMatrix2D((W/2,H/2),0,s); fr=cv2.warpAffine(fr,M,(W,H),borderMode=cv2.BORDER_REFLECT)
      if k<4: fr=cv2.GaussianBlur(fr,(0,0),(4-k)*2.0)
    emit(fr); last=fr
while fi<int(TOTAL*FPS): emit(last)
enc.stdin.close(); enc.wait(); print('done',fi)
