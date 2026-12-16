import pcbnew as k,sys,json
from pathlib import Path
base=Path(__file__).parent
i=sys.argv[1]
b=k.LoadBoard(str(base.parent/f'Iteration_{i}/Iteration_{i}.kicad_pcb'))
def xy(p):return [p.x/1e6,p.y/1e6]
out={}
for z in b.Zones():
 n=z.GetNetname()
 if n not in ['DC_BUS_POS','PWR_GND']:continue
 p=z.GetFilledPolysList(z.GetLayer())
 assert p.OutlineCount()>0
 def points(o):return [xy(o.CPoint(j)) for j in range(o.PointCount())]
 polys=[]
 for j in range(p.OutlineCount()):
  polys.append(points(p.Outline(j)))
  polys.extend(points(p.Hole(j,h)) for h in range(p.HoleCount(j)))
 pads=[[*xy(a.GetPosition()),a.GetSize().x/1e6,a.GetDrillSize().x/1e6] for f in b.GetFootprints() for a in f.Pads() if a.GetNetname()==n and a.GetDrillSize().x]
 pads.extend([*xy(t.GetPosition()),t.GetWidth(0)/1e6,t.GetDrillValue()/1e6] for t in b.GetTracks() if isinstance(t,k.PCB_VIA) and t.GetNetname()==n)
 groups=sorted([a[:2] for a in pads if abs(a[2]-(.75 if n=='PWR_GND' else .60))<1e-5 and (a[2]==.75 or n=='DC_BUS_POS')])
 assert len(groups)==9
 src=next(xy(a.GetPosition()) for a in b.FindFootprintByReference('J20').Pads() if a.GetNetname()==n)
 out[n]=dict(polys=polys,pads=pads,src=src,groups=groups)
(base/f'planes{i}.json').write_text(json.dumps(out))
