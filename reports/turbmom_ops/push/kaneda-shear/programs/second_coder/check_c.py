# Uniform random velocity gradient A (small-scale limit q<<k). Linearised momentum eq. in particle labels:
#   d(P dv)/dt = -2 P(k) (int A^T k) (k.A dv)/k^2   (the 2 = both velocities in the pressure source)
# isotropic average over traceless A must give eta = c (2/15) <w.w> tau from (23); find c.
import numpy as np
rng=np.random.default_rng(0); N=4_000_000
A=rng.normal(size=(N,3,3)); 
# isotropise: random solenoidal-gradient tensor, any isotropic traceless ensemble
A-=np.trace(A,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3
# homogeneity requires <A_ab A_ba>=0: rescale symmetric and antisymmetric parts to equal norm
S=(A+A.transpose(0,2,1))/2; W=(A-A.transpose(0,2,1))/2
S*=np.sqrt((W**2).sum((1,2)).mean()/(S**2).sum((1,2)).mean()); A=S+W
Z=(A**2).sum((1,2)).mean(); k=np.array([0,0,1.]); P=np.eye(3)-np.outer(k,k)
M=2*np.einsum('ib,nab,a,c,ncl,li->',P,A,k,k,A,P,optimize=True)/N
eta_per_tau=M/2
print('eta/(Z tau) =',eta_per_tau/Z,' 2/15 =',2/15,' => c =',eta_per_tau/Z/(2/15))
