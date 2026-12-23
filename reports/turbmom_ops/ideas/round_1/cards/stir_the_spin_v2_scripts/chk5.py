# independent implementation of the carried-ball a priori: pchip fields, Gauss quadrature, brentq for each eddy size
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from load import rows,R
a,A=0.268,56.8; ct=0.312/a
gs,gw=np.polynomial.legendre.leggauss(32); gw=gw*(1-gs*gs); gw/=gw.sum()
xs,ws=np.polynomial.legendre.leggauss(16)
def run(y,S,t,k,Re,lab):
    nu=1/Re
    Sf=PchipInterpolator(np.r_[y,2-y[::-1][1:]],np.r_[S,-S[::-1][1:]]); Kf=PchipInterpolator(np.r_[y,2-y[::-1][1:]],np.r_[k,k[::-1][1:]])
    def eddy(y0):
        d=min(y0,2-y0); K=max(float(Kf(y0)),1e-14)
        def g(r):
            V=Sf(y0+r*gs); return 1/d**2+(gw@V**2)/(ct**2*K)-1/r**2
        r=d if g(d)<=0 else brentq(g,1e-9,d,xtol=1e-10*d)
        V=Sf(y0+r*gs); nt=a*r*np.sqrt(K)*(1-np.exp(-np.sqrt(K)*d/nu/A)); return r,nt*(gw@V)
    pts=np.concatenate([np.geomspace(5/Re,.1,20),np.linspace(.12,.97,20)])
    edges=np.unique(np.r_[0,np.geomspace(2/Re,0.1,40),np.linspace(0.1,1.9,60),2-np.geomspace(2/Re,0.1,40),2])
    Y=[];W=[];Rr=[];F=[]
    for lo,hi in zip(edges[:-1],edges[1:]):
        for x,w in zip(xs,ws):
            y0=0.5*(hi+lo)+0.5*(hi-lo)*x; r,f=eddy(y0); Y.append(y0);W.append(0.5*(hi-lo)*w);Rr.append(r);F.append(f)
    Y,W,Rr,F=map(np.array,(Y,W,Rr,F))
    m=np.array([np.sum(np.where(abs(p-Y)<Rr,0.75*(1-((p-Y)/Rr)**2)/Rr,0)*F*W) for p in pts])
    e=np.log(m/PchipInterpolator(y,t)(pts)); print(lab,'Re %.0f rms %.3f'%(Re,np.sqrt(np.mean(e**2))),flush=True)
def hj(n,Re):
    q=rows(R+'channel_dns/'+n); m=q[:,0]<=1; q=q[m]
    run(q[:,0],q[:,6]*Re,-q[:,10],0.5*(q[:,3]**2+q[:,4]**2+q[:,5]**2),Re,'Jimenez group')
for n,Re in [('hoyas_jimenez_Re550.prof',547),('hoyas_jimenez_Re950.prof',934),('hoyas_jimenez_Re2000.prof',2003),('lozano_jimenez_Re4200.prof',4179)]: hj(n,Re)
for f in ['bpo_chann1000.dat','bpo_chann4000.dat']:
    q=rows(R+'channel_dns_bpo2014/'+f); y,yp,U=q[:,0],q[:,1],q[:,2]; Re=yp[-1]/y[-1]; m=y<=1
    y=np.r_[0,y[m]];U=np.r_[0,U[m]];t=np.r_[0,-q[m,6]];k=np.r_[0,0.5*(q[m,3]**2+q[m,4]**2+q[m,5]**2)]
    S=PchipInterpolator(y,U).derivative()(y);S[0]=Re;S[-1]=0
    run(y,S,t,k,Re,'Bernardini')
m=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat');v=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_vel_fluc_prof.dat')
run(m[:,0],m[:,3]*1000.5,-v[:,5],v[:,8],1000.5,'Lee-Moser')
