import numpy as np
rng=np.random.default_rng(1)
def rdt(S,Om,n=40000,nt=None,tmax=6.0):
    # T=1; exponential lifetime weighting
    mu,w=np.polynomial.legendre.leggauss(96)
    ph=(np.arange(128)+0.5)*2*np.pi/128
    # k1 = polar axis component: refine near k1=0
    s=np.sort(np.concatenate([mu**3]))
    ww=w*3*mu**2
    M,P=np.meshgrid(mu**3,ph,indexing='ij'); W=np.repeat(ww[:,None],128,1)
    k1=M.ravel(); r=np.sqrt(1-k1**2); k2=r*np.cos(P.ravel()); k3=r*np.sin(P.ravel()); W=W.ravel()/W.sum()
    # isotropic start: two orthonormal polarisations
    K=np.stack([k1,k2,k3],1)
    a=np.cross(K,np.array([1.,0,0])); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(K,a)
    U=np.stack([a,b],0)
    def f(t,U):
        kk=np.stack([k1,k2-S*k1*t,k3],1); k2n=(kk**2).sum(1)
        u1,u2,u3=U[...,0],U[...,1],U[...,2]
        cr=np.stack([np.zeros_like(u1),-u3,u2],-1)
        p=(2*S*kk[:,0]*u2+2*Om*(kk*cr).sum(-1))/k2n
        d=-2*Om*cr+kk*p[...,None]
        d[...,0]-=S*u2
        return d
    dt=min(0.04,0.5/max(2*abs(Om),abs(S),1))
    nt=int(np.ceil(tmax/dt)); dt=tmax/nt
    acc_uv=0;acc_vv=0
    for i in range(nt):
        t=i*dt
        def stats(U):
            return (W*(U[...,0]*U[...,1]).sum(0)).sum(),(W*(U[...,1]**2).sum(0)).sum()
        if i==0: uv,vv=stats(U)
        g1=f(t,U);g2=f(t+dt/2,U+dt/2*g1);g3=f(t+dt/2,U+dt/2*g2);g4=f(t+dt,U+dt*g3)
        U=U+dt/6*(g1+2*g2+2*g3+g4)
        uvn,vvn=stats(U)
        acc_uv+=dt/2*(uv*np.exp(-t)+uvn*np.exp(-t-dt)); acc_vv+=dt/2*(vv*np.exp(-t)+vvn*np.exp(-t-dt))
        uv,vv=uvn,vvn
    return acc_uv,acc_vv
data=[(1.0,4.4,.86),(1.7,4.9,.71),(3.4,5.9,.51),(9.5,8.4,.26),(22.1,9.9,.21)]
for c in (0.38,1.0):
    for Om,S,d in data:
        uv0,vv0=rdt(c*S,0); uv,vv=rdt(c*S,c*Om)
        F=(uv/vv)/(uv0/vv0)
        print(f"c={c} Om*tau={Om} S*tau={S} F={F:.3f} data={d} F/data={F/d:.2f}  uv0/vv0={-uv0/vv0:.2f} uv ratio={uv/uv0:.2f} vv ratio={vv/vv0:.2f}",flush=True)
