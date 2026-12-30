import numpy as np, trio
from scipy.linalg import expm
e=[(1,0,0),(0,1,0),(0,0,1)]; n=[1,1.5,2]
print("A: equal stirring F=1 (law exactly Gaussian E=1 for every g)")
for g in (0,2.):
    t=trio.Trio(g*np.array([1,.6,-1.6]),n,[1,1,1],16)
    print(" g",g,"E",[round(t.mean(tuple(2*np.array(q))),6) for q in e],"T",round(t.mean((1,1,1)),8),"<x4>",[round(t.mean(tuple(4*np.array(q))),5) for q in e],"<y2z2>",round(t.mean((0,2,2)),5))
    for a in range(3):
        f=t.poly({e[a]:1.}); print("   G%d(.25,.5,1)"%(a+1),[round(float(t.p@t.d(expm(t.L*u)@f,a)),4) for u in (.25,.5,1)])
print("B: first-order formula S_a = x_a/E_a - T x_b x_c/(E E E), and the pairs-only; also true cubic coefficient")
for g in (.5,1.,2.):
    t=trio.Trio(g*np.array([1,.6,-1.6]),n,[1.5,1,.5],16)
    E=[t.mean(tuple(2*np.array(q))) for q in e]; T=t.mean((1,1,1)); k=g*(1/1.5+.6-3.2)/4.5
    print(" g",g,"T",round(T,4),"T first order in g",round(k*.75,4),"T/EEE",round(T/np.prod(E),4),"gq/sum nu",round(k,4))
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3; f=t.poly({e[a]:1.}); yz=t.poly({tuple(np.add(e[b],e[c])):1.})
        out=[]
        for u in (.25,.5,1.):
            U=expm(t.L*u); h=U@f
            G=float(t.p@t.d(h,a))
            C=float(t.p@t.d(h,a)) 
            # <x_a(t) phi(0)> = <phi exp(Lt)x_a>, by quadrature
            from numpy.polynomial import hermite_e as H
            x,w=H.hermegauss(40); w=w/w.sum(); X=np.stack(np.meshgrid(x,x,x,indexing='ij'),-1).reshape(-1,3)*t.sc; W=np.einsum('i,j,k->ijk',w,w,w).ravel()
            B=t.ev(X); P=W*(t.p@B); Y=h@B
            v1=(P*Y*X[:,a]).sum()/E[a]; v2=v1-T/np.prod(E)*(P*Y*X[:,b]*X[:,c]).sum()
            out.append("t=%.2f true %.4f pairs %.4f first-order %.4f"%(u,G,v1,v2))
        print("  swirl",a+1,"; ".join(out))
