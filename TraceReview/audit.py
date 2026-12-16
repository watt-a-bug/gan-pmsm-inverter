import pcbnew as k, math,json,hashlib,sys
from pathlib import Path
i=sys.argv[1]
base=Path(__file__).resolve().parent
path=base.parent/('Iteration_'+i)/('Iteration_'+i+'.kicad_pcb')
b=k.LoadBoard(str(path))
thick=b.GetDesignSettings().GetBoardThickness()/1e6
def xy(p):return [p.x/1e6,p.y/1e6]
def kind(n,w,v):
 if n.startswith('MOTOR_'):return 'Motor'
 if n.startswith('PHASE_'):return 'Switch trunk' if w>=1 else 'Bootstrap link'
 if n.startswith('SHUNT_') and n.endswith('_TOP'):return 'Shunt trunk' if w>=1 else 'Sense tap' if w<.27 else 'Pad collector'
 if n=='PWR_GND':return 'Shunt return' if w>=1 or v and w==.75 else 'Shared return'
 if n=='DC_BUS_POS':return 'DC bus'
 if n in ['PWR_3V3','GATE_12V','CTRL_GND','CTRL_3V3','ENCODER_5V'] or n.startswith('AUX12'):return 'Auxiliary'
 return 'Signal'
rows=[]
for t in b.GetTracks():
 v=isinstance(t,k.PCB_VIA)
 w=(t.GetWidth(0) if v else t.GetWidth())/1e6
 h=t.GetDrillValue()/1e6 if v else 0
 n=t.GetNetname()
 length=thick if v else t.GetLength()/1e6
 area=math.pi*.02*(h+.02) if v else w*.035
 R=.01724*length/area
 rows.append(dict(net=n,role=kind(n.split('/')[-1],w,v),layer='Via' if v else t.GetLayerName(),w=w,h=h,a=xy(t.GetStart()),b=xy(t.GetEnd()),length=length,uuid=t.m_Uuid.AsString(),R_mOhm=R,V_mV=5*R,P_mW=25*R,J=5/area))
rows.sort(key=lambda t:(t['net'],t['a'],t['b']))
assert len(set(t['uuid'] for t in rows))==len(rows)==len(b.GetTracks())
vias=[t for t in rows if t['h']]
print('Segments',len(rows)-len(vias),'Vias',len(vias),'board',thick)
for p in 'UVW':
 r=[t for t in rows if t['net'].endswith(('PHASE_'+p+'_SW','MOTOR_'+p)) and not t['h'] and t['w']>=1]
 print(p,sum(t['length'] for t in r),sum(t['P_mW'] for t in r))
meta=dict(board=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),thickness=thick,segments=len(rows)-len(vias),vias=len(vias),rows=rows)
raw=json.dumps(meta,ensure_ascii=True)
(base/('I'+i+'.json')).write_text(raw)
(base/('I'+i+'.html')).write_text((base/'template.htm').read_text(encoding='utf8').replace('PAYLOAD',raw).replace('REVISION',i),encoding='utf8')
