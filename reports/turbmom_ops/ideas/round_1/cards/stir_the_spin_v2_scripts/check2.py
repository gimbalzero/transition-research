# independent implementation of the F3 a priori operator: adaptive-free composite Gauss-Legendre in y0, monotone cubic in S
import numpy as np, sys
from scipy.interpolate import PchipInterpolator
from load import rows, R
kap,A,cr=0.3174,35.91,0.7852
xs,ws=np.polynomial.legendre.leggauss(24)
def run(y,S,t,Re,label):
    nu=1/Re; P=PchipInterpolator(np.concatenate([y,2-y[::-1][1:]]),np.concatenate([S,-S[::-1][1:]]))
    def F(y0):
        d=y0*(2-y0)/2; r=cr*d
        s,w=np.polynomial.legendre.leggauss(64); w=w*(1-s*s); w/=w.sum()
        V=P(y0[:,None]+r[:,None]*s[None,:]); Om=V@w; Q=np.sqrt(V**2@w)
        nt=(kap*d)**2*Q
        for i in range(300):
            nt=0.5*nt+0.5*(kap*d*(1-np.exp(-d*np.sqrt((nu+nt)*Q)/nu/A)))**2*Q
        return nt*Om
    yy=np.interp(np.concatenate([np.geomspace(5/Re,0.1,20),np.linspace(.12,.97,20)]),y,y)
    model=[]
    for yp in yy:
        # y0 range whose window covers yp: |yp-y0| < cr*y0(2-y0)/2
        grid=np.linspace(1e-7,2-1e-7,200001); inside=grid[np.abs(yp-grid)<cr*grid*(2-grid)/2]
        a,b=inside.min(),inside.max(); ed=np.linspace(a,b,13); val=0
        for lo,hi in zip(ed[:-1],ed[1:]):
            y0=0.5*(hi+lo)+0.5*(hi-lo)*xs; r=cr*y0*(2-y0)/2; z=(yp-y0)/r
            val+=0.5*(hi-lo)*np.sum(ws*np.where(abs(z)<1,0.75*(1-z*z)/r,0)*F(y0))
        model.append(val)
    e=np.log(np.array(model)/np.interp(yy,y,t))
    print(label,'Re',Re,'rms ln tau %.3f max %.2f'%(np.sqrt(np.mean(e**2)),np.abs(e).max()))
def hj(n,Re):
    a=rows(R+'channel_dns/'+n); y,yp,U=a[:,0],a[:,1],a[:,2]; m=y<=1
    run(y[m],a[m,6]*Re,-a[m,10],Re,'Jimenez group')
def bpo(n):
    f=R+'channel_dns_bpo2014/'+n; a=rows(f); y,yp,U,uv=a[:,0],a[:,1],a[:,2],-a[:,6]
    Re=yp[-1]/y[-1]; m=(y<=1)
    y,yp,U,uv=y[m],yp[m],U[m],uv[m]
    y=np.concatenate([[0],y]); U=np.concatenate([[0],U]); uv=np.concatenate([[0],uv])
    S=PchipInterpolator(y,U).derivative()(y); S[0]=Re; S[-1]=0
    run(y,S,uv,Re,'Bernardini')
for n,Re in [('hoyas_jimenez_Re550.prof',547),('hoyas_jimenez_Re950.prof',934),('hoyas_jimenez_Re2000.prof',2003),('lozano_jimenez_Re4200.prof',4179)]: hj(n,Re)
bpo('bpo_chann4000.dat'); bpo('bpo_chann1000.dat')
