import sys, numpy as np
sys.dont_write_bytecode=True
sys.path.insert(0,'tools')
from b1d_row_guard import RowGuard
from scipy.linalg import solve_banded
K,A,P,Q,SD=0.401,25.2,0.639,0.352,0.5
_log=open('guard.log','a')
G_=RowGuard('lena rule C',log=lambda m:_log.write(m+'\n'))
xg,wg=np.polynomial.legendre.leggauss(10)
def panels(a,b):
    f=np.concatenate([[0],0.5*2.0**(-np.arange(30,-1,-1)*0.8)])
    f=np.unique(np.concatenate([f,1-f,np.linspace(0,1,25)]))
    e=a+(b-a)*f; h=np.diff(e)/2; c=(e[1:]+e[:-1])/2
    return (c[:,None]+h[:,None]*xg).ravel(),(h[:,None]*wg).ravel()
def roots(tf,lv):
    ys=np.linspace(0,1,2001); g=tf(ys)-lv; out=[]
    for i in np.where(g[:-1]*g[1:]<0)[0]:
        a,b=ys[i],ys[i+1]
        for _ in range(55):
            m=(a+b)/2
            if (tf(np.array([m]))[0]-lv)*g[i]>0: a=m
            else: b=m
        out.append(float(a))
    out+=[float(ys[i]) for i in np.where(g[1:-1]==0)[0]+1 if g[i-1]*g[i+1]<0]
    return sorted(out)
def split(t1,t2,zeros,rule):
    """position of the split, from wall 1"""
    if t1*t2<0: return zeros[0]
    if t1==0 and t2==0: return 0.5
    if t2==0: return 1.0
    if t1==0: return 0.0
    return 0.5 if rule=='V1' else abs(t1)/(abs(t1)+abs(t2))
def length(y,t,own,nu,t1,t2,ri=None,q=0.0):
    tw=np.abs(np.where(own==0,t1,t2)); d=np.where(own==0,y,1-y)
    th=np.divide(np.abs(t),tw,out=np.zeros_like(t),where=tw>0)
    l=(1-np.exp(-d*np.sqrt(tw)/nu*th**SD/A))*K*d*np.minimum(th**P,1.0)
    # wall with no friction: tau_hat is unbounded, factor min(.,1)=1, damping ->1
    l=np.where((tw==0)&(t!=0),K*d,l)
    if ri is not None and q: l=l*((ri+y)/np.where(own==0,ri,ri+1))**q
    return l
def solve(kind,tf,Rg,rule,p=None):
    """one guarded solve.  H=1, nu=1/Rg.  kind gap | annulus | curved. tf(y) is the stress."""
    nu=1.0/Rg; t1,t2=float(tf(np.array([0.]))[0]),float(tf(np.array([1.]))[0])
    tm=float(np.max(np.abs(tf(np.linspace(0,1,201)))))
    pr,before={'gap':('couette_poiseuille',{}),'annulus':('annulus',dict(alpha=p)),'curved':('curved_channel',dict(R=p))}[kind]
    with G_.solve(pr,Re_tau=np.sqrt(tm)/nu,**before) as s:
        twin=None
        if kind=='gap' and abs(t1-t2)<1e-6:
            twin=G_.solve('couette',Re_tau=np.sqrt(tm)/2/nu); twin.__enter__()
        z=roots(tf,0.0); sp=split(t1,t2,z,rule)
        br={0.0,0.5,1.0,sp,*z}
        for lv in (abs(t1),-abs(t1),abs(t2),-abs(t2)): br.update(roots(tf,lv))
        br=sorted(br); Y=[];W=[]
        for a,b in zip(br[:-1],br[1:]):
            if b-a>1e-13:
                y,w=panels(a,b); Y.append(y);W.append(w)
        y=np.concatenate(Y);w=np.concatenate(W);t=tf(y)
        own=(y>sp).astype(int)
        ri=None if kind=='gap' else (p/(1-p) if kind=='annulus' else p-0.5)
        l=length(y,t,own,nu,t1,t2,ri,Q if kind=='annulus' else 0.0)
        S=2*t/(nu+np.sqrt(nu*nu+4*l*l*np.abs(t)))
        if kind=='gap':
            DU=float(np.sum(w*S)); Ub=float(np.sum(w*S*(1-y)))
            if abs(DU)<1e-9: s.result(Re_tau=np.sqrt(tm)/2/nu,Re_d=abs(DU)/nu,G=1e30,Re_q=abs(Ub)/nu)
            else: s.result(Re_d=abs(DU)/nu,G=abs(t1-t2)/DU**2,Re_q=abs(Ub)/nu)
            if twin: twin.result(Re_c=abs(DU)/4/nu)
        elif kind=='annulus':
            ro=ri+1; r=ri+y; DU=float(np.sum(w*S)); Ub=float(np.sum(w*S*(ro*ro-r*r))/(ro*ro-ri*ri))
            s.result(alpha=p,R_b=abs(Ub)/nu)
        else:
            ro=ri+1; r=ri+y; DU=float(np.sum(w*S/r)); Ub=float(np.sum(w*S/r*(ro*ro-r*r))/2)
            s.result(R=p,Re_b=abs(Ub)/nu)
    Um=float(np.sum(w[y<0.5]*S[y<0.5]))
    return dict(DU=DU,split=sp,Um=Um-DU/2)
