"""D78 part 3: the neutral members of the wall families under M1-M4' (evaluation of committed conditions; no law, no
mean-flow solver beyond the exact channel balance). reports/turbmom_derivations.md, D78 sections 0, 5.

For each operator and Re_tau, the kappa at which the channel family W1 (A 25.4) is neutral:
  modal  (M1 L_mol, M2 L_ev0, M3 L_ev1): sup over (alpha, beta) of the growth rate = 0
  energy (M4 L_ev0, M4' L_ev1): sup over (alpha, beta) and fields of P/D = 1
Sensitivity: A 20 and 30, family W2p, at Re_tau 550. Arguments: the Re_tau values (default 180 550; the
Re_tau 2000 log is produced by turbmom_d78_channel2000.py). At Re_tau 2000 the modal conditions are only signed at
fixed kappa (the near-laminar profile there, Re_cl ~ 2e6, is not resolved well enough for a root search). Convergence: the sup at the root recomputed at a finer N.
Measured kappa and B are NOT read here (comparison is a later, separate step).
"""
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_d78_common as C  # noqa: E402

T0 = time.time()
ALPHAS = (0.3, 0.6, 1.0, 1.5, 2.5)
BETAS = (0.0, 1.0)


def modal_sup(prof, Rt, N, op):
    best = max((C.growth(prof, a, b, Rt, N=N, op=op), a, b) for a in ALPHAS for b in BETAS)
    g, a0, b0 = best
    r = minimize_scalar(lambda la: -C.growth(prof, np.exp(la), b0, Rt, N=N, op=op),
                        bounds=(np.log(a0) - 0.7, np.log(a0) + 0.7), method="bounded", options=dict(xatol=0.02))
    return max(g, -r.fun), (np.exp(r.x) if -r.fun > g else a0), b0


def energy_sup(prof, Rt, N, op, alpha=0.0):
    """max over beta of P/D at alpha: grid, then a bounded refinement around EVERY local maximum of the grid."""
    f = lambda lb: -C.energy_ratio(prof, alpha, np.exp(lb), Rt, N=N, op=op)
    grid = np.log([0.3, 0.6, 1.0, 1.5, 2.2, 3.5, 6.0, 12.0, 30.0, 60.0, 120.0])
    vals = [f(lb) for lb in grid]
    best = (-min(vals), np.exp(grid[int(np.argmin(vals))]))
    for i in range(len(grid)):
        if vals[i] <= min(vals[max(i - 1, 0)], vals[min(i + 1, len(grid) - 1)]):
            lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
            r = minimize_scalar(f, bounds=(lo, hi), method="bounded", options=dict(xatol=0.01))
            if -r.fun > best[0]:
                best = (-r.fun, np.exp(r.x))
    return best


def root(fun, brackets):
    vals = [(k, fun(k)) for k in brackets]
    for (k1, f1), (k2, f2) in zip(vals, vals[1:]):
        if f1 * f2 < 0:
            return brentq(fun, k1, k2, xtol=2e-4 * k1), vals
    return None, vals


NS = {180: (80, 110), 550: (100, 140), 2000: (160, 220)}


