from c import *
print("1a Couette round-off, code A")
rng=np.random.default_rng(2)
worst=0; sw=0
for x in rng.uniform(0.85,1.02,40):
    b=solve('gap',lin(x,x),900,'C'); v=solve('gap',lin(x,x),900,'V1'); worst=max(worst,abs(b['DU']/v['DU']-1)); sw=max(sw,abs(b['split']-.5))
for g in (1e-6,1e-12,1e-15,-1e-15,2.2e-16,-1.1e-16):
    b=solve('gap',lin(1.0,1.0-g),7000,'C'); v=solve('gap',lin(1.,1.),7000,'V1'); worst=max(worst,abs(b['DU']/v['DU']-1)) if abs(g)<1e-9 else worst
print(f"  worst |C/V1-1| {worst:.1e}, |split-.5| {sw:.1e}")
print("1b Couette field solver")
for Rg,DU in ((900,30.),(900,40.6),(7000,50.)):
    for n in (800,1600):
        c=fv(n,Rg,'C',DU,0.0); v=fv(n,Rg,'V1',DU,0.0)
        print(f"  Rg {Rg} DU {DU} n {n}: tau C/V1-1 {c['t1']/v['t1']-1:+.1e} split {c['sp']:.12f} res {c['res']:.0e}")
print("1c body force, nearly equal walls (d=+-1e-9, 0)")
for beta,t in [(2.0,0.5),(-4.0,0.5),(0.5,1.0),(-0.4,1.0)]:
    for Rg in (900,):
        o=[solve('gap',lin(t-d,t+d,beta),Rg,'C') for d in (-1e-9,0,1e-9)]; v=solve('gap',lin(t,t,beta),Rg,'V1')
        print(f"  beta {beta} t {t}: DU {o[0]['DU']:.6f} {o[1]['DU']:.6f} {o[2]['DU']:.6f}; V1 {v['DU']:.6f}; midU-mean {o[0]['Um']:+.1e} {o[2]['Um']:+.1e}")
print("1d moving-wall annulus, gradient against motion, through equal stresses")
for p in (0.1,0.5):
    ri=p/(1-p); Cs=ri*(ri+1)/2
    for Rg in (900,7000):
        o={r:[solve('annulus',ann(p,Cs+d,-1.0),Rg,r,p)['DU'] for d in (-1e-9,0,1e-9)] for r in ('C','V1')}
        xs=np.unique(np.concatenate([Cs*np.linspace(.3,2.5,111),Cs*(1+np.r_[-np.logspace(-7,-2,11),0,np.logspace(-7,-2,11)])]))
        res={}
        for r in ('C','V1'):
            D=np.array([solve('annulus',ann(p,x,-1.0),Rg,r,p)['DU'] for x in xs]); dd=np.diff(D)/D[:-1]
            res[r]=(int((dd<-1e-9).sum()),float(dd.min()))
        print(f"  alpha {p} Rg {Rg}: C {o['C'][0]:.5f} {o['C'][1]:.5f} {o['C'][2]:.5f} | V1 {o['V1'][0]:.5f} {o['V1'][2]:.5f}; downward steps (min rel) C {res['C']} V1 {res['V1']}")
G_.close()
