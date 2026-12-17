import csv,itertools as it,numpy as np,json,math,xml.etree.ElementTree as et
from collections import Counter
from pathlib import Path
def save(fn,head,rows):
 with open(fn+'.csv','w',newline='',encoding='utf-8-sig') as f:w=csv.writer(f);w.writerow(head.split());w.writerows(rows)
net=et.parse('8.xml')
nodes={(m.get('ref'),m.get('pin')):n.get('name').split('/')[-1] for n in net.findall('./nets/net') for m in n.findall('node')}
def check(ref,names):
 for i,n in names.items():assert nodes[ref,str(i)]==n,(ref,i,n)
for i,p in enumerate('UVW'):
 check('U'+str(i+1),{**dict.fromkeys(range(1,8),'SHUNT_'+p+'_TOP'),**dict.fromkeys(range(13,16),'DC_BUS_POS'),**dict.fromkeys([16,17,18,19,22],'PHASE_'+p+'_SW'),23:p+'_BOOT',24:'GATE_15V',25:p+'_GAN_IN_HIGH',26:p+'_GAN_IN_LOW',27:'PWR_GND'})
 check('U'+str(i+4),{1:'PHASE_'+p+'_SW',2:'MOTOR_'+p,3:'CTRL_GND',4:'CTRL_GND',8:'CTRL_3V3',7:'HALL_OC_N',9:'HALL_'+p+'_THRESHOLD'})
 check('U'+str(9+i),{1:'POWER_TRIP_N',7:'POWER_TRIP_N',4:'PWR_GND',8:'PWR_3V3'})
