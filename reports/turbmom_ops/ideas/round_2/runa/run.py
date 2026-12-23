import sys, json
sys.dont_write_bytecode = True
import os; W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
from lib import *
which = sys.argv[1]
r = Run(which, W)
fl = {n: iwa(n) for n in (6, 7, 8, 9, 10)}
out = {'const': {}, 'res': {}}
ub5 = ub(T)
if which == 'wrong':
    a = r.fit(v1, 23, 29); b = r.fit(cardR, 23, 29)
    laws = {'V1': v1(AV), 'V1f': v1(a), 'R': cardR(b)}; out['const'] = {'V1': AV, 'V1f': a, 'R': b}
elif which == 'flat':
    c1 = r.fit(N1, 0.9, 1.15); c2 = 1.15; A3 = r.fit(N3, 23, 29)
    laws = {'N1': N1(1.0), 'N1f': N1(c1), 'N2': N2(1.0), 'N2f': N2(c2), 'N3f': N3(A3)}; out['const'] = {'N1': 1, 'N1f': c1, 'N2': 1.0, 'N2f': c2, 'N3f': A3}
elif which == 'pub':
    A4 = r.fit(M, 20, 32); laws = {'M26': M(26.0), 'Mf': M(A4)}; out['const'] = {'M26': 26.0, 'Mf': A4}
elif which == 'sound':
    laws = {'S1': (lambda d: own(d)), 'S2+': (lambda d: own(d, Sfac=np.exp(0.017))), 'S2-': (lambda d: own(d, Sfac=np.exp(-0.017))),
            'F+': (lambda d: own(d, eps=0.05)), 'F-': (lambda d: own(d, eps=-0.05))}
elif which == 'ref':
    laws = {}
    for tag, make in (('V1f', v1), ('R', cardR)):
        for dd in (-0.0126, -0.0025, 0.0025, 0.0126):
            k = f'{tag}{100*dd:+.2f}'
            c = r.fit(make, 22, 30, target=ub5*(1+dd)); laws[k] = make(c); out['const'][k] = c
print('constants', out['const'], flush=True)
for name, law in laws.items():
    get = law if callable(law) and not isinstance(law, Law) else (lambda d, law=law: law)
    l5 = get(T)
    f5 = r.friction(l5, T)
    Gm5 = [r.G(l5, Re5, Re5*ub5, m, k) - Gdata(T) for m, k in (('A', 1), ('B', 2))]
    out['res'][f'{name}|5186'] = [f5, Gm5]
    print(f'{name:9s}  5186  err {f5:+.3f}%   G-Gdata {Gm5[0]:+.3f} {Gm5[1]:+.3f}', flush=True)
    for n, d in fl.items():
        law_d = get(d)
        fr = [r.friction(law_d, d, m, k) for m, k in (('A', 1), ('B', 1))]
        w7 = [r.G(law_d, d['Re'], d['Re']*ub(d), m, k) - Gdata(d) - Gm5[i] for i, (m, k) in enumerate((('A', 1), ('B', 2)))]
        out['res'][f'{name}|{d["Re"]:.0f}'] = [fr, w7]
        print(f'{name:9s} {d["Re"]:5.0f}  err {fr[0]:+.3f} {fr[1]:+.3f}%   W7 miss {w7[0]:+.3f} {w7[1]:+.3f}', flush=True)
r.g.close()
json.dump(out, open(f'{W}/res_{which}.json', 'w'), indent=1, default=float)
