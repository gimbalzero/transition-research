import numpy as np, solve
from solve import summary, RowGuard
solve.d_of=lambda y: np.minimum(y,2-y)
g=RowGuard("freya-F3c")
for Re,Ns in [(750,[121,241,481]),(1500,[241,481])]:
    for N in Ns:
        with g.solve("plane",Re_tau=Re) as s:
            y,S,e=solve.solve_F3(Re,N,p=(0.218,31.5,0.896));ub=summary(y,S,Re)[0];s.result(Re_tau=Re,Re_b=ub*Re)
        i=np.diff(S); print('F3c',Re,N,'resid %.1e'%e,'Ub_int %.4f'%ub,'largest increase %.3g'%i.max(),'S at .1 .5 .9',np.interp([.1,.5,.9],y,S).round(3),flush=True)
g.close()
