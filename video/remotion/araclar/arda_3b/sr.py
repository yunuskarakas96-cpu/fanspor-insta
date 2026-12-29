# SRVGGNetCompact (realesr-general-x4v3) -> onnx, torch'suz
import zipfile,pickle,numpy as np,collections,onnx,onnxruntime as ort,cv2,sys
from onnx import helper as H,numpy_helper as N,TensorProto as T
z=zipfile.ZipFile('/home/claude/w/x4.pth');pk=[n for n in z.namelist() if n.endswith('data.pkl')][0];root=pk[:-8]
class S:pass
def reb(st,off,size,stride,*a):
    d,k=st;return np.frombuffer(z.read(root+'data/'+k),d)[off:off+int(np.prod(size))].reshape(size)
class U(pickle.Unpickler):
    def find_class(s,m,n):
        if n=='_rebuild_tensor_v2':return reb
        if n=='OrderedDict':return collections.OrderedDict
        return {'FloatStorage':np.float32,'HalfStorage':np.float16}.get(n) or (_ for _ in ()).throw(Exception(m+n))
    def persistent_load(s,p):return(p[1],p[2])
sd=U(z.open(pk)).load();sd=sd.get('params',sd);sd=sd.get('params_ema',sd) if isinstance(sd,dict) else sd
ks=[int(k.split('.')[1]) for k in sd];n=max(ks);nodes=[];init=[];x='in'
for i in range(n+1):
    w=sd[f'body.{i}.weight'].astype(np.float32)
    if w.ndim==4:
        init+= [N.from_array(w,f'w{i}'),N.from_array(sd[f'body.{i}.bias'].astype(np.float32),f'b{i}')];nodes.append(H.make_node('Conv',[x,f'w{i}',f'b{i}'],[f'o{i}'],pads=[1,1,1,1]))
    else: init.append(N.from_array(w.reshape(-1,1,1),f'w{i}'));nodes.append(H.make_node('PRelu',[x,f'w{i}'],[f'o{i}']))
    x=f'o{i}'
init.append(N.from_array(np.array([1,1,4,4],np.float32),'sc'))
nodes+=[H.make_node('DepthToSpace',[x],['ps'],blocksize=4,mode='CRD'),H.make_node('Resize',['in','','sc'],['up'],mode='nearest'),H.make_node('Add',['ps','up'],['out'])]
g=H.make_graph(nodes,'g',[H.make_tensor_value_info('in',T.FLOAT,[1,3,None,None])],[H.make_tensor_value_info('out',T.FLOAT,None)],init)
m=H.make_model(g,opset_imports=[H.make_opsetid('',17)]);m.ir_version=9;onnx.save(m,'/home/claude/w/x4.onnx')
