# TOY. Wave k: stress profile w_k(y)=k*f(ky), f(z)=z^2 exp(-z) (invented). Damping d_k = C nu k^2 (C=10, invented).
# Mean shear S=(tau - sum A_k w_k)/nu, tau=1-y, y in (0,1), nu=1/Re. Residents: A>0, sigma_k=<w_k,S>-d_k=0; others sigma<0.
# = minimum of (1/2nu)|tau-WA|^2 + d.A over A>=0 (convex). Solved by coordinate descent / active set.
import numpy as np
def setup(Re,nk,ny=1500):
    nu=1.0/Re
    # y grid log-spaced to resolve wall
    e=np.concatenate([[0],np.geomspace(0.05/Re,1,ny)]); y=0.5*(e[1:]+e[:-1]); dy=np.diff(e)
    k=np.geomspace(0.5,2*Re,nk)
    z=np.outer(y,k); W=k*z*z*np.exp(-z); W=np.hstack([W,-W])   # a wave shape may carry either sign
    k=np.concatenate([k,k]); nk=2*nk
    return nu,y,dy,k,W,1-y,10*nu*k**2
def solve(Re,nk,seed):
    nu,y,dy,k,W,tau,d=setup(Re,nk); nk=len(k)
    G=(W*dy[:,None]).T@W/nu; b=(W*dy[:,None]).T@tau/nu-d
    # NNQP by active set (Lawson-Hanson on Gram form), order of entry randomised by seed
    rng=np.random.default_rng(seed); A=np.zeros(nk); P=[]
    for it in range(4000):
        s=b-G@A                       # sigma
        cand=[j for j in range(nk) if j not in P and s[j]>1e-9*abs(b).max()]
        if not cand: break
        j=rng.choice(cand) if seed else cand[int(np.argmax(s[cand]))]
        P.append(j)
        while True:
            x=np.linalg.lstsq(G[np.ix_(P,P)],b[P],rcond=1e-14)[0]
            if (x>0).all(): A[:]=0; A[P]=x; break
            xo=A[P]; al=min(xo[i]/(xo[i]-x[i]) for i in range(len(P)) if x[i]<=0)
            xn=xo+al*(x-xo); A[:]=0; A[P]=xn
            P=[p for p in P if A[p]>1e-13*max(A.max(),1e-30)]; A[[q for q in range(nk) if q not in P]]=0
    s=b-G@A; R=W@A; S=(tau-R)/nu
    return k,A,S,y,dy,s/ (abs(b).max()), it
def groups(k,A):
    idx=np.nonzero(A>0)[0]; g=[]
    for i in idx:
        if g and i-g[-1][-1]<=2: g[-1].append(i)
        else: g.append([i])
    return g
for Re in (100,316,1000,3162):
    for nk in (200,400):
        out=[]
        for seed in (0,1,2):
            k,A,S,y,dy,s,it=solve(Re,nk,seed); U=np.sum(S*dy); out.append((U,S,A,s.max()))
        U,S,A,sm=out[0]; g=groups(k,A)
        kr=[float(np.sum(k[x]*A[x])/A[x].sum()) for x in g]
        spread=max(np.sqrt(np.sum((o[1]-S)**2*dy)/np.sum(S**2*dy)) for o in out[1:])
        neg=int(np.sum(A[nk:]>0)); print(f"Re={Re:5d} nk={nk} negative-sign members={neg} minS={S.min():.2g}: gain U={U:7.3f} residents(groups)={len(g)} members={[len(x) for x in g]} k={np.round(kr,1)} max_sigma={sm:.1e} spread_over_entry_orders={spread:.1e}")
