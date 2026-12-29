import onnxruntime as ort,cv2,numpy as np
_s=ort.InferenceSession('/home/claude/w/x4.onnx')
def up(b,out=None,mix=.75,tile=256,pad=12):
    h,w=b.shape[:2];f=b[...,::-1].astype(np.float32)/255;o=np.zeros((h*4,w*4,3),np.float32)
    for y in range(0,h,tile):
        for x in range(0,w,tile):
            y0,x0=max(0,y-pad),max(0,x-pad);y1,x1=min(h,y+tile+pad),min(w,x+tile+pad)
            r=_s.run(None,{'in':f[y0:y1,x0:x1].transpose(2,0,1)[None]})[0][0].transpose(1,2,0);ye,xe=min(h,y+tile),min(w,x+tile)
            o[y*4:ye*4,x*4:xe*4]=r[(y-y0)*4:(ye-y0)*4,(x-x0)*4:(xe-x0)*4]
    k=cv2.resize(b,(w*4,h*4),interpolation=cv2.INTER_CUBIC).astype(np.float32);o=o.clip(0,1)[...,::-1]*255*mix+k*(1-mix)
    if out:o=cv2.resize(o,out,interpolation=cv2.INTER_AREA)
    return o.clip(0,255).astype('uint8')
