"""The reference of ../k4.py tested by itself (longer() taken away for the energy sum, which the wall cut breaks on purpose).
(a) energy: the exchange summed over all wave vectors must vanish (round field: int 4 pi k^2 dk of gain + loss Q).  (b) its step: finer points.  (c) its range in |P|."""
import sys, inspect, numpy as np
sys.path.insert(0, __file__.rsplit("/", 2)[0]); sys.path.insert(0, __file__.rsplit("/reports/", 1)[0] + "/src")
import k4
Kd = 6.0
src = inspect.getsource(k4.round_program)
wide = src.replace("np.log(0.05), np.log(12 * Kd), 6", "np.log(0.01), np.log(20 * Kd), 9").replace("def round_program", "def round_wide")
assert wide != src
exec(wide, k4.__dict__)
# (c) and (b) at the waves of K4
for ky in (8.04, 16.07, 16.84):
    for r in (0.0, 1.0):
        a = k4.round_program(ky, r * ky, Kd, 54, 20)
        for name, b in (("72/28 points", k4.round_program(ky, r * ky, Kd, 72, 28)), ("|P| from 0.01 to 20 Kd, 54/20", k4.round_wide(ky, r * ky, Kd, 54, 20))):
            print(f"ky {ky:6.2f} vertical/k {r}: {name}: gain {abs(b[0]/a[0]-1):.1e} loss {abs(b[1]/a[1]-1):.1e} h {abs(b[2]/a[2]-1):.1e}", flush=True)
# (a)
keep = k4.longer
k4.longer = lambda p: 1 + 0 * p
for n, na, m, top in ((30, 12, 40, 80), (40, 16, 56, 100)):
    x, w = np.polynomial.legendre.leggauss(m)
    l0, l1 = np.log(0.02), np.log(top)
    K = np.exp((l0 + l1) / 2 + (l1 - l0) / 2 * x)
    W = w * (l1 - l0) / 2 * K**3 * k4.g(K)                             # the wave's own memory, the third leg of the trio
    v = np.array([k4.round_wide(k, 0.0, Kd, n, na)[:2] for k in K])
    gain, loss = W @ v[:, 0], W @ (v[:, 1] * k4.spectrum(K, Kd))
    print(f"energy sum, points {n}/{na}, {m} wave numbers to {top}: gain {gain:.6e}  loss {loss:.6e}  left over / gain {(gain + loss)/gain:+.1e}", flush=True)
