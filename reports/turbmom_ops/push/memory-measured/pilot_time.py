import time, numpy as np
from box import Box
for N in (96,128):
    b=Box(N,.0118); r=np.random.default_rng(0); u=b.random(r,lambda k:k**-1.7)
    a=time.time(); 
    for _ in range(3): u,_x=b.step(u,[],.001,r)
    print(N,"base step",(time.time()-a)/3)
