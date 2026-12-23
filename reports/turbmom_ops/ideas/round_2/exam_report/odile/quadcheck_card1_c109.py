import sys,inspect,numpy as np
from common import flows, laws, script_law, script, starter
F=flows(); _,Re,Ub,Reb=F["c109"]
m=script(1)
src=inspect.getsource(m.birth_speed).replace("600","6000")
exec(src.replace("def birth_speed","def fine_speed"), m.__dict__)
m.birth_speed=m.fine_speed
# script law with a ten times finer birth quadrature, through the starter's own search
r=starter.at_bulk("channel",Reb,Re,0.03,m.law("channel"))
print("C109 fine-script", r["state"], 100*r.get("friction_error",np.nan))
# and bulk number of the unchanged script law on a fine sweep of Re_tau
s=script_law(1,"channel")
import importlib
from common import script as sc
s=sc(1).law("channel")
v=[Re*f*starter.solve("channel",Re*f,s,asked=Reb)[3]/Reb-1 for f in 1+np.arange(-3,4)*2e-5]
print("C109 sweep steps of the unchanged script, per 2e-5 in Re_tau:", np.round(np.diff(v),7))
