"""Cards P, Q, R.  Channel/pipe evaluations are reachable only through wall(), which opens a guard block first."""
import sys, numpy as np
from scipy.interpolate import PchipInterpolator as PI
from scipy.linalg import solve_banded
sys.path.insert(0,'tools')
from b1d_row_guard import RowGuard, NearRow
from data import *
H=53.; _ref=lm('5200'); RE5=_ref['Re']
_y=_ref['y'][1:]; _l=np.sqrt(_ref['uv'][1:])/_ref['S'][1:]
_lp=PI(np.log(_y),np.log(_l))
def l5186(y):
    y=np.asarray(y,float); out=np.zeros_like(y); m=y>_y[0]
    out[m]=np.exp(_lp(np.log(np.minimum(y[m],_y[-1]))))
    n=(~m)&(y>0); out[n]=_l[0]*(y[n]/_y[0])**1.5
    return out

# ---- cards: algebraic lengths ----
def lenP(y,taufun,conv):
    ya=np.maximum(y,H); l0=l5186(y)
    if conv=='norm': l0=l0/np.sqrt(1-np.minimum(ya,_y[-1])/RE5)
    return l0*np.sqrt(np.clip(taufun(ya),0,None))
def y_e(taufun,ymax,n):
    g=np.linspace(0,ymax,n); f=g*np.sqrt(np.clip(taufun(g),0,None)); t=min(24.9,f.max())
    i=int(np.argmax(f>=t-1e-12))
    if f.max()<24.9: return g[int(np.argmax(f))]
    a,b=g[i-1],g[i]
    for _ in range(60):
        c=.5*(a+b)
        if c*np.sqrt(max(taufun(c),0))>=t: b=c
        else: a=c
    return b
def lenR(y,taufun,ymax,rad,n=20001):
    ye=y_e(taufun,ymax,n); ys=np.maximum(y,ye); ts=np.clip(taufun(ys),0,None)
    return 0.401*y*rad(ys)**0.352*np.minimum(ts**0.639,1)*(1-np.exp(-y*np.sqrt(ts)/24.9))
def Sroot(l,tau,method):
    tau=np.clip(tau,0,None)
    if method=='closed': return 2*tau/(1+np.sqrt(1+4*l*l*tau))
    a=np.zeros_like(tau); b=tau.copy()
    for _ in range(80):
        c=.5*(a+b); m=c+l*l*c*c>tau; b=np.where(m,c,b); a=np.where(m,a,c)
    return .5*(a+b)

# ---- card Q ----
def Qsolve(taufun,h,n,method,bc,k,A,c,ylo=1e-3):
    t=np.linspace(np.log(ylo),np.log(h),n); dt=t[1]-t[0]; y=np.exp(t); tau=np.clip(taufun(y),0,None)
    D=1-np.exp(-y*np.sqrt(tau)/A); a=k*k*D*D; M=np.minimum(y,1/k)
    if method=='green':
        w=np.full(n,dt); w[0]=w[-1]=dt/2
        G=np.exp(-np.abs(t[:,None]-t[None,:])/c)
        if bc=='neumann': G=G+np.exp(-(2*t[-1]-t[:,None]-t[None,:])/c)
        G*=w[None,:]/(2*c)
        tail=np.exp(-(t-t[0])/c)*ylo/(2*(1+c))
        if bc=='neumann': tail=tail+np.exp(-(2*t[-1]-t-t[0])/c)*ylo/(2*(1+c))
    for it in range(80):
        f=y*tau*(1-a*M*M); df=-2*y*tau*a*M
        if method=='green':
            F=M-G@f-tail; J=-G*df[None,:]; J[np.diag_indices(n)]+=1
            d=np.linalg.solve(J,-F)
        else:
            r=c*c/dt**2
            F=np.empty(n); ab=np.zeros((3,n))
            F[1:-1]=M[1:-1]-r*(M[2:]-2*M[1:-1]+M[:-2])-f[1:-1]
            ab[1,1:-1]=1+2*r-df[1:-1]; ab[0,2:]=-r; ab[2,:-2]=-r
            F[0]=M[0]-ylo/(1-c*c); ab[1,0]=1
            # top: ghost point;  neumann M_t=0, free (bounded, no source above) M_t=-M/c
            beta=0 if bc=='neumann' else 1/c
            F[-1]=M[-1]-r*(2*M[-2]-2*M[-1]-2*dt*beta*M[-1])-f[-1]
            ab[1,-1]=1+2*r+2*r*dt*beta-df[-1]; ab[2,-2]=-2*r
            d=solve_banded((1,1),ab,-F)
        M=M+d
        if np.abs(d).max()<1e-10: break
    else: raise RuntimeError('Q no convergence')
    S=tau*(1-a*M*M)
    return y,M,S,D,tau

# ---- one profile ----
def profile(card,taufun,ymax,rad,res,method,conv):
    """returns y,S,l  on a grid from ~0 to ymax"""
    if card=='Q':
        bc,k,A,c=conv
        n={1:1000,2:2000}[res]
        if method=='A': y,M,S,D,tau=Qsolve(taufun,ymax,4*n,'fd',bc,k,A,c)
        else: y,M,S,D,tau=Qsolve(taufun,ymax,n,'green',bc,k,A,c)
        uv=(k*D*M)**2*tau
        l=np.sqrt(uv)/np.where(S>0,S,np.nan)
        return np.r_[0,y],np.r_[taufun(0.),S],np.r_[0,l]
    n=4000*res
    y=np.unique(np.r_[0,np.geomspace(1e-3,ymax,n),np.linspace(0,ymax,n),YD,[53,60,80,100,200] if ymax>200 else [53]])
    l=lenP(y,taufun,conv) if card=='P' else lenR(y,taufun,ymax,rad,10001*res)
    return y,Sroot(l,taufun(y),'closed' if method=='A' else 'bisect'),l

def bulk(y,S,h,pipe):
    U=np.r_[0,np.cumsum(.5*(S[1:]+S[:-1])*np.diff(y))]
    if pipe: return 2*np.trapezoid(U*(1-y/h),y)/h
    return np.trapezoid(U,y)/h

GUARD=None
def guard():
    global GUARD
    if GUARD is None: GUARD=RowGuard('wall-layer exam (Otto)')
    return GUARD
REB_PIPE={180:5300,361:11700,550:19000,1000:37700}
def wall(card,kind,Re,res,method,conv):
    """one channel/pipe evaluation: guard block around the only call"""
    g=guard()
    pipe=kind=='pipe'
    before=dict(Re_b=REB_PIPE[round(Re_nom(Re))]) if pipe else dict(Re_tau=Re)
    try:
        with g.solve('pipe' if pipe else 'plane',**before) as s:
            tf=lambda y: 1-np.asarray(y,float)/Re
            rad=(lambda ys: np.clip(1-ys/Re,0,None)) if pipe else (lambda ys: np.ones_like(ys))
            y,S,l=profile(card,tf,Re,rad,res,method,conv)
            ub=bulk(y,S,Re,pipe)
            if pipe: s.result(Re_b=2*ub*Re)
            else: s.result(Re_tau=Re,Re_b=ub*Re)
        return dict(y=y,S=S,l=l)
    except NearRow as e:
        return None
def Re_nom(Re):
    return min(REB_PIPE,key=lambda k:abs(k-Re))
