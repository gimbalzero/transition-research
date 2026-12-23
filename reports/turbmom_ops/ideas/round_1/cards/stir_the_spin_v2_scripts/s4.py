import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from solve import grid,d_of,D1mat,summary,RowGuard,damp,P1
from s3 import newton, solve
from load import rows,R
g=RowGuard("freya-s4")
def F1solve(Re,N,x0=None):
    kap,A,c=P1; nu=1/Re;y=grid(N,Re);d=d_of(y);D=D1mat(y);D[-1,:]=0;h=y[-1]-y[-2];D[-1,-2]=-1/h;D[-1,-1]=1/h
    def res(x):
        S=np.append(x,0.0);Q=np.sqrt(S**2+(c*kap*d*(D@S))**2)
        return ((nu+damp(kap,d,Q,nu,A))*S-(1-y))[:-1]
    if x0 is None: x0=(np.minimum(Re,1/(0.41*np.maximum(y,1e-9)))*(1-y))[:-1]
    x,e,it=newton(res,x0,tol=1e-11); return y,np.append(x,0),e
prev=None
for N in [121,181,241]:
    x0=None
    if prev is not None: x0=np.interp(grid(N,1500),*prev)[:-1]
    with g.solve("plane",Re_tau=1500) as s:
        y,S,e=F1solve(1500,N,x0);ub=summary(y,S,1500)[0];s.result(Re_tau=1500,Re_b=ub*1500)
    prev=(y,S); print('F1 1500',N,'resid %.1e'%e,'Ub_int %.4f'%ub,'increases',int(np.sum(np.diff(S)>0)),flush=True)
g.close()
# second implementation of F1 and F2 a priori: cubic spline derivative, Lee-Moser and BPO data
def apriori(y,S,t,k,Re,lab):
    nu=1/Re;sp=CubicSpline(y,S) ; S2=sp(y,1); d=y*(2-y)/2
    pts=np.concatenate([np.geomspace(5/Re,.1,20),np.linspace(.12,.97,20)])
    kap,A,c=P1;Q=np.sqrt(S**2+(c*kap*d*S2)**2); m=damp(kap,d,Q,nu,A)*S
    e=np.log(np.interp(pts,y,m)/np.interp(pts,y,t)); out='F1b %.3f'%np.sqrt(np.mean(e**2))
    if k is not None:
        sk=np.sqrt(np.maximum(k,1e-30));l=1/np.sqrt(1/np.maximum(0.2158*d,1e-12)**2+np.abs(S2)/(0.3459**2*np.maximum(sk,1e-9)))
        m=(1-np.exp(-sk*d/nu/60.71))*sk*l*S
        e=np.log(np.interp(pts,y,m)/np.interp(pts,y,t));out+='  F2 %.3f'%np.sqrt(np.mean(e**2))
    print(lab,Re,out)
for Re,n in [(1000.5,'1000')]:
    m=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat');v=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_vel_fluc_prof.dat')
    y=m[:,0];apriori(y,m[:,3]*Re,-v[:,5],v[:,8],Re,'LeeMoser')
for f in ['bpo_chann1000.dat','bpo_chann4000.dat']:
    a=rows(R+'channel_dns_bpo2014/'+f);y,yp,U=a[:,0],a[:,1],a[:,2];Re=yp[-1]/y[-1];m=y<=1
    y=np.r_[0,y[m]];U=np.r_[0,U[m]];t=np.r_[0,-a[m,6]];k=np.r_[0,0.5*(a[m,3]**2+a[m,4]**2+a[m,5]**2)]
    S=PchipInterpolator(y,U).derivative()(y);S[0]=Re;S[-1]=0
    apriori(y,S,t,k,Re,'BPO')
