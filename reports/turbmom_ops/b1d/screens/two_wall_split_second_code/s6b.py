from s4 import *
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
