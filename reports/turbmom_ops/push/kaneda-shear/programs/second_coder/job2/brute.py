# literal transcription of the page's equations: uniform time grid, trapezoid + Richardson, pointwise (collocated) exchange
import numpy as np, sys
NU=0.03; br=[0,1.5,3,4.5,6.5,8,10,13,17,22]; P=3
xg,wg=np.polynomial.legendre.leggauss(P+1); ne=len(br)-1
kn=np.concatenate([br[e]+(br[e+1]-br[e])*(xg+1)/2 for e in range(ne)]); wk=np.concatenate([wg*(br[e+1]-br[e])/2 for e in range(ne)]); n=len(kn)
def phi(e,x):
    t=2*(x-br[e])/(br[e+1]-br[e])-1; o=np.ones((len(x),P+1))
    for i in range(P+1):
        for j in range(P+1):
            if i!=j: o[:,i]*=(t-xg[j])/(xg[i]-xg[j])
    return o
x,w=np.polynomial.legendre.leggauss(P+5)
def kern():
    K={s:np.zeros((n,n,n)) for s in ('S','Z','s','d','X')}; K['h']=np.zeros((n,n)); K['1']=np.zeros((n,n))
    for j,k in enumerate(kn):
        for eq in range(ne):
            c,d=br[eq],br[eq+1]
            bq=sorted({c,d}|{u for z in br for u in (z-k,z+k,k-z) if c<u<d}|({k} if c<k<d else set()))
            for a,b in zip(bq[:-1],bq[1:]):
                if b-a<1e-10: continue
                Q=a+(b-a)*(x+1)/2; FQ=phi(eq,Q)
                for q,wq,fq in zip(Q,w*(b-a)/2,FQ):
                    for em in range(ne):
                        lo,hi=max(br[em],abs(k-q)),min(br[em+1],k+q)
                        if hi-lo<1e-12: continue
                        m=lo+(hi-lo)*(x+1)/2; W=2*np.pi*q*m/k*wq*w*(hi-lo)/2; FM=phi(em,m)
                        mu=(m*m-k*k-q*q)/(2*k*q); s2=1-mu*mu
                        sA=s2/2*(2*k*k-k*q*mu-2*k*k*q*q*s2/m**2); zA=k*q*mu*s2/2
                        h=k*k*q*q*s2*s2/m**2; sig=sA+zA*(k*k-q*q)/m**2
                        Bm=-NU*(m*m-k*k); Bq=-NU*(q*q-k*k)
                        nu=(k*k+q*q-m*m)/(2*k*q)          # here m plays p=|k-q|
                        dd=k*k*(1-nu*nu)*(2*k*k-5*k*q*nu+q*q+2*q*q*nu*nu)/m**2/2
                        xx=(m*m+q*q-k*k)/(2*m*q); yy=(k*k+q*q-m*m)/(2*k*q); zz=(k*k+m*m-q*q)/(2*k*m)
                        X=2*k*k*(m/k)*(xx*yy+zz**3)        # 2 k^2 b(k,p,q), p=m
                        im=slice(em*(P+1),(em+1)*(P+1)); iq=slice(eq*(P+1),(eq+1)*(P+1))
                        K['h'][j,iq]+=(W@h)*fq; K['1'][j,iq]+=(W@(Bq*zA))*fq
                        for name,v in (('S',Bm*sA),('Z',Bq*zA*(-(q*q-k*k)/m**2)),('s',sig),('d',dd),('X',X)):
                            K[name][j,im,iq]+=np.outer((W*v)@FM,fq)
    return K
K=kern(); vis=NU*kn**2
E0=lambda k:32*np.sqrt(2/np.pi)*3.0**-5*k**4*np.exp(-2*k*k/9)
def trap(a,b,h):
    w=np.zeros(b-a+1)
    if b>a: w[:]=h; w[0]=w[-1]=h/2
    return w