check('U8',{1:'PWR_3V3',2:'LDO_IN',3:'PWR_GND'})
check('U22',{**dict.fromkeys([1,2,5,*range(8,19)],'AUX12_RETURN'),**dict.fromkeys([*range(19,28),30,31,35,36],'PWR_GND'),28:'GATE_15V',29:'GATE_15V',6:'AUX12_IN',7:'AUX12_IN',4:'AUX_EN',33:'BIAS_FB',34:'BIAS_FB'})
check('U7',{1:'CTRL_3V3',8:'CTRL_GND',16:'PWR_3V3',9:'PWR_GND'})
check('U19',{1:'CTRL_3V3',2:'CTRL_GND',8:'CTRL_GND',16:'PWR_3V3',9:'PWR_GND',15:'PWR_GND'})
check('R69',{1:'GATE_15V',2:'LDO_IN'})
check('C20',{1:'LDO_IN'})
for i in range(6):
 key='UVW'[i//2]+'_'
 raw='CTRL_PWM_'+key;safe='CTRL_SAFE_'+key+'HL'[i%2]
 check('U'+str(23+i),{1:raw+'HL'[i%2],2:'CTRL_GND',3:'CTRL_GND',4:safe,5:'CTRL_3V3',6:raw+'LH'[i%2]})
 check('U7',{2+i:safe})
 check('J'+str(i+1),{1:raw+'HL'[i%2]})
 check('RN1',{2+i:raw+'HL'[i%2]})
 check('C'+str(50+i),{1:'CTRL_3V3',2:'CTRL_GND'})
# 8B revision. Require raw inputs, domain-specific supplies, clean outputs and source returns.
for i,p in enumerate('UVW'):
 check('R'+str(70+2*i),{1:p+'_GATE_LOW',2:'SHUNT_'+p+'_TOP'})
 check('R'+str(71+2*i),{1:p+'_GATE_HIGH',2:'PHASE_'+p+'_SW'})
for i,(dom,raw,out,ref,pin) in enumerate([('PWR','POWER_TRIP_N','TRIP_CLEAN_N','U18',6),('CTRL','HALL_OC_N','CTRL_HALL_CLEAN_N','U20',2)]):
 u='U'+str(29+i)
 check(u,{1:dom+'_NC_'+u,2:raw,3:dom+'_GND',4:out,5:dom+'_3V3'})
 check(ref,{pin:out})
 check('C'+str(56+i),{1:dom+'_3V3',2:dom+'_GND'})
 assert {(r,k) for (r,k),net in nodes.items() if net==out}=={(ref,str(pin)),(u,'4')}
for ref in ('C4','C58'):check(ref,{1:'DC_BUS_POS',2:'PWR_GND'})
for ref,n in [('U29','PWR_NC_U29'),('U30','CTRL_NC_U30')]:
 assert [k for k,vv in nodes.items() if vv==n]==[(ref,'1')]
assert len(nodes)==604
save('pin-map','Ref Pin Net Class',[(m.get('ref'),m.get('pin'),n.get('name'),n.get('class')) for n in net.findall('./nets/net') for m in n.findall('node')])
rows=list(csv.reader(open('Parts.csv',encoding='utf-8-sig')))[1:]
groups={}
for r,val,fp,x,y,a,dnp in rows:
 k='mechanical' if r.startswith('H') else 'DNP' if dnp=='True' else 'fit'
 groups.setdefault((k,val,fp),[]).append(r)
save('BOM','Disposition Value_or_device Footprint Qty References Sourcing',[[k,v,p,len(rr),' '.join(rr),'TE CRGP2512F56K candidate only (2W), verify derating' if 'R65' in rr else 'Nichicon UCY2W101MHD matched pair. See capacitor review.' if 'C58' in rr else 'verify exact order code, availability and footprint' if k=='fit' else k] for (k,v,p),rr in groups.items()])
print(Counter({s:sum(len(g) for (k,v,p),g in groups.items() if k==s) for s in ['fit','DNP','mechanical']}))
cases=[]
for vs,r2 in it.product([3.135,3.234,3.3,3.465],[1040,1070,1100]):
 a=[vs/(1+10000*(1+x*.001)*(1/(r2*(1+y*.001))+1/120000)) for x,y in it.product([-1,1],repeat=2)]
 cases.append([vs,r2,min(a),max(a),min(a)>=.3,min(a)*25 if min(a)>=.3 else 'out of spec',max(a)*25 if max(a)>=.3 else 'out of spec'])
save('Hall','Vs_V bottom_ohm minVOC_V maxVOC_V within_VOC_range trip_est_min_A trip_est_max_A',cases)
bounds=[]
for a,b,c,d,e,f,g,h,o in it.product([-1,1],repeat=9):
 ref=1.25*(1+g*.005);rs=.020*(1+h*.01);r1=1000*(1+a*.001);r2=4990*(1+b*.001)
 def trip(up,dn):return ((ref*dn/(up+dn)+o*.002)*(r1+r2)-ref*r1)/r2/rs
 bounds.append([trip(10500*(1+e*.001),1000*(1+f*.001)),trip(3050*(1+c*.001),1000*(1+d*.001))])
save('trip-corners','negative_A positive_A',bounds)
print('limits',np.min(bounds,0),np.max(bounds,0))
save('enable-logic','armed pwmH pwmL outH outL overlap',[[a,h,l,a*h*(1-l),a*l*(1-h),0] for a,h,l in it.product([0,1],repeat=3)])
# Power-side assumed logic load beyond U7/U19. Both gate networks and VDD/VBS bias.
power=[]
for f,other,ig in it.product([20,50],[5,10,20,30],[2,5]):
 high=14.977;ss=(high-3)/3.6
 drive=3*(ss+.245+.65)+6*(12+2.4)*f*.001
 ldo=5.7+5+other
 total=drive+ldo+ig+high/65.9
 volt=high-.200*(ldo+ig)
 diss=(ldo*(volt-3.3)+ig*volt)/1000
 power.append([f,other,ig,drive,ldo,total,100-total,diss,40+diss*275.2,total*high/1000,volt,200*((ldo+ig)/1000)**2,volt>=4.5])
save('bias','kHz extra_logic_mA LDO_GND_mA drivers_mA LDO_output_mA U22_mA margin_mA U8_W U8_Tj_at40_C U22_out_W U8_input_V R69_W headroom_estimate',power)
bus=[]
for V,c,rr in it.product([325,357.5],[160.3,200.3,240.3],[.99,1,1.01]):
 C=c*1e-6;R=224e3*rr
 bus.append([V,c,R,.5*C*V**2,V/R*1000,V**2/R/4,C*R,C*R*math.log(V/60),C*R*math.log(V/30),.5*C*(450**2-V**2)])
save('dc-link','Vstart C_uF R_ohm initial_J mA each_W tau_s to60_s to30_s J_to_450V',bus)
print('nominal',bus[4],power[3])
