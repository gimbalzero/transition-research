import numpy as np, re
from scipy.interpolate import PchipInterpolator
from fit import *
def F5(p,q,n=81,ny=900):
    kap,A,cR,cr=p; y=q['y'];S=q['S'];nu=q['nu'];k=q['k']
    ye=np.concatenate([y,2-y[::-1][1:]]); Se=np.concatenate([S,-S[::-1][1:]]); ke=np.concatenate([k,k[::-1][1:]])
    g=np.geomspace(y[1]/2,0.05,200); y0=np.unique(np.concatenate([g,np.linspace(0.05,1.95,ny)[1:],2-g[::-1][1:]])); d0=dist(y0,'harm'); r=cr*d0
    s=np.linspace(-1,1,n); w=1-s**2; w/=w.sum()
    X=y0[:,None]+r[:,None]*s[None,:]
    V=np.interp(X,ye,Se); Om=V@w; Sp=(V*s[None,:])@w/((s**2)@w)/r
    sk=np.sqrt(np.interp(y0,ye,ke))
    l=1/np.sqrt(1/(kap*d0)**2+np.abs(Sp)/(cR**2*np.maximum(sk,1e-9)))
    F=(1-np.exp(-sk*d0/nu/A))*sk*l*Om
    z=(y[:,None]-y0[None,:])/r[None,:]
    return (np.where(abs(z)<1,0.75*(1-z**2),0)/r[None,:])@(F*np.gradient(y0))
s=fit(F5,[0.2,60,0.35,0.4],bounds=([0.05,1,0.01,0.02],[2,200,10,1.0])); print('F5',s.x,np.sqrt(np.mean(s.fun**2)))
report('F5',F5,s.x)
# F2 on boundary layer
txt=open('/home/user/transition-research/reports/turbmom_ops/ideas/round_1/datapack.txt').read()
blk=txt.split('FLAT-PLATE BOUNDARY LAYER')[1].split('UNIFORM SHEAR')[0]
for part in blk.split('Re_theta')[1:]:
    Re=float(re.search(r'Re_tau ([\d.]+)',part).group(1))
    a=np.array([[float(x) for x in l.split()] for l in part.split('\n')[2:] if l.strip() and l.strip()[0].isdigit()])
    y=a[:,0];S=a[:,3]*Re;t=a[:,7];k=0.5*(a[:,4]+a[:,5]+a[:,6]);
    S2=PchipInterpolator(y,S).derivative()(y)
    q=dict(y=y,S=S,S2=S2,k=k,nu=1/Re)
    m=F2([0.2158,60.71,0.3459],q,mode='near') if False else None
    d=y; sk=np.sqrt(k); kap,A,cR=0.2158,60.71,0.3459
    l=1/np.sqrt(1/(kap*d)**2+np.abs(S2)/(cR**2*sk)); m=(1-np.exp(-sk*d*Re/A))*sk*l*S
    l0=kap*d; m0=(1-np.exp(-sk*d*Re/65.3))*sk*0.168*d*S
    print(Re,'F2 model/data',' '.join(f"{yy:.3g}:{mm/tt:.2f}" for yy,mm,tt in zip(y,m,t) if yy>0.01))
    print(Re,'F2 no-stiffness',' '.join(f"{yy:.3g}:{mm/tt:.2f}" for yy,mm,tt in zip(y,m0,t) if yy>0.01))
