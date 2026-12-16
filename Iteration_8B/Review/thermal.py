"""Steady-state sensitivity on a 0.5 mm projected copper mesh. Run in Review (numpy, scipy, matplotlib)."""
import numpy as np, csv,itertools
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import splu
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
cu=np.load('copper.npz')['cu'].astype(float)/255
ny,nx=cu.shape[1:];Y,X=np.mgrid[0:ny,0:nx]*.5+.25
nodes=np.arange(ny*nx).reshape(ny,nx)
parts={a[0]:[float(a[3])-47,float(a[4])-36] for a in list(csv.reader(open('Parts.csv',encoding='utf-8-sig')))[1:]}
def patch(ref,w,h):
 x,y=parts[ref];m=(abs(X-x)<w/2)&(abs(Y-y)<h/2)
 return (m/m.sum()).ravel()
G=np.array([patch('U'+str(i),8,6) for i in (1,2,3)]).T
R=np.array([patch('R'+str(i),6.3,3.2) for i in (17,18,19)]).T
# U22 lead conduction on both banks. No copper bridge added across its isolation gap.
x,y=parts['U22']
lead=(abs(abs(X-x)-4.975)<.925)&(abs(Y-y)<5.85)
lead=(lead/lead.sum()).ravel()
AUX=sum(.005*patch("U"+str(i),2,2) for i in range(23,29))+.90*lead+.15*patch('R69',6,3)+.19*patch('U8',2,3)+sum(.07*patch('U'+str(i),8,7) for i in (4,5,6))
B=sum(patch('R'+str(i),6.3,3.2) for i in range(65,69))
def thermal(h,inner,factor):
 # 2-D single-temperature sheet with area-weighted in-plane conductivity.
 g=.30*.00146+385*factor*1e-6*(35*(cu[0]+cu[3])+inner*(cu[1]+cu[2]))
 l=np.r_[nodes[:,:-1].ravel(),nodes[:-1].ravel()]
 r=np.r_[nodes[:,1:].ravel(),nodes[1:].ravel()]
 g=g.ravel();v=2*g[l]*g[r]/(g[l]+g[r])
 K=coo_matrix((np.r_[v,v,-v,-v],(np.r_[l,r,l,r],np.r_[l,r,r,l])),shape=(nodes.size,)*2).tocsc()+diags(np.full(nodes.size,2*h*.0005**2))
 sol=splu(K,permc_spec='MMD_AT_PLUS_A').solve(np.column_stack([G,R,AUX,B]))
 assert np.allclose(sol.sum(0)*2*h*.0005**2,[1,1,1,1,1,1,AUX.sum(),4],rtol=.0001)
 return sol
rows=[];images=[]
for h,inner,factor in [(10,35,1),(25,35,1),(50,35,1),(10,70,1),(25,70,1),(25,35,.5),(50,70,.5),(50,70,1)]:
 T=thermal(h,inner,factor);m=G.T@T;leadR=lead@T
 for I,fs,ramp,ta,vbus in itertools.product([3.69,5],range(10000,50001,5000),[40,100,160],[25,40,55],[325,357.5]):
  iavg=I*2**.5*2/np.pi
  # Per leg: one hard turn-on plus one turn-off overlap per period, combined effective width in ns
  overlap=.5*vbus*iavg*ramp*1e-9*fs
  oss=33e-12*vbus**2*fs
  dead=2*300e-9*fs*2.2*iavg
  extra=overlap+oss+dead+.05
  sh=.020*I**2/2
  pb=vbus**2/(16*56000)
  loads=np.r_[np.zeros(3),[sh]*3,1,pb]
  tj=np.full(3,ta,dtype=float)
  for _ in range(120):
   ron=.11+.13*(np.clip(tj,25,150)-25)/125
   p=I**2*ron+extra;loads[:3]=p
   new=ta+m@loads+4*p/2
   if abs(new-tj).max()<.0001:break
   tj=new
  rows.append([h,inner,factor,I,fs,ramp,ta,vbus,overlap,oss,dead,sh,p.sum(),ta+leadR@loads,*tj,tj.max(),tj.max()>=125,tj.max()>=150])
  if I==3.69 and fs==20000 and ramp==100 and ta==40 and vbus==325:
   print(h,inner,factor,np.round(p,2),np.round(tj,1),round(ta+lead@(T@loads),1),flush=True)
   if inner==35 and factor==1:images.append((h,(ta+T@loads).reshape(ny,nx),tj))
with open('thermal.csv','w',newline='') as f:
 writer=csv.writer(f);writer.writerow('h_per_face_Wm2K inner_um lateral_factor A_rms Hz overlap_ns ambient_C bus_V overlap_leg_W oss_leg_W dead_leg_W shunt_each_W bridges_W U22_leads_C U1_C U2_C U3_C hottest_C above_125 outside_model_150'.split());writer.writerows(rows)
fig,ax=plt.subplots(1,3,figsize=(12,4.8),layout='constrained')
for a,(h,field,tj) in zip(ax,images):
 z=a.imshow(field,vmin=40,vmax=max(im[1].max() for im in images),extent=(0,137,135,0),cmap='inferno')
 for j in (1,2,3):a.text(*parts['U'+str(j)],'U'+str(j),fontsize=8,ha='center',va='center',color='black',bbox=dict(facecolor='white',alpha=.75,edgecolor='none'))
 a.set(title=f'h = {h} W/m²K per face',xlabel='mm',ylabel='mm')
fig.colorbar(z,ax=ax,shrink=.7,label='Projected board temperature (°C)')
fig.suptitle('Illustrative board heating  /  325 V · 20 kHz · 3.69 A RMS · 40 °C ambient · 100 ns overlap sum',fontsize=13)
fig.savefig('Thermal.png',dpi=160)

