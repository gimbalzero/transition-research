import sys;sys.path.insert(0,sys.argv[1])
import numpy as np;from cut import run
r=range(-2,3);KS=[(a,c,d) for a in r for c in r for d in r if (a,c,d)>(0,0,0) and a*a+c*c+d*d<=3.2]
w=lambda n,t:(n[0]**2+(n[1]-t*n[0])**2+n[2]**2)
o=[]
for k in KS:
    if w(k,1.9)>3.5: continue
    for q in KS:
        if q==k: continue
        a=np.cross(q,(.3,.5,-.7));a/=np.linalg.norm(a);D=[]
        for N in (19,38): D.append(run(1.,.05,3.5,k,q,a,1.9,N))
        o.append((D[1][1]['trio']*D[1][0],D[0][1]['trio']*D[0][0],D[1][0],k,q,D[1][2]))
o.sort(key=lambda x:-x[0]);print(len(o))
for x in o[:8]:print("abs miss N38 %.1e N19 %.1e size %.2f k %s q %s %s"%x)
