import sys, numpy as np
sys.path.insert(0,'/home/user/transition-research/tools')
sys.dont_write_bytecode=True
from b1d_row_guard import RowGuard, NearRow
K,A,P,Q,SD=0.401,25.2,0.639,0.352,0.5
glog=open('guard.log','a'); G_=RowGuard('lena two-wall',log=lambda m: glog.write(m+'\n'))

def taus(t1,t2):
    d=abs(t1)+abs(t2)
    return (t1*abs(t2)+t2*abs(t1))/d if d else 0.0

def owner(y,t,t1,t2,H,rule):
    """0 wall1, 1 wall2.  rule B (form B, pointwise) or V1"""
    near=(y>H/2).astype(int)
    if rule=='V1':
        if t1*t2<0 or (t1*t2==0 and (t1 or t2)):
            ts=0.0; side=np.sign(t1-ts) or -np.sign(t2-ts)
        else: return near
    else:
        ts=taus(t1,t2); side=np.sign(t1-ts) or -np.sign(t2-ts)
    s=np.sign(t-ts)*side
    return np.where(s>0,0,np.where(s<0,1,near))

def length(y,t,own,H,nu,t1,t2,r=None,rw=None,q=0.0):
    tw=np.abs(np.where(own==0,t1,t2)); d=np.where(own==0,y,H-y)
    with np.errstate(divide='ignore',invalid='ignore'):
        th=np.where(tw>0,np.abs(t)/tw,0.0)
    D=1-np.exp(-d*np.sqrt(tw)/nu*th**SD/A)
    l=D*K*d*np.minimum(th**P,1.0)
    if r is not None and q: l=l*(r/np.where(own==0,rw[0],rw[1]))**q
    return l

def strain(t,l,nu): return 2*t/(nu+np.sqrt(nu*nu+4*l*l*np.abs(t)))

xg,wg=np.polynomial.legendre.leggauss(12)
def panels(a,b,m=44):
    f=np.concatenate([[0],0.5*2.0**(-np.arange(m,-1,-1)*0.55)])
    f=np.unique(np.concatenate([f,1-f,np.linspace(0,1,41)]))
    e=a+(b-a)*f; h=np.diff(e)/2; c=(e[1:]+e[:-1])/2
    return (c[:,None]+h[:,None]*xg).ravel(), (h[:,None]*wg).ravel()

def breaks(tf,H,levels):
    ys=np.linspace(0,H,4001); out={0.0,H/2,H}
    t=tf(ys)
    for lv in levels:
        g=t-lv
        for i in np.where(g[:-1]*g[1:]<0)[0]:
            a,b=ys[i],ys[i+1]
            for _ in range(60):
                m=(a+b)/2
                if (tf(np.array([m]))[0]-lv)*g[i]>0: a=m
                else: b=m
            out.add(a)
        for i in np.where(g[1:-1]==0)[0]+1:
            if g[i-1]*g[i+1]<0: out.add(ys[i])
    return sorted(out)

def integ(tf,H,nu,t1,t2,rule,weight=None,r0=None,q=0.0,ownf=None):
    """code A.  returns y,w,S"""
    lv=[taus(t1,t2),0.0,abs(t1),-abs(t1),abs(t2),-abs(t2)]
    b=breaks(tf,H,lv); Y=[];W=[]
    for a,c in zip(b[:-1],b[1:]):
        if c-a<1e-14*H: continue
        y,w=panels(a,c); Y.append(y);W.append(w)
    y=np.concatenate(Y);w=np.concatenate(W);t=tf(y)
    own=owner(y,t,t1,t2,H,rule) if ownf is None else ownf(y,t)
    r=None if r0 is None else r0+y
    rw=None if r0 is None else (r0,r0+H)
    S=strain(t,length(y,t,own,H,nu,t1,t2,r,rw,q),nu)
    return y,w,S,own

