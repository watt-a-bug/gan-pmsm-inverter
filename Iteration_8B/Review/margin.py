from pathlib import Path
exec(Path('switching.py').read_text().split('cases=[')[0])
target=2.5*(1+54.9/11)
results=[];sust=[];starts=[]
for bus in [325,280,357.5]:
 cmd=3.69
 for n in range(4):
  row,d,w=drive(20000,cmd,bus,300)
  if n<3:cmd+=3.69-np.mean(row[5:8])
 for tag,v,rss in [('8',12.09,2700),('8B',target,3600)]:
  params=list(itertools.product([v*.987-.25,v,v*1.013+.25],[15,36,54],[.45,1],[1,1.2],[-2.2,0,1.3]))
  rail,R,C,vd,sw=np.array(params).T
  cap=C*1e-6;eq=rail-vd-sw-R*.000245
  tau=R*cap
  if bus==325:
   for p,e,t in zip(params,eq,tau):
    starts.append([tag,*p,e,(-t*1e6*np.log(1-10/e)) if e>10 else 'unreachable'])
  def advance(vb,du):
   t=du*50e-6
   vm=vb-(t*((vb-3)/rss+.000245)+.6e-6*.000245+12e-9)/cap
   return vm,vm+np.maximum(0,eq-vm)*(1-np.exp(-np.maximum(0,49.4e-6-t)/tau))
  for phase,ds in zip('UVW',d.T):
   vb=eq.copy();low=vb.copy();high=vb.copy()
   for duty in np.tile(ds,3):
    vm,vb=advance(vb,duty)
    low=np.minimum(low,vm);high=np.maximum(high,vb)
   for p,a,b in zip(params,low,high):results.append([tag,bus,phase,*p,max(ds),a,b,a>=10 and b<=20])
  for duty in [d.max(),.85,.9,.92,.95,.98]:
   vb=eq.copy()
   for _ in range(500):vm,vb=advance(vb,duty)
   for p,a in zip(params,vm):sust.append([tag,bus,duty,*p,a])
  group=[x for x in results if x[0]==tag and x[1]==bus]
  print(tag,bus,len(group),row[5:10],d.max(),min(x[-3] for x in group),max(x[-2] for x in group),sum(not x[-1] for x in group),min(x[-3] for x in group if x[3]==v and x[7]==0))
  if bus==325:print([(q,min(x[-1] for x in sust if x[0]==tag and x[2]==q)) for q in sorted(set(x[2] for x in sust))])
fields='VDD_V Rboot_ohm Ceff_uF Vf_V SW_charge_V '
save('margin','rev bus_V phase '+fields+'peak_duty min_VBS max_VBS in_range',results)
save('sustained','rev bus_V duty '+fields+'min_VBS',sust)
save('initial','rev '+fields+'asymptotic_V us_to_10V_ideal',starts)
fig,ax=plt.subplots(figsize=(9,4.4),layout='constrained')
for rev,color in [('8','#aa472b'),('8B','#007876')]:
 sub=[x for x in sust if x[0]==rev and x[1]==325]
 duties=sorted(set(x[2] for x in sub))
 ax.plot(np.array(duties)*100,[min(x[-1] for x in sub if x[2]==q) for q in duties],'o-',label='Iteration '+rev,color=color)
ax.axhline(10,ls='--',color='#333',label='10 V operating floor')
ax.set(title='Sustained duty stress   /   20 kHz, lowest modeled corner',xlabel='High-side duty (%)',ylabel='Bootstrap minimum (V)')
ax.grid(alpha=.15);ax.legend();fig.savefig('Bootstrap.png',dpi=165)
