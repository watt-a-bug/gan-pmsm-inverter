from ctypes import CDLL, CFUNCTYPE, c_char_p, c_int, c_void_p
import csv
import os
from pathlib import Path
import re

work = Path(__file__).resolve().parent
os.chdir(work)
kicad = Path(r'C:\Program Files\KiCad\10.0\bin')
with os.add_dll_directory(str(kicad)):
    engine = CDLL(str(kicad / 'ngspice.dll'))
messages = []
callback = CFUNCTYPE(c_int, c_char_p, c_int, c_void_p)

@callback
def receive(message, ident, data):
    messages.append(message.decode(errors='replace'))
    return 0

engine.ngSpice_Init.argtypes = [callback, c_void_p, c_void_p, c_void_p, c_void_p, c_void_p, c_void_p]
engine.ngSpice_Command.argtypes = [c_char_p]
assert engine.ngSpice_Init(receive, None, None, None, None, None, None) == 0

def command(text):
    return engine.ngSpice_Command(text.encode())

command('set ngbehavior=pslt')
command('set noaskquit')


# Explicit envelope model. Idealized current-limited source, no proprietary converter loop.
pattern = """Isolated 12 V replacement rail envelope only
.param vtarget={vtarget} ctotal={ctotal} limit={limit} icrun={current}
Vss soft 0 PWL(0 0 0.5m 0 10.5m {{vtarget}})
Breg 0 bias I=max(0,min({limit},(V(soft)-V(bias))/0.5))
Crail bias 0 {{ctotal}}
Rleak bias 0 100k
Iavg bias 0 PWL(0 0.005 8m 0.005 8.1m {{icrun}})
Igate bias 0 PULSE(0 0.060 12m 100n 100n 1u 50u)
.tran 0.2u 22m 0 0.2u
.end
"""
results=[]
for case, voltage, cap, limit, current in [
    ('nominal',12, '21u', 0.100,.035),
    ('low-setpoint-max-load',11.82,'32u',0.083,.065),
    ('low-cap-fast-load-step',11.82,'12u',0.083,.065),
    ('overload-screen',11.82,'12u',0.083,.090),
]:
    messages.clear()
    (work/'bias-envelope.cir').write_text(pattern.format(vtarget=voltage,ctotal=cap,limit=limit,current=current))
    assert command('source bias-envelope.cir') == 0, messages
    assert command('run') == 0, messages
    command('meas tran settled_min min v(bias) from=12m to=22m')
    command('meas tran settled_max max v(bias) from=12m to=22m')
    log='\n'.join(messages)
    (work/f'{case}.log').write_text(log)
    readings=[float(re.search(name+r'\s*=\s*(\S+)',log)[1]) for name in ('settled_min','settled_max')]
    results.append((case,voltage,cap,limit,current,*readings))
    command('remcirc')
    command('destroy all')
with (work/'bias-envelope-results.csv').open('w',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['case','output_setting_V','effective_capacitance','modeled_current_limit_A','modeled_load_A','min_settled_V','max_settled_V'])
    writer.writerows(results)
print(*results,sep='\n')