# ---- every solve below enters the guard BEFORE it is computed
def plane_solve(tf,t1,t2,nu,G,rule,ownf=None):
    """plane gap H=1, mean pressure gradient G (body force, if any, is inside tf). returns y,w,S,own,DU,Ub"""
    tm=np.sqrt(max(abs(t1),abs(t2),np.max(np.abs(tf(np.linspace(0,1,201))))))
    twin=abs(G)<1e-6
    with G_.solve('couette_poiseuille',Re_tau=tm/nu) as s:
        c=G_.solve('couette',Re_tau=tm/2/nu) if twin else None
        if c: c.__enter__()
        y,w,S,own=integ(tf,1.0,nu,t1,t2,rule,ownf=ownf)
        DU=float(np.sum(w*S)); Ub=float(np.sum(w*S*(1-y)))
        if abs(DU)<1e-9: s.result(Re_tau=tm/2/nu,Re_d=abs(DU)/nu,G=1e30,Re_q=abs(Ub)/nu)
        else: s.result(Re_d=abs(DU)/nu,G=G/DU**2,Re_q=abs(Ub)/nu)
        if c: c.result(Re_c=abs(DU)/4/nu)
    return y,w,S,own,DU,Ub

def gap(t2,Rg,rule='B',G=1.0):
    t1=t2+G
    return plane_solve(lambda y:t1-G*y,t1,t2,1.0/Rg,G,rule)[4]

# ---- code B: finite-volume field solver, U unknown at nodes, Picard on nu_t, literal pointwise ownership
from scipy.linalg import solve_banded
def grid(n,beta=3.2):
    s=np.linspace(-1,1,n+1); y=(1+np.tanh(beta*s)/np.tanh(beta))/2; y[0]=0;y[-1]=1; return y
def fv(n,nu,G,DUw,flip=None,iters=4000,init_noise=0.0,rule='B'):
    with G_.solve('couette_poiseuille',Re_tau=np.sqrt(max(abs(G),(DUw*nu*20)**1,nu*nu))/nu) as s:
        c=G_.solve('couette',Re_tau=abs(DUw)*nu/nu) if abs(G)<1e-6 else None
        if c: c.__enter__()
        y=grid(n); h=np.diff(y); yf=(y[1:]+y[:-1])/2; hc=(y[2:]-y[:-2])/2
        U=DUw*y.copy(); nut=np.zeros(n)+10*nu; res=1
        for it in range(iters):
            k=(nu+nut)/h
            ab=np.zeros((3,n-1)); ab[1]=-(k[1:]+k[:-1]); ab[0,1:]=k[1:-1]; ab[2,:-1]=k[1:-1]
            rhs=-G*hc; rhs[-1]-=k[-1]*DUw
            Un=np.concatenate([[0],solve_banded((1,1),ab,rhs),[DUw]])
            S=np.diff(Un)/h; t=(nu+nut)*S
            t1=t[0]+G*yf[0]; t2=t[-1]-G*(1-yf[-1])
            own=owner(yf,t,t1,t2,1.0,rule if rule!='Btol' else ('V1' if abs(t1-t2)<=1e-8*abs(t1) else 'B'))
            if flip is not None: own=flip(yf,own,t1,t2)
            new=length(yf,t,own,1.0,nu,t1,t2)**2*np.abs(S)
            res=np.max(np.abs(Un-U))/max(np.max(np.abs(Un)),1e-30); U=Un
            nut=0.5*(nut+new)
            if res<1e-11 and it>20: break
        Ub=float(np.sum((U[1:]+U[:-1])/2*h))
        s.result(Re_d=abs(DUw)/nu,G=G/DUw**2,Re_q=abs(Ub)/nu)
        if c: c.result(Re_c=abs(DUw)/4/nu)
    share=float(np.sum(h*(own==0)))
    return dict(t1=t1,t2=t2,Ub=Ub,share=share,res=res,it=it,own=own,y=yf)
