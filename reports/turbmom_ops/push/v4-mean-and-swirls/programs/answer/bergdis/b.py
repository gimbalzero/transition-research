import numpy as np, trio, itertools
from scipy.linalg import expm
from numpy.polynomial import hermite_e as H
e=np.eye(3,dtype=int); n=np.array([1,1.5,2.]); F=np.array([1.5,1,.5]); A0=np.array([1,.6,-1.6])
x,w=H.hermegauss(40); w=w/w.sum(); W=np.einsum('i,j,k->ijk',w,w,w).ravel()
for g in (.05,.1,.2):
    A=g*A0; t=trio.Trio(A,n,F,14); X=np.stack(np.meshgrid(x,x,x,indexing='ij'),-1).reshape(-1,3)*t.sc; B=t.ev(X); P=W*(t.p@B)
    m=lambda q:t.mean(tuple(int(z) for z in q))
    E=np.array([m(2*e[a]) for a in range(3)]); T=m((1,1,1)); k=(A/F).sum()/n.sum()
    c=[m(2*e[(a+1)%3]+2*e[(a+2)%3]) - E[(a+1)%3]*E[(a+2)%3] for a in range(3)]
    print("g",g,"identity sum A<y2z2> - (sum nu) T =",f"{sum(A[a]*(c[a]+E[(a+1)%3]*E[(a+2)%3]) for a in range(3))-n.sum()*T:.1e}")
    # Hermite (orthogonal) quartic part of P: joint cumulant, predicted at order g^2
    d=k*(A-k*n*F); Fp=F
    pred=[]
    for a in range(3):
        b,cc=(a+1)%3,(a+2)%3
        # joint cumulant <y2z2>-<y2><z2> from Phi4 (all three terms) plus h1^2/2
        pred.append(None)
    print("   cumulant <y2z2>-<y2><z2> / g^2:",np.round(np.array(c)/g**2,4),"  <x^4>-3E^2 /g^2:",np.round([(m(4*e[a])-3*E[a]**2)/g**2 for a in range(3)],4))
    # regression slope of M_bc at held a
    Q=P.reshape(40,40,40); z=x*t.sc[0]
    for h in range(3):
        b,cc=[i for i in range(3) if i!=h]; R=np.moveaxis(Q,h,0)
        p0=R.sum((1,2)); M=np.einsum('ijk,j,k->i',R,z,z)/p0
        keep=abs(x)<3; co=np.polynomial.polynomial.polyfit(z[keep],M[keep],5,w=np.sqrt(p0[keep]))
        print("   hold %d: slope M_bc(0)=%.5f  T=%.5f  T/E_h=%.5f  <qM>=%.5f"%(h+1,co[1],T,T/E[h],(p0*z*M).sum()))
    # answer errors
    S={}
    z0=z
    for a in range(3):
        f=t.poly({tuple(e[a]):1.})
        errs=[]
        G=[];Y=[]
        for u in (.25,.5,1,2):
            h_=expm(t.L*u)@f; G.append(t.p@t.d(h_,a)); Y.append(h_@B)
        def ans(s): return np.array([(y*s).sum() for y in Y])-G
        row=["pairs %.4f"%(np.abs(ans(X[:,a]*P/E[a])).max()/g**2),
             "1st-order cubic %.4f"%(np.abs(ans(P*(X[:,a]/E[a]-T/np.prod(E)*X[:,(a+1)%3]*X[:,(a+2)%3]))).max()/g**2)]
        for h in range(3):
            b,cc=[i for i in range(3) if i!=h]; R=np.moveaxis(Q,h,0)
            p0=R.sum((1,2)); M=np.array([[np.einsum('ijk,j,k->i',R,z**((i==0)+(j==0)),z**((i==1)+(j==1)))/p0 for j in (0,1)] for i in (0,1)])
            r=(t.p@B).reshape(40,40,40); # marginal law relative to reference, smooth
            V=H.hermevander(x,14)
            dif=lambda f_: H.hermeval(x,H.hermeder(np.linalg.lstsq(V*np.sqrt(w)[:,None],f_*np.sqrt(w),rcond=None)[0]))/t.sc[0]
            m0=p0/w; N=M*m0; dp=dif(m0); dM=(np.array([[dif(N[i,j]) for j in (0,1)] for i in (0,1)])-M*dp)/m0
            Mi=np.linalg.inv(np.moveaxis(M,-1,0)); zz=np.meshgrid(z,z,indexing='ij'); U=np.stack(zz); y=np.einsum('nij,jkl->nikl',Mi,U)
            quad=.5*np.einsum('nikl,ijn,njkl->nkl',y,dM,y); tr=.5*np.einsum('nij,jin->n',Mi,dM)
            s=np.zeros((3,40,40,40)); sh=z/t.sc[0]**2-dp/m0; s[h]=np.moveaxis(-quad+(tr+sh)[:,None,None],0,h); s[b]=np.moveaxis(y[:,0],0,h); s[cc]=np.moveaxis(y[:,1],0,h)
            row.append("hold%d %.4f"%(h+1,np.abs(ans(s[a].ravel()*P)).max()/g**2))
        print("   answer %d max error/g^2:"%(a+1),", ".join(row))
    k_=k; delta=(A-k*n*F)/g
    print("   predicted u_b^2u_c^2 coefficient/g^2 in ln P:",np.round([-(k/g)*delta[a]/(2*(n[(a+1)%3]+n[(a+2)%3])) for a in range(3)],4)," times F_b F_c:",np.round([-(k/g)*delta[a]/(2*(n[(a+1)%3]+n[(a+2)%3]))*F[(a+1)%3]*F[(a+2)%3] for a in range(3)],4))
