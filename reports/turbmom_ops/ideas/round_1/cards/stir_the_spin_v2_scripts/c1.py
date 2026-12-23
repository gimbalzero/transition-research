import numpy as np
from scipy.optimize import least_squares
from fit import D, res, fit, damp, dist, F1b, F2, F3b
def capped(p,q):      # control: point mixing length with a cap, 3 constants like F1, F3, F3c
    kap,A,lam=p; y=q['y']; d=np.minimum(y,2-y); l=1/np.sqrt(np.sqrt(1/(kap*d+1e-12)**4+1/lam**4))
    S=q['S']; nu=q['nu']; nt=l**2*np.abs(S)
    for i in range(80):
        ys=d*np.sqrt((nu+nt)*np.abs(S))/nu; nt=0.5*nt+0.5*(l*(1-np.exp(-ys/A)))**2*np.abs(S)
    return nt*S
def rm(f,p,**kw): return np.sqrt(np.mean(res(p,f,(547,934,2003,4179),**kw)**2))
s=fit(capped,[0.4,26,0.14]); print('capped mixing length (control)',s.x.round(4),rm(capped,s.x).round(3))
def near(f): return lambda p,q: f(p,q,mode='near')
s=fit(near(F3b),[0.22,31.5,0.896],bounds=([0.1,1,0.05],[2,100,1.0])); p3c=s.x; print('F3c',s.x.round(4),rm(near(F3b),s.x).round(3))
for name,f,p,i in [('F1 c',F1b,[0.3512,21.89,0.6387],2),('F2 b',F2,[0.2158,60.71,0.3459],2),('F3 cr',F3b,[0.3174,35.91,0.7852],2),('F3c cr',near(F3b),list(p3c),2)]:
    out=[]
    for fac in [1/1.5,1.5]:
        pp=list(p); pp[i]=p[i]*fac
        if 'cr' in name and pp[i]>1: pp[i]=1.0
        fro=rm(f,pp)
        free=[j for j in range(3) if j!=i]
        g=lambda x,q: f([x[0],x[1],pp[i]] ,q)
        ss=fit(g,[p[0],p[1]],bounds=([0.05,1],[2,200]))
        out.append(f'x{fac:.2f}: frozen {fro:.3f} refit {np.sqrt(np.mean(ss.fun**2)):.3f}')
    print(name,out)
