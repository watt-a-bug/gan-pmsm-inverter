"""8B component and operating-point sensitivity. Run from Review."""
from pathlib import Path
import csv, hashlib, json, xml.etree.ElementTree as ET
exec(Path('switching.py').read_text(encoding='utf8').split('cases=[')[0])
def rows(f):
    with open(f+'.csv',encoding='utf-8-sig') as h:
        return list(csv.DictReader(h))
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha('../Iteration_8.kicad_pcb')==json.loads(Path('I8.json').read_text())['sha256']
for r in rows('cam-manifest'):
    assert sha('../Fab-HOLD/'+r['file'])==r['SHA256']
assert len(rows('cam-manifest'))==14
parts={r['Ref']:r for r in rows('Parts')}
bom={}
for r in rows('India-BOM'):
    refs=r['References'].split()
    assert len(refs)==int(r['Qty'])
    for ref in refs:
        assert ref not in bom and parts[ref]['Footprint']==r['Footprint']
        bom[ref]=r['Candidate']
assert len(bom)==169 and len(set(bom.values()))==55
assert set(parts)-set(bom)=={'H1','H2','H3','H4','R58','R59','R60'}
xml=ET.parse('8.xml')
pins={(n.get('ref'),n.get('pin')):net.get('name') for net in xml.findall('nets/net') for n in net.findall('node')}
assert pins=={(r['Ref'],r['Pin']):r['Net'] for r in rows('pin-map')} and len(pins)==604
fields={c.get('ref'):c.findtext("fields/field[@name='MPN']") for c in xml.findall('components/comp') if c.findtext("fields/field[@name='MPN']")}
assert len(fields)==48 and all(bom[k]==m for k,m in fields.items())
for r in rows('assembly'):
    assert r['mismatch']=='[]'
print('BOM, footprint, netlist, CAM hashes and 48 MPN fields agree')
out=[]
for rpm in [4300,4500,4600]:
    cmd=3.69
    for j in range(4):
        row,d,_=drive(20000,cmd,325,300,rpm)
        cmd+=3.69-np.mean(row[5:8])
    for cap in [.10,.15,.20,.25,.30,.35,.40,.45,.50,.75,1.0]:
        for q in [12,15,18]:
            eq=2.5*(1+54.9/11)*.987-.25-1.2-1.3-54*.000245
            v=np.full(3,eq)
            low=eq
            for u in np.tile(d,(3,1)):
                v-=((u*50e-6)*((v-3)/3564+.000245)+.6e-6*.000245+q*1e-9)/(cap*1e-6)
                low=min(low,float(v.min()))
                v+=np.maximum(eq-v,0)*(1-np.exp(-np.maximum(0,(1-u)*50e-6-.6e-6)/(54*cap*1e-6)))
            out.append([rpm,cap,q,float(d.max()),low,low>=10.4])
save('effective-cap-screen','rpm effective_uF assumed_nC duty min_boot_V meets_10p4',out)
print('4600 rpm',[(c,q,round(v,3)) for r,c,q,d,v,b in out if r==4600 and c in (.1,.20,.45)])
for name in ['thermal','transition','regulator','startup','bank-screen','envelope']:
    r=rows(name)
    print(name,len(r))
    if name=='startup': print('no headroom',sum(x['us_to_4p5']=='never' for x in r))
    if name=='thermal': print([(x['h_per_face_Wm2K'],x['inner_um'],x['hottest_C']) for x in r if [x[k] for k in ['Hz','ambient_C','A_rms','overlap_ns','bus_V','lateral_factor']]==['20000','40','3.69','100','325','1']])
