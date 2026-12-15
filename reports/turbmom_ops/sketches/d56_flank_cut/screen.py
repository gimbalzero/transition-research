"""D56 sketch-lane screen (SCREEN-GRADE; never evidence). Written and committed before it was run.

Decisive test, stated in advance: candidate R1 (l -> l max(1 - beta max(-q, 0), 0)) on the Principle's self-similar
plane jet, beta = 10 (upper end of Bradshaw's convex range), grids n 1001 and 2001. If S >= 0.13 the member is
killed at a physical beta (screen-grade). Also reported: beta = 7; the round jet at beta 7 and 10; and the beta
that brings the plane jet to 0.110 (bisection over 0-400), as information.
The loop mirrors sigma.similarity's 'principle' branch (same edge rule, relaxation, shooting), with g(q) applied to
the length. q from the current profile, exact similarity kinematics (D55 E4 e).
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402


def qprof(kind, xi, f, fp, Fi, S):
    xs = np.maximum(xi, 1e-12)
    if kind == "plane_jet":
        Ux = -S * (f / 2 + xi * fp); Uy = fp; Vx = -S**2 * (xi * f - Fi / 4 + xi**2 * fp); Vy = -Ux
        SS = Ux**2 + Vy**2 + 0.5 * (Uy + Vx) ** 2
    else:
        Ux = -S * (f + xi * fp); Uy = fp; Vx = -S**2 * (xi * f + xi**2 * fp)
        Vr = S * (xi * fp + Fi / xs**2); Vo = S * (f - Fi / xs**2)
        SS = Ux**2 + Vr**2 + Vo**2 + 0.5 * (Uy + Vx) ** 2
    WW = 0.5 * (Uy - Vx) ** 2
    with np.errstate(invalid="ignore", divide="ignore"):
        q = (SS - WW) / (SS + WW)
    return np.where(np.isfinite(q) & (f > 0), q, 0.0)


def solve(kind, beta, n=1001, L=5.0, iters=3000, tol=1e-7, relax=0.5):
    k_ = SG.CONST
    xi = np.linspace(0.0, L, n); h = xi[1] - xi[0]
    j = 1 if kind == "round_jet" else 0
    xe = 3.0
    N = np.maximum(k_["kappa"] * SG.H(xe + xi, np.maximum(xe - xi, 0)) * 0.3, 1e-6)
    S_old = None
    for it in range(iters):
        i1 = int(round(1.0 / h)); lo, hi = 1e-6, 50.0
        for _ in range(80):
            mid = np.sqrt(lo * hi)
            fm, _ = SG._shoot_f(kind, mid, xi[: i1 + 1], N[: i1 + 1])
            lo, hi = (mid, hi) if fm[-1] > 0.5 else (lo, mid)
            if hi / lo < 1 + 1e-10:
                break
        S = np.sqrt(lo * hi)
        f, I = SG._shoot_f(kind, S, xi, N)
        w = 0.5 * I * f if kind == "plane_jet" else I * f / np.maximum(xi, 1e-12)
        fp = -S * w / np.maximum(N, 1e-12); fp[f <= 0] = 0.0
        jj = int(np.argmax(f < 0.01))
        x01 = float(np.interp(0.01, [f[jj], f[jj - 1]], [xi[jj], xi[jj - 1]])) if jj > 0 else L
        xe_new = k_["c"] * x01
        rb = np.clip(xi / xe, 0, 1) if j else 1.0
        Lam = SG.length(np.full(n, np.inf), np.ones(n), np.full(n, np.inf), xe + xi, np.maximum(xe - xi, 0.0), 1.0, rb)
        q = qprof(kind, xi, f, fp, I, S)
        g = np.maximum(1.0 - beta * np.maximum(-q, 0.0), 0.0)
        Nn = np.maximum((g * Lam) ** 2 * np.abs(fp), 1e-12)
        dN = float(np.max(np.abs(np.log(Nn[f > 0.02]) - np.log(N[f > 0.02]))))
        N = np.exp((1 - relax) * np.log(N) + relax * np.log(Nn))
        conv = S_old is not None and abs(S / S_old - 1) < tol and abs(xe_new - xe) < 1e-6 and dN < 1e-5
        S_old = S
        if conv:
            break
        xe = 0.5 * xe + 0.5 * xe_new
    return S, conv, it + 1, x01


for kind in ("plane_jet", "round_jet"):
    for n in (1001, 2001):
        S0 = solve(kind, 0.0, n)
        out = [f"beta 0: S {S0[0]:.4f} ({'conv' if S0[1] else 'NOT conv'}, x_1% {S0[3]:.3f})"]
        for beta in (7.0, 10.0):
            r = solve(kind, beta, n)
            out.append(f"beta {beta:g}: S {r[0]:.4f} ({'conv' if r[1] else 'NOT conv'}, x_1% {r[3]:.3f})")
        print(f"[screen] {kind} n {n}: " + ";  ".join(out))
# beta that brings the plane jet to 0.110 (information only), n 1001
lo, hi = 0.0, 400.0
for _ in range(30):
    mid = 0.5 * (lo + hi)
    s = solve("plane_jet", mid, 1001)[0]
    lo, hi = (mid, hi) if s > 0.110 else (lo, mid)
print(f"[screen] plane jet: beta needed for S = 0.110 (n 1001): {0.5 * (lo + hi):.1f}"
      f"  (S at that beta {solve('plane_jet', 0.5 * (lo + hi), 1001)[0]:.4f})")
