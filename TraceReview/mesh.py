from pathlib import Path
import json,cv2,numpy as np,sys
import scipy.sparse as sp
from scipy.sparse.linalg import splu
base=Path(__file__).parent
i=sys.argv[1]
result=[]
for n,d in json.loads((base/f'planes{i}.json').read_text()).items():
 for step in [.3,.2]:
  org=np.min(np.vstack(d['polys']),axis=0)-1
  mx=np.max(np.vstack(d['polys']),axis=0)+1
  def pt(x):return np.rint((np.array(x)-org)/step).astype(np.int32)
  shape=tuple(pt(mx)[::-1]+1)
  m=np.zeros(shape,np.uint8)
  cv2.fillPoly(m,[pt(p) for p in d['polys']],1)
  contacts=np.zeros(shape,np.int32)
  for x,y,D,h in d['pads']:
   id=1 if [x,y]==d['src'] else 2+d['groups'].index([x,y])//3 if [x,y] in d['groups'] else 0
   p=tuple(pt([x,y]));R=max(1+round(h/2/step),round(D/2/step))
   cv2.circle(m,p,R,1,-1)
   cv2.circle(m,p,round(h/2/step),0,-1)
   if id:cv2.circle(contacts,p,R,id,-1)
  _,labels=cv2.connectedComponents(m,connectivity=4)
  use=labels==labels[(contacts==1)&(m>0)][0]
  assert all((use&(contacts==j)).any() for j in range(1,5))
  node=np.full(shape,-1,dtype=int);node[use]=np.arange(use.sum())
  refs=[]
  for j in range(1,5):
   tag=(contacts==j)&use;node[tag]=node[tag][0];refs.append(node[tag][0])
  ids,node=np.unique(node,return_inverse=True);node=node.reshape(shape)-1;refs=np.searchsorted(ids,refs)-1
  edges=[]
  for axis in (0,1):
   a=node.take(range(shape[axis]-1),axis);b=node.take(range(1,shape[axis]),axis)
   ok=(a>=0)&(b>=0)&(a!=b);edges.append((a[ok],b[ok]))
  a,b=map(np.concatenate,zip(*edges))
  adj=sp.coo_matrix((np.ones(len(a)),(a,b)),shape=(node.max()+1,)*2).tocsr()
  L=sp.csgraph.laplacian(adj+adj.T).tocsc()
  good=np.arange(L.shape[0])!=refs[0]
  rhs=np.zeros((L.shape[0],3));rhs[refs[1:],:]=np.eye(3)*5
  v=np.zeros_like(rhs)
  v[good]=splu(L[good,:][:,good],permc_spec='MMD_AT_PLUS_A').solve(rhs[good])
  drops=v[refs[1:],:].diagonal()*.01724/.035
  print(n,step,len(v),drops,flush=True)
  result.append([n,step,len(v),drops.tolist()])
  if step==.2:
   vmap=v[node,2];vmap[~use]=0
   u=cv2.applyColorMap(np.uint8(255*vmap/vmap.max()),cv2.COLORMAP_TURBO);u[~use]=248
   cv2.imwrite(str(base/f'I{i}-{n}.png'),u)
(base/f'grid{i}.json').write_text(json.dumps(result))

