"""Check nominal package row pitches and all IC pin counts against the exported pads."""
from collections import defaultdict
import math,csv
pads=defaultdict(dict)
for r in csv.DictReader(open('pads.csv',encoding='utf-8-sig')):
 pads[r['ref']].setdefault(r['pad'],(float(r['x_mm']),float(r['y_mm']),float(r['drill_mm'])))
rows=[]
for n in range(1,31):
 a,b,count,pitch,part=next(v for start,end,v in [
 (1,3,(2,3,27,.65,'Infineon IGI60L1111B1M')),
 (4,6,(3,4,10,1.27,'TMCS1123')),
 (7,7,(1,2,16,1.27,'ISO7760')),
 (8,8,(1,2,3,1.9,'TLV760')),
 (9,11,(1,2,8,1.27,'TLV9022')),
 (12,14,(1,2,8,.5,'SN74LVC2G08')),
 (15,15,(1,2,3,1.9,'REF33')),
 (16,16,(1,2,6,.95,'TPS3808')),
 (17,17,(1,2,5,.95,'SN74LVC1G07')),
 (18,18,(1,2,8,.5,'SN74LVC1G74')),
 (19,19,(1,2,16,1.27,'ISO7731')),
 (20,20,(1,2,5,.95,'SN74LVC1G08')),
 (21,21,(1,2,16,1.27,'AM26LV32E')),
 (22,22,(1,2,36,.65,'RECOM R12C2T12/R')),
 (23,28,(1,2,6,.65,'SN74LVC1G97')),
 (29,30,(1,2,5,.65,'SN74LVC1G17'))] if start<=n<=end)
 ref='U'+str(n);p=pads[ref];actual=math.dist(p[str(a)][:2],p[str(b)][:2])
 assert len(p)==count and abs(actual-pitch)<.002,(ref,count,len(p),actual,pitch)
 link='https://www.ti.com/lit/ds/symlink/'+part.lower()+'.pdf'
 if n<=3:link='https://www.infineon.com/assets/row/public/documents/24/49/infineon-igi60l1111b1m-datasheet-en.pdf'
 if n==22:link='https://recom-power.com/pdf/Econoline/R12C2T12_R.pdf'
 rows.append([ref,part,count,a,b,pitch,round(actual,4),link])
for r in ['J20','J21','J32']:
 p=pads[r];pitch=5.08 if r=='J21' else 9.52
 assert all(abs(a[2]-1.3)<1e-6 for a in p.values())
 for j in range(1,len(p)):
  actual=math.dist(p[str(j)][:2],p[str(j+1)][:2])
  assert abs(actual-pitch)<.001
  part='1715721' if r=='J21' else '1714984'
  rows.append([r,part,len(p),j,j+1,pitch,round(actual,4),'https://www.phoenixcontact.com/gb/products/'+part+'/pdf'])
with open('package-check.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('ref family pins pad_a pad_b expected_mm actual_mm drawing'.split());w.writerows(rows)
print(len(rows),'package and terminal checks')

