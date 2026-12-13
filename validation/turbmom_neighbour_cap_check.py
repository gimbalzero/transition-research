import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import numpy as np
from turbmom.data import load_all
from turbmom import rans1d, principle
C=dict(principle.CONST); C['q']=0.352
P=load_all()
geom=lambda p: "channel" if p.geometry=="open_channel" else p.geometry
def mk(alpha):
    def f(yp, eta, S, ctx):
        g=ctx['geometry']; k=C
        t=np.maximum(ctx['tau'],1e-12); F=t**k['p']
        if g=='pipe': F=F*np.maximum(1-eta,1e-12)**k['q']
        # neighbour stress region: channel = other half (width delta); pipe = other side (width R); open channel / couette: none
        Wn = 1.0 if ctx.get('nb',g) in ('channel','pipe') else 0.0
        if Wn>0: F=np.maximum(F, np.minimum(1, alpha*Wn/(k['kappa']*np.maximum(eta,1e-9))))
        l=k['kappa']*yp*(1-np.exp(-yp*np.sqrt(t)/k['A']))*F
        return l**2*np.abs(S)
    return f
for p in P:
    ctxg=geom(p)
    e0=rans1d.compare(p, rans1d.solve(principle.closure(C), ctxg, p.Re_tau))
    f=mk(0.084)
    if p.geometry=='open_channel':
        g2=lambda yp,eta,S,ctx: mk(0.084)(yp,eta,S,{**ctx,'nb':'open'}); e1=rans1d.compare(p, rans1d.solve(g2, ctxg, p.Re_tau))
    else: e1=rans1d.compare(p, rans1d.solve(f, ctxg, p.Re_tau))
    print(f"{p.name:16s} base {100*e0['Cf_err']:+6.1f}% rms {e0['U_rms']:.2f} | nb-rule {100*e1['Cf_err']:+6.1f}% rms {e1['U_rms']:.2f}")
