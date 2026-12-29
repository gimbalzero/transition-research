from linear import *
import time
t0=time.time()
for N,H,al0 in ((50,12,None),(70,15,None),(90,18,None)):
    s=OS(N,H,1.0,N*3)
    def crit(al):
        lo=2000.
        while s.frozen(al,lo*1.25)<0: lo*=1.25
        return brentq(lambda R: s.frozen(al,R),lo,lo*1.25,xtol=1e-2)
    r=minimize_scalar(crit,bounds=(0.35,0.55),method='bounded',options={'xatol':2e-3})
    print(f"frozen N={N} H={H}: Re_delta={r.fun:.1f} alpha*delta={r.x:.4f} Re_delta1={r.fun/np.sqrt(np.pi):.1f} t={time.time()-t0:.0f}",flush=True)
