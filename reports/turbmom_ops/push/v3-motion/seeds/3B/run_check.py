from linear import *
import time
t0=time.time()
# check: exponential profile 1-exp(-y), no suction term; published (Hughes & Reid 1965) Re_delta*=47047, alpha=0.1630 (quoted from memory)
for N,H in ((60,30),(80,40)):
    s=OS(N,H,2.0,N*3)
    def op(al,R):
        s.mats(al,R); v=s.V[0]; y=s.y
        U=1-np.exp(-y); U2=-np.exp(-y)
        C=v.T@(s.w[:,None]*(-1j*al*U[:,None]*s.L+1j*al*U2[:,None]*v))
        return np.max(eigvals(-solve(s.M,C+s.Q)).real)
    for al in (0.16,0.163,0.17):
        print(N,al,brentq(lambda R: op(al,R),40000,70000,xtol=1),flush=True)
print(time.time()-t0)