def fv(n,Rg,rule,DUw,G,body=None,iters=3000):
    """code B: finite volume, unknown U, plane gap; (nu+nut)U' = tau1 - G y + body(y). one guarded solve"""
    nu=1.0/Rg; body=body or (lambda y:0*y)
    with G_.solve('couette_poiseuille',Re_tau=np.sqrt(max(abs(G),abs(DUw)*nu*20,1e-3))*Rg) as s:
        twin=None
        if abs(G)<1e-6:
            twin=G_.solve('couette',Re_c=abs(DUw)/4/nu); twin.__enter__()
        x=np.linspace(-1,1,n+1); y=(1+np.tanh(2.8*x)/np.tanh(2.8))/2; y[0]=0;y[-1]=1
        h=np.diff(y); yf=(y[1:]+y[:-1])/2
        U=DUw*y; nut=np.full(n,10*nu)
        for it in range(iters):
            k=(nu+nut)/h
            ab=np.zeros((3,n-1)); ab[1]=-(k[1:]+k[:-1]); ab[0,1:]=k[1:-1]; ab[2,:-1]=k[1:-1]
            # flux F_f = k dU = tau1 - G yf + body(yf)
            src=np.diff(-G*yf+body(yf)); rhs=src.copy(); rhs[-1]-=k[-1]*DUw
            Un=np.concatenate([[0],solve_banded((1,1),ab,rhs),[DUw]])
            S=np.diff(Un)/h; t=(nu+nut)*S
            t1=float(t[0]+G*yf[0]-body(yf[:1])[0]+body(np.array([0.]))[0]); t2=t1-G+float(body(np.array([1.]))[0]-body(np.array([0.]))[0])
            z=[]
            for i in np.where(t[:-1]*t[1:]<0)[0]: z.append(yf[i]-t[i]*(yf[i+1]-yf[i])/(t[i+1]-t[i]))
            if t1*t2<0 and not z: z=[0.0 if abs(t1)<abs(t2) else 1.0]
            sp=split(t1,t2,z,rule)
            new=length(yf,t,(yf>sp).astype(int),nu,t1,t2)**2*np.abs(S)
            res=np.max(np.abs(Un-U))/max(np.max(np.abs(Un)),1e-30); U=Un; nut=0.5*(nut+new)
            if res<1e-10 and it>20: break
        Ub=float(np.sum((U[1:]+U[:-1])/2*h))
        s.result(Re_d=abs(DUw)/nu,G=abs(G)/DUw**2,Re_q=abs(Ub)/nu)
        if twin: twin.result(Re_c=abs(DUw)/4/nu)
    return dict(t1=t1,sp=sp,res=res,Ub=Ub)
def lin(t1,t2,beta=0.0): return lambda y:t1+(t2-t1)*y+beta*y*(1-y)
def ann(p,C,Gp): ri=p/(1-p); return lambda y:C/(ri+y)-Gp*(ri+y)/2
def cur(p,C,Gp): ri=p-0.5; return lambda y:Gp/2+C/(ri+y)**2
