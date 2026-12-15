"""Operator audit item 6 (NOTES 2026-12-15): energy conservation of single triads on the CLOSED log window
(UniformLog, below = "zero"), with the solver's own machinery (A6Modes, triad_ops, as transfer_mem) and the a‴ coarse
smoke background interpolated to n = 32, 48, 64 (as fp80).  A numerics check, not evidence for any law.
fp49 checked the identity only on HalfLine with smooth test fields.  Here the members sit at |p| != 1, so each
member's table covers a different y-range of the common grid (the window offset), which is where edge defects hide.
[EXACT] For one triad (k, p, q), k = p + q, with a common time weight theta, the sum over the three members of
W.diag(N + N^H + Gam R + R Gam^H) is zero.  Measured: res = |sum| / sum of |member rates|, theta = 1.
Triads: k = e_0.4 (angle 0.4 rad), p = a (cos b, sin b) for (a, b) in {(0.3, 1.0), (0.7, -0.9), (1.5, 2.2), (3.0, -2.6)}.
Env BELOW (default "zero"; "c1" = the C1 continuation below xi_min, added after the first run to locate the
imbalance: SOURCE = the cut if the c1 residual is < 0.1 x the zero residual at every |p| at n = 64, rule fixed before
that run).  Env DOP (default "committed"; "sbp4" = the grid derivative and weights replaced by the SBP4 pair of
lra_t.markov.sbp4_pair, d/dxi = (1/xi) D_s, w = H xi, everywhere incl. the projector; added after the c1 run: SOURCE =
the non-SBP derivative if every sbp4 residual is < 1e-6, rule fixed before that run).  Env TAPER=1 (added after the sbp4 run, rule fixed before it): the background is multiplied by
T(xi) = exp(-(xi/5)^2) (1 - exp(-(xi/0.05)^2)) on both sides before projection, so every member vanishes near both
window ends; SOURCE = flux through the window ends if every tapered residual is < 1e-5 at n = 64.  Decision rule (fixed before the run): CLEAN if res <= 1e-3 for every triad at n = 64 and res does not increase from
n = 48 to 64; DEFECT otherwise (the failing |p| printed).  Prints no kappa, stress, production or energy of the state."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.markov import A6Modes, sbp4_pair
from lra_t.transfer import triad_ops
from lra_t.assemble import smooth_projector

HERE = os.path.dirname(os.path.abspath(__file__))
r0 = np.load(os.path.join(HERE, "states_a6", "smoke_a3_coarse.npz"))["r"]; Nt = r0.shape[0]
g0 = UniformLog(32, 0.01, 30.0); g0.below = "zero"
TRI = [(0.3, 1.0), (0.7, -0.9), (1.5, 2.2), (3.0, -2.6)]
out = {}
for n in (32, 48, 64):
    g = UniformLog(n, 0.01, 30.0); g.below = os.environ.get("BELOW", "zero")
    if os.environ.get("DOP", "committed") == "sbp4":
        _Ds, _Hd = sbp4_pair(n, g.h); g.D = _Ds / g.xi[:, None]; g.w = _Hd * g.xi
    W3 = np.tile(g.w, 3)
    M = np.kron(np.eye(3), g0.interp_matrix(g.xi)); r = []
    for j in range(Nt):
        th = np.pi * j / Nt; P = smooth_projector(g, (np.cos(th), np.sin(th)), None, weighted=True)
        Mt = M
        if os.environ.get("TAPER") == "1":
            x = g.xi; Tp = np.exp(-(x / 5) ** 2) * (1 - np.exp(-(x / 0.05) ** 2)); Mt = np.kron(np.eye(3), np.diag(Tp)) @ M
        R = P @ Mt @ r0[j] @ Mt.conj().T @ P.conj().T; r.append(0.5 * (R + R.conj().T))
    modes = A6Modes(g, np.array(r), None)

    def rate(o, pairs):
        K = modes.mode(o); N = np.zeros((3 * n, 3 * n), complex); Gam = np.zeros_like(N)
        for x in pairs:
            y = (o[0] - x[0], o[1] - x[1]); A, B = modes.mode(x), modes.mode(y)
            nz, gm = triad_ops(n, K["D"], K["P"], K["P"][None], A["D"], A["R"][None], B["D"], B["P"], B["P"][None],
                               B["R"][None], np.array([1.0]))
            N += nz; Gam += gm[0]
        R = K["R"]
        return np.real(np.sum(W3 * np.diag(N + N.conj().T + Gam @ R + R @ Gam.conj().T)))

    line = []
    for a, b in TRI:
        k = (np.cos(0.4), np.sin(0.4)); p = (a * np.cos(b), a * np.sin(b)); q = (k[0] - p[0], k[1] - p[1])
        neg = lambda m: (-m[0], -m[1])
        rk = rate(k, [p, q]); rp = rate(p, [k, neg(q)]); rq = rate(q, [k, neg(p)])
        res = abs(rk + rp + rq) / (abs(rk) + abs(rp) + abs(rq))
        out[(n, a)] = res; line.append(f"|p| {a}: {res:.1e}")
    print(f"n {n}: " + "; ".join(line))
bad = [a for a, _ in TRI if out[(64, a)] > 1e-3 or out[(64, a)] > out[(48, a)]]
print("CLEAN" if not bad else f"DEFECT at |p| {bad}")
