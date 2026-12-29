"""Check of sigma by size on linear motion: full tensors at S = +-1e-4, cut where the wave at the time of reading has |k(t)| < K. Own quadrature, nothing shared with endless.cpp."""
import numpy as np
nu,t=.03,.8;x,wx=np.polynomial.legendre.leggauss(16);ph=(np.arange(32)+.5)*np.pi/16
ks=(np.arange(5600)+.5)*.0025;n0=4*np.pi*np.sum(ks**2*ks**2*np.exp(-2*ks**2/9))*.0025*2/3
def cum(K,S):
    tot=0
    for c,w in zip(x,wx):
        for f in ph:
            d=np.array([np.sqrt(1-c*c)*np.cos(f),np.sqrt(1-c*c)*np.sin(f),c])          # direction at the reading; k(t) = kd inside K, label k0 = k(t) + t A^T k(t)
            kk=ks[ks<K][::4]+.00375;kt=d[None]*kk[:,None];k0=kt.copy();k0[:,1]+=S*t*kt[:,0]
            M=np.broadcast_to(np.eye(3),(len(kk),3,3)).copy();N=24;h=t/N
            def L(s):
                q=k0.copy();q[:,1]-=S*s*k0[:,0];q2=(q**2).sum(1);o=np.zeros(M.shape);o[:,:,1]+=2*q*(S*q[:,0]/q2)[:,None];o[:,0,1]-=S;o[:,range(3),range(3)]-=nu*q2[:,None];return o
            for i in range(N):
                a=L(i*h);b=L((i+.5)*h);e=L((i+1)*h);m1=a@M;m2=b@(M+h/2*m1);m3=b@(M+h/2*m2);m4=e@(M+h*m3);M=M+h/6*(m1+2*m2+2*m3+m4)
            k2=(k0**2).sum(1);P=np.eye(3)-k0[:,:,None]*k0[:,None,:]/k2[:,None,None];R=M@P@np.swapaxes(M,1,2)
            tot+=w*2*np.pi/32*(R[:,0,1]*k2*np.exp(-2*k2/9)/n0*kk**2).sum()*.01
    return tot
print("t .8, linear motion, sigma up to K:"," ".join(f"{K}:{-(cum(K,1e-4)-cum(K,-1e-4))/2e-4:.6f}" for K in (1.5,2.5,3.5,5.5)))
