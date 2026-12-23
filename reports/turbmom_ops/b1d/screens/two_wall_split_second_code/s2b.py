from lena import *
r=np.random.default_rng(2).uniform(0.5,2,5000)
bad=[x for x in r if taus(x,x)!=x]; print("fraction of tau in [0.5,2] with computed tau_s != tau:",len(bad)/5000)
for Rg in (900.,7000.):
    nu=1/Rg
    for x in bad[:2]:
        out={}
        for rule in ('V1','B'):
            y,w,S,own,out[rule],_=plane_solve(lambda y:np.full_like(y,x),x,x,nu,0.0,rule)
            sh=np.sum(w*(own==0))
        print(f"Rg {Rg:g} tau={float(x)!r} tau_s-tau={taus(x,x)-x:+.1e}: B wall1 share {sh:.4f}, DU_B/DU_V1-1 {out['B']/out['V1']-1:+.4f}")
G_.close()
