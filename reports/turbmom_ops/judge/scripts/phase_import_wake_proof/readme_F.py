# Independent: Delta E[B^4] for m=3 by direct expectation over unsorted times,
# computed via an angular-Fourier moment ODE (Galerkin in angle harmonics), numerically,
# and compared to the closed F(tau) of README sec 3.
import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp
lam=1.0
# conditional moments m_j(theta,t)=E[B^j | Theta_t=theta] * density ; forward equation:
# d/dt m_j = lam m_j'' + j V(theta,t) m_{j-1},  V = a e^{-t} cos th + s b e^{-9t} cos 3th, m_0=1 (uniform)
N=20  # harmonics -N..N
def run(a,b,s,T):
    def rhs(t,y):
        M=y.reshape(5,2*N+1).astype(complex) if False else y.view(complex).reshape(5,2*N+1)
        out=np.zeros_like(M)
        n=np.arange(-N,N+1)
        for j in range(5):
            out[j]=-lam*n**2*M[j]
            if j>0:
                prev=M[j-1]; src=np.zeros_like(prev)
                for (f,c) in [(1,a*np.exp(-t)/2),(-1,a*np.exp(-t)/2),(3,s*b*np.exp(-9*t)/2),(-3,s*b*np.exp(-9*t)/2)]:
                    src+=c*np.roll(prev,f)*(1 if True else 0)
                    # zero wraparound
                    if f>0: src[:f]-=c*np.roll(prev,f)[:f]
                    else: src[f:]-=c*np.roll(prev,f)[f:]
                out[j]+=j*src
        return out.reshape(-1).view(float)
    y0=np.zeros((5,2*N+1),complex); y0[0,N]=1
    sol=solve_ivp(rhs,[0,T],y0.reshape(-1).view(float),rtol=1e-12,atol=1e-14,method='DOP853')
    M=sol.y[:,-1].view(complex).reshape(5,2*N+1)
    return M[4,N].real
tau=sp.symbols('tau')
F=sp.Rational(13,1512)-7*sp.exp(-2*tau)/400+sp.exp(-6*tau)/72+(sp.Rational(19,1800)-tau/30)*sp.exp(-12*tau)-sp.exp(-14*tau)/56+sp.exp(-18*tau)/432
print('F series', sp.series(F,tau,0,6))
print('F(inf)',sp.limit(F,tau,sp.oo))
for T in [0.05,0.25,1.0,3.0]:
    a,b=0.6,1.0
    d=run(a,b,1,T)-run(a,b,-1,T)
    print(T, d/(a**3*b), float(F.subs(tau,T)))
# README finite certificate: sigma=k=b=t=1, a=3/5, nu=1/4 -> lam=1/4, tau=1/4, DeltaM4=a^3 b F/lam^4
print('DeltaM4 cert', float((sp.Rational(3,5))**3*F.subs(tau,sp.Rational(1,4))*4**4))
