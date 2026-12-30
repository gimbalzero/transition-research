import numpy as np
r=np.random.default_rng(1); g=2.; A=g*np.array([1,.6,-1.6])[:,None]; n=np.array([1,1.5,2.])[:,None]; F=np.array([1.5,1,.5])[:,None]
M=100000; dt=.005; x=r.standard_normal((3,M))*np.sqrt(F)
def drift(x): return A*x[[1,2,0]]*x[[2,0,1]]-n*x
def jv(x,v): return A*(v[[1,2,0]]*x[[2,0,1]]+x[[1,2,0]]*v[[2,0,1]])-n*v
def step(x,v=None):
    dw=np.sqrt(2*n*F*dt)*r.standard_normal((3,M)); k=drift(x); y=x+dt*k+dw; x1=x+.5*dt*(k+drift(y))+dw
    if v is None: return x1
    kv=jv(x,v); return x1, v+.5*dt*(kv+jv(y,v+dt*kv))
for i in range(1200): x=step(x)
v=np.zeros((3,M)); v[2]=1
for i in range(1,201):
    x,v=step(x,v)
    if i in(50,100,200): print("t",i*dt,"nudge G33 by tangent twins",round(float(v[2].mean()),4),"+-",round(float(v[2].std()/M**.5),4))
