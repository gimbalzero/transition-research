"""Fast partners: exact equation (a) of page 2.1 against the ways of putting full answers in. Run: python fast.py"""
import numpy as np, itertools, sys
from concurrent.futures import ProcessPoolExecutor
I=np.eye(3)
QS=np.array([q for q in itertools.product((-1,0,1),repeat=3) if any(q)],float)
def pj(k): return I-np.outer(k,k)/(k@k)
def geom(t,A):                              # dk/dt=-A^T k, A^2=0 (simple shear)
    return I-A.T*t
def Lop(k,A,nu): return -A+2*np.outer(k,k@A)/(k@k)-nu*(k@k)*I
def hop(k,qs,d,f=1):                            # white limit of (5)
    P=pj(k);h=np.zeros((3,3))
    for q in qs:
        m=k+q; q1=P@q; h+=2*d*(k@pj(q)@k)*np.outer(q1,q1)/(m@m)
        if f: h+=2*d*(m@q)/(m@m)*np.outer(pj(q)@k,q)      # partners' own forgetting, met by the nudged path (B_q Z with friction)
    return h
class Exact:
    def __init__(s,k0,A,nu,d,N,qset):
        s.k0,s.A,s.nu,s.d,s.N,s.Q=k0,A,nu,d,N,qset
        r=np.arange(-N,N+1); s.n=np.stack(np.meshgrid(r,r,r,indexing='ij'),-1).astype(float)
    def shift(s,w,q):                       # value at n goes to n+q, pieces leaving the net are lost
        o=np.zeros_like(w); N=2*s.N+1; a=[];b=[]
        for c in q.astype(int): a.append(slice(max(c,0),N+min(c,0))); b.append(slice(max(-c,0),N+min(-c,0)))
        o[tuple(a)]=w[tuple(b)]; return o
    def b(s,w,q0,q,e,m,m2):                 # w (...,3,c)
        me=(m@e)[...,None,None]; wq=np.einsum('...ic,i->...c',w,q)[...,None,:]
        f=s.shift(me*w,q0)+s.shift(wq*e[:,None],q0)
        f=f-m[...,:,None]*(np.einsum('...i,...ic->...c',m,f)/m2)[...,None,:]
        return -1j*f+1j*me*w
    def rhs(s,t,w):
        M=geom(t,s.A); m=(s.k0+s.n)@M.T; m2=(m*m).sum(-1)[...,None]
        o=-np.einsum('ij,...jc->...ic',s.A,w)+2*m[...,:,None]*(np.einsum('...i,...ic->...c',m@s.A,w)/m2)[...,None,:]-s.nu*m2[...,None]*w
        for q0 in s.Q:
            q=M@q0; u,_,_=np.linalg.svd(pj(q))
            for e in u.T[:2]: o=o+s.d*s.b(s.b(w,-q0,-q,e,m,m2),q0,q,e,m,m2)
        return o
    def run(s,T,nt):
        w=np.zeros(s.n.shape+(3,),complex); w[s.N,s.N,s.N]=pj(s.k0); dt=T/nt; out=[pj(s.k0)]; dev=0
        for i in range(nt):
            t=i*dt; a=s.rhs(t,w)
            if i==nt//2:                    # check of (c)
                M=geom(t,s.A); ks=(s.k0+s.n)@M.T; q=s.Q@M.T; P=pj(M@s.k0)
                lhs=P@a.sum((0,1,2)); r=0
                for ix in np.ndindex(w.shape[:3]):
                    if abs(w[ix]).max()>1e-13: r=r+(Lop(ks[ix],s.A,s.nu)-hop(ks[ix],q,s.d))@w[ix]
                dev=abs(lhs-P@r).max()/abs(lhs).max()
            b=s.rhs(t+dt/2,w+dt/2*a); c=s.rhs(t+dt/2,w+dt/2*b); e=s.rhs(t+dt,w+dt*c)
            w=w+dt/6*(a+2*b+2*c+e); out.append(pj(geom(t+dt,s.A)@s.k0)@w.sum((0,1,2)).real)
        return np.array(out),dev
