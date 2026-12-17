"""Run from Review with KiCad 10 Python."""
import pcbnew as k,csv,json,re,hashlib,math,collections,sys
from pathlib import Path
p=Path('../Iteration_8.kicad_pcb')
board=k.LoadBoard(str(p));fab=Path('../Fab-HOLD')
def save(n,header,rows):
 with open(n+'.csv','w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(rows)
def xy(a):return [round(x/1e6,6) for x in (a.x,a.y)]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for f in ['DRC','FullDRC','ERC']:
 q=json.loads(Path('../'+f+'.json').read_text())
 # Continue diagnostics only on the two recorded unconnected pad warnings. They remain open for release.
 for item in q.get('schematic_parity',[]):
  assert item['severity']=='warning' and item['type']=='net_conflict' and len(item['items'])==1 and item['items'][0]['description'] in {f'Pad 1 [unconnected-(U{n}-NC-Pad1)] of U{n} on B.Cu' for n in (29,30)},item
  print('OPEN parity finding',f,item)
  assert '--diagnose-known-nc' in sys.argv, 'Release held. To continue diagnostic checks only, use --diagnose-known-nc.'
 assert not any(q.get(x) for x in ('violations','unconnected_items')) and not any(s['violations'] for s in q.get('sheets',[]))
cam=[];drills=[];paste=set();mask=set()
for f in sorted(fab.iterdir()):
 t=f.read_text(encoding='utf8');s=f.suffix
 if s=='.drl':
  assert t.strip().endswith('M30')
  tools=dict(re.findall(r'T(\d+)C([\d.]+)',t))
  for l in t.splitlines():
   if re.fullmatch(r'T\d+',l):diam=float(tools[l[1:]])
   if l.startswith('X'):
    a,b=map(float,l[1:].split('Y'));drills.append((a,-b,diam,'NPTH' in f.name))
 elif s=='.gbrjob':
  j=json.loads(t);assert all((fab/z['Path']).exists() for z in j['FilesAttributes'])
 else:
  assert t.strip().endswith('M02*') and '%MOMM*%' in t and '%TF.SameCoordinates,Original*%' in t
  if s in ('.gtp','.gbp'):paste|=set(re.findall(r'%TO.C,([^*]+)',t))
  if s in ('.gts','.gbs'):mask|=set(re.findall(r'%TO.C,([^*]+)',t))
  if s=='.gm1':assert re.findall(r'X(-?\d+)Y(-?\d+)D0[12]',t)==[(str(x*1000000),str(-y*1000000)) for x,y in [(47,36),(184,36),(184,171),(47,171),(47,36)]]
 cam.append([f.name,len(f.read_bytes()),digest(f),t.count('D03*'),t.count('G36*')])
assert len(cam)==14
save('cam-manifest','file bytes SHA256 flashes regions',cam)
pins={(r['Ref'],r['Pin']):r['Net'] for r in csv.DictReader(open('pin-map.csv',encoding='utf-8-sig'))}
seen=set();pads=[];parts=[];holes=[];vias=[];smd=[];edges=[]
for f in board.GetFootprints():
 ref=f.GetReference();p1=[];a,b=xy(f.GetPosition());un=[]
 for pad in f.Pads():
  n=pad.GetNumber();net=pad.GetNetname();x,y=xy(pad.GetPosition());w,h=xy(pad.GetSize());dia=pad.GetDrillSize().x/1e6
  if dia:holes.append((x,y,dia,pad.GetAttribute()==k.PAD_ATTRIB_NPTH))
  else:smd.append(pad)
  if n:
   seen.add((ref,n))
   if pins.get((ref,n))!=net:un.append([ref,n,net,pins.get((ref,n))])
  if n=='1':p1.append((x,y))
  pads.append([ref,n,net,x,y,w,h,pad.GetOrientationDegrees(),dia,pad.IsOnLayer(k.F_Mask if f.GetLayer()==0 else k.B_Mask),pad.IsOnLayer(k.F_Paste if f.GetLayer()==0 else k.B_Paste)])
 bb=f.GetBoundingBox(False,False);x,y=xy(bb.GetPosition());w,h=xy(bb.GetSize())
 edge=min(x-47,y-36,184-x-w,171-y-h)
 if edge<0:edges.append((ref,edge))
 parts.append([ref,f.GetValue(),f.GetFPID().GetLibItemName(),a,b,f.GetOrientationDegrees(),len(set(t.GetNumber() for t in f.Pads())),str(p1),f.GetLayerName(),ref in paste,ref in mask,round(edge,3),str(un)])
 assert not un,un
assert seen==set(pins),(len(seen),len(pins))
for t in board.GetTracks():
 if isinstance(t,k.PCB_VIA):
  a,b=xy(t.GetPosition());holes.append((a,b,t.GetDrillValue()/1e6,False));vias.append(t)
  assert not any(pad.HitTest(t.GetPosition(),int(t.GetDrillValue()/2)) for pad in smd),('Drill overlaps SMD',t.GetPosition())
assert len(drills)==len(holes) and len(holes)-len(vias)==49
for x,y,r,z in drills:
 m=next(c for c in holes if c[2:]==(r,z) and abs(x-c[0])<=.000501 and abs(y-c[1])<=.000501)
 holes.remove(m)
assert sum(z for x,y,r,z in drills)==4
save('pads','ref pad net x_mm y_mm local_w local_h degrees drill_mm mask_layer paste_layer',sorted(pads))
save('assembly','ref value footprint x y angle pin_count pin1_positions side paste_objects mask_objects bbox_edge_mm mismatch',sorted(parts))
print(len(pads),len(seen),len(parts),len(paste),len(mask),edges,'paste missing',set(p.GetParentFootprint().GetReference() for p in smd)-paste)
assert {p.GetParentFootprint().GetReference() for p in smd}<=paste&mask
audit=json.loads(Path('I8.json').read_text());assert audit['sha256']==digest(p)
assert {t.m_Uuid.AsString() for t in board.GetTracks()}=={t['uuid'] for t in audit['rows']}
rows=[]
for t in audit['rows']:
 n=t['net'].split('/')[-1];role=t['role'];I=3.69 if role in ['Motor','Switch trunk'] else 3.69/math.sqrt(2) if role=='Shunt trunk' else None
 R=t['R_mOhm']*(1+.00393*80)
 rows.append([t['uuid'],n,role,t['layer'],*t['a'],*t['b'],t['length'],t['w'],t['h'],t['R_mOhm'],R,5*R,25*R,I or '',I*I*R if I else ''])
save('copper-hot','uuid net role layer x1 y1 x2 y2 length_mm width_or_OD_mm hole_mm R20_mOhm R100_mOhm stress5A_mV stress5A_mW assumed_Arms illustrative_mW',rows)
for phase in 'UVW':
 tr=[r for r in rows if r[1] in ('PHASE_'+phase+'_SW','MOTOR_'+phase) and r[2] in ('Motor','Switch trunk') and not r[10]]
 print(phase,min(r[9] for r in tr),sum(r[11] for r in tr),sum(r[14] for r in tr))


