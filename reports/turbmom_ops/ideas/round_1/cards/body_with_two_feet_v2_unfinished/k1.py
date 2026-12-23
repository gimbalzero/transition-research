from f9 import *
for mode in ('ball','pop'):
    P=Plane(grid(20000,0.5,1.04,200),mode)
    Pi=P.give(np.ones(P.n),1+0*P.yf); G=1/(P.df+1e-9); gb=P.feel(G)
    for v in (100,500):
        i=np.argmin(np.abs(P.y-v)); j=np.argmin(np.abs(P.yf-v))
        print(mode,v,'Pi/tau',Pi[j],'gbar*y',gb[i]*P.y[i])
