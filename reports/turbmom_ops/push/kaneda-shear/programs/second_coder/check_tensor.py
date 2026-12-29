import numpy as np
from scipy.integrate import quad, dblquad
rng=np.random.default_rng(1); d=np.eye(3)
P=lambda k:d-np.outer(k,k)/(k@k)
P3=lambda k:np.einsum('m,in->imn',k,P(k))+np.einsum('n,im->imn',k,P(k))
def bb(k,p,q):
    x=(p*p+q*q-k*k)/(2*p*q);y=(k*k+q*q-p*p)/(2*k*q);z=(k*k+p*p-q*q)/(2*k*p)
    return p/k*(x*y+z**3)
for _ in range(4):
    p,q=rng.normal(size=(2,3)); k=p+q
    K,Pn,Qn=[np.linalg.norm(v) for v in (k,p,q)]
    A=np.einsum('iab,cde,ac,bd,ie->',P3(k),P3(p),P(p),P(q),P(k))
    B=np.einsum('iab,ecd,ie,ac,bd->',P3(k),P3(k),P(k),P(p),P(q))
    print('A/(2k2 b)=',A/(2*K*K*bb(K,Pn,Qn)),' B/(4k2 a)=',B/(2*K*K*(bb(K,Pn,Qn)+bb(K,Qn,Pn))))
# full tensor H_ii by 3-D quadrature over q (spherical), against the scalar (p,q) form
g=lambda k:np.exp(-0.11*k**1.3); Qs=lambda k:k*k*np.exp(-0.7*k*k); Qt=lambda k:g(k)*Qs(k)
def full(K,qmax,n=80,nm=80,nphi=8):
    xq,wq=np.polynomial.legendre.leggauss(n); xm,wm=np.polynomial.legendre.leggauss(nm)
    k=np.array([0,0,K]); tot=0; J=np.zeros((3,3))
    for Qn,w1 in zip((xq+1)*qmax/2,wq*qmax/2):
        for mu,w2 in zip(xm,wm):
            for ph in 2*np.pi*(np.arange(nphi)+.5)/nphi:
                q=Qn*np.array([np.sqrt(1-mu*mu)*np.cos(ph),np.sqrt(1-mu*mu)*np.sin(ph),mu]); p=k-q; Pn=np.linalg.norm(p)
                w=w1*w2*Qn*Qn*2*np.pi/nphi
                G=g(Pn)*P(p); Q_q=Qt(Qn)*P(q); Q_p=Qt(Pn)*P(p); Q_k=Qt(K)*P(k); Gk=g(K)*P(k)
                # (19) with all two-time fields at the same (t,s'), one s' value
                t1=-np.einsum('iab,cde,ac,bd,ie->',P3(k),P3(p),G,Q_q,Q_k,optimize=True)
                t2=.5*np.einsum('iab,ecd,ie,ac,bd->',P3(k),P3(k),Gk,Q_p,Q_q,optimize=True)
                tot+=w*(t1+t2)
                J+=w*P(k)@np.outer(p,p)@P(k)*(k@P(q)@p)/(p@p)*Qs(Qn)
    return tot,J
def scalar(K,qmax):
    # g(k)g(p)g(q) [ 2k^2 b Q(q)(Q(p)-Q(k)) ] with the same g Qs split as above
    def f(p,Q):
        return 2*np.pi*p*Q/K*2*K*K*bb(K,p,Q)*g(K)*g(p)*g(Q)*Qs(Q)*(Qs(p)-Qs(K))
    return dblquad(lambda p,Q:f(p,Q),1e-9,qmax,lambda Q:abs(K-Q),lambda Q:K+Q,epsabs=1e-11)[0]
def etak(K,qmax):
    I=lambda q:quad(lambda m:(1-m*m)**2/(K*K+q*q-2*K*q*m),-1,1,limit=200)[0]
    return np.pi*K*K*quad(lambda q:q**4*I(q)*Qs(q),0,qmax,points=[K])[0]
for K in (0.6,1.3,2.5):
    t,J=full(K,7.0,60,60,6)
    print('k',K,'H_ii full',t,'scalar',scalar(K,7.0),' eta full',np.trace(J)/2,'scalar',etak(K,7.0))
