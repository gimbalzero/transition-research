# Periodic stack of cells with ALTERNATING heights h_a,h_b (all sheets equivalent by mirror symmetry).
# Half a cell of each kind is solved, with mirror (zero normal derivative) conditions at the cell mid-planes.
# Toy: two stacked uniform-vorticity roll cells of UNEQUAL height sharing a sheet (thin-sheet limit,
# inviscid zones). lap(psi) = -1 where psi>0 (lower cell), +wb where psi<0 (upper). psi=0 on the box
# z in[0,1], y in[0,2]. One solve of a single field, so speed and pressure are continuous at the sheet.
# Fixed point: the sheet y=eta(z) is where psi=0.  Not a wall flow, nothing calibrated.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def run(f,M,H=1.0):
    Nz,Ny=M,int(M*H); hz,hy=1/Nz,H/Ny
    z=np.linspace(0,1,Nz+1)[1:-1]; y=(np.arange(Ny)+0.5)*hy
    T=lambda n,h: sp.diags([1.0,-2.0,1.0],[-1,0,1],(n,n))/h**2
    def TN(n,h):
        A=T(n,h).tolil(); A[0,0]=-1/h**2; A[-1,-1]=-1/h**2; return A.tocsr()
    lu=sl.splu(sp.csc_matrix(sp.kron(T(len(z),hz),sp.eye(len(y)))+sp.kron(sp.eye(len(z)),TN(len(y),hy))))
    eta=np.full(len(z),f*H)
    for it in range(600):
        frac=np.clip((eta[:,None]-(y[None,:]-hy/2))/hy,0,1)     # share of each node below the sheet
        p1=lu.solve(-frac.ravel()).reshape(frac.shape)
        p2=lu.solve((1-frac).ravel()).reshape(frac.shape)
        def line(wb):
            p=p1+wb*p2; out=np.empty(len(z))
            for i in range(len(z)):
                neg=np.where(p[i]<0)[0]
                if len(neg)==0: out[i]=H; continue
                j=neg[0]
                out[i]=0.0 if j==0 else y[j-1]+hy*p[i,j-1]/(p[i,j-1]-p[i,j])
            return out,p
        lo,hi=1e-3,1e3                       # larger wb pushes the sheet down
        for _ in range(50):
            mid=np.sqrt(lo*hi)
            if line(mid)[0].mean()>f*H: lo=mid
            else: hi=mid
        new,p=line(mid); d=np.abs(new-eta).max(); eta=eta+0.5*(new-eta)
        if d<1e-6: break
    # speed along the sheet (|grad psi|), mean
    i=len(z)//2
    py=np.gradient(p,hy,axis=1); pz=np.gradient(p,hz,axis=0)
    q=np.hypot(py,pz); qs=np.array([np.interp(eta[k],y,q[k]) for k in range(len(z))])
    return mid,eta.mean()/H,eta.min(),eta.max(),qs.mean(),d,it
for M in (64,96):
    print("M",M,"(width 1; full cell heights 2*share and 2*(1-share))")
    for f in (0.5,0.45,0.4,0.33,0.25):
        wb,fm,lo,hi,qm,d,it=run(f,M)
        print(f"  lower height share {f:.2f}: heights ratio r={(1-fm)/fm:5.3f}  wb/wa={wb:7.4f}  sheet y in[{lo:.3f},{hi:.3f}]  mean sheet speed/wa={qm:.4f}  resid={d:.1e} it={it}")
