import numpy as np,json
from pathlib import Path
for i in '56':
 d=json.loads((Path(__file__).parent/f'planes{i}.json').read_text())['DC_BUS_POS']
 p=np.array(d['polys'][0]);q=np.roll(p,1,axis=0)
 def width(x):
  a=(p[:,0]>x)!=(q[:,0]>x);u,v=p[a],q[a];y=np.sort(u[:,1]+(x-u[:,0])*(v[:,1]-u[:,1])/(v[:,0]-u[:,0]))
  return round(sum(y[1::2]-y[::2]),5),x,list(y)
 print(i,width(92.59),width(78.74))
 for lo,hi in [(70,80),(80,110),(110,145)]:
  print(min(width(x) for x in np.arange(lo,hi,.01)))
