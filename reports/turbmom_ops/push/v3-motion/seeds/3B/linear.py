# Linear renewed layer. length delta=2sqrt(nu T), speed U, Re=U delta/nu=2sqrt(U^2T/nu). 2-D (Squire holds: base is linear in U).
import numpy as np, time
from numpy.linalg import solve, eigvals
from scipy.special import erf
from scipy.linalg import expm
from scipy.optimize import minimize_scalar, brentq
from bounds import basis
class OS:
    def __init__(s,N,H,c,nq):
        y,w,V,E=basis(N,H,c,nq); s.y,s.w=y,w; s.V=[v.astype(float) for v in V]
    def mats(s,al,Re):
        v,d,dd=s.V; w=s.w[:,None]
        M=d.T@(w*d)+al*al*v.T@(w*v); L=dd-al*al*v
        s.M=M; s.Q=L.T@(w*L)/Re; s.L=L; s.al=al; s.Re=Re
    def op(s,a):           # dv/dt' = A v  at layer age a=sqrt(t/T)
        v=s.V[0]; y=s.y; al=s.al
        U=erf(y/a); U2=-4*y*np.exp(-(y/a)**2)/(np.sqrt(np.pi)*a**3)
        C=v.T@(s.w[:,None]*(-1j*al*U[:,None]*s.L+1j*al*U2[:,None]*v))
        return -solve(s.M,C+s.Q)
    def monodromy(s,steps,a0=0.02):
        n=s.V[0].shape[1]; I=np.eye(n); P=np.eye(n,dtype=complex)
        a=np.linspace(a0,1,steps+1)
        for i in range(steps):
            am=(a[i]+a[i+1])/2; h=s.Re/2*am*(a[i+1]-a[i])   # dt' = (Re/2) a da
            A=s.op(am)*h
            P=expm(A)@P
        return P
    def mu(s,al,Re,steps):
        s.mats(al,Re); return np.max(np.abs(eigvals(s.monodromy(steps))))
    def frozen(s,al,Re):
        s.mats(al,Re); return np.max(eigvals(s.op(1.0)).real)
