import numpy as np
# directions: Gauss in cos, even in angle; e = strain of U = S y over S, w = turning part
x,wx=np.polynomial.legendre.leggauss(12);ph=np.arange(24)*2*np.pi/24
A=np.zeros((3,3));A[0,1]=1;e=(A+A.T)/2;I=np.eye(3);a=np.zeros((3,3));b=a.copy()
for c,w in zip(x,wx):
    for f in ph:
        k=np.array([np.sqrt(1-c*c)*np.cos(f),np.sqrt(1-c*c)*np.sin(f),c]);P=I-np.outer(k,k);a+=w/48*P@e@P;b+=w/48*(k@e@k)*P
print("round averages: P e P =",a[0,1]/e[0,1],"(7/15 =",7/15,")  (kek) P =",b[0,1]/e[0,1],"(-2/15 =",-2/15,")")
# start of the answer on Hallveig's spectrum: a1' = -2U, a2' = k dU/dk
k=np.linspace(1e-3,21,20001);h=k[1]-k[0];U=k**2*np.exp(-2*k**2/9);n=np.sum(4*np.pi*k**2*U*2/3)*h;U/=n
s=-np.sum(4*np.pi*k**2*(7/30*(-2*U)-1/15*k*np.gradient(U,k)))*h
print("start of sigma/t over <u'^2>:",s,"(exact .4)")
# linear motion in weak shear, no swirl on swirl, by integrating the two functions at fixed k (nu .03): viscosity at the moving wave, U0(|k(0)|)
nu=.03
for t in (.4,.8,1.2,1.6):
    # own numbers from the full tensors at S = 1e-4, both signs
    r=0
    for S in (1e-4,-1e-4):
        F=0
        kk=np.linspace(.05,14,280);hk=kk[1]-kk[0]
        for c,w in zip(x,wx):
            f=ph[None,:];K0=kk[:,None]*0+1
            kv=np.stack([kk[:,None]*np.sqrt(1-c*c)*np.cos(f),kk[:,None]*np.sqrt(1-c*c)*np.sin(f),kk[:,None]*c*np.ones_like(f)],-1)   # wave at the start
            M=np.broadcast_to(np.eye(3),kv.shape[:2]+(3,3)).copy();N=16;dt=t/N
            def L(tt):
                q=kv.copy();q[...,1]-=S*tt*kv[...,0];q2=(q**2).sum(-1);o=np.zeros(M.shape);o[...,:,1]+=2*q*(S*q[...,0]/q2)[...,None];o[...,0,1]-=S;o[...,range(3),range(3)]-=nu*q2[...,None];return o
            for i in range(N):
                l0,l1,l2=L(i*dt),L((i+.5)*dt),L((i+1)*dt);a1=l0@M;a2=l1@(M+dt/2*a1);a3=l1@(M+dt/2*a2);a4=l2@(M+dt*a3);M=M+dt/6*(a1+2*a2+2*a3+a4)
            k2=(kv**2).sum(-1);P=np.eye(3)-kv[...,:,None]*kv[...,None,:]/k2[...,None,None];R=M@P@np.swapaxes(M,-1,-2);u=(k2*np.exp(-2*k2/9)/n)
            F+=w/48*2*np.pi*2*(R[...,0,1]*u*kk[:,None]**2).sum()*hk
        r-=F/S/2
    print(f"no swirl on swirl, t = {t}: sigma = {r:.4f}")
