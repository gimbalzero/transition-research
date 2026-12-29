import sys,os;sys.path.insert(0,sys.argv[1]);import numpy as np,subprocess
from cut import run
b=sys.argv[2];T=1.9;e=1e-5;w=lambda n,t:(n[0]**2+(n[1]-t*n[0])**2+n[2]**2)
def G(N,st,q):
    f="/tmp/on";subprocess.run([b,"1","0",".05","3.5",repr(T/N),str(N),str(T),"2","0","1000",f+".bin",repr(st),f+"g.bin"],check=True,stdout=subprocess.DEVNULL,env=dict(os.environ,ONLY="%d,%d,%d"%q))
    return {tuple(int(z) for z in x[:3]):x[3:].reshape(3,3) for x in np.fromfile(f+"g.bin").reshape(-1,12)}
def life(n):
    t=np.linspace(0,T,381);i=[w(n,x)<=3.5 for x in t]
    return "out" if not any(i) else "%.2f-%.2f"%(t[i.index(True)],t[len(i)-1-i[::-1].index(True)])
r=range(-2,3);KS=[(a,c,d) for a in r for c in r for d in r if (a,c,d)>(0,0,0) and a*a+c*c+d*d<=3.2]
N=57;o=[]
for q in KS:
    x,y=G(N,e,q),G(N,0.,q)
    for k in x:
        ref=sum(run(1.,.05,3.5,k,q,v,T,N,"trio")[1] for v in np.linalg.svd(np.eye(3)-np.outer(q,q)/np.dot(q,q))[0][:,:2].T)
        o.append((abs((x[k]-y[k])/e-ref).max(),abs(ref).max(),k,q))
o.sort(key=lambda x:-x[0])
for x in o[:12]: k,q=x[2:];print("miss %.3f size %.2f k %s q %s"%x,"q",life(q),"k+q",life(tuple(np.add(k,q))),"k-q",life(tuple(np.subtract(k,q))))
print("median",np.median([x[0] for x in o]))
