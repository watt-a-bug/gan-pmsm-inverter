import pathlib
t=pathlib.Path('thermal.py').read_text(encoding='utf8')
exec(t.split('rows=[];')[0])
import csv
out=[]
for h,inner in [(10,35),(25,35),(25,70),(50,70)]:
 T=thermal(h,inner,1);m=G.T@T;leadR=lead@T
 for scale,bus in itertools.product([1.,1.1,1.25,1.5],[200,220,230,240,325]):
  I,fs,ramp,ta,vbus=3.69,20000,100,40,bus
  exec(t[t.index('  iavg='):t.index('  rows.append')].replace('I**2*ron','I**2*ron*scale').replace('\n  ','\n').lstrip())
  out.append([bus,h,inner,scale,*tj,tj.max(),tj.max()>=125])
with open('source_thermal.csv','w',newline='') as f:
 writer=csv.writer(f);writer.writerow('bus_V h inner_um Ron_scale U_C V_C W_C peak_C above_125'.split());writer.writerows(out)
slew=[]
from scipy.signal import lsim
from itertools import product
time=np.linspace(0,400e-9,4001)
for tr in [10,30,65,100]:
 slopes=[]
 for l,c,rs in product([5,15,30],[66,120],[.4,2]):
  vin=np.minimum(time/(tr*1e-9),1)
  _,vo,_=lsim(([1],[l*1e-9*c*1e-12,rs*c*1e-12,1]),vin,time);slopes.append(max(abs(np.diff(vo)))/.1)
 for bus in (220,240,325):slew.append([bus,tr,bus/tr,min(slopes)*bus,max(slopes)*bus])
with open('edge_sensitivity.csv','w',newline='') as f:
 writer=csv.writer(f);writer.writerow('bus_V ramp_ns average_V_ns min_peak_V_ns max_peak_V_ns'.split());writer.writerows(slew)
