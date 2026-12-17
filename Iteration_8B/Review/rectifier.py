"""Run from Review. Fixed ideal bus, no field weakening or startup. Source properties are unknown."""
from pathlib import Path
import numpy as np, math,csv
# Reuse 8B motor differential equations, update phase R and Ke, measure edge peaks too.
source=Path('switching.py').read_text(encoding='utf8').split('cases=[')[0]
assert 'R=1.664;E=36*rpm' in source
exec(source.replace('R=1.664;E=36*rpm','R=res;E=ke*rpm').replace('dts=[]','peak=0;dts=[]').replace('dts.append(hi-lo)','peak=max(peak,max(abs(cur)),max(abs(cur2)));dts.append(hi-lo)').replace('np.max(abs(ii)),','peak,'))
rows=[]
for res,ke,corner in [(1.535,36,'catalog'),(1.535*1.1,37.8,'upper_R_Ke')]:
 for bus in (200,220,230,240,325):
  for rpm in ([2600,2700,2800,2900,3000,3200,3300,3500,4600] if bus<325 else [4600]):
   cmd=3.69;why='outside linear range'
   for j in range(4):
    try:sim=drive(20000,cmd,bus,300,rpm)
    except ValueError as exc:
     if str(exc)!='pulse swallowed':raise
     sim=None;why='insufficient PWM pulse time'
    if sim is None:break
    row,d,w=sim
    if j<3:cmd+=3.69-np.mean(row[5:8])
   base=[corner,res,ke,bus,rpm,bus/math.sqrt(2),ke*rpm/1000]
   if sim is None:
    rows.append(base+['']*7+[why]);continue
   eq=2.5*(1+54.9/11)*.987-.25-1.2-1.3-54*.000245
   v=np.full(3,eq);m=v.copy();cap=.45e-6
   for du in np.tile(d,(3,1)):
    v-=((du*50e-6)*((v-3)/3564+.000245)+.6e-6*.000245+12e-9)/cap
    m=np.minimum(m,v);v+=np.maximum(eq-v,0)*(1-np.exp(-np.maximum(0,(1-du)*50e-6-.6e-6)/(54*cap)))
   ok=abs(np.mean(row[5:8])-3.69)<.01 and row[13]<=.90 and min(m)>=10.4 and row[8]<5.74557
   rows.append(base+[np.mean(row[5:8]),row[8],row[11],row[12],row[13],min(m),5.74557-row[8],'screen only' if ok else 'outside screen'])
   print(corner,bus,rpm,round(row[8],3),round(row[13],4),round(min(m),3),ok,flush=True)
save('rectifier','scenario R_phase_ohm Ke_line_rms bus_V rpm ideal_LL_limit_V EMF_LL_V mean_phase_Arms edge_peak_A mean_DC_A AC_link_A peak_duty min_VBS_V margin_to_shunt_A classification',rows)

