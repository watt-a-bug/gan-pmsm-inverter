"""Generate plots from the final Review CSV files."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt,csv,numpy as np
from matplotlib.patches import Rectangle
def data(n):return list(csv.reader(open(n+'.csv',encoding='utf-8-sig')))[1:]
fig,ax=plt.subplots(1,2,figsize=(11,4.5),layout='constrained')
for a in ax:
 a.spines[['right','top']].set_visible(False);a.grid(alpha=.17)
a=ax[0]
for h,i,c in [(25,35,'#ab4520'),(25,70,'#147577'),(50,70,'#234163')]:
 y=[(float(t[4])/1000,float(t[17])) for t in data('thermal') if t[:4]==[str(h),str(i),'1','3.69'] and t[5:8]==['100','40','325']]
 a.plot(*zip(*y),'o-',color=c,label=f'h={h}, inner {i} µm')
a.axhline(125,ls='--',color='#888')
a.set(title='40 °C ambient, 325 V, 100 ns overlap',xlabel='PWM frequency (kHz)',ylabel='Estimated hottest junction (°C)');a.legend(fontsize=8)
a=ax[1]
for rpm,c in [(4600,'#ab4520'),(4300,'#147577'),(3900,'#234163')]:
 y=[(float(t[2]),min(map(float,t[14:17]))) for t in data('envelope')[9:] if int(t[4])==rpm]
 a.plot(*zip(*y),'o-',label=str(rpm)+' rpm',color=c)
a.axhline(10,ls='--',color='#888');a.set(title='20 kHz, adverse charge model',xlabel='DC bus voltage (V)',ylabel='Lowest VB − SW (V)');a.legend(fontsize=8)
fig.savefig('limits.png',dpi=170)
fig,ax=plt.subplots(figsize=(15,14.7),layout='constrained')
ax.set(xlim=(46,185),ylim=(172,35),aspect='equal',xlabel='KiCad X (mm)',ylabel='KiCad Y (mm)',title='Assembly index  /  top view, red markers show first pad, dashed outline marks underside parts')
ax.add_patch(Rectangle((47,36),137,135,facecolor='#edf5f6',edgecolor='#315d6c'))
for ref,value,fp,x,y,deg,num,pad,side,*_ in data('assembly'):
 import ast
 p=ast.literal_eval(pad);x,y=map(float,[x,y])
 if ref in ['J20','J32']:x+=9.52
 if ref in ('C4','C58'):x+=3.75
 if ref=='J16':x+=8.89
 if ref=='J17':x+=3.81
 if ref=='J21':x+=2.54
 if ref=='J18':y+=1.27
 if ref=='RN1':x+=7.62
 color='#075865' if ref[0]=='U' else '#5e4b35' if ref[0]=='J' else '#566777'
 ax.text(x,y,ref,ha='center',va='center',fontsize=6 if ref[0] not in 'UJ' else 7,color='white',bbox=dict(boxstyle='round,pad=.12',facecolor=color,edgecolor='orange' if side=='B.Cu' else color,linestyle='--'))
 if p and ref[0] in 'UJ' or ref in ['RN1','C4','C58']:ax.plot(*p[0],'o',ms=3,color='#d44a2d',zorder=5)
fig.savefig('Assembly-map.png',dpi=170)

