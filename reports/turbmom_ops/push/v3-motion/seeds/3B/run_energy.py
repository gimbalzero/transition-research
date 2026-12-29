from bounds import *
t0=time.time()
# length delta = 2 sqrt(nu t), speed U:  U' = (2/sqrt(pi)) exp(-y^2)
Up=lambda y: 2/np.sqrt(np.pi)*np.exp(-y*y)
for N,H,c,nq in ((30,15,1.5,120),(45,25,2.0,180),(60,40,2.0,240)):
    Re,a,b=Re_E(Up,N,H,c,nq)
    R=Re**2/4; print(f"N={N} H={H}: Re_delta_E={Re:.4f} alpha*delta={a:.4f} beta*delta={b:.4f} R_E=U^2T/nu={R:.3f}  Stokes-only T+={2*np.sqrt(R/np.pi):.3f} U+={(np.pi*R/4)**.25:.3f}",flush=True)
print("s",time.time()-t0)