def run(mode,N):
    h=1.6/N; U=np.zeros((N+1,n)); U[0]=E0(kn)/(8*np.pi*kn**2)
    g=np.zeros((N+1,N+1,n)); g[0,0]=1; c=np.zeros((N+1,N+1,n)); c[0,0]=U[0]
    Ng=np.zeros((N+1,N+1,n)); Nc=np.zeros((N+1,N+1,n)); T=np.zeros((N+1,n))
    e=np.exp(-vis*h)
    for t in range(1,N+1):
        g[t,:t]=g[t-1,:t]*e; g[t,t]=1; U[t]=U[t-1]*e*e; c[t,:t]=c[t-1,:t]*e; c[t,t]=U[t]
        for it in range(8):
            if mode!='B':
                for s in range(t+1): c[t,s]=g[t,s]*U[s]
            def ph(a): # phi(a,y) for y=0..t
                return np.concatenate([c[a,:a+1],c[a+1:t+1,a]])
            PH=np.array([ph(a) for a in range(t+1)])          # [x,y,k]
            F=np.zeros_like(PH); F[:,1:]=np.cumsum((PH[:,1:]+PH[:,:-1])*h/2,axis=1)
            gr=g[t,:t+1]; pr=c[t,:t+1]
            # exchange, pointwise
            J=np.zeros(n); wr=trap(0,t,h)
            for r in range(t+1):
                M=np.einsum('kab,a,b->k',K['X'],pr[r],pr[r],optimize=True)*gr[r] - pr[r]*np.einsum('kab,a,b->k',K['X'],gr[r],pr[r],optimize=True)
                J+=wr[r]*M
            T[t]=J
            if mode=='B':
                Sg=np.array([np.einsum('kab,a,b->k',K['s'],gr[r],pr[r],optimize=True) for r in range(t+1)])
                D=np.array([np.einsum('kab,a,b->k',K['d'],pr[r],pr[r],optimize=True) for r in range(t+1)])
                for s in range(t+1):
                    Ng[t,s]=-trap(s,t,h)@(Sg[s:]*g[s:t+1,s])
                    Nc[t,s]=-wr@(Sg*PH[s,:t+1])+(trap(0,s,h)@(D[:s+1]*g[s,:s+1]))
            else:
                Gam=np.array([trap(r,t,h)@g[r:t+1,r] for r in range(t+1)])
                if mode=='A':
                    V=[np.einsum('kab,a->kb',K['S'],gr[r]) for r in range(t+1)]
                    Z2=[np.einsum('kab,a,b->k',K['Z'],Gam[r],pr[r],optimize=True) for r in range(t+1)]
                for s in range(t+1):
                    hh=K['h']@(F[t,t]-F[t,s]); N_=-hh*g[t,s]
                    if mode=='A' and s<t:
                        wt=trap(s,t,h)
                        for r in range(s,t+1):
                            Kk=np.sum(V[r]*(F[r,t]-F[r,s])[None,:],axis=1)+K['1']@(F[t,r]-F[t,s])+Z2[r]
                            N_+=wt[r-s]*g[r,s]*Kk
                    Ng[t,s]=N_
            U[t]=U[t-1]*e*e+h/2*(T[t-1]*e*e+T[t])
            for s in range(t):
                g[t,s]=g[t-1,s]*e+h/2*(Ng[t-1,s]*e+Ng[t,s])
                if mode=='B': c[t,s]=c[t-1,s]*e+h/2*(Nc[t-1,s]*e+Nc[t,s])
            c[t,t]=U[t]
    out={}
    for tt in (.4,.8,1.2,1.6):
        i=int(round(tt/h))
        full=0; band=0
        for el in range(ne):
            xx=br[el]+(br[el+1]-br[el])*(x+1)/2; ww=w*(br[el+1]-br[el])/2; F_=phi(el,xx); sl=slice(el*(P+1),(el+1)*(P+1))
            v=ww@(8*np.pi*xx**2*(F_@U[i,sl])); full+=v
        two=0
        for el in range(ne):
            xx=br[el]+(br[el+1]-br[el])*(x+1)/2; ww=w*(br[el+1]-br[el])/2; F_=phi(el,xx); sl=slice(el*(P+1),(el+1)*(P+1))
            two+=ww@(8*np.pi*xx**2*(F_@c[i,0,sl]) if mode=='B' else E0(xx)*(F_@g[i,0,sl]))
        out[tt]=np.array([full/3,two/3])
    return out
mode=sys.argv[1]
R=[run(mode,N) for N in (32,64,128)]
for tt in (.4,.8,1.2,1.6):
    a,b,c_=[r[tt] for r in R]
    r1=(4*b-a)/3; r2=(4*c_-b)/3
    print(mode,tt,'u2 %.6f two %.6f'%tuple((16*r2-r1)/15),'(last extrapolation change %.1e)'%np.max(abs(r2-r1)))
