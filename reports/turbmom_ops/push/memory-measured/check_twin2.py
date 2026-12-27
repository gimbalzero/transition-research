"""The trio reading in the moving frame against two true runs, in real turbulence. python check_twin2.py STATE.npz N nu dt
Base u and base +- h x nudge, each with its own particles from the same starting grid, stirring off, double precision; (F_C(+) - F_C(-)) / 2h against Trios.read, at lags to 0.24.
Line, fixed before the first run: rms error over the lags at most 2% of the rms of the difference, every class. Only the error is printed, no curve."""
import sys
import numpy as np
from trio import Trios
from box import Box
N, nu, dt = int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); b = Box(N, nu, np.float64); u = b.proj(np.load(sys.argv[1])["u"].astype(complex)); C = "LMES"; r = np.random.default_rng(5); every = int(round(0.024 / dt))
sg = [b.signs(r) for _ in C]; d = [b.signed(c, u, z) for c, z in zip(C, sg)]; h = [1e-3 * np.sqrt(b.energy(u) / b.energy(x)) for x in d]


def go(u, tang, read):
    p = Trios(b, len(tang)); o = []
    for i in range(10 * every + 1):
        if i % 2 == 0:
            p.advance(u, tang, 0 if i == 10 * every else 2 * dt)
            if i % every == 0: o.append(read(p))
        if i < 10 * every: u, tang = b.step(u, tang, dt, None)
    return np.array(o)


lin = go(u, d, lambda p: p.read(C, sg)); ok = 0
for i, c in enumerate(C):
    f = [go(u + s * h[i] * d[i], [0 * u], lambda p: b.reading(c, sg[i] * p.full(p.legs))) for s in (1, -1)]; fd = (f[0] - f[1]) / 2 / h[i]; e = np.sqrt(((lin[:, i] - fd)**2).mean() / (fd**2).mean()); ok += e < 2e-2
    print("class %s: reading against twins, relative error %.1e, limit 2e-2: %s" % (c, e, "pass" if e < 2e-2 else "FAIL"), flush=True)
print("all classes:", "pass" if ok == 4 else "FAIL")
