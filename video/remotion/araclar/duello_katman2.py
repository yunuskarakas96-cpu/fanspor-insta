src=open('/tmp/claude-0/duello/hazir.py').read();i=src.index("F='/home");exec(src[:i])
F='/home/claude/fanspor-insta/video/projeler/duello-uzun/'
b=cv2.imread(F+'foto/S9-nou-camp.jpg')[690:1235];b=up(b,2.2);b=sharp(b,.35,1.4).astype(np.float32)/255;y=b.mean(2,keepdims=True)
f=y+(b-y)*.62;f=np.clip((f-.42)*1.18+.40,0,1);h,w=f.shape[:2];yy=np.linspace(0,1,h)[:,None,None]
f*=np.array([1.22,1.0,.80])*(.72+.1*np.clip(1-np.abs(yy-.45)*2,0,1));f*=np.clip((yy-.03)/.13,0.12,1)
cv2.imwrite(O+'nc.jpg',(f.clip(0,1)*255).astype('uint8'),[1,93]);print(f.shape)
d=cv2.imread(F+'fal/d_2.png');print(d.shape);d=d[:, :2050];d=cv2.resize(d,None,fx=1.1,fy=1.1,interpolation=cv2.INTER_CUBIC);cv2.imwrite(O+'pecete.jpg',d,[1,93])
g=cv2.GaussianBlur(cv2.imread(O+'f21.jpg'),(0,0),9);cv2.imwrite(O+'bern.jpg',g,[1,93])
