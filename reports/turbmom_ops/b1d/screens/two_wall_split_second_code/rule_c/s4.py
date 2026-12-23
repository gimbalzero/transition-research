from c import *
for Rg in (900,30000):
    print(f"Rg {Rg}: same-sign walls, G=1, scan tau2 from 1e-6 to 30: folds and reversed zone")
    xs=np.logspace(-6,1.5,121)
    for beta in (-1.5,-3.0,-6.0,-12.0,1.5,6.0):
        line=f"  beta {beta:+}:"
        for r in ('C','V1'):
            D=np.array([solve('gap',lin(x+1,x,beta),Rg,r)['DU'] for x in xs]); dd=np.diff(D); i=np.where(dd<-1e-9*np.abs(D[:-1]))[0]
            line+=f" {r}: down {len(i)}"+(f" (tau2 {xs[i[0]]:.2g}..{xs[i[-1]+1]:.2g}, fall {sum(dd[i]):+.2f})" if len(i) else "")+f", DU {D[0]:.2f}->{D[-1]:.2f};"
        print(line)
G_.close()
