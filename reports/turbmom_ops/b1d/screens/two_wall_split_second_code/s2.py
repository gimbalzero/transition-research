from lena import *
print("floating tie: tau_s==tau for equal stresses, random failures:",sum(taus(x,x)!=x for x in np.random.default_rng(1).uniform(-10,10,200000)))
print("-- Couette, H=1, tau=1, code A")
for nu in [1/900.,1/7000.,1/60000.]:
    Rg=1/nu
    v1=gap(1.0,Rg,'V1',G=0.0); b=gap(1.0,Rg,'B',G=0.0)
    print(f"Rg {Rg:g} Re_c {abs(v1)/4/nu:.1f}: V1 {v1:.10f} B {b:.10f} rel {b/v1-1:.1e}")
    for G in [1e-2,1e-4,1e-8,1e-12,1e-15,4e-16,2.2e-16,1.1e-16,1e-18]:
        out=[]
        for g in (G,-G):
            t2=1.0-g  # keep t1=1
            y,w,S,own,DU,_=plane_solve(lambda y:1.0-g*y,1.0,t2,nu,g,'B')
            frac=np.sum(w*(own==0))
            wrong=np.sum(w*((own==1)&(y<0.45)))+np.sum(w*((own==0)&(y>0.55)))
            out.append(f"{g:+.1e}: DU/V1-1 {DU/v1-1:+.2e} wall1 share {frac:.4f} misowned {wrong:.3f}")
        print("  "," | ".join(out))
G_.close()
