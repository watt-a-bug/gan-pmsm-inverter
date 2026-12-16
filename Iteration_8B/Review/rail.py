from pathlib import Path
exec(Path('switching.py').read_text().split('cases=[')[0])
v=2.5*(1+54.9/11);rails=[v*.987-.25,v,v*1.013+.25]
rows=[]
for voltage,r,io,ig in itertools.product(rails,[198,202],[15.7,20.7,30.7,40.7],[2,5]):
 i=(ig+io)*.001;vi=voltage-r*i;p=vi*i-3.3*io*.001
 rows.append([voltage,r,io,ig,vi,vi-4.5,i*i*r,p,40+275.2*p])
save('regulator','VDD R69_ohms output_mA ground_mA U8_Vin margin_to_4p5 R69_W U8_W U8_C_at40',rows)
print('minimum input, peak resistor and junction',min(x[4] for x in rows),max(x[6] for x in rows),max(x[-1] for x in rows))
z=[]
for voltage,cc,vf,r in itertools.product([10.646,12.17,*rails,16.618],[446.5,470,493.5],[2.8,3,3.2],[3564,3600,3636]):
 z.append([voltage,cc,vf,r,(cc*(voltage-vf)-2400)/(cc+170),1000*(voltage-vf)/r,1000*(voltage-vf)**2/r])
save('gate-charge','drive_V Cc_pF Vf_V Rss_ohm VN_est_V Iss_mA steady_mW',z)
print('VN range',min(x[4] for x in z),max(x[4] for x in z),'peak mW',max(x[6] for x in z))
# Provisionally screen the nominal request against a 90 percent duty ceiling.
# No code here implements firmware protection or changes controller configuration.
data=np.genfromtxt('margin.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
for bus in (280,325,357.5):
 m=data[(data['rev']=='8B')&(data['bus_V']==bus)]
 print(bus,len(m),min(m['min_VBS']),max(m['max_VBS']),max(m['peak_duty']),sum(m['in_range']))
