import numpy as np
from scipy.special import jv
from scipy.integrate import solve_ivp
t=3.0
print('inviscid M=J0',jv(0,t),'F=-J1',-jv(1,t),'T1=2J1^2/t',2*jv(1,t)**2/t,'J1(J0+J2)',jv(1,t)*(jv(0,t)+jv(2,t)))
nu=1e-4; N=30; n=np.arange(-N,N+1)
def col(j):
    def rhs(s,y):
        b=y.view(complex); a=np.exp(-nu*s)
        out=-nu*(n**2+1)*b
        up=np.zeros_like(b); dn=np.zeros_like(b)
        up[1:]=b[:-1]; dn[:-1]=b[1:]
        out=out-1j*a/2*(up+dn)
        return out.view(float)
    y0=np.zeros(2*N+1,complex); y0[N+j]=1
    return solve_ivp(rhs,[0,t],y0.view(float),rtol=1e-12,atol=1e-14,method='DOP853').y[:,-1].view(complex)
h0=col(0); h1=col(1)
M=h0[N]; F=-1j*np.exp(-nu*t)*(h0[N-1]+h0[N+1])/2
Q12=h0[N+1]*np.conj(h0[N+2])+h1[N+1]*np.conj(h1[N+2])
print('viscous nu=1e-4: M',M,'F',F,'T1',Q12.imag)
