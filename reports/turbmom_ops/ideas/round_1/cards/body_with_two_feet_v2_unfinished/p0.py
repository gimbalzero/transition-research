from f9 import *
import sys, time
sys.path.insert(0,'/home/user/transition-research/tools')
from b1d_row_guard import RowGuard
CF={'ball':7.436,'local':16.46}
g=RowGuard('anouk2 carried struts')
def est(R): return 2*R*(2.44*np.log(R)+2.0)
for mode in ('ball','local'):
    for R in (180.0,):
        with g.solve('pipe',Re_b=float(est(R))) as s:
            t=time.time(); r=pipe_solve(R,mode,CF[mode],C[mode])
            s.result(Re_b=float(2*r['Ub']*R))
        print(mode,R,'Ub+',round(r['Ub'],3),'Ucl+',round(r['Ucl'],3),r['it'],r['err'],time.time()-t)
g.close()
