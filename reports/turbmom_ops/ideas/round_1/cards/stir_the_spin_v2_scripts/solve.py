import sys,time, numpy as np
sys.path.insert(0,'/home/user/transition-research/tools')
from scipy.optimize import least_squares
from b1d_row_guard import RowGuard
P1=(0.3512,21.89,0.6387); P3=(0.3174,35.91,0.7852)
def grid(N,Re):
    # clustered, wall y=0 to centre y=1
    b=np.arcsinh(Re/8.0); s=np.linspace(0,1,N)
    return np.sinh(b*s)/np.sinh(b)
def damp(kap,dd,Q,nu,A):
    nt=(kap*dd)**2*Q
    for _ in range(200):
        new=(kap*dd*(1-np.exp(-dd*np.sqrt((nu+nt)*Q)/nu/A)))**2*Q
        if np.max(np.abs(new-nt))<1e-13: return new
        nt=0.5*nt+0.5*new
    return nt
def d_of(y): return y*(2-y)/2
def D1mat(y):
    n=len(y);M=np.zeros((n,n))
    for i in range(1,n-1):
        h0=y[i]-y[i-1];h1=y[i+1]-y[i]
        M[i,i-1]=-h1/(h0*(h0+h1));M[i,i]=(h1-h0)/(h0*h1);M[i,i+1]=h0/(h1*(h0+h1))
    h0=y[1]-y[0];M[0,0]=-1/h0;M[0,1]=1/h0
    return M
def solve_F1(Re,N,p=P1):
    kap,A,c=p; nu=1/Re; y=grid(N,Re); dd=d_of(y); D=D1mat(y)
    # centre: S odd about y=1 -> S(1)=0, S'(1) one-sided from mirror
    h=y[-1]-y[-2]; D[-1,:]=0; D[-1,-2]=-1/h; D[-1,-1]=1/h
    tau=1-y
    def R(S):
        Q=np.sqrt(S**2+(c*kap*dd*(D@S))**2)
        return nu*S+damp(kap,dd,Q,nu,A)*S-tau
    S=np.where(y<11*nu,Re*1.0,1/(0.41*np.maximum(y,1e-9)))*(1-y)
    S[0]=Re
    from scipy.optimize import root
    sol=least_squares(R,S,xtol=1e-14,ftol=1e-14,gtol=1e-14,x_scale=np.maximum(np.abs(S),1),max_nfev=200)
    return y,sol.x,np.max(np.abs(R(sol.x)))
def kern(y,p):
    kap,A,cr=p
    ye=np.concatenate([y,2-y[::-1][1:]])
    y0=ye[1:-1]; d0=d_of(y0); r=cr*d0
    s=np.linspace(-1,1,81); w=1-s**2; w/=w.sum()
    # linear interpolation operator from S (odd extension) to window samples
    n=len(y); ne=len(ye)
    E=np.zeros((ne,n))
    for i in range(n): E[i,i]=1
    for j,i in enumerate(range(n-2,-1,-1)): E[n+j,i]=-1
    W=np.zeros((len(y0),len(s),2)); I=np.zeros((len(y0),len(s)),int)
    X=y0[:,None]+r[:,None]*s[None,:]
    I=np.clip(np.searchsorted(ye,X)-1,0,ne-2); T=(X-ye[I])/(ye[I+1]-ye[I])
    wy=np.gradient(ye)[1:-1]
    z=(y[:,None]-y0[None,:])/r[None,:]
    G=np.where(np.abs(z)<1,0.75*(1-z**2),0)/r[None,:]
    G=G*wy[None,:]
    return y0,d0,w,I,T,E,G
def solve_F3(Re,N,p=P3,S0=None):
    kap,A,cr=p; nu=1/Re; y=grid(N,Re); y0,d0,w,I,T,E,G=kern(y,p)
    tau=1-y
    def F(S):
        Se=E@S; V=Se[I]*(1-T)+Se[I+1]*T
        Om=V@w; Q=np.sqrt(V**2@w)
        return damp(kap,d0,Q,nu,A)*Om
    def R(S): return (nu*S+G@F(S)-tau)
    S=np.where(y<11*nu,Re*1.0,1/(0.41*np.maximum(y,1e-9)))*(1-y); S[-1]=0
    S=np.minimum(S,Re)
    def Rin(x): return R(np.append(x,0.0))[:-1]
    sol=least_squares(Rin,S[:-1],xtol=1e-13,ftol=1e-13,gtol=1e-13,x_scale=np.maximum(np.abs(S[:-1]),1),max_nfev=150)
    S=np.append(sol.x,0); return y,S,np.max(np.abs(R(S)[:-1]))
def summary(y,S,Re):
    U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(y))])
    yp=y*Re
    wig=np.sum(np.diff(S)>0)/len(S)
    return np.trapezoid(U,y), U[-1], np.interp([10,30,100],yp,U), np.interp([0.5],y,U)[0], wig
if __name__=='__main__':
    g=RowGuard("freya-screen")
    for Re in [750,1500]:
        for fn,f in [('F1',solve_F1),('F3',solve_F3)]:
            for N in [121,241]:
                t=time.time()
                with g.solve("plane",Re_tau=Re) as s:
                    y,S,err=f(Re,N)
                    ub,uc,u,um,wig=summary(y,S,Re)
                    s.result(Re_tau=Re,Re_b=ub*Re)
                print(f'{fn} Re{Re} N{N} resid {err:.1e} U+(10,30,100,.5h,c)={u.round(3)} {um:.3f} {uc:.3f} nonmonotone {wig:.3f} minS {S.min():.3g} t={time.time()-t:.0f}s',flush=True)
    g.close()
