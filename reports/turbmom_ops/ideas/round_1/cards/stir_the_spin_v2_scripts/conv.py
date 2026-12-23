from solve import *
g=RowGuard("freya-conv")
prev=None
for N in [241,481,721]:
    with g.solve("plane",Re_tau=750) as s:
        y,S,err=solve_F3(750,N); s.result(Re_tau=750,Re_b=summary(y,S,750)[0]*750)
    pts=[0.02,0.1,0.21,0.3,0.5,0.65,0.7,0.8,0.9,0.95]
    v=np.interp(pts,y,S); print(N,err,summary(y,S,750)[0],v.round(3))
    if prev is not None: print('  max rel diff at pts',np.max(np.abs(v/prev-1)))
    prev=v
g.close()
