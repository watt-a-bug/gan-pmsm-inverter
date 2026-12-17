"""Run in this folder using Python, numpy, scipy and matplotlib. Exploratory model, no vendor SPICE macro."""
import csv,math,itertools
import numpy as np
from scipy.signal import lsim
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def save(fn,head,rows):
 with open(fn+'.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(head.split());w.writerows(rows)
# Centered space vector PWM with actual blanking inserted on each phase.
# During blanking, current sign selects clamping rail. No current controller or trip intervention.
def drive(fs=20000,amps=3.69,bus=325,dt=300,rpm=4600,L=.003285):
 T=1/fs;blank=dt*1e-9;w=2*math.pi*rpm/30;R=1.664;E=36*rpm/1000*math.sqrt(2/3)
 B=E+amps*math.sqrt(2)*complex(R,w*L)
 if abs(B)*math.sqrt(3)>bus:return
 cur=np.zeros(3);phi=np.arange(3)*(-2*math.pi/3)
 dur=3*2*math.pi/w;N=round(fs*dur)
 dts=[];ii=[];cc=[];busI=[];duties=[];ts=[]
 for k in range(round(.024*fs)+N):
  z=np.exp(1j*(w*k*T+phi));cmd=(z*B*np.exp(1j*w*T/2)).real
  duty=.5+(cmd-(max(cmd)+min(cmd))/2)/bus
  a=(1-duty)*T/2;b=T-a
  if min(duty.min(),1-duty.max())*T<blank:raise ValueError('pulse swallowed')
  edges=sorted([0,*a,*(a+blank),*b,*(b+blank),T])
  if k>=round(.024*fs):duties.append(duty)
  for lo,hi in zip(edges,edges[1:]):
   if hi-lo<1e-15:continue
   mid=(lo+hi)/2;high=(mid>=a+blank)&(mid<b);low=(mid<a)|(mid>=b+blank)
   rail=high|(~(high|low)&(cur<0))
   decay=math.exp(-R*(hi-lo)/L)
   u=(rail.astype(float)-sum(rail)/3)*bus/R
   cur2=decay*cur+(1-decay)*u-(z*E/complex(R,w*L)*(np.exp(1j*w*hi)-decay*np.exp(1j*w*lo))).real
   if k>=round(.024*fs):
    dts.append(hi-lo);ii.append((cur+cur2)/2);cc.append((cur+cur2)*low/2);busI.append(np.dot(rail,(cur+cur2)/2));ts.append((k-round(.024*fs))*T+mid)
   cur=cur2
 dts=np.array(dts);ii=np.array(ii);cc=np.array(cc);busI=np.array(busI)
 rms=np.sqrt(np.average(ii**2,axis=0,weights=dts));avg=np.average(busI,weights=dts)
 row=[fs,amps,bus,dt,rpm,*rms,np.max(abs(ii)),np.max(abs(cc)),np.average(cc**2,axis=0,weights=dts).max()*.02,avg,np.sqrt(np.average((busI-avg)**2,weights=dts)),np.max(duties)]
 return row,np.array(duties),np.c_[ts,ii,cc,busI]
cases=[(f,3.69,325,300) for f in [10000,15000,20000,25000,30000,40000,50000]]+[(20000,3.69,325,x) for x in (0,100,200,500,800)]+[(20000,i,v,300) for i,v in [(5,325),(4.059,325),(3.69,280),(3.69,292.5),(3.69,357.5)]]
out=[]
for c in cases:
 row,du,wave=drive(*c);out.append(row)
 if c==(20000,3.69,325,300):base=du;sig=wave;print(row,flush=True)
save('pwm','Hz commanded_Arms bus_V blanking_ns rpm U_rms V_rms W_rms peak_A lowSide_peak_A shunt_W mean_bus_A AC_link_rms_A max_duty',out)
save('20k_waveform','time_s iU_A iV_A iW_A shU_A shV_A shW_A bus_A',sig)
# Periodic high side capacitor charge balance. Quiescent draw in both states.
boot=[]
for V,R,C,VD in itertools.product([14.53,14.977,15.43],[36,54],[.45,1.0],[1,1.2]):
 vb=V-VD;cap=C*1e-6;minv=vb
 for duty in np.tile(base[:,0],3):
  vb-=(duty*50e-6*((vb-3)/3600+.000245)+12e-9)/cap
  minv=min(vb,minv)
  veq=V-VD-R*.000245
  vb=veq-(veq-vb)*np.exp(-max(0,(1-duty)*50e-6-.6e-6)/(R*cap))
 boot.append([V,R,C,VD,minv,minv-10])
save('bootstrap','VDD_V Rboot_ohm effective_uF diode_V min_VBS_V margin_to_10V',boot)
# Gate network with forward gate approximated by a 2.8 V knee plus 50 ohms.
def gate(t,y):
 cc,vg=y;vin=14.977 if t<25 else 0
 ic=(vin-cc-vg)/220
 return [ic*1000/.47,(ic-vg/68000+(vin-vg)/3600-max((vg-2.8)/50,0))*1000/.17]
t1=solve_ivp(gate,[0,25],[0,0],max_step=.002,rtol=1e-7,atol=1e-9)
t2=solve_ivp(gate,[25,50],t1.y[:,-1],max_step=.002,rtol=1e-7,atol=1e-9)
t=np.r_[t1.t,t2.t];vg=np.r_[t1.y[1],t2.y[1]]
save('gate','us VGS_V',zip(t[::4],vg[::4]))
print('Vg min max, gate current plateau mA',vg.min(),vg.max(),(14.977-t1.y[1,-2])/3.6,'boot min/max',min(z[4] for z in boot),max(z[4] for z in boot))
# Lumped series RLC driven by a finite voltage ramp. Slopes independent of vendor gate driver logic timing.
edges=[];traces=[];time=np.linspace(0,400e-9,4001)
for l,c,rs,tr in itertools.product([5,15,30],[66,120],[.4,2],[10,30,65,100]):
 vin=np.minimum(time/(tr*1e-9),1)*325
 _,vo,_=lsim(([1],[l*1e-9*c*1e-12,rs*c*1e-12,1]),vin,time)
 edges.append([l,c,rs,tr,325/tr,vo.max(),vo.max()-325,1/(2*np.pi*np.sqrt(l*c*1e-21))/1e6])
 if l==15 and c==66 and rs==.4:traces.append((tr,vo))
save('edges','nH pF damping_ohm ramp_ns mean_dvdt_Vns peak_V overshoot_V f0_MHz',edges)
# Illustrative skew envelope, no claimed min/max device bound
save('blanking','command_ns mismatch_ns upstream_skew_ns turnoff_tail_ns remaining_ns',[[d,10,s,q,d-10-s-q] for d,s,q in itertools.product([100,200,300,500,800],[10,30,60],[50,100,200,300])])
fig,ax=plt.subplots(2,2,figsize=(12,7),layout='constrained')
for i in range(3):ax[0,0].plot(sig[:,0]*1e3,sig[:,1+i],lw=.7,label='UVW'[i])
ax[0,0].set(xlim=(0,7),title='20 kHz SVM   /   300 ns blanking, open loop',xlabel='Time (ms)',ylabel='Phase current (A)');ax[0,0].legend(ncol=3)
ax[0,1].plot(t,vg);ax[0,1].set(title='Gate RC approximation   /   no Miller coupling',xlabel='Time (µs)',ylabel='Gate voltage (V)')
for tr,v in traces:ax[1,0].plot(time*1e9,v,label=f'{tr} ns')
ax[1,0].legend();ax[1,0].set(xlim=(0,160),title='15 nH / 66 pF / 0.4 Ω   •   sensitivity only',xlabel='Time (ns)',ylabel='Step response (V)')
ax[1,1].plot([x[3] for x in [out[7],*out[8:10],out[2],*out[10:12]]],[x[5] for x in [out[7],*out[8:10],out[2],*out[10:12]]],'o-')
ax[1,1].axhline(3.69,linestyle='--',color='orange');ax[1,1].set(title='No deadtime compensation   /   4600 rpm',xlabel='Blanking (ns)',ylabel='Phase U RMS (A)')
for a in ax.ravel():a.grid(alpha=.2)
fig.savefig('Switching.png',dpi=156)
print('edges',min(e[5] for e in edges),max(e[5] for e in edges))

