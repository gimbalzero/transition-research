"""DERIV_LRA_T 9.4(i) on UniformLog (judge R2): exact triad conservation of the A6 triad operators with the
W-orthogonal smooth projector, for triads of every scale ratio the uncut closure uses (|p|/|k| from 1/1000 to 1000),
with fields zero below xi_min and above xi_max (below = "zero").  Each triad (k, p, q) is evaluated in its three
frames on the common physical grid (the k = 1 grid); the sum of the three energy changes must vanish.
Also: the Dirichlet angular interpolation of R (field.py) can have negative weights (judge finding 4a); the script
reports the smallest weighted eigenvalue of interpolated test tables at off-table angles.  Blind: no kappa."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.transfer import triad_ops, dmats
from lra_t.assemble import smooth_projector



def setgrid(nn):
    global n, g, Wd, s
    n = nn; g = UniformLog(n, 0.01, 30.0); g.below = "zero"; Wd = np.tile(g.w, 3); s = g.s


def field(m):
    """A test field with the log-layer shape: r(|m| y) for a fixed Gaussian-in-s kernel, R_m = |m|^-2 r(|m| y)."""
    a = np.hypot(*m); E = np.kron(np.eye(3), g.interp_matrix(a * g.xi))      # rows: values at |m| y
    xi = g.xi; f = xi / (1 + xi) ** 2 * np.exp(-xi / 10)
    K = np.sqrt(f)[:, None] * np.exp(-(s[:, None] - s[None, :]) ** 2 / (2 * 0.36)) * np.sqrt(f)[None, :]
    P = smooth_projector(g, m, None, weighted=True)
    R = P @ (E @ np.kron(np.eye(3), K) @ E.T) @ P.conj().T / a ** 2
    return dict(P=P, R=0.5 * (R + R.conj().T), D=dmats(g.D, m))


neg = lambda m: (-m[0], -m[1])
k = (1.0, 0.0)
print("Gate (set before the n = 48 run): the residual is discretisation error, not a defect of the closure, if for the")
print("local triads (|p| from 0.1 to 10) the worst relative residual falls by at least 2x from n = 32 to n = 48 and is")
print("below 1e-2 at n = 48.  Exact (round-off) conservation is not expected: the 6th-order differences with trapezoid")
print("weights are not summation-by-parts, so the integration by parts behind the identity holds only to discretisation order (observed about 2).")
res = {}
for nn in (32, 48):
    setgrid(nn); worst = 0.0
    print(f"n = {nn}: relative residual |sum| / sum |parts| per triad")
    for rho in (1e-3, 1e-2, 0.1, 0.5, 1.0, 2.0, 10.0, 100.0, 1000.0):
        for ang in (0.7, 2.0):
            p = (rho * np.cos(ang), rho * np.sin(ang)); q = (k[0] - p[0], k[1] - p[1])
            parts = []
            for a, b, c in ((k, p, q), (p, k, neg(q)), (q, k, neg(p))):
                A, B, C = field(a), field(b), field(c); T = 0
                for x, y in ((B, C), (C, B)):
                    nz, gm = triad_ops(n, A["D"], A["P"], A["P"][None], x["D"], x["R"][None], y["D"], y["P"], y["P"][None],
                                       y["R"][None], np.array([1.0]))
                    T = T + nz + nz.conj().T + gm[0] @ A["R"] + A["R"] @ gm[0].conj().T
                parts.append(np.real(np.sum(Wd * np.diag(T))))
            rel = abs(sum(parts)) / max(sum(abs(x) for x in parts), 1e-300)
            if 0.1 <= rho <= 10:
                worst = max(worst, rel)
            print(f"  |p| {rho:8.3g} angle {ang:.1f}: parts {np.array(parts)}  rel {rel:.1e}")
    res[nn] = worst; print(f"  n = {nn}: worst local residual {worst:.2e}")
ok = res[48] <= 0.5 * res[32] and res[48] < 1e-2
print(f"local residual ratio n48/n32 = {res[48] / res[32]:.3f}: {'PASS' if ok else 'FAIL'}")
print("Extreme ratios (|p| = 1e-3, 1e2, 1e3) are reported, not gated: their parts are tiny or enter the closure with")
print("weight rho^2 d ln rho; their relative residual reflects the window edges (fields cut at xi_min, xi_max).")

setgrid(32)
# Dirichlet interpolation positivity (finding 4a) on Nt = 8 tables of the test field
from lra_t.field import Field
Nt = 8; r = np.array([field((np.cos(np.pi * j / Nt), np.sin(np.pi * j / Nt)))["R"] for j in range(Nt)])
F = Field(g, None, r, np.zeros((Nt, 1, 1, 1)))
W12 = np.sqrt(Wd); mins = []
for phi in np.linspace(0, np.pi, 33)[:-1] + np.pi / 64:
    R = F.R((np.cos(phi), np.sin(phi))); R = 0.5 * (R + R.conj().T)
    ev = np.linalg.eigvalsh(W12[:, None] * R * W12[None, :]); mins.append(ev.min() / ev.max())
print(f"interpolated tables at 32 off-table angles: smallest weighted eigenvalue / largest = {min(mins):+.2e}"
      " (negative means the interpolation itself leaves the PSD cone; reported, not a gate)")
