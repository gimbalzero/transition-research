from c import *
print("coarse grids, field solver vs quadrature: relative error of tau1; DU imposed")
for Rg in (900,7000):
    for t2,beta in [(0.05,0.0),(0.01,0.0),(0.05,-6.0),(0.01,-3.0),(1.0,-3.0)]:
        for r in ('C','V1'):
            DU=solve('gap',lin(t2+1,t2,beta),Rg,r)['DU']
            out=[]
            for n in (50,100,200,800):
                q=fv(n,Rg,r,DU,1.0,body=lambda y,b=beta:b*y*(1-y),iters=1500)
                out.append(f"n{n} {q['t1']/(t2+1)-1:+.1e}"+("!" if q['res']>1e-6 else ""))
            print(f"  Rg {Rg} tau2 {t2} beta {beta:+} {r}: "+" ".join(out))
G_.close()
