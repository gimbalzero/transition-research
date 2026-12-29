# (1) scalar reductions vs full tensors; (2) page (3) and Sigma vs exact 2nd-order perturbation from the momentum equation
import numpy as np
from scipy.integrate import solve_ivp, quad
P=lambda v:np.eye(3)-np.outer(v,v)/(v@v)
def scal(k,q,mu):
    m=np.sqrt(k*k+q*q+2*k*q*mu); s2=1-mu*mu
    sA=s2/2*(2*k*k-k*q*mu-2*k*k*q*q*s2/m**2); zA=k*q*mu*s2/2
    h=k*k*q*q*s2*s2/m**2
    sig=s2/2*(2*k*k-k*q*mu-2*k*k*q*q*s2/m**2+k*q*mu*(k*k-q*q)/m**2)
    return m,sA,zA,h,sig
def dsc(k,q,mu):
    p2=k*k+q*q-2*k*q*mu
    return k*k*(1-mu*mu)*(2*k*k-5*k*q*mu+q*q+2*q*q*mu*mu)/p2/2
rng=np.random.default_rng(3)
for _ in range(3):
    kv,qv=rng.normal(size=(2,3)); k,q=np.linalg.norm(kv),np.linalg.norm(qv); mu=kv@qv/k/q
    m,sA,zA,h,sig=scal(k,q,mu); mv=kv+qv; Pk,Pq,Pm=P(kv),P(qv),P(mv)
    tr=lambda T:np.trace(Pk@T@Pk)/2
    b=Pq@kv                                     # c = b * (time integral)
    j=Pm.T@qv
    h_f=tr(2*(kv@b)*np.outer(Pk@qv,Pk@qv)/m**2)
    S_f=tr(Pm@((kv@b)*np.eye(3)+np.outer(b,qv)))
    Z1=tr(-np.outer(b,qv)); Z2=tr(-Pq@(np.outer(kv,j)+np.outer(j,qv)))
    Sig_f=tr((kv@Pq@kv)*Pm+np.outer(Pm@Pq.T@kv,qv)+np.outer(Pq@kv,Pm.T@kv)+np.outer(Pq@Pm.T@kv,qv))
    pv=kv-qv; Pp=P(pv); D_f=tr((kv@Pq@kv)*Pp+np.outer(Pp@kv,Pq.T@kv))
    print('full-scalar: h %.1e S %.1e Z1 %.1e Z2 %.1e Sig %.1e D %.1e'%(h_f-h,S_f-sA,Z1-zA,Z2-(-(q*q-k*k)/m**2*zA),Sig_f-sig,D_f-dsc(k,q,mu)))
# perturbation test
def perturb(k,q,mu,nu,T):
    kv=np.array([0,0,k]); qv=q*np.array([np.sqrt(1-mu*mu),0,mu])
    e1s=[np.array([1.,0,0]),np.array([0,1.,0])]
    n1=np.cross(qv,[0,1,0]); n1/=np.linalg.norm(n1); pols=[n1,np.array([0,1.,0])]
    dV=0; dU=0
    for sg in (1,):
        w=sg*qv
        for eh in pols:
            for e in e1s:
                nA,nB=kv+w,kv-w
                def N(du,n,wv): return -1j*P(n+wv)@((eh@n)*du+(wv@du)*eh)
                def rhs(t,y):
                    duA,duB,du2,dzA,dzB,dz2=y.reshape(6,3)
                    a=np.exp(-nu*q*q*t); tau=t if nu==0 else (1-a)/(nu*q*q); du0=e*np.exp(-nu*k*k*t); dz0=e*(t if nu==0 else (1-np.exp(-nu*k*k*t))/(nu*k*k))
                    fA=-nu*(nA@nA)*duA+a*N(du0,kv,w); fB=-nu*(nB@nB)*duB+a*N(du0,kv,-w)
                    f2=-nu*k*k*du2+a*(N(duA,nA,-w)+N(duB,nB,w))
                    gA=duA+1j*tau*(eh@kv)*du0+1j*a*(w@dz0)*eh
                    gB=duB+1j*tau*(eh@kv)*du0-1j*a*(w@dz0)*eh
                    g2=du2+1j*tau*(eh@kv)*(duA+duB)-(eh@kv)**2*tau*tau*du0+1j*a*(-w@dzA)*eh+1j*a*(w@dzB)*eh
                    return np.concatenate([fA,fB,f2,gA,gB,g2])
                sol=solve_ivp(rhs,(0,T),np.zeros(18,complex),rtol=1e-11,atol=1e-13)
                y=sol.y[:,-1]; f=rhs(T,y).reshape(6,3); Y=y.reshape(6,3)
                dz2dot=f[5]
                # d/dt of dv2 = d2z2/dt2 by differencing the exact right side
                d=1e-5; yp=solve_ivp(rhs,(T,T+d),y,rtol=1e-12,atol=1e-14).y[:,-1]; ym=solve_ivp(rhs,(T,T-d),y,rtol=1e-12,atol=1e-14).y[:,-1]
                acc=(rhs(T+d,yp)[15:]-rhs(T-d,ym)[15:])/(2*d)
                dV+=e@(acc+nu*k*k*dz2dot); dU+=e@(f[2]+nu*k*k*Y[2])
    return dV.real/2,dU.real/2
def closure(k,q,mu,nu,T,bw=True):
    RA=RB=0
    g=lambda w,t:np.exp(-nu*w*w*t)
    C=lambda r,rr:np.exp(-nu*q*q*(r+rr))
    Ci=lambda r,x,y:quad(lambda rr:C(r,rr),x,y)[0]
    for sg in (1,-1):
        m,sA,zA,h,sig=scal(k,q,sg*mu)
        Bm=-nu*(m*m-k*k); Bq=-nu*(q*q-k*k)
        IS=quad(lambda r:g(m,T-r)*g(k,r)*Ci(r,0,T),0,T)[0]
        Gam=lambda r:quad(lambda r1:g(m,r1-r),r,T)[0]
        IZ=quad(lambda r:g(k,r)*(Ci(T,0,r)-(q*q-k*k)/m**2*Gam(r)*C(T,r)),0,T)[0]
        RA+=-h*Ci(T,0,T)*g(k,T)+(Bm*sA*IS+Bq*zA*IZ if bw else 0)
        RB+=-quad(lambda r:sig*C(T,r)*g(m,T-r)*g(k,r),0,T)[0]
    return RA,RB
for k,q,mu,nu,T in ((1.3,0.7,0.4,0.0,0.6),(1.3,0.7,0.4,0.3,0.6),(1.0,2.2,-0.3,0.2,0.8),(2.0,0.05,0.6,0.25,0.5),(0.8,1.1,0.8,0.5,1.0)):
    a=perturb(k,q,mu,nu,T); b=closure(k,q,mu,nu,T); c=closure(k,q,mu,nu,T,False)
    print('k %g q %g mu %g nu %g t %g | A: exact %.9f page %.9f (B_w=0 %.6f) | B: exact %.9f page %.9f'%(k,q,mu,nu,T,a[0],b[0],c[0],a[1],b[1]))
