from lib import *
def bal(n,d,uv,S=None):
    y=d['y'];Re=d['Re'];S=d['S'] if S is None else S
    r=S+uv-(1-y/Re); k=(y<0.98*Re)
    print(f"{n:10s} max|S+uv-tau|={np.abs(r[k]).max():.4f} rms={np.sqrt(np.mean(r[k]**2)):.4f}")
for n,d in [('ch5200',lm(5200))]+[(f'pipe{n}',pipe(n)) for n in (180,360,550,1000)]:
    bal(n,d,d['uv']); Re=d['Re']
    I=np.trapezoid(d['S']*(1-d['y']/Re)**(2 if d['geo']=='pipe' else 1),d['y'])
    print(f"   Re_tau {Re:.2f}  Ub two ways ratio-1 {ub_data(d)/I-1:+.5f}  Re_b {reb(d['geo'],Re,ub_data(d)):.0f}")
for wl in ('WL6','WL7'):
    d=kasagi(wl); bal(wl,d,d['uv']); print('   S(column)-grad(U) max', float(np.abs(d['S']-d['Sg']).max().round(4)), 'Prod/S vs -uv max', float(np.abs(d['Pk']/np.maximum(d['S'],1e-9)-d['uv'])[d['y']<0.9*d['Re']].max().round(4)))
    print(f"   Ub(integral)/Ub(Re_m header)-1 = {ub_data(d)/(d['Rem']/2/d['Re'])-1:+.5f}; dU+/dy+ at wall {d['S'][0]:.3f}; y_end/Re {d['y'][-1]/d['Re']:.4f}")
