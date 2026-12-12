import numpy as np
from fractions import Fraction as Fr
from scipy.integrate import solve_ivp
Kw=(0,2,0)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def modes(s,mu,phi=None):
    r_coef=np.array([0,s,0],complex) if phi is None else np.array([0,1,0])*np.exp(1j*phi)
    m={ (0,2,0):np.array([mu,0,0],complex),(1,1,0):np.array([1,-1,0],complex),(0,1,1):np.array([0,1,-1],complex),(-1,0,-1):r_coef}
    out={}
    for k,v in m.items():
        out[k]=v; out[tuple(-x for x in k)]=np.conj(v)
    return out
def B(k,cg,cl):
    k=np.array(k,float); w=np.dot(k,cg)*cl; return -1j*(w-k*np.dot(k,w)/np.dot(k,k))
def conv(U1,U2):
    out={}
    for g,cg in U1.items():
        for l,cl in U2.items():
            h=add(g,l)
            if h==(0,0,0): continue
            out[h]=out.get(h,0)+B(h,cg,cl)
    return out
# Stationary degree recursion: u_n = sum_{d} Q(u_d,u_{n-d}), Q=B/|k|^2
def steady(s,mu,phi=None,nmax=5):
    U={1:modes(s,mu,phi)}
    for n in range(2,nmax+1):
        acc={}
        for d in range(1,n):
            for h,v in conv(U[d],U[n-d]).items(): acc[h]=acc.get(h,0)+v
        U[n]={h:v/dot(h,h) for h,v in acc.items()}
    return U
for s in (1,-1):
    U=steady(s,0.25,nmax=3)
    F3=4*U[3].get(Kw,np.zeros(3))[0]   # force = |K|^2 * u_K nonlinear part
    print('steady s',s,'F3',F3,'claim',-13/9*s-194/225)
U0=steady(1,0.25,0.0,5); Upi=steady(1,0.25,np.pi,5)
F5a=4*U0[5][Kw][0]; F5b=4*Upi[5][Kw][0]
a=(F5a+F5b)/2; b=(F5a-F5b)/2
# sign convention: their V_n multiplies (-i)^(n-1); real force: check both
print('deg5 F(phi=0),F(pi)',F5a,F5b,' a,b',a,b,' claim',154723248919/83587140000,6390357331/1837080000)
# Decaying case degree-3 Delta F with mean eps (mu=1)
def decay(s,mu,T):
    m1=modes(s,mu)
    keys1=list(m1)
    # degree2 field via ODE; integrate degree1 analytically: c1(t)=c1(0)exp(-|k|^2 t)
    def c1(t): return {k:v*np.exp(-dot(k,k)*t) for k,v in m1.items()}
    pairs=conv(m1,m1); keys2=list(pairs)
    def rhs(t,y):
        U2={k:y[3*i:3*i+3] for i,k in enumerate(keys2)}
        src=conv(c1(t),c1(t))
        return np.concatenate([-dot(k,k)*U2[k]+src.get(k,0) for k in keys2])
    sol=solve_ivp(rhs,[0,T],np.zeros(3*len(keys2),complex),rtol=1e-12,atol=1e-15,method='DOP853')
    U2={k:sol.y[3*i:3*i+3,-1] for i,k in enumerate(keys2)}
    C1=c1(T)
    F=conv(C1,U2).get(Kw,0)+conv(U2,C1).get(Kw,0)
    return F[0]
for T in [0.25,1.0,3.0]:
    dF=decay(1,1,T)-decay(-1,1,T); x=np.exp(-2*T)
    print('decay T',T,'exp(4t)dF',np.exp(4*T)*dF,'claim',-2-2*x/3+8*x*x/3)
