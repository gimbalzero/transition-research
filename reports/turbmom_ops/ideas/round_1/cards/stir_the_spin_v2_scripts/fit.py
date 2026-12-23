import numpy as np, sys
from scipy.optimize import least_squares
from load import get
d=get()
def prep(c):
    Re=c['Re']; m=c['y']<=1.0001
    y=c['y'][m]; S=c['dU'][m]*Re; t=c['uv'][m]; k=0.5*(c['uu']+c['vv']+c['ww'])[m]
    nu=1.0/Re
    S2=np.gradient(S,y,edge_order=2)
    sel=(c['yp'][m]>=5)&(y<=0.97)
    # even sampling in ln y+ below 0.1h and in y above
    pts=np.unique(np.concatenate([np.geomspace(5/Re,0.1,20),np.linspace(0.1,0.97,20)]))
    idx=np.unique([np.argmin(abs(y-p)) for p in pts])
    return dict(y=y,S=S,S2=S2,t=t,k=k,nu=nu,idx=idx,Re=Re)
D={R:prep(c) for R,c in d.items()}
def dist(y,mode): return y*(2-y)/2 if mode=='harm' else np.minimum(y,2-y)
def F1(p,q,mode='harm',cfix=None):
    kap,A,c=p[0],p[1],(p[2] if cfix is None else cfix)
    y=q['y']; dd=dist(y,mode)
    Q=np.sqrt(q['S']**2+(c*kap*dd*q['S2'])**2)
    f=1-np.exp(-np.sqrt(dd**2*Q/q['nu'])/A)
    return (kap*dd*f)**2*Q*q['S']
def F2(p,q,mode='harm'):
    kap,A,cR=p   # C_mu^(1/4) absorbed in kap: nu_t = sqrt(k) * l
    y=q['y']; dd=dist(y,mode); sk=np.sqrt(q['k'])
    l=1/np.sqrt(1/(kap*np.maximum(dd,1e-12))**2+np.abs(q['S2'])/(cR**2*np.maximum(sk,1e-9)))
    f=1-np.exp(-sk*dd/q['nu']/A)
    return f*sk*l*q['S']
def F3(p,q,mode='harm',n=81):
    kap,A,cr=p
    y=q['y']; S=q['S']; nu=q['nu']
    ye=np.concatenate([y,2-y[::-1][1:]]); Se=np.concatenate([S,-S[::-1][1:]])
    y0=np.concatenate([np.geomspace(y[1]/2,0.05,200),np.linspace(0.05,1.95,900)[1:],2-np.geomspace(y[1]/2,0.05,200)[::-1][1:]])
    y0=np.unique(y0); d0=dist(y0,mode); r=cr*d0
    s=np.linspace(-1,1,n); w=(1-s**2); w/=w.sum()
    vals=np.interp(y0[:,None]+r[:,None]*s[None,:],ye,Se)
    Om=vals@w; Q=np.sqrt(vals**2@w)
    f=1-np.exp(-np.sqrt(d0**2*Q/nu)/A)
    F=(kap*d0*f)**2*Q*Om
    W=np.gradient(y0)
    out=np.empty_like(y)
    for i,yy in enumerate(y):
        z=(yy-y0)/r
        G=np.where(abs(z)<1,0.75*(1-z**2)/r,0.0)
        out[i]=np.sum(G*F*W)
    return out
def res(p,fun,Rs,**kw):
    out=[]
    for R in Rs:
        q=D[R]; m=fun(p,q,**kw)[q['idx']]; t=q['t'][q['idx']]
        out.append(np.log(np.maximum(m,1e-12)/t))
    return np.concatenate(out)
def fit(fun,p0,Rs=(547,934,2003,4179),bounds=(0.01,200),**kw):
    s=least_squares(res,p0,bounds=bounds,args=(fun,Rs),kwargs=kw,x_scale=np.abs(p0))
    return s
def report(name,fun,p,**kw):
    for R,q in D.items():
        e=res(p,fun,(R,),**kw); m=fun(p,q,**kw)[q['idx']]/q['t'][q['idx']]
        yp=q['y'][q['idx']]*R; y=q['y'][q['idx']]
        bands=[(5,30),(30,0.15*R),(0.15*R,0.6*R),(0.6*R,0.98*R)]
        print(f'  {name} Re{R}: rms ln {np.sqrt(np.mean(e**2)):.3f} | '+' '.join(f'{np.mean(m[(yp>=a)&(yp<b)]):.2f}' for a,b in bands))

def damp(kd,dd,Q,nu,A,it=60):
    nt=(kd*dd)**2*Q
    for _ in range(it):
        ys=dd*np.sqrt((nu+nt)*Q)/nu
        new=(kd*dd*(1-np.exp(-ys/A)))**2*Q
        nt=0.5*nt+0.5*new
    return nt
def F1b(p,q,mode='harm',cfix=None):
    kap,A,c=p[0],p[1],(p[2] if cfix is None else cfix)
    y=q['y']; dd=dist(y,mode); Q=np.sqrt(q['S']**2+(c*kap*dd*q['S2'])**2)
    return damp(kap,dd,Q,q['nu'],A)*q['S']
def F3b(p,q,mode='harm',n=81,ny=900):
    kap,A,cr=p
    y=q['y']; S=q['S']; nu=q['nu']
    ye=np.concatenate([y,2-y[::-1][1:]]); Se=np.concatenate([S,-S[::-1][1:]])
    g=np.geomspace(y[1]/2,0.05,200)
    y0=np.unique(np.concatenate([g,np.linspace(0.05,1.95,ny)[1:],2-g[::-1][1:]])); d0=dist(y0,mode); r=cr*d0
    s=np.linspace(-1,1,n); w=(1-s**2); w/=w.sum()
    vals=np.interp(y0[:,None]+r[:,None]*s[None,:],ye,Se)
    Om=vals@w; Q=np.sqrt(vals**2@w)
    F=damp(kap,d0,Q,nu,A)*Om
    W=np.gradient(y0); out=np.empty_like(y)
    for i,yy in enumerate(y):
        z=(yy-y0)/r
        out[i]=np.sum(np.where(abs(z)<1,0.75*(1-z**2)/r,0.0)*F*W)
    return out
