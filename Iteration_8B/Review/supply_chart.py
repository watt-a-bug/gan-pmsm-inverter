"""Generate the source comparison panel and independent signal checks."""
import math,csv,json,hashlib
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def read(name):
 with open(name+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
data=read('rectifier')
assert len(data)==74 and all(x['classification']=='outside linear range' for x in data if x['rpm']=='4600' and x['bus_V'] in ('220','240'))
assert all(x['classification']=='screen only' for x in data if x['rpm']=='3000' and x['bus_V']=='240')
traces=json.loads(Path('I8.json').read_text())
assert traces['sha256']==hashlib.sha256(Path('../Iteration_8.kicad_pcb').read_bytes()).hexdigest()
with open('slow_edges.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('net trace_plus_barrel_mm R_ohm assumed_pF ns_per_V_0p8_to_2 raw_over_10ns_V_for_comparison_only schmitt_input buffered_net'.split())
 for name,r in [('POWER_TRIP_N',10000),('HALL_OC_N',4700)]:
  length=sum(t['length'] for t in traces['rows'] if t['net']==name)
  for cap in (2,5,10,20,40):
   rise=r*cap*.001*math.log((3.3-.8)/(3.3-2))/1.2
   w.writerow([name,length,r,cap,rise,rise>10,*({'POWER_TRIP_N':('U29','TRIP_CLEAN_N'),'HALL_OC_N':('U30','CTRL_HALL_CLEAN_N')}[name])])
   if cap==20:print(name,length,rise)
fig,ax=plt.subplots(1,2,figsize=(10.2,4.25),layout='constrained')
for a in ax:a.spines[['right','top']].set_visible(False);a.grid(alpha=.15)
for bus,color in [('200','#a66725'),('220','#9c422c'),('230','#305a80'),('240','#007a75')]:
 sub=[t for t in data if t['scenario']=='upper_R_Ke' and t['bus_V']==bus and t['peak_duty']]
 for a,field,k in zip(ax,['peak_duty','min_VBS_V'],[100,1]):
  a.plot([int(t['rpm']) for t in sub],[float(t[field])*k for t in sub],'.-',color=color,label=bus+' V')
ax[0].axhline(90,color='#333',ls='--');ax[0].set(title='Peak duty • 90% screening ceiling',ylabel='Duty (%)',xlabel='Speed (rpm)')
ax[1].axhline(10.4,color='#333',ls='--');ax[1].set(title='Bootstrap • 10.4 V screening floor',ylabel='Lowest VB minus SW (V)',xlabel='Speed (rpm)')
ax[0].legend(fontsize=8);fig.savefig('Source-comparison.png',dpi=170)

