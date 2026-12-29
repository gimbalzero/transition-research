# Energy bound from the equations: max of -int u v U' / int |grad|^2 over div-free fields, v=Dv=0 and u=0 at walls.
# Modes e^{i(a x+b z)}: split horizontal velocity into q (along k) = i Dv/k and s (across k); u=(a q - b s)/k.
# Second-order finite differences on a mapped grid. Re_E = 1/lambda_max.
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize
def solve(a,b,N,Up,y0,y1,stretch):
    # nodes; y = y0 + (y1-y0)*g(t)
    t=np.linspace(0,1,N+1)
    y = y0+(y1-y0)*(np.sinh(stretch*t)/np.sinh(stretch) if stretch else t)
    h=np.diff(y); n=N-1; I=np.eye(N+1)[:,1:-1]           # interior values -> all nodes
    D1=(I[1:]-I[:-1])/h[:,None]                          # derivative at midpoints
    wn=np.zeros(N+1); wn[:-1]+=h/2; wn[1:]+=h/2          # node weights
    # second derivative at nodes, wall value from v=0,Dv=0 (ghost)
    D2=np.zeros((N+1,n))
    for j in range(1,N):
        hm,hp=h[j-1],h[j]
        for jj,c in ((j-1,2/(hm*(hm+hp))),(j,-2/(hm*hp)),(j+1,2/(hp*(hm+hp)))):
            if 0<jj<N: D2[j,jj-1]+=c
    D2[0,0]=2/h[0]**2; D2[N,n-1]=2/h[-1]**2
    k2=a*a+b*b; k=np.sqrt(k2)
    V=I; q=1j*D1/k                                       # q at midpoints
    Am=(I[1:]+I[:-1])/2
    # s at nodes
    Z=np.zeros((N+1,n))
    ym=(y[1:]+y[:-1])/2
    # dissipation: |grad v|^2+|grad q|^2+|grad s|^2
    Kv=(D1.T*h)@D1 + k2*(V.T*wn)@V
    Kq=((D2.T*wn)@D2)/k2 + (D1.T*h)@D1
    Ks=(D1.T*h)@D1 + k2*(I.T*wn)@I
    B=np.block([[Kv+Kq, np.zeros((n,n))],[np.zeros((n,n)),Ks]]).astype(complex)
    # production -Re int conj(v) u U'
    wu=h*Up(ym)
    vq=(Am.T*wu)@q*(a/k); vs=(I.T*(wn*Up(y)))@I*(-b/k)
    M=np.zeros((2*n,2*n),complex); M[:n,:n]=vq; M[:n,n:]=vs
    A=-(M+M.conj().T)/2
    d=1/np.sqrt(np.real(np.diag(B)))
    return eigh(A*np.outer(d,d),B*np.outer(d,d),eigvals_only=True,subset_by_index=[2*n-1,2*n-1])[0]
def crit(N,Up,y0,y1,st,starts):
    f=lambda p:-solve(abs(p[0]),abs(p[1])+1e-9,N,Up,y0,y1,st)
    vals=[(f(p),p) for p in starts]; p0=min(vals)[1]
    r=minimize(f,p0,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-12,'maxiter':600})
    return -1/r.fun, abs(r.x[0]), abs(r.x[1])
starts=[[a,b] for a in (1e-4,.5,1,2) for b in (.3,1,2,3)]
cases=[("Couette",lambda y:np.ones_like(y),-1,1,0),("Poiseuille",lambda y:-2*y,-1,1,0),
       ("erf",lambda y:2/np.sqrt(np.pi)*np.exp(-y*y),0,12,3.0)]
for name,Up,y0,y1,st in cases:
    res=[]
    for N in (100,200,400):
        Re,a,b=crit(N,Up,y0,y1,st,starts); res.append(Re)
        print(name,N,"Re_E=%.5f alpha=%.5f beta=%.5f"%(Re,a,b),flush=True)
    R=res[2]+(res[2]-res[1])/3
    print(name,"Richardson Re_E=%.5f"%R, ("R=U2T/nu=%.4f"%(R*R/4)) if name=="erf" else "")
for H in (8,18):
    Re,a,b=crit(400,cases[2][1],0,H,3.0 if H<12 else 3.5,starts); print("erf H",H,Re,Re*Re/4)
