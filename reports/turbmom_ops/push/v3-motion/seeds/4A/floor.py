# Energy floor in the self-similar medium: U'=u/(lam*y), nu=lam*u*y.  Gain possible only if lam^2 < max P/D.
import numpy as np, scipy.linalg as sl
def run(theta,N,Y=40.0,y1=1e-4,u_wall_free=True,slip=False):
    nodes=np.concatenate([[0.0],np.geomspace(y1,Y,N)])
    n=len(nodes); ndof=2*n  # Hermite (value,slope) per node, for v and for eta
    a,b=np.cos(theta),np.sin(theta)
    g,gw=np.polynomial.legendre.leggauss(8)
    D=np.zeros((2*ndof,2*ndof),complex); P=D.copy()
    for e in range(n-1):
        y0,h=nodes[e],nodes[e+1]-nodes[e]
        s=(g+1)/2; w=gw*h/2; y=y0+s*h
        H=np.array([1-3*s**2+2*s**3, h*(s-2*s**2+s**3), 3*s**2-2*s**3, h*(-s**2+s**3)])
        H1=np.array([(-6*s+6*s**2)/h, 1-4*s+3*s**2, (6*s-6*s**2)/h, -2*s+3*s**2])
        H2=np.array([(-6+12*s)/h**2, (-4+6*s)/h, (6-12*s)/h**2, (-2+6*s)/h])
        Z=np.zeros_like(H)
        v=np.vstack([H,Z]); v1=np.vstack([H1,Z]); v2=np.vstack([H2,Z])
        et=np.vstack([Z,H]); et1=np.vstack([Z,H1])
        u=1j*(a*v1-b*et); u1=1j*(a*v2-b*et1)
        W=1j*(b*v1+a*et); W1=1j*(b*v2+a*et1)
        idx=[2*e,2*e+1,2*e+2,2*e+3]; idx=idx+[ndof+i for i in idx]
        q=lambda F,wt: (F.conj()*wt)@F.T
        De=(q(np.sqrt(2)*a*u,w*y)+q(np.sqrt(2)*v1,w*y)+q(np.sqrt(2)*b*W,w*y)
            +q(u1+1j*a*v,w*y)+q(W1+1j*b*v,w*y)+q(b*u+a*W,w*y))
        M=(u.conj()*(w/y))@v.T
        Pe=-(M+M.conj().T)/2
        D[np.ix_(idx,idx)]+=De; P[np.ix_(idx,idx)]+=Pe
    # v=v'=0 at wall and far; eta=0 far; eta at wall free or zero
    fix={0,1,ndof-2,ndof-1,2*ndof-2,2*ndof-1}
    if not u_wall_free: fix|={ndof}
    if slip: fix-={1}
    keep=[i for i in range(2*ndof) if i not in fix]
    Dk=D[np.ix_(keep,keep)]; Pk=P[np.ix_(keep,keep)]
    d=1/np.sqrt(np.real(np.diag(Dk))); Dk=Dk*np.outer(d,d); Pk=Pk*np.outer(d,d)
    m=len(keep)
    return sl.eigh(Pk,Dk,eigvals_only=True,subset_by_index=[m-1,m-1])[0]
for th in []:
    q=run(np.radians(th),120)
    print(f"angle of wavevector from stream {th:3d} deg: Q={q:.5f}  lam_E={np.sqrt(max(q,0)):.4f}",flush=True)
for N,Y,y1,fr in []:
    q=run(np.pi/2,N,Y,y1,fr); print("conv",N,Y,y1,fr,f"Q={q:.6f} lam_E={np.sqrt(q):.5f}")
print("limits")
for Y,y1 in []:
    q=run(np.pi/2,240,Y,y1,True); print("Y",Y,"y1",y1,f"Q={q:.6f} lam_E={np.sqrt(q):.5f}",flush=True)
print("slip wall (v=0 only): the natural condition when nu->0")
for th in [90,75,60,45,30,0]:
    q=run(np.radians(th),160,40,1e-6,True,True); print(f"angle {th:3d} Q={q:.6f} lam_E={np.sqrt(q):.5f}",flush=True)
for N,Y,y1 in [(120,40,1e-4),(160,40,1e-6),(240,40,1e-9),(240,80,1e-6)]:
    q=run(np.pi/2,N,Y,y1,True,True); print("conv",N,Y,y1,f"Q={q:.6f} lam_E={np.sqrt(q):.5f}")
