from lena import *
from scipy.optimize import brentq
def curv(kind,p,C,Gp):
    """H=1. annulus: p=radius ratio, tau=C/r-Gp r/2.  curved: p=r_c/H, tau=Gp/2 + C/r^2 (a=Gp/2, b=C)"""
    ri=p/(1-p) if kind=='annulus' else p-0.5; ro=ri+1
    if kind=='annulus': tf=lambda y:C/(ri+y)-Gp*(ri+y)/2
    else: tf=lambda y:Gp/2+C/(ri+y)**2
    return ri,ro,tf
def solve(kind,p,C,Gp,Rg,rule,Uo=None):
    nu=1/Rg; ri,ro,tf=curv(kind,p,C,Gp); t1,t2=float(tf(0.)),float(tf(1.))
    q=Q if kind=='annulus' else 0.0
    tm=np.max(np.abs(tf(np.linspace(0,1,201))))
    pr,before=('annulus',dict(alpha=p)) if kind=='annulus' else ('curved_channel',dict(R=p))
    with G_.solve(pr,Re_tau=np.sqrt(tm)/nu,**before) as s:
        y,w,S,own=integ(tf,1.0,nu,t1,t2,rule,r0=ri,q=q)
        r=ri+y
        if kind=='annulus':
            val=np.sum(w*S)                       # U(ro)-U(ri)
            U=lambda: 0
            Ub=np.sum(w*S*(ro*ro-r*r))/(ro*ro-ri*ri)   # moving part, inner wall at rest
            s.result(alpha=p,R_b=abs(Ub)/nu)
        else:
            val=np.sum(w*S/r)                     # U_o/r_o - U_i/r_i
            # U/r cumulative -> bulk: int U dr = int (S/r)(ro^2-r^2)/2
            Ub=np.sum(w*S/r*(ro*ro-r*r))/2
            s.result(R=p,Re_b=abs(Ub)/nu)
    # crossing of tau by ownership
    i=np.argsort(y); ch=np.where(np.diff(own[i])!=0)[0]
    split=[float((y[i][k]+y[i][k+1])/2) for k in ch]
    return dict(val=float(val),Ub=float(Ub),t1=t1,t2=t2,split=split,tf=tf)
def pressure(kind,p,Rg,rule):
    ri,ro,_=curv(kind,p,0,1)
    # bracket C so that the walls have opposite signs
    lo,hi=(ri*ri/2,ro*ro/2) if kind=='annulus' else (-ro*ro/2,-ri*ri/2)
    d=(hi-lo)*1e-6
    C=brentq(lambda C:solve(kind,p,C,1.0,Rg,rule)['val'],lo+d,hi-d,xtol=1e-13)
    return C,solve(kind,p,C,1.0,Rg,rule)
