import tml, numpy as np
from scipy.optimize import brentq
c=1.118
for n in (100001,400001,1600001):
    def S(cp):
        zf=brentq(lambda s: (lambda r: np.interp(1.0,r[0],r[1])-0.99)(tml.sol(cp,s,n)),1.000001,cp-1e-9)
        z,F,Fp,hp=tml.sol(cp,zf,n); return hp*2*np.interp(0.9,F,z)
    a,b=S(c),S(2*c-1); print(n, round(a,5), round(b,5), round(b/a,4))
# also kappa check: S at c' = c should scale as kappa^2
