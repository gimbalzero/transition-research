# Independent: quintic B-spline Galerkin in (v, eta); min over div-free of int|grad w|^2 / (-int u v f')
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh
def space(n,H,st,p=5):
    t=np.sinh(st*np.linspace(0,1,n+1))/np.sinh(st)*H
    kn=np.r_[[0]*p,t,[H]*p]; nb=len(kn)-p-1
    x,w=np.polynomial.legendre.leggauss(10)
    y=np.concatenate([(a+b)/2+(b-a)/2*x for a,b in zip(t[:-1],t[1:])])
    wq=np.concatenate([(b-a)/2*w for a,b in zip(t[:-1],t[1:])])
    B=[np.array([BSpline(kn,np.eye(nb)[i],p)(y,nu=d) for i in range(nb)]).T for d in range(3)]
    V=[b[:,2:-2] for b in B]; E=[b[:,1:-1] for b in B]
    return y,wq,V,E
def ratio(a,b,S):
    y,w,(v,v1,v2),(e,e1,_)=S; k2=a*a+b*b; Z=np.zeros_like(e); Zv=np.zeros_like(v)
    C=lambda P,Q: np.hstack([P,Q])
    V=C(v+0j,Z); V1=C(v1+0j,Z)
    U=C(1j*a*v1,-1j*b*e)/k2; U1=C(1j*a*v2,-1j*b*e1)/k2
    Wz=C(1j*b*v1,1j*a*e)/k2; W1=C(1j*b*v2,1j*a*e1)/k2
    G=lambda P,Q,q:(P.conj().T*q)@Q
    f=2/np.sqrt(np.pi)*np.exp(-y*y)
    A=G(U,V,w*f); A=-(A+A.conj().T)/2
    D=sum(G(F,F,w) for F in (U1,V1,W1))+k2*sum(G(F,F,w) for F in (U,V,Wz))
    s=1/np.sqrt(np.real(np.diag(D))); A=A*np.outer(s,s); D=D*np.outer(s,s)
    n=len(s); lm=eigh((A+A.conj().T)/2,(D+D.conj().T)/2,eigvals_only=True,subset_by_index=[n-1,n-1])[0]
    return 1/lm
S=space(50,14,3.0)
al=[0,0.02,0.1,0.25,0.5,1,1.5,2,3,5]; be=[0,0.02,0.1,0.3,0.6,0.887,1.2,1.8,3,5,10]
T=[(ratio(a,b,S),a,b) for a in al for b in be if a or b]
T.sort(); print("five lowest (ratio,alpha,beta):",[(round(float(r),3),a,b) for r,a,b in T[:5]])
from scipy.optimize import minimize_scalar
for n,H,st in ((40,12,3.0),(60,14,3.0),(80,25,3.8)):
    S=space(n,H,st)
    r=minimize_scalar(lambda b:ratio(0,b,S),bounds=(0.6,1.2),method='bounded',options={'xatol':1e-5})
    print(n,H,"Re=%.5f beta=%.4f U2t/nu=%.4f"%(r.fun,r.x,r.fun**2/4))
for a,b in ((0.05,0.887),(0.2,0.887),(0,0.03),(0.03,0)):
    print("long/oblique",a,b,ratio(a,b,space(80,300,7.0)))
