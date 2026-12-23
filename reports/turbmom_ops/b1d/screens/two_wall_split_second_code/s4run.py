from s4 import *
print("step 4: pressure driven, form B vs V1")
for kind,p in [('annulus',0.1),('annulus',0.5),('annulus',0.9),('curved',3.0),('curved',8.0),('curved',30.0)]:
    for Rg in (900,30000):
        CB,b=pressure(kind,p,Rg,'B'); CV,v=pressure(kind,p,Rg,'V1')
        ri=curv(kind,p,0,1)[0]
        z=np.sqrt(2*CB)-ri if kind=='annulus' else np.sqrt(-2*CB)-ri
        print(f" {kind} {p} Rg {Rg}: tau_s={taus(b['t1'],b['t2'])!r}; zero of stress {z:.8f}; split B {b['split'][0] if b['split'] else None:.8f}; Ub B/V1-1 {b['Ub']/v['Ub']-1:+.1e}; CB-CV {CB-CV:+.1e}; t1,t2 {b['t1']:.4f},{b['t2']:.4f}")
G_.close()
