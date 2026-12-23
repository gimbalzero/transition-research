import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
n=1.25; Ce2=(n+1)/n; lam=1.55; Ce1=1+(Ce2-1)/lam      # decay exponent; plain-shear production/dissipation
def rhs(t,z,C1,C2,cG,R):
    xx,yy,zz,xy,e=z; S=1.0; O=-R*S/2; k=0.5*(xx+yy+zz)
    P=np.array([-2*xy*S,0,0,-yy*S]); G=np.array([4*O*xy,-4*O*xy,0,2*O*(yy-xx)])
    Pk=0.5*P[:3].sum(); Q=P+cG*G; dv=np.array([2/3*0.5*Q[:3].sum()]*3+[0])
    phi=-C1*e/k*(np.array([xx,yy,zz,xy])-np.array([2/3*k]*3+[0]))-C2*(Q-dv)
    d=P+G+phi-np.array([2/3*e]*3+[0])
    return [*d, e/k*(Ce1*Pk-Ce2*e)]
def run(C1,C2,cG,R,T=60):
    z=[2/3,2/3,2/3,0,0.3]
    s=solve_ivp(rhs,[0,T],z,args=(C1,C2,cG,R),rtol=1e-9,atol=1e-14,method='LSODA')
    xx,yy,zz,xy,e=s.y[:,-1];k=(xx+yy+zz)/2
    s14=solve_ivp(rhs,[0,8],z,args=(C1,C2,cG,R),rtol=1e-9,atol=1e-14).y[:,-1]; s14b=solve_ivp(rhs,[0,14],z,args=(C1,C2,cG,R),rtol=1e-9,atol=1e-14).y[:,-1]
    return dict(b11=xx/2/k-1/3,b22=yy/2/k-1/3,b12=xy/2/k,PoverE=-xy/e,k8=(s14[:3].sum())/2,k14=s14b[:3].sum()/2)
def res(p):
    r=run(p[0],p[1],0,0,T=40); return [(r['b11']-.212)/.049,(r['b22']+.157)/.035,(r['b12']+.156)/.01]
p=least_squares(res,[1.8,.6]).x; print('C1 C2',p.round(3),'Ce1 Ce2',round(Ce1,3),Ce2,run(*p,0,0))
for cG in [0,0.5]:
    for R in [-1,-0.5,0.35,0.5]:
        r=run(*p,cG,R); print('cG',cG,'R',R,{k:round(float(v),3) for k,v in r.items()},flush=True)
