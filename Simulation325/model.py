import numpy as np, math,json
from pathlib import Path
from math import pi,sqrt
def run(speed,bus,amps=3.69,ind=1,ke=1,angle=0,mode='SVM',fs=20000,rf=1):
 f=speed/30; w=2*pi*f; T=1/fs
 L=.00657/2*ind; R=3.07/2*rf+.11+.01+.009
 E=36*speed/1000*ke*sqrt(2/3)
 A=amps*sqrt(2)
 B=E+A*complex(R,w*L)
 need=abs(B)*(sqrt(3) if mode=='SVM' else 2)
 result=dict(speed=speed,bus=bus,amps=amps,ind=ind,ke=ke,angle=angle,mode=mode,fs=fs,rf=rf,Hz=f,minbus=need)
 if need>bus: return dict(result,limited=True)
 N=fs*30//math.gcd(fs*30,speed) if speed else 100
 start=round(.03*fs)
 i=np.zeros(3); v=[];sh=[];dt=[];tp=[];tot=0
 emf=E/complex(R,w*L)
 for k in range(start+N):
  z=np.exp(1j*(w*k*T+angle*pi/180-2*pi*np.arange(3)/3))
  cmd=(z*B*np.exp(1j*w*T/2)).real
  if mode=='SVM':cmd-=(max(cmd)+min(cmd))/2
  duty=.5+cmd/bus
  on=(1-duty)*T/2;off=T-on
  edges=sorted([0,*on,*off,T])
  for a,b in zip(edges,edges[1:]):
   if b-a<1e-14:continue
   hi=((a+b)/2>on)&((a+b)/2<off)
   u=(hi.astype(float)-sum(hi)/3)*bus/R
   decay=math.exp(-R*(b-a)/L)
   new=i*decay+u*(1-decay)-(z*emf*(np.exp(1j*w*b)-decay*np.exp(1j*w*a))).real
   if k>=start:
    v.extend([i,new]);sh.extend([i*(~hi),new*(~hi)]);dt.extend([(b-a)/2]*2);tp.extend([(k-start)*T+a,(k-start)*T+b])
   i=new
 vv=np.array(v); ss=np.array(sh)
 if speed==4600 and bus==325 and ind==1 and amps==3.69 and ke==1 and mode=='SVM' and rf==1:
  np.savetxt('wave.txt',np.c_[tp,vv,ss],header='seconds iu iv iw lowU lowV lowW')
 return dict(result,limited=False,rms=np.sqrt(np.average(vv**2,axis=0,weights=dt)).tolist(),peak=float(np.abs(vv).max()),lowpeak=float(np.abs(ss).max()),maxShuntW=float(np.average(ss**2,axis=0,weights=dt).max()*.02))
cases=[run(0,325,angle=a) for a in [0,30,60,90,120,150]]+[run(r,325) for r in [500,1500,3000,4600]]+[run(4600,u) for u in [48,280,292.5,357.5]]+[run(4600,325,mode='SPWM'),run(4600,325,ke=1.05,rf=1.1),run(4600,325,ind=.8),run(4600,325,amps=5),run(4600,325,amps=3.69*1.1)]
Path('data.json').write_text(json.dumps(cases,indent=2))
for r in cases:print(r['speed'],r['bus'],round(r['minbus'],2),[round(r.get(k,0),4) for k in ['peak','lowpeak','maxShuntW']])


