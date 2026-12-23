# integral-constraint law: spreading D S' plus an independent return lam*beta*S, lam fixed by stress = 0 at mid channel
import numpy as np
from scipy.optimize import least_squares
from scipy.integrate import cumulative_trapezoid
from fit import D
lam_log={}
def law(p,q,Re):
    kap,A=p; y=q['y']; S=q['S']; k=q['k']; nu=q['nu']; sk=np.sqrt(k)
    f=1-np.exp(-sk*y/nu/A); Dv=kap*y*(1-y/2)*sk*f; beta=sk*f
    Sp=q['S2']
    I1=np.r_[0,cumulative_trapezoid(Dv*Sp,y)]; I2=np.r_[0,cumulative_trapezoid(beta*S,y)]
    lam=-I1[-1]/I2[-1]; lam_log[Re]=lam
    return I1+lam*I2, Dv*S
for which in ['constraint','local']:
    def res(p):
        out=[]
        for Re,q in D.items():
            a,b=law(p,q,Re); m=a if which=='constraint' else b
            out.append(np.log(np.maximum(m[q['idx']],1e-12)/q['t'][q['idx']]))
        return np.concatenate(out)
    s=least_squares(res,[0.2,60],bounds=([0.02,1],[2,500]))
    r=res(s.x); print(which,s.x.round(3),'rms',np.sqrt(np.mean(r**2)).round(3),{k:round(float(v),3) for k,v in lam_log.items()} if which=='constraint' else '')
    if which=='constraint':
        for Re,q in D.items():
            a,_=law(s.x,q,Re); m=a[q['idx']]/q['t'][q['idx']]; yy=q['y'][q['idx']]
            print('  ',Re,'model/data at y/h .1 .3 .6 .9:',np.interp([.1,.3,.6,.9],yy,m).round(2), 'negative points',int((a[q['idx']]<0).sum()))
