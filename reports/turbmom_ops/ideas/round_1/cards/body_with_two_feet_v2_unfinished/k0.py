# check the two pipe kernels: exact radial quadrature against brute points over the ball
import numpy as np
from f9 import *
R=100.; P=Pipe(pipe_faces(R,1.0,1.1,R/30),'ball')
rng=np.random.default_rng(1)
Uf=lambda y:y/R*(2-y/R)          # test velocity, shear dU/dy
G=2/R*(1-P.yf/R); gb=P.feel(G)
for i in (3,P.n//2,P.n-2):
    y=P.y[i]; r=R-y; p=rng.normal(size=(2000000,3)); p/=np.linalg.norm(p,axis=1)[:,None]; p*=y*rng.random(len(p))[:,None]**(1/3)
    px=r+p[:,0]; py=p[:,1]; rr=np.hypot(px,py); yy=R-rr
    print(i,y,'kernel',gb[i],'points',np.mean(2/R*(1-yy/R)*px/rr))
tau=P.y*0+1.0; Pi=P.give(tau,1+0*P.yf); print('Pi near axis for tau=const',Pi[-5:])
