from fit import *
# ablations of the stiffness terms
def F2n(p,q):
    return F2([p[0],p[1],1e9],q)
s=fit(F2n,[0.2,60]); print('F2 no stiffness',s.x,np.sqrt(np.mean(s.fun**2))); report('F2n',F2n,s.x)
import fit as F
def F3v(mode):
    def f(p,q,n=81,ny=900):
        kap,A,cr=p; y=q['y'];S=q['S'];nu=q['nu']
        ye=np.concatenate([y,2-y[::-1][1:]]); Se=np.concatenate([S,-S[::-1][1:]])
        g=np.geomspace(y[1]/2,0.05,200); y0=np.unique(np.concatenate([g,np.linspace(0.05,1.95,ny)[1:],2-g[::-1][1:]])); d0=dist(y0,'harm'); r=cr*d0
        s=np.linspace(-1,1,n); w=1-s**2; w/=w.sum()
        V=np.interp(y0[:,None]+r[:,None]*s[None,:],ye,Se); Om=V@w
        Q=np.abs(Om) if mode=='mean' else np.abs(np.interp(y0,ye,Se))
        Fl=damp(kap,d0,Q,nu,A)*Om; W=np.gradient(y0); z=(y[:,None]-y0[None,:])/r[None,:]
        return (np.where(abs(z)<1,0.75*(1-z**2),0)/r[None,:])@(Fl*W)
    return f
for mode in ['mean','point']:
    f=F3v(mode); s=fit(f,[0.32,36,0.8],bounds=([0.1,1,0.05],[2,100,1.0])); print('F3 strength',mode,s.x,np.sqrt(np.mean(s.fun**2))); report(mode,f,s.x)
# F3 with near-wall distance, and window bound
s=fit(F3b,[0.3,20,0.5],mode='near',bounds=([0.1,1,0.05],[2,100,1.0])); print('F3 nearest-wall d',s.x,np.sqrt(np.mean(s.fun**2)))
for cr in [0.3,0.5,0.7,0.9,1.0]:
    s=fit(lambda p,q: F3b([p[0],p[1],cr],q),[0.32,36],Rs=(547,934,2003,4179)); print('F3 cr fixed',cr,s.x.round(3),np.sqrt(np.mean(s.fun**2)).round(3))
