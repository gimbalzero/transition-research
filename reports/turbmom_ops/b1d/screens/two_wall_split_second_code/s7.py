from s4 import *
def mid(pr,before,tf,nu,ri=None,q=0.0,n=8000,after=None):
    t1,t2=float(tf(0.)),float(tf(1.))
    with G_.solve(pr,Re_tau=np.sqrt(max(abs(t1),abs(t2)))/nu,**before) as s:
        y=grid(n,2.8); h=np.diff(y); ym=(y[1:]+y[:-1])/2; t=tf(ym)
        own=owner(ym,t,t1,t2,1.0,'B')
        l=length(ym,t,own,1.0,nu,t1,t2,None if ri is None else ri+ym,None if ri is None else (ri,ri+1),q)
        lo=np.zeros(n); hi=np.abs(t)/nu            # bisection for S
        for _ in range(60):
            m=(lo+hi)/2; big=(nu+l*l*m)*m>np.abs(t); hi=np.where(big,m,hi); lo=np.where(big,lo,m)
        S=np.sign(t)*lo; val=float(np.sum(h*S)); s.result(**after(h,ym,S,val))
    return val
for p in (0.1,0.5):
    ri,ro,_=curv('annulus',p,0,-1.0); Cs=ri*ro/2
    for Rg in (900,7000):
        out=[]
        for d in (-1e-9,1e-9):
            _,_,tf=curv('annulus',p,Cs+d,-1.0)
            out.append(mid('annulus',dict(alpha=p),tf,1/Rg,ri,Q,after=lambda h,y,S,v:dict(R_b=abs(np.sum(h*S*(ro*ro-(ri+y)**2))/(ro*ro-ri*ri))*Rg)))
        print(f"annulus {p} Rg {Rg}: DU below/above C* {out[0]:.4f} / {out[1]:.4f}")
for beta,t in [(2.0,0.5),(-4.0,0.5),(0.5,1.0),(-0.4,1.0)]:
    out=[]
    for d in (-1e-9,1e-9):
        tf=lambda y:t-d+2*d*y+beta*y*(1-y)
        out.append(mid('couette_poiseuille',{},tf,1/900,after=lambda h,y,S,v:dict(Re_d=abs(v)*900,G=2*d/v**2,Re_q=abs(np.sum(h*S*(1-y)))*900)))
    print(f"body force Rg 900 beta {beta} t {t}: DU {out[0]:.4f} / {out[1]:.4f}")
G_.close()
