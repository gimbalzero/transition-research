from lena import *
def rg(t2,Rg,rule='B'): return gap(t2,Rg,rule)
for Rg in (900.,7000.,60000.):
    print(f"Rg {Rg:g}")
    for d in (1e-3,1e-6,1e-9,1e-12):
        m,p=rg(-d,Rg),rg(d,Rg); v=(rg(-d,Rg,'V1'),rg(d,Rg,'V1'))
        print(f"  d={d:g}: B below {m:.8f} above {p:.8f} diff {p-m:.2e} rel {(p-m)/m:.1e}; V1 {v[0]:.4f} {v[1]:.4f}")
    z=rg(0.0,Rg); print(f"  at 0: {z:.8f}; one-sided slopes at 1e-7: {(z-rg(-1e-7,Rg))/1e-7:.3f} {(rg(1e-7,Rg)-z)/1e-7:.3f}")
    # monotonic scan
    pos=np.concatenate([np.logspace(-12,6,181)])
    xs=[]
    for c in (0.0,-0.5,-1.0):
        xs+=list(c+pos[pos<10])+list(c-pos[pos<10])+[c]
    xs+=list(pos)+list(-1-pos)+list(np.linspace(-3,2,1001))
    xs=np.unique(np.array(xs))
    D=np.array([rg(x,Rg) for x in xs]); dD=np.diff(D); 
    i=np.argmin(dD)
    rel=dD/np.maximum(np.abs(D[:-1]),1)
    print(f"  {len(xs)} points tau2 in [{xs[0]:.2g},{xs[-1]:.2g}]: smallest step {dD[i]:.3e} at tau2={float(xs[i]):.6g}; most negative relative step {rel.min():.1e}; steps< -1e-10 rel: {(rel<-1e-10).sum()}")
    big=np.argmax(dD); print(f"  largest step {dD[big]:.3f} at tau2 {float(xs[big]):.4g} (dx {xs[big+1]-xs[big]:.2g})")
    # symmetry tau1<->tau2
    for x in (0.3,3.0,1e3):
        print(f"  antisym DU(x)+DU(-1-x), x={x:g}: {rg(x,Rg)+rg(-1-x,Rg):.1e}")
for Rg in (900.,60000.):
    xs=np.linspace(-0.53,-0.47,601); D=np.array([rg(x,Rg) for x in xs]); dD=np.diff(D)
    bad=np.where(dD<0)[0]
    print("fine scan about tau2=-0.5, Rg",Rg,"downward steps",len(bad),[(round(float(xs[i]),5),float(dD[i]),float(D[i]),float(D[i+1])) for i in bad[:4]],"DU(-.51,-.5,-.49)",rg(-.51,Rg),rg(-.5,Rg),rg(-.49,Rg))
G_.close()
