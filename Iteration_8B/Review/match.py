from pathlib import Path
exec(Path('switching.py').read_text().split('cases=[')[0])
matches=[]
for fs in (10000,20000,30000,50000):
 cmd=3.69
 for j in range(4):
  row,du,wave=drive(fs,cmd,325,300)
  if j<3:cmd+=3.69-np.mean(row[5:8])
 matches.append(row)
 print(fs,np.round(row[1:14],4),flush=True)
save('equal-rms','Hz feedforward_Arms bus_V blanking_ns rpm U_rms V_rms W_rms peak_A lowSide_peak_A shunt_W mean_bus_A AC_link_rms_A max_duty',matches)
