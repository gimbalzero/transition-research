import numpy as np, scipy.linalg as sl
from rolls import cheb,cess
for Ret in (500,2000):
    ut=1.0; h=0.5; nu=ut*h/Ret
    for N in (130,):
        y,D=cheb(N); n=N+1; I=np.eye(n); d=np.minimum(y,1-y); e=1e-4
        f=lambda s: cess(np.minimum(s,1-s),h,Ret,nu)
        yy=np.clip(y,e,1-e); nb=f(y); dn=(f(yy+e)-f(yy-e))/(2*e); d2=(f(yy+e)-2*f(yy)+f(yy-e))/e**2
        w=np.zeros(n); V=np.vander(2*y-1,n,increasing=False)
        from numpy.polynomial import chebyshev as C
        def integ(vals):
            c=C.chebfit(2*y-1,vals,N); ci=C.chebint(c); return 0.5*(C.chebval(1,ci)-C.chebval(-1,ci))
        res={}
        for flow,tau in (('couette',ut**2*np.ones(n)),('channel',ut**2*(1-2*y))):
            G=[]
            for k in (1.26,2.5,5.0):
                D2=D@D; L=D2-k*k*I
                Op=np.diag(nb)@L@L+np.diag(2*dn)@(D2@D-k*k*D)+np.diag(d2)@(D2+k*k*I)
                B=L.copy(); A=Op.copy()
                for row,bc in ((0,I[0]),(1,D[0]),(n-2,D[-1]),(n-1,I[-1])): A[row]=bc; B[row]=0
                s,V=sl.eig(A,B); m=np.isfinite(s); s=s[m]; V=V[:,m]
                ok=(np.abs(s.imag)<1e-6*np.abs(s))&(s.real<0); idx=np.where(ok)[0]; i=idx[np.argsort(-s[idx].real)][1 if flow=="channel" else 0]
                v=V[:,i].real
                Au=D@np.diag(nb)@D-k*k*np.diag(nb); rhs=tau/nb*v; Au[0]=I[0]; Au[-1]=I[-1]; rhs[0]=rhs[-1]=0
                u=np.linalg.solve(Au,rhs)
                core=((y>0.2)&(y<0.8)).astype(float); G.append((integ(-u*v*np.sign(tau))/integ(v*v)*ut/h, integ(-u*v*np.sign(tau)*core)/integ(v*v*core)*ut/h, k))
            res[flow]=G
        for c,m in zip(res['couette'],res['channel']): print(Ret,N,'k %.2f G couette %.1f channel %.1f ratio %.2f | core %.1f %.1f ratio %.2f'%(c[2],c[0],m[0],c[0]/m[0],c[1],m[1],c[1]/m[1]))
