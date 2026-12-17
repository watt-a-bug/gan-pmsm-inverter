from pathlib import Path
import math,csv,itertools
def read(name):
 return list(csv.DictReader(Path(name+'.csv').open(encoding='utf-8-sig')))
nom=next(x for x in read('envelope') if (x['Hz'],x['bus_V'],x['rpm'])==('20000','325','4600'))
link=float(nom['AC_link_A'])
rating=.835
with open('bank-screen.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('switching_bank_A worst_share rectifier_bank_A switching_can_A low_can_A equivalent_120Hz_A utilization below_catalog_screen'.split())
 for share,lf in itertools.product([.5,.55,.6,.65,.7,.75,1],[0,.25,.5,.75,1,1.5,2]):
  eq=share*math.hypot(link/1.8,lf)
  w.writerow([link,share,lf,link*share,lf*share,eq,eq/rating,eq<rating])
with open('precharge-screen.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('V C_uF energy_J ideal_step_resistor_J Q_C peak_at_100ohm_A ideal_95pct_at_100ohm_s'.split())
 for r in read('dc-link')[1::3]:
  voltage=float(r['Vstart']);c=float(r['C_uF'])*1e-6;e=.5*c*voltage**2
  w.writerow([voltage,c*1e6,e,e,c*voltage,voltage/100,-math.log(.05)*100*c])
print(link,link*.6,math.sqrt((rating/.6)**2-(link/1.8)**2))

