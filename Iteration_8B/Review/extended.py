"""Run from Review. Screening only. No firmware deployment."""
from pathlib import Path
exec(Path('switching.py').read_text(encoding='utf8').split('cases=[')[0])
from itertools import product
results=[]
for fs,bus,rpm in [(f,325,4600) for f in range(10000,50001,5000)]+[(20000,b,r) for b in (280,292.5,300,310,325,357.5) for r in (3900,4100,4300,4600)]:
 cmd=3.69
 for i in range(4):
  row,d,w=drive(fs,cmd,bus,300,rpm)
  if i!=3:cmd+=3.69-np.mean(row[5:8])
 # Low bias, adverse fixed switch offset, forward drop and slope, hot-side sensitivity.
 rail=2.5*(1+54.9/11)*.987-.25
 eq=rail-1.2-1.3-54*.000245
 v=np.full(3,eq);m=v.copy();T=1/fs;cap=.45e-6
 for du in np.tile(d,(3,1)):
  v-=((du*T)*((v-3)/3564+.000245)+.6e-6*.000245+12e-9)/cap
  m=np.minimum(v,m);v+=np.maximum(eq-v,0)*(1-np.exp(-np.maximum(0,(1-du)*T-.6e-6)/(54*cap)))
 results.append([*row,*m,1e6*T*(1-d.max())-.6,5.74557-row[9],row[13]<=.90 and min(m)>=10.4 and row[9]<5.74557])
 print(fs,bus,rpm,'peak %.3f duty %.4f min %.3f'%(row[8],row[13],m.min()),results[-1][-1],flush=True)
save('envelope','Hz feedforward_A bus_V ns rpm U_A V_A W_A peak_A low_peak_A shunt_W mean_DC_A AC_link_A duty VB_U VB_V VB_W recharge_us trip_margin_A screen_only',results)
save('ripple','Hz bus_V rpm RMS_link_A share ESR_ohm C4_A C4_W',[[r[0],r[2],r[4],r[12],share,esr,r[12]*share,esr*(r[12]*share)**2] for r in results for share,esr in product([.5,.75,1],[.05,.1,.25,.5])])
# Compare the Infineon charge proxy against target. Not a nonlinear model.
g=[]
for c,r,v in product([390,430,470,510,560],[3300,3600,3900],[10.646,12.17,13.4,14.977,16.618]):
 vn=(c*(v-3)-2400)/(c+170);iss=(v-3)/r
 g.append([c,r,v,vn,iss*1000,1000*iss*(v-3),4<=vn<=5])
save('gate-options','Cc_pF Rss_ohm Vdrive_V VN_V Iss_mA diss_mW target',g)
# Startup sensitivity after rail step. Idealized constant input/ground current, no LDO foldback.
z=[]
for rail,r,c,i in product([14.53,14.977,15.43],[198,202],[.45,1],[.0177,.0257,.0357,.0457,.0557]):
 end=rail-r*i
 z.append([rail,r,c,i,end, -r*c*math.log(1-4.5/end) if end>4.5 else 'never',rail**2/r])
save('startup','step_V R69 Ceff_uF load_A U8_V us_to_4p5 R69_initial_W',z)
# Distinct corner assumptions for the typical-only VOC impedance.
a=[]
for R in [1040,1100]:
 for vs,ri in product([3.135,3.3,3.465],[60000,120000,240000]):
  voc=[vs/(1+10000*(1+x*.001)*(1/(R*(1+y*.001))+1/ri)) for x,y in product([-1,1],repeat=2)]
  a.append([R,vs,ri,min(voc),max(voc),min(voc)>=.3,min(voc)*25*.9 if min(voc)>=.3 else 'invalid',max(voc)*25*1.1 if min(voc)>=.3 else 'invalid'])
save('oc-range','Rlower Vs input_ohms VOC_min VOC_max valid low_A high_A',a)
# Steady truth table and transition risks. C B A order per TI table 7-1
def gate(b,c):return [0,0,1,1,0,1,0,1][4*c+2*b]
q=[]
for arm,h,l in product([0,1],repeat=3):
 oh,ol=arm*gate(h,l),arm*gate(l,h)
 assert not (oh and ol) and oh==arm*h*(1-l) and ol==arm*l*(1-h)
 q.append([arm,h,l,oh,ol,oh*ol])
save('enable-logic','armed pwmH pwmL outH outL overlap',q)
save('transition','blank_ns gate_delta_ns isolation_delta_ns AND_delta_ns driver_delta_ns tail_ns remaining_ns',[[b,g,i,a,d,t,b-g-i-a-d-t] for b,g,i,a,d,t in product([0,100,200,300,500],[0,10],[5,20],[5,10],[10,25],[30,100,200])])

