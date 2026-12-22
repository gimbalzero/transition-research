import numpy as np, scipy.linalg as sl, sys
D0=__file__.split('reports/')[0]+'data/curved_channel_dns/'
def cheb(N):
    x=np.cos(np.pi*np.arange(N+1)/N); c=np.r_[2,np.ones(N-1),2]*(-1)**np.arange(N+1)
    X=np.tile(x,(N+1,1)).T; D=np.outer(c,1/c)/(X-X.T+np.eye(N+1)); D-=np.diag(D.sum(1))
    return (x+1)/2, 2*D      # y in [0,1]
def lam(y,D,nu,dnu,d2nu,two_Om,shear,k):
    n=len(y); I=np.eye(n); D2=D@D; L=D2-k*k*I
    Op=np.diag(nu)@L@L + np.diag(2*dnu)@(D2@D-k*k*D) + np.diag(d2nu)@(D2+k*k*I)
    Au=D@np.diag(nu)@D - k*k*np.diag(nu)
    Au[0]=I[0]; Au[-1]=I[-1]
    R=np.diag(shear); R[0]=0; R[-1]=0
    M=k*k*np.diag(two_Om)@np.linalg.solve(Au,R)
    for row,bc in ((0,I[0]),(1,D[0]),(n-2,D[-1]),(n-1,I[-1])):
        Op[row]=bc; M[row]=0
    mu=sl.eigvals(M,Op); mu=mu[np.isfinite(mu)]
    mu=mu[(np.abs(mu.imag)<1e-8*np.abs(mu)+1e-14)&(mu.real>1e-12)]
    return 1/mu.real.max() if len(mu) else np.inf
def lmin(*a):
    ks=np.geomspace(1.0,30,18); v=[lam(*a,k) for k in ks]; i=int(np.argmin(v))
    ks2=np.linspace(ks[max(i-1,0)],ks[min(i+1,len(ks)-1)],9); v2=[lam(*a,k) for k in ks2]; j=int(np.argmin(v2))
    return v2[j],ks2[j]
def cess(d,h,Ret,nu):   # total viscosity; d distance to wall
    eta=np.clip(d/h,0,1); yp=Ret*eta
    return nu*(0.5*np.sqrt(1+(0.426*Ret)**2/9*(2*eta-eta**2)**2*(3-4*eta+2*eta**2)**2*(1-np.exp(-yp/25.4))**2)+0.5)
def nub(y,nu,ut_i,ut_o):   # v2 (after v1 numbers): continuous; v1 jumped at y=0.5 when ut_i!=ut_o
    ut=np.sqrt((1-y)*ut_i**2+y*ut_o**2)
    return cess(np.minimum(y,1-y),0.5,ut*0.5/nu,nu)
if __name__=='__main__':
    for N in (120,160):
        y,D=cheb(N); one=np.ones(N+1); z=0*one
        v,k=lmin(y,D,one,z,z,one,-one,); print('check RB N',N,v,k)
    Rts={(6,20000):(442,608),(6,40000):(841,1132),(10,20000):(471,611),(10,40000):(874,1128),(20,20000):(492,600),(20,40000):(901,1111),(40,20000):(507,584),(40,40000):(920,1085)}
    for (R,Re),(Ri,Ro) in Rts.items():
        a=np.loadtxt(D0+f'R{R}_Re{Re}_stats_out.dat')
        rc=40.5 if R==40 else R; nu=1/Re; uti=Ri*nu/0.5; uto=Ro*nu/0.5
        yd=a[:,1]; U=a[:,2]; uv=a[:,8]; g=a[:,9]; dU=a[:,10]
        out=[]
        for N in (100,130):
            y,D=cheb(N); r=rc-0.5+y
            nb=nub(y,nu,uti,uto); dn=D@nb; d2=D@dn
            # piecewise-smooth viscosity: derivatives from a polynomial-safe finite difference
            h=1e-4; f=lambda s: nub(np.clip(s,0,1),nu,uti,uto)
            yy=np.clip(y,h,1-h); dn=(f(yy+h)-f(yy-h))/(2*h); d2=(f(yy+h)-2*f(yy)+f(yy-h))/h**2
            Ui=np.interp(y,np.r_[0,yd,1],np.r_[0,U,0])
            dUi=np.interp(y,np.r_[0,yd,1],np.r_[uti**2/nu,dU,-uto**2/nu])
            vA,kA=lmin(y,D,nb,dn,d2,2*Ui/r,dUi+Ui/r)
            # background straight channel, bulk velocity 1: solve for u_tau
            yq=np.linspace(0,0.5,20001)
            def bulk(ut):
                nn=cess(yq,0.5,ut*0.5/nu,nu); dUq=ut**2*(1-yq/0.5)/nn
                Uq=np.r_[0,np.cumsum(0.5*(dUq[1:]+dUq[:-1])*np.diff(yq))]; return Uq,dUq
            lo,hi=0.01,0.2
            for _ in range(50):
                m=0.5*(lo+hi); Uq,_=bulk(m); (lo,hi)=(m,hi) if np.trapezoid(Uq,yq)/0.5<1 else (lo,m)
            Uq,dUq=bulk(m); d=np.minimum(y,1-y)
            Ub=np.interp(d,yq,Uq); dUb=np.interp(d,yq,dUq)*np.where(y<0.5,1,-1)
            nb0=nub(y,nu,m,m); f0=lambda s: nub(np.clip(s,0,1),nu,m,m)
            dn0=(f0(yy+h)-f0(yy-h))/(2*h); d20=(f0(yy+h)-2*f0(yy)+f0(yy-h))/h**2
            v0,k0=lmin(y,D,nb0,dn0,d20,2*Ub/r,dUb+Ub/r)
            out.append((vA,kA,v0,k0))
        sel=(yd>=0.7)&(yd<=0.9)
        E=np.median((-(-uv[sel])/g[sel]*-1 if False else uv[sel]/g[sel])/nub(yd[sel],nu,m,m))
        E2=np.median((uv[sel]/g[sel])/nub(yd[sel],nu,uti,uto))
        print(f'R {rc:5} Re {Re} S-A lam* {out[0][0]:.3g}/{out[1][0]:.3g} k {out[1][1]:.2f} | S-B lam0 {out[0][2]:.3g}/{out[1][2]:.3g} k {out[1][3]:.2f} E {E:.2f} (E own-utau {E2:.2f}) utau0 {m:.4f} uti {uti:.4f} uto {uto:.4f}')
