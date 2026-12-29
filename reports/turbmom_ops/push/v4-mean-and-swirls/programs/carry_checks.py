"""Checks of carry.py. No physics is printed: only whether the balance closes.  python carry_checks.py"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from copies import Box; from carry import terms, tables, TERMS
rng = np.random.default_rng(7)
for xm in (False, True):
    s = Box(24, .053333, xmean=xm); u = s.random(rng, 1, 1.); u[0] += s.F
    for _ in range(50): u = s.advance(u, .04)
    f, S = terms(s, u[0]); f = f[:12]; tot = f.sum((1, 2, 3)); sc = abs(tot).max(); keep = [i for i, n in enumerate(TERMS) if not (xm and n.startswith("ww>w"))]
    v = s.phys(u[0]); y = 2*np.pi*np.arange(24)/24; c = np.cos(y)[None, :, None]
    print("restricted" if xm else "full")
    print("  1 S against the mean in space            %.1e" % abs(S + 2*(v[0]*v[1]*c).mean()))
    g = s.phys(s.rhs(u)[0] - s.nu*s.k2*u[0]); d = -2*((v[0]*g[1] + v[1]*g[0])*c).mean()
    print("  2 sum of terms against the solver's rate %.1e" % (abs(tot[keep].sum() - d)/sc))
    e = 1e-3; h = lambda x: terms(s, x[0])[1]; a = u
    for e in (2e-2, 1e-2): 
        p = s.step(u, e); q = s.step(p, e); mid = terms(s, p[0])[0].sum((1, 2, 3))[keep].sum()
        print("  3 against the change in time, step %.2f   %.1e" % (e, abs((h(q) - h(u))/(2*e) - mid)/sc))
    k, kh, *_ = tables(s, u[0]); k, kh = k[:12], kh[:12]; print("  4 tables add up                          %.1e %.1e" % (abs(k.sum(1) - tot).max()/sc, abs(kh.sum(1) - tot).max()/sc))
# 5 production by a second route: -v db/dy in space, cos y weight, on fields that need no cut
s = Box(24, .05); u = s.random(rng, 1, 1.)[0]; u = u*(abs(s.k[1]) <= 2); f, _ = terms(s, u)
v = s.phys(u); b = v[0].mean((0, 2), keepdims=True); ky = np.fft.fftfreq(24, 1/24)[None, :, None]; db = np.fft.ifft(1j*ky*np.fft.fft(b, axis=1), axis=1).real
print("5 production, second route %.1e ; carrying by b (no cut) %.1e" % (abs(f[0].sum() - 2*(v[1]**2*db*c).mean()), abs(f[1].sum())))
# 6 the pressure's transport, 2 <p sin y w_x>, from a pressure solved for in space by separate transforms; with redistribution it must give the whole
f, _ = terms(s, u); w = v - v.mean(1, keepdims=True); k = [np.fft.fftfreq(24, 1/24).reshape(q) for q in ((-1,1,1), (1,-1,1), (1,1,-1))]; k2 = k[0]**2 + k[1]**2 + k[2]**2; k2[0,0,0] = 1
for name, cut in (("small field, no cut", 2),):
    uu = u*((abs(s.k) <= 2).all(0)); f, _ = terms(s, uu); v = s.phys(uu); w = v - v.mean(1, keepdims=True)
    p = np.fft.ifftn(-sum(k[i]*k[j]*np.fft.fftn(w[i]*w[j]) for i in range(3) for j in range(3))/k2).real; p -= p.mean(0, keepdims=True); sy = np.sin(y)[None, :, None]
    print("6 redistribution + transport against the whole, %s: %.1e of %.1e" % (name, abs(f[12].sum() + 2*(p*sy*w[0]).mean() - f[10].sum()), abs(f[10].sum())))
    print("7 'handing on' into waves is 2 <sin y w_x w_y^2>: %.1e of %.1e" % (abs(f[9].sum() - 2*(sy*w[0]*w[1]**2).mean()), abs(f[9].sum())))
