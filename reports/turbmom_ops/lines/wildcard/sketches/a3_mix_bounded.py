"""Audition 3, mixing layer (screen-grade). Spatial mixing layer U1 = 1, U2 = r in similarity form eta = y/x
(dividing streamline at eta = 0, as sigma.mixing_layer_kl), nu_t = nu0 (1 - r) F(e), e = 2|eta| (thin-layer form of
2|dU/dx|/|dU/dy| for U = U(y/x)). nu0 set per r so that S = 0.085 at a = 0 (the base mapping between jets and
mixing layer is not fixed by this sketch); then a is switched on with nu0 unchanged.  Reports S(a)/S(0) per r."""
import numpy as np
from turbmom.sigma import upwind, diff_coeffs, tri


def mix(r, nu0, a, n=801, iters=60000, tol=1e-10):
    L = 1.2 * (1 - r) / (1 + r) + 0.05
    eta = np.linspace(-L, L, n); h = eta[1] - eta[0]; i0 = n // 2; m = np.ones(n)
    u = r + (1 - r) * 0.5 * (1 + np.tanh(eta / (0.1 * L)))
    ee = 2 * np.abs(eta); N = nu0 * (1 - r) / (1 + a * ee / np.sqrt(1 + ee * ee))
    for it in range(iters):
        F = np.concatenate([[0.0], np.cumsum(0.5 * (u[1:] + u[:-1]) * h)]); F -= F[i0]
        dt = 0.5 * h * h / N.max()
        cw, ce = upwind(-F, eta); aw, ae = diff_coeffs(eta, m, N)
        di = 1 / dt + aw + ae + cw + ce; lo = -(aw + cw); up = -(ae + ce); rhs = u / dt
        di[0], up[0], rhs[0] = 1, 0, r; di[-1], lo[-1], rhs[-1] = 1, 0, 1
        un = tri(lo, di, up, rhs); ch = np.max(np.abs(un - u)) / dt; u = un
        if ch < tol:
            break
    g = (u - r) / (1 - r)
    return 0.5 * (1 + r) / (1 - r) * (np.interp(0.9, g, eta) - np.interp(0.1, g, eta))


for r in (0.0, 0.6, 0.9):
    lo, hi = 1e-5, 1e-1
    for _ in range(40):
        mid = np.sqrt(lo * hi)
        lo, hi = (mid, hi) if mix(r, mid, 0) < 0.085 else (lo, mid)
    nu0 = np.sqrt(lo * hi)
    out = [f"a {a:g}: S {mix(r, nu0, a):.4f}" for a in (0, 4, 8, 12, 16)]
    print(f"r {r:.1f} nu0 {nu0:.3e}  " + "  ".join(out), flush=True)
