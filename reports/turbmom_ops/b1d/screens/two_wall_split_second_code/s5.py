from lena import *
print("code B (field solver) vs code A; Delta U imposed, compare wall stress tau1 and U_b")
for Rg,t2 in [(900,0.0005),(900,0.05),(900,1.0),(900,-0.3),(7000,0.05),(7000,-2.0)]:
    nu=1/Rg
    y,w,S,own,DU,Ub=plane_solve(lambda y:t2+1-y,t2+1,t2,nu,1.0,'B')
    for n in (400,800,1600,3200):
        r=fv(n,nu,1.0,DU)
        print(f" Rg {Rg} t2 {t2}: n {n} tau1 err {r['t1']/(t2+1)-1:+.1e} Ub err {r['Ub']/Ub-1:+.1e} share {r['share']:.4f} (A {np.sum(w*(own==0)):.4f}) res {r['res']:.0e}")
print("one cell moved across the split (n=400, 1600)")
def fl(sign):
    def f(yf,own,t1,t2):
        own=own.copy(); i=np.where(np.diff(own)!=0)[0]
        if len(i): 
            j=i[0]; 
            if sign>0: own[j+1]=own[j]
            else: own[j]=own[j+1]
        return own
    return f
for Rg,t2 in [(900,0.05),(900,0.0005),(7000,0.01)]:
    nu=1/Rg; DU=gap(t2,Rg)
    for n in (400,1600):
        b=fv(n,nu,1.0,DU)
        for sg in (1,-1):
            r=fv(n,nu,1.0,DU,flip=fl(sg))
            print(f" Rg {Rg} t2 {t2} n {n} move {sg:+d}: dtau1/tau1 {r['t1']/b['t1']-1:+.1e} dUb/Ub {r['Ub']/b['Ub']-1:+.1e}")
print("Couette in the field solver, G=0, literal rule")
for Rg,DUs in [(900,30.),(900,40.5996484195),(7000,50.),(900,25.),(900,35.)]:
    nu=1/Rg
    for n in (400,800,1600):
        r=fv(n,nu,0.0,DUs)
        print(f" Rg {Rg} dU {DUs:.4g} n {n}: tau1 {r['t1']:.6f} tau2 {r['t2']:.6f} wall1 share {r['share']:.4f} res {r['res']:.0e} it {r['it']}")
    t=r['t1']
    y,w,S,own,DU,_=plane_solve(lambda y:np.full_like(y,1.0),1.0,1.0,nu,0.0,'V1')
G_.close()
