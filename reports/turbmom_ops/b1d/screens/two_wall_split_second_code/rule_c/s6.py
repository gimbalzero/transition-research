from c import *
def mid(t1,t2,beta,Rg,rule,n=8000):
    """second code: plain midpoint sum, S by bisection"""
    nu=1/Rg; tf=lin(t1,t2,beta); tm=float(np.max(np.abs(tf(np.linspace(0,1,201)))))
    with G_.solve('couette_poiseuille',Re_tau=np.sqrt(tm)/nu) as s:
        x=np.linspace(-1,1,n+1); y=(1+np.tanh(2.8*x)/np.tanh(2.8))/2; h=np.diff(y); ym=(y[1:]+y[:-1])/2; t=tf(ym)
        sp=split(t1,t2,roots(tf,0.0),rule)
        l=length(ym,t,(ym>sp).astype(int),nu,t1,t2)
        lo=np.zeros(n); hi=np.abs(t)/nu
        for _ in range(60):
            m=(lo+hi)/2; big=(nu+l*l*m)*m>np.abs(t); hi=np.where(big,m,hi); lo=np.where(big,lo,m)
        S=np.sign(t)*lo; D=float(np.sum(h*S)); Ub=float(np.sum(h*S*(1-ym)))
        s.result(Re_d=abs(D)/nu,G=abs(t1-t2)/D**2,Re_q=abs(Ub)/nu)
    return D
print("second code on the folds (Rg 900, G=1)")
for beta,pts in ((-6.0,(0.003,0.0065,0.02,0.042,0.08)),(-12.0,(0.001,0.0024,0.02,0.056,0.1))):
    print(f"  beta {beta}:",", ".join(f"tau2 {x}: {mid(x+1,x,beta,900,'C'):.3f}" for x in pts))
print("second code, both walls 1e-6*(a,b), beta 2:",[round(mid(a*1e-6,b*1e-6,2.0,900,'C'),3) for a,b in ((1,1),(1,3),(1,1000))])
print("second code, beta -6 across tau2=0:",[round(mid(1+d,d,-6.0,900,r),3) for r in ('C','V1') for d in (-1e-9,1e-9)])
DU=solve('gap',lin(1.05,0.05,-6.0),900,'C')['DU']
print("field solver beta -6 tau2 .05 fine grids:",[f"{fv(n,900,'C',DU,1.0,body=lambda y:-6*y*(1-y))['t1']/1.05-1:+.1e}" for n in (1600,3200)])
G_.close()
