# -uv+(y+) of the published smallest-width state (Yang, Willis & Hwang 2019, fig 4e, Re=30000), read by eye, +-0.03
import numpy as np
Y=np.array([0,5,10,15,20,25,30,35,38.]); G=np.array([0,.07,.40,.70,.81,.67,.37,.07,0])
g=lambda y: np.interp(y,Y,G,left=0,right=0)
# 1. stress share of finer and of larger copies at the peak height 20, ratio r
for r in [1.3,1.6,1.9,2.5,3]:
    fin=sum(g(20*r**n) for n in range(1,40)); lar=sum(g(20/r**n) for n in range(1,40))
    print(f"r={r}: finer copies {fin:.3f}  larger copies {lar:.3f}  needed 0.19")
# 2. copy ladder: total stress share, averaged over ln y, is int g dln y / ln r
yy=np.geomspace(0.5,38,20000); I=np.trapezoid(g(yy)/yy,yy); r=np.exp(I)
print(f"int g dln y={I:.3f} -> ratio for mean sum 1: r={r:.3f}")
ph=np.geomspace(20,20*r,400)
tot=np.array([sum(g(p*r**n) for n in range(-30,30)) for p in ph])
print(f"sum of copies over one period: min {tot.min():.3f} max {tot.max():.3f}")
# 3. form A slope by the height where the shear is read (constant stress: S+=1-g)
for y in [10,15,20,25,30]:
    print(f"read at y+={y}: f={g(y):.2f}  kappa=1/(y(1-f))={1/(y*(1-g(y))):.3f}")
for f in [.79,.81,.83]:
    print(f"peak f={f}: kappa(limit)={1/(20*(1-f)):.3f}  kappa(finite Re_tau 268, S=1-20/268-f)={1/(20*(1-20/267.9-f)):.3f}")
