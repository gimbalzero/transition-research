from s4 import *
print("Couette field solver, small G, literal B (n=800)")
for G in (1e-3,1e-6,1e-10,-1e-10):
    rb=fv(800,1/900,G,30.0,iters=1500); rv=fv(800,1/900,G,30.0,rule='V1')
    print(f" G {G:g}: B tau1 {rb['t1']:.6f} share {rb['share']:.4f} res {rb['res']:.0e}; V1 tau1 {rv['t1']:.6f}")
print("body-force gap: tau(y)=t1+(t2-t1)y+beta*y(1-y); beta!=0 is force antisymmetric about mid-gap (heated vertical slot)")
for Rg in (900,7000):
    nu=1/Rg
    for beta,t in [(2.0,0.5),(-4.0,0.5),(0.5,1.0),(-0.4,1.0)]:
        def run(d,rule):
            t1,t2=t-d,t+d
            tf=lambda y:t1+(t2-t1)*y+beta*y*(1-y)
            y,w,S,own,DU,Ub=plane_solve(tf,t1,t2,nu,t1-t2,rule)
            Um=float(np.sum(w[y<0.5]*S[y<0.5]))
            return DU, Um-DU/2, float(np.sum(w*(own==0)))
        for rule in ('B','V1'):
            out=[run(d,rule) for d in (-1e-9,0.0,1e-9)]
            print(f" Rg {Rg} beta {beta} t {t} {rule}: "+"; ".join(f"d={d:+.0e}: DU {o[0]:.4f} midU-mean {o[1]:+.4f} share1 {o[2]:.3f}" for d,o in zip((-1e-9,0,1e-9),out)))
print("moving-wall annulus, pressure gradient against motion (tau=C/r+r/2), through equal wall stresses C*=ri*ro/2")
for p in (0.1,0.5):
    for Rg in (900,7000):
        ri,ro,_=curv('annulus',p,0,-1.0); Cs=ri*ro/2
        for rule in ('B','V1'):
            v=[solve('annulus',p,Cs+d,-1.0,Rg,rule)['val'] for d in (-1e-9,1e-9)]
            xs=Cs+np.linspace(-0.5,0.5,81)*abs(Cs)*1.0
            D=np.array([solve('annulus',p,x,-1.0,Rg,rule)['val'] for x in xs])
            print(f" alpha {p} Rg {Rg} {rule}: DU just below/above C*: {v[0]:.4f} / {v[1]:.4f} (jump {v[1]-v[0]:+.3f}, {100*(v[1]-v[0])/v[0]:+.1f}%); downward steps in scan {int((np.diff(D)<0).sum())}, largest down {np.diff(D).min():.3f}")
G_.close()
