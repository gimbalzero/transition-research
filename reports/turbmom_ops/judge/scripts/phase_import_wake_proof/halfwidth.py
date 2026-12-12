import numpy as np, math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial.hermite_e import hermeval
lam=0.25; a=0.6; b=1.0; T=1.0; J=20; N=3*J+3
def moments(s):
    n=np.arange(-N,N+1)
    def shift(v,f):
        out=np.zeros_like(v)
        if f>0: out[f:]=v[:-f]
        else: out[:f]=v[-f:]
        return out
    def rhs(t,y):
        M=y.view(complex).reshape(J+1,2*N+1); out=np.empty_like(M)
        for j in range(J+1):
            out[j]=-lam*n**2*M[j]
            if j>0:
                p=M[j-1]; ca=a*np.exp(-lam*t)/2; cb=s*b*np.exp(-9*lam*t)/2
                out[j]+=j*(ca*(shift(p,1)+shift(p,-1))+cb*(shift(p,3)+shift(p,-3)))
        return out.reshape(-1).view(float)
    y0=np.zeros((J+1,2*N+1),complex); y0[0,N]=1
    sol=solve_ivp(rhs,[0,T],y0.reshape(-1).view(float),rtol=1e-13,atol=1e-16,method='DOP853')
    return sol.y[:,-1].view(complex).reshape(J+1,2*N+1)[:,N].real
L=math.sqrt(1+2*0.25*T)
def hw(s):
    mb=moments(s); c=np.array([mb[j]/L**j/math.factorial(j) for j in range(J+1)])
    prof=lambda x: math.exp(-x*x/2)*hermeval(x,c)
    p0=prof(0)
    return L*brentq(lambda x: prof(x)-p0/2,0.5,2.0,xtol=1e-15), mb[4]
hp,m4p=hw(1); hm,m4m=hw(-1)
print('h+',hp,'h-',hm,'h- - h+',hm-hp,'DeltaM4',m4p-m4m)