def case(Rt, family="W1", A=25.4, ops=("mol", "ev0", "ev1", "E0", "E1")):
    N, N2 = NS[Rt]
    out = {}
    for op in ops:
        if op in ("mol", "ev0", "ev1"):
            fun = lambda k: modal_sup(C.mean_profile(k, A, Rt, family), Rt, N, op)[0]
            kr, vals = root(fun, (0.002, 0.005, 0.01, 0.02, 0.04, 0.08))
            if kr is None:
                print(f"  {op:4s} Re_tau {Rt:5d} {family} A {A}: no sign change; sup growth at kappa "
                      + ", ".join(f"{k:.3f}: {v:+.3f}" for k, v in vals))
                continue
            p = C.mean_profile(kr, A, Rt, family)
            g1, a1, b1 = modal_sup(p, Rt, N, op)
            g2 = C.growth(p, a1, b1, Rt, N=N2, op=op)
            if max(abs(g1), abs(g2)) > 1e-3:
                print(f"  modal {op:4s} Re_tau {Rt:5d} {family} A {A:4.1f}: NOT A ROOT (sup growth jumps across the"
                      f" bracket; growth at the bracket point N {N}: {g1:+.1e}, N {N2}: {g2:+.1e}); no value reported")
                continue
            print(f"  modal {op:4s} Re_tau {Rt:5d} {family} A {A:4.1f}: kappa_m = {kr:.4f}  (mode alpha {a1:.2f}"
                  f" beta {b1:.1f}; growth at root N {N}: {g1:+.1e}, N {N2}: {g2:+.1e})")
        else:
            o = "ev0" if op == "E0" else "ev1"
            fun = lambda k: energy_sup(C.mean_profile(k, A, Rt, family), Rt, N, o)[0] - 1.0
            kr, vals = root(fun, (0.4, 0.7, 1.0, 1.4, 2.0))
            if kr is None:
                print(f"  energy {o} Re_tau {Rt}: no sign change " + ", ".join(f"{k}: {v:+.3f}" for k, v in vals))
                continue
            p = C.mean_profile(kr, A, Rt, family)
            m1, b1 = energy_sup(p, Rt, N, o)
            m2 = C.energy_ratio(p, 0.0, b1, Rt, N=N2, op=o)
            ma = max(C.energy_ratio(p, a, b1, Rt, N=N, op=o) for a in (0.25, 0.5, 1.0))
            edge = "  [optimum at the beta-grid edge 120: a lower bound on kappa_E]" if b1 > 110 else ""
            print(f"  energy {o} Re_tau {Rt:5d} {family} A {A:4.1f}: kappa_E = {kr:.4f}  (optimum alpha 0,"
                  f" beta {b1:.2f}; P/D at root N {N}: {m1:.4f}, N {N2}: {m2:.4f}; best over alpha 0.25-1: {ma:.4f}){edge}")
        out[op] = kr
    return out


print("D78 part 3: neutral kappa of the channel family W1 (Cess; A 25.4 unless stated)")
print("units h, u_tau; modal growth in u_tau/h; energy criterion P/D = 1\n")
res = {}
RTS = [int(a) for a in sys.argv[1:]] or [180, 550]
for Rt in RTS:
    print(f"Re_tau {Rt}")
    res[Rt] = case(Rt) if Rt != 2000 else case(Rt, ops=("E0", "E1"))
if 2000 in RTS:
    print("Re_tau 2000, modal: sign of the sup growth at fixed kappa (N 160 and 220), no root search")
    for op in ("mol", "ev0"):
        for k in (0.005, 0.01, 0.02, 0.04):
            p = C.mean_profile(k, 25.4, 2000)
            g1, a1, b1 = modal_sup(p, 2000, 160, op)
            g2 = C.growth(p, a1, b1, 2000, N=220, op=op)
            print(f"  modal {op:4s} kappa {k:.3f}: sup growth {g1:+.3e} (N 160, alpha {a1:.2f}, beta {b1:.0f});"
                  f" same mode N 220: {g2:+.3e}")
if 550 in RTS:
    print("\nsensitivity at Re_tau 550")
for fam, A in ((("W1", 20.0), ("W1", 30.0), ("W2p", 25.4)) if 550 in RTS else ()):
    case(550, fam, A, ops=("ev0", "E0", "E1"))
print("\nB of the neutral members, inner-layer quadrature of W1 (A 25.4): B = lim U+ - ln(y+)/kappa")
yp = np.concatenate([np.linspace(0, 50, 50001)[:-1], np.geomspace(50, 1e7, 200001)])


def Bof(k, A):
    nT = 1 + 0.5 * (np.sqrt(1 + (2 * k * yp * (1 - np.exp(-yp / A))) ** 2) - 1)   # W1 inner limit (Y -> 1)
    Up = np.concatenate([[0], np.cumsum(0.5 * (1 / nT[1:] + 1 / nT[:-1]) * np.diff(yp))])
    return Up[-1] - np.log(yp[-1]) / k


for Rt in RTS:
    for op, kr in res[Rt].items():
        if kr is not None:
            print(f"  Re_tau {Rt:5d} {op:4s}: kappa {kr:.4f}  B(kappa, 25.4) = {Bof(kr, 25.4):+.3f}")
print(f"\nrun time {time.time() - T0:.0f} s")