def ways(k0,A,nu,d,T,nt,Q,way):
    """G' = (L-h)G + P sum B_m S,  S' = (L_m - a h_m) S + 2 d [k.Dk + Dk q^T] G   (white limit of (3),(6); Z=0)"""
    nq=len(Q); dt=T/nt; y=np.zeros((nq+1,3,3)); y[0]=pj(k0); out=[y[0].copy()]
    def f(t,y):
        M=geom(t,A);k=M@k0;qs=Q@M.T;P=pj(k);o=np.zeros_like(y);hk=P@hop(k,qs,d,way!='kaneda')
        if way in('kaneda','kaneda+f'): o[0]=(Lop(k,A,nu)-hk)@y[0]; return o
        lg=(A.T-A)@np.outer(k,k)/(k@k); acc=np.zeros((3,3))
        for i,q in enumerate(qs):
            m=k+q; Dk=pj(q)@k; hm=hop(m,qs,d) if way!='linear' else 0*I
            o[i+1]=(Lop(m,A,nu)-hm)@y[i+1]+2*d*pj(m)@((k@Dk)*I+np.outer(Dk,q))@y[0]
            B=2*np.outer(m,m@A)/(m@m)-nu*(m@m-k@k)*I+lg
            if way=='lossB': B=B-(hm-hk)
            acc+=B@y[i+1]
        o[0]=(Lop(k,A,nu)-hk)@y[0]+P@acc; return o
    for i in range(nt):
        t=i*dt;a=f(t,y);b=f(t+dt/2,y+dt/2*a);c=f(t+dt/2,y+dt/2*b);e=f(t+dt,y+dt*c)
        y=y+dt/6*(a+2*b+2*c+e); out.append(y[0].copy())
    return np.array(out)
K0=np.array([1.3,.7,.45]); W=('kaneda','kaneda+f','taken','linear','lossB')
def shear(S): A=np.zeros((3,3)); A[0,1]=S; return A
def job(a):
    kind,S,d,N,nt,T=a; A=shear(S); nu=.05
    ex,dev=Exact(K0,A,nu,d,N,QS).run(T,nt); lin=ways(K0,A,nu,0,T,nt,QS,'kaneda'); sc=abs(lin).max()
    r={w:ways(K0,A,nu,d,T,nt,QS,w) for w in W}
    return a,dev,[np.linalg.norm(ex[-1])/np.linalg.norm(lin[-1])]+[abs(r[w]-ex).max()/sc for w in W],ex[-1]
if __name__=='__main__':
    # uniform partner
    e=Exact(K0,shear(1.),.05,.1,1,np.array([[0.,0,0]]))
    A=shear(1.); q=np.zeros(3)
    w=np.random.default_rng(0).normal(size=(3,3,3,3,3)).astype(complex); m=(K0+e.n); m2=(m*m).sum(-1)[...,None]
    w=w-m[...,:,None]*(np.einsum('...i,...ic->...c',m,w)/m2)[...,None,:]
    print('uniform partner: size of its action',abs(e.b(w,q,q,np.array([1.,0,0]),m,m2)).max())
    J=[('small',S,d,2,16,1.) for S in (0,1.) for d in (4e-4,2e-4,1e-4)]
    J+=[('main',S,d,3,n,1.5) for S,n in ((0,1),(.5,2),(1.,3)) for d,n in ((.01,40*n),(.03,100*n))]
    J+=[('net+1',1.,.01,4,160,1.5),('step/2',1.,.01,3,240,1.5),('net+1',0,.03,4,160,1.5)]
    with ProcessPoolExecutor(4) as p: R=list(p.map(job,J,chunksize=1))
    print('kind S d N nt T | miss of (c) | exact/linear size at T | largest miss: '+' '.join(W))
    for a,dev,r,_ in R: print(*a,'| %.1e |'%dev,'%.3f |'%r[0],' '.join('%.2e'%x for x in r[1:]))
    for x in R[-3:]:
        b=[z for z in R if z[0][0]=='main' and z[0][1:3]==x[0][1:3]][0][3]
        print(x[0][0],x[0][1:3],'changes exact answer by %.1e'%abs(x[3]-b).max())
