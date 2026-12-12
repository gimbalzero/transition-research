import numpy as np
def rows(p):
    return np.array([[float(v) for v in l.split()] for l in open(p) if l.strip() and l.lstrip()[0] not in "%#*" and all(c in "0123456789.+-eE " for c in l.strip())])
M=rows("couette_dns/Cou2000.16pi.avg.txt")
E=None
for c in ("uu","vv","ww"):
    B=rows(f"couette_budget_hoyas2024/Cou2000.16pi6pi.{c}.txt")
    E = 0.5*abs(B[:,2]) if E is None else E+0.5*abs(B[:,2])
yb=B[:,0]
for q in (0.1,0.2,0.3,0.5,0.7,0.8,0.9,1.0):
    i=np.argmin(abs(M[:,0]-q)); j=np.argmin(abs(yb-q))
    k=0.5*(M[i,3]**2+M[i,4]**2+M[i,5]**2); tau=-M[i,6]; P=tau*M[i,7]
    print(f"y/h {M[i,0]:.3f} k+ {k:.3f} tau {tau:.3f} tau/k {tau/k:.3f} P/eps(mean P) {P/E[j]:.3f} ratio {tau/k/np.sqrt(P/E[j]):.3f} eps*kappa*y+ {E[j]*0.41*M[i,1]:.3f}")
