import numpy as np
a=np.load("gauss_96_2.npy"); print(a.shape); m=a.mean(0); t=np.linspace(0,.72,21); L=lambda x:np.trapezoid(x/x[0],t); rg=np.random.default_rng(0)
for j,b in enumerate(("5-8","8-12.7","12.7-16","16-23.5")):
    for p,q,n in ((0,1,"moving"),(2,3,"fixed")):
        dd=[np.log(L(a[s][:,:,p,j].mean(0))/L(a[s][:,:,q,j].mean(0))) for s in rg.integers(0,len(a),(1000,len(a)))]
        print(b,n,"ln area ratio %+.3f +- %.3f"%(np.log(L(m[:,p,j])/L(m[:,q,j])),np.std(dd)),"| ans"," ".join("%.3f"%x for x in (m[:,p,j]/m[0,p,j])[::2]),"| avg"," ".join("%.3f"%x for x in (m[:,q,j]/m[0,q,j])[::2]))
z=np.load("/tmp/claude-0/s/114099247258/scratchpad/audit_wt/reports/turbmom_ops/push/memory-measured/set1.npz"); print("set1 16-23.5 moving %+.3f fixed %+.3f"%tuple(np.log(L(z[x].mean(0)[:,5])/L(z[y].mean(0)[:,5])) for x,y in (("GL","QL"),("GE","QE"))))
