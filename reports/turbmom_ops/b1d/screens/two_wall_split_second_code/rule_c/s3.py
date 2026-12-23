from c import *
for Rg in (900,30000):
    print(f"Rg {Rg}: fixed mean gradient G=1 and body force, tau = t1 - y + beta y(1-y); wall stress through zero (offsets +-1e-9)")
    for beta,at in [(-1.2,'tau2'),(-1.5,'tau2'),(-3.0,'tau2'),(-6.0,'tau2'),(1.5,'tau1'),(3.0,'tau1')]:
        t20=0.0 if at=='tau2' else -1.0
        line=f"  beta {beta} {at}=0:"
        for r in ('C','V1'):
            a,b=(solve('gap',lin(t20+d+1,t20+d,beta),Rg,r) for d in (-1e-9,1e-9))
            xs=np.unique(t20+np.r_[-np.linspace(.01,.4,20),-np.logspace(-6,-2,5),np.logspace(-6,-2,5),np.linspace(.01,.4,20)])
            D=np.array([solve('gap',lin(x+1,x,beta),Rg,r)['DU'] for x in xs]); dd=np.diff(D)
            line+=f" {r} split {a['split']:.3f}->{b['split']:.3f} DU {a['DU']:.3f}->{b['DU']:.3f} ({100*(b['DU']-a['DU'])/abs(a['DU']):+.1f}%), down {int((dd<-1e-9*np.abs(D[:-1])).sum())} worst {dd.min():+.2f};"
        print(line)
print("both wall stresses 1e-6*(a,b) with body force beta y(1-y), Rg 900")
for beta in (2.0,-2.0):
    for a,b in [(1,1),(1,3),(1,1000),(1000,1),(1,-1)]:
        o={r:solve('gap',lin(a*1e-6,b*1e-6,beta),900,r) for r in ('C','V1')}
        print(f"  beta {beta:+} ({a},{b}): C split {o['C']['split']:.3f} DU {o['C']['DU']:.3f}; V1 split {o['V1']['split']:.3f} DU {o['V1']['DU']:.3f}")
G_.close()
