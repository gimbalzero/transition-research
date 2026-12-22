import numpy as np
exec(open('rdt.py').read().split("data=[")[0])
def dim(S,tmax=8):
    mu,w=np.polynomial.legendre.leggauss(96); ph=(np.arange(128)+0.5)*2*np.pi/128
    M,P=np.meshgrid(mu**3,ph,indexing='ij'); W=np.repeat((w*3*mu**2)[:,None],128,1)
    k1=M.ravel(); r=np.sqrt(1-k1**2); k2=r*np.cos(P.ravel()); k3=r*np.sin(P.ravel()); W=W.ravel()/W.sum()
    K=np.stack([k1,k2,k3],1); a=np.cross(K,np.array([1.,0,0])); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(K,a)
    U=np.stack([a,b],0)
    def f(t,U):
        kk=np.stack([k1,k2-S*k1*t,k3],1); p=2*S*kk[:,0]*U[...,1]/(kk**2).sum(1)
        d=kk*p[...,None]; d[...,0]-=S*U[...,1]; return d
    def st(t,U):
        kk=np.stack([k1,k2-S*k1*t,k3],1); n=(kk**2).sum(1)
        e=(U**2).sum(-1).sum(0)*W
        return np.array([(e*kk[:,i]**2/n).sum() for i in range(3)]+[e.sum()])
    dt=0.02; acc=0; s=st(0,U)
    for i in range(int(tmax/dt)):
        t=i*dt
        g1=f(t,U);g2=f(t+dt/2,U+dt/2*g1);g3=f(t+dt/2,U+dt/2*g2);g4=f(t+dt,U+dt*g3)
        U=U+dt/6*(g1+2*g2+2*g3+g4); sn=st(t+dt,U)
        acc=acc+dt/2*(s*np.exp(-t)+sn*np.exp(-t-dt)); s=sn
    return acc
for ST in (1e-6,1.7,4.4):
    a=dim(ST); print(f"S T={ST:.1f}: chi streamwise {3*a[0]/a[3]:.2f} wall-normal {3*a[1]/a[3]:.2f} spanwise {3*a[2]/a[3]:.2f}")
