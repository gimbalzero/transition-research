from lena import *
for Rg,DU in [(900,30.),(900,40.5996484195),(7000,50.),(900,25.),(900,35.)]:
    for rule in ('V1','Btol','B'):
        r=fv(800,1/Rg,0.0,DU,rule=rule,iters=4000 if rule!='B' else 1500)
        print(f"Rg {Rg} dU {DU:.4g} {rule:5s}: tau {r['t1']:.6f} share {r['share']:.4f} res {r['res']:.0e} it {r['it']}")
G_.close()
