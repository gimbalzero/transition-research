import numpy as np
from scipy.optimize import minimize_scalar, brentq
n=1.2; Bg=2/n-1; kap=0.41
def hs(m):
    b22=-5*m/(3*(1+2*m)); f=np.sqrt(max((1+1/Bg)*m*(1-2*m/Bg)/3,0))/(1+2*m)
    return np.array([-2*b22,b22,b22,-f])
dat=np.array([0.212,-0.157,-0.055,-0.156]); sig=np.array([0.049,0.035,0.035,0.010])
for lo,hi in ((0.005,0.1),(0.1,0.33)):
    r=minimize_scalar(lambda m:np.sum(((hs(m)-dat)/sig)**2),bounds=(lo,hi),method='bounded')
    m=r.x; print('root region',lo,hi,'m',m,'chi2',r.fun,'b',hs(m).round(3))
    f_log=np.sqrt(1.5*m*(1-3*m)/3)
    for K,name in ((1.5,'ball'),(1.0,'local')):
        B=kap/(K*f_log)**1.5; g=Bg/B; lam=m/g
        print('   ',name,'B',B,'gamma',g,'lambda',lam,'log: tau_b/q',f_log,'q/u^2',1/(K*f_log),'B>2lam',B>2*lam)
