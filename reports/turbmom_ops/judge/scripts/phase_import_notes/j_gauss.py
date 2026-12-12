import numpy as np, itertools
nodes,w=np.polynomial.hermite_e.hermegauss(3); w=w/w.sum()   # probabilists' GH: exact for N(0,1) to degree 5
def run(dim,n,modes,batch=81):
    k=np.fft.fftfreq(n,1/n); K=np.array(np.meshgrid(*([k]*dim),indexing='ij')); K2=(K**2).sum(0); K2i=np.where(K2>0,1/np.where(K2>0,K2,1),0)
    ax=tuple(range(-dim,0))
    phys=lambda h: np.fft.ifftn(h,axes=ax,norm='forward').real
    spec=lambda f: np.fft.fftn(f,axes=ax,norm='forward')
    def N(a,bh):  # -P[(a.grad) b], a physical (B,dim,...), bh spectral
        out=[]
        for c in range(dim):
            out.append(-spec(sum(a[:,j]*phys(1j*K[j]*bh[:,c]) for j in range(dim))))
        out=np.stack(out,1); d=(K*out).sum(1,keepdims=True)*K2i
        return out-K*d
    nv=2*len(modes); idx=np.array(list(itertools.product(range(3),repeat=nv)))
    tot=0.0
    for s in range(0,len(idx),batch):
        I=idx[s:s+batch]; X=nodes[I]; W=np.prod(w[I],1)
        uh=np.zeros((len(I),dim)+(n,)*dim,complex)
        for m,(kv,e,var) in enumerate(modes):
            Z=np.sqrt(var/2)*(X[:,2*m]+1j*X[:,2*m+1])
            pos=tuple(int(c)%n for c in kv); neg=tuple((-int(c))%n for c in kv)
            for c in range(dim):
                uh[(slice(None),c)+pos]+=Z*e[c]; uh[(slice(None),c)+neg]+=np.conj(Z)*e[c]
        u=phys(uh); uth=N(u,uh); ut=phys(uth); utth=N(ut,uh)+N(u,uth); utt=phys(utth)
        f=(utt[:,0]*u[:,1]+2*ut[:,0]*ut[:,1]+u[:,0]*utt[:,1]).mean(axis=tuple(range(1,dim+1)))
        tot+=np.dot(W,f)
    return tot
# Gaussian 2-D note: velocity polarization perpendicular to k, vorticity variance n -> velocity variance n/|k|^2
tri=((2,3),(3,-2),(-5,-1)); ns=(1,4/3,1)
modes=[]
for kv,nn in zip(tri,ns):
    k2=kv[0]**2+kv[1]**2; e=np.array([-kv[1],kv[0]])/np.sqrt(k2)   # u=-psi_y, v=psi_x: u_hat = -i ky psi, v_hat = i kx psi ; direction (-ky,kx)
    modes.append((kv,e,nn/k2))
print('gaussian 2D E C\'\'(0) =',run(2,32,modes),' claimed 88/12675 =',88/12675)
X,Y,Zv=np.eye(3)
A=[(X,Y,1),(2*X,Zv,1),(Zv,Y,1),(X-Y-Zv,X+Zv,1)]
B=[(X,Zv,1),(2*X,Y,1),(Zv,Y,1),(X-Y-Zv,X+Zv,1)]
print('3D A',run(3,16,A),'claimed',2020/363); print('3D B',run(3,16,B),'claimed',-488/363)
