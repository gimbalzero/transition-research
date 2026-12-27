import numpy as np,sys
sys.path.insert(0,"/tmp/claude-0/s/114099247258/scratchpad/audit_wt/reports/turbmom_ops/push/memory-measured"); sys.dont_write_bytecode=True
from theory import Theory
D="/tmp/claude-0/s/114099247258/scratchpad/audit_wt/reports/turbmom_ops/push/memory-measured/"
a=np.load("gauss_64_1.npy"); print(a.shape,"draws,lags,(GL,QL,GE,QE,GLfix),bands"); m=a.mean(0); t=np.linspace(0,.72,21)
th=Theory(64,.0169); sp=np.load(D+"set1.npz")["spec"].astype(float).mean(0)[:th.K2+1]
K=21;r=np.arange(-K-1,K+2);q=(r[:,None,None]**2+r[None,:,None]**2+r[None,None]**2).ravel();cnt=np.bincount(q[q<=th.K2],minlength=th.K2+1); U=sp/np.maximum(cnt,1);U[0]=0
G=th.memory(U,np.linspace(0,.72,161))[:,::8]
rg=np.random.default_rng(0); L=lambda x:np.trapezoid(x/x[0],t)
for j,(lo,hi) in enumerate(((2.5,5),(5,8),(8,12.7))):
    o=(th.k>=lo)&(th.k<hi); g=(sp[o][:,None]*G[o]).sum(0)/sp[o].sum(); print("waves",lo,hi,"  lag"," ".join("%6.3f"%x for x in t[::2])); print("   theory   "," ".join("%6.3f"%x for x in g[::2]))
    for i,nm in enumerate(("answer mov","avg mov","answer fix","avg fix","ans unnudged")): print("   %-12s"%nm," ".join("%6.3f"%x for x in (m[:,i,j]/m[0,i,j])[::2]),"  area %.4f"%L(m[:,i,j]))
    for p,q_ in ((0,1),(2,3)):
        dd=[np.log(L(a[s][:,:,p,j].mean(0))/L(a[s][:,:,q_,j].mean(0))) for s in rg.integers(0,len(a),(1000,len(a)))]; print("   ln area ratio answer/avg %s: %+.3f +- %.3f"%(("moving","fixed")[p>0],np.log(L(m[:,p,j])/L(m[:,q_,j])),np.std(dd)))
z=np.load(D+"set1.npz")
for c,b in ((1,"2.5-5"),(2,"5-8"),(3,"8-12.7")): print("set1 for comparison",b,"ln area ratio moving %+.3f fixed %+.3f"%tuple(np.log(L(z[x].mean(0)[:,c])/L(z[y].mean(0)[:,c])) for x,y in (("GL","QL"),("GE","QE"))))
