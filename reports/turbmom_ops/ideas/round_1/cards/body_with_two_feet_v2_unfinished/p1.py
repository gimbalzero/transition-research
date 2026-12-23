from f9 import *
import sys, time
sys.path.insert(0,'/home/user/transition-research/tools')
from b1d_row_guard import RowGuard
CF={'ball':7.436,'local':16.46,'pop':14.50}
g=RowGuard('anouk2 carried struts')
def est(R): return 2*R*(2.44*np.log(R)+1.2)
for a in sys.argv[1:]:
    mode,R,d0,gr,om,itm=a.split(':'); R=float(R)
    try:
        with g.solve('pipe',Re_b=float(est(R))) as s:
            t=time.time(); r=pipe_solve(R,mode,CF[mode],C[mode],float(d0),float(gr),R/(40 if float(gr)>1.06 else 60),om=float(om),itmax=int(itm))
            s.result(Re_b=float(2*r['Ub']*R))
        print('RES',mode,R,gr,'n',r['P'].n,'Ub+',round(r['Ub'],3),'Ucl+',round(r['Ucl'],3),'it',r['it'],'err %.1e'%r['err'],round(time.time()-t))
        np.savez(f'p9_{mode}_{int(R)}_{gr}.npz',yf=r['yf'],U=r['U'],S=r['S'],Pi=r['Pi'],R=r['R'])
    except Exception as e: print('STOP',mode,R,str(e)[:100])
g.close()
