# Energy floor T_E (all amplitudes, all widths) and linear ceiling T_L for the renewed Rayleigh-Stokes layer. Toy eigenproblems.
import numpy as np, time, sys
from numpy.polynomial import legendre as Lg
from scipy.linalg import eigh, solve, eig
from scipy.special import erf, erfc
from scipy.optimize import minimize_scalar, minimize, brentq

def basis(N, H, c, nq):
    # y in [0,H]; y = c(1+s)/(1-s+2c/H) clusters near the wall (scale c)
    s,w = Lg.leggauss(nq); d = 1-s+2*c/H
    y = c*(1+s)/d; yp = c*(2+2*c/H)/d**2
    def P(n,m,x):
        a=np.zeros(n+1); a[n]=1
        return Lg.legval(x, Lg.legder(a,m) if m else a)
    Pm=[np.array([P(n,m,s) for n in range(N+4)]) for m in range(3)]
    n=np.arange(N)
    a=-2*(2*n+5)/(2*n+7); b=(2*n+3)/(2*n+7)
    V=[(Pm[m][:N]+a[:,None]*Pm[m][2:N+2]+b[:,None]*Pm[m][4:N+4]) for m in range(3)]
    E=[(Pm[m][:N]-Pm[m][2:N+2]) for m in range(3)]
    def phys(F):
        ypp = 2*yp/d            # d2y/ds2
        f0=F[0].T; f1=(F[1]/yp).T; f2=(F[2]/yp**2 - F[1]*ypp/yp**3).T
        return f0,f1,f2
    return y, w*yp, phys(V), phys(E)

def energy_lmax(Up, al, be, y, w, V, E):
    # largest -int u v U' / int |grad u|^2  =  1/Re_crit  at wavenumbers al, be
    k2=al*al+be*be; N=V[0].shape[1]; Z=np.zeros_like(V[0])
    v =np.hstack([V[0],Z]);      vd=np.hstack([V[1],Z])
    u =np.hstack([1j*al*V[1], -1j*be*E[0]])/k2; ud=np.hstack([1j*al*V[2], -1j*be*E[1]])/k2
    z =np.hstack([1j*be*V[1],  1j*al*E[0]])/k2; zd=np.hstack([1j*be*V[2],  1j*al*E[1]])/k2
    G=lambda a,b,q: (a.conj().T*q)@b
    A=G(u,v,w*Up(y)); A=-(A+A.conj().T)/2
    B=sum(G(f,f,w) for f in (ud,vd,zd))+k2*sum(G(f,f,w) for f in (u,v,z))
    sc=1/np.sqrt(np.real(np.diag(B))); A=A*sc[:,None]*sc; B=B*sc[:,None]*sc
    return eigh((A+A.conj().T)/2,(B+B.conj().T)/2,eigvals_only=True,subset_by_index=[2*N-1,2*N-1])[0]

def Re_E(Up, N=40, H=20, c=2.0, nq=160, verbose=False):
    y,w,V,E=basis(N,H,c,nq)
    f=lambda p: -energy_lmax(Up,abs(p[0]),abs(p[1]),y,w,V,E)
    best=min(([a,b] for a in (1e-3,0.5,1.0,1.5,2.5) for b in (0.5,1.0,2.0,3.0)),key=f)
    r=minimize(f,best,method='Nelder-Mead',options={'xatol':1e-4,'fatol':1e-9,'maxiter':400})
    return -1/r.fun, abs(r.x[0]), abs(r.x[1])
