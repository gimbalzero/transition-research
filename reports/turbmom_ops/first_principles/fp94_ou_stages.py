"""fp94 (DERIV_LRA_T 9.23, screen for option 2; SKETCH GRADE): how many OU stages embed the scalar LRA memory m(tau) of
the converged a5 n48 state (states_a6/smoke_a5_n48_run.npz, table gtab) within 10%.
Each stage is the position correlation of a damped oscillator (a 2-dimensional OU process with PSD noise):
    c(tau; a, w) = e^{-a tau} (cos w tau + (a / w) sin w tau)  (w > 0),   e^{-a tau} (1 + a tau)  (w = 0),
which is a positive-definite function with c'(0) = 0 (the smooth start of the LRA memory).  A nonnegative mixture
sum_i c_i c(tau; a_i, w_i), sum c_i = 1, is the u-correlation of an augmented OU of dimension 2K, PSD by construction.
Greedy forward selection over a dictionary (a in geomspace(0.03, 10, 40), w/a in {0, 0.25, 0.5, 1, 2}), NNLS weights
on [0, 40], stops when all three hold at that angle:
  sup |fit - m| <= 0.03;  |int fit / int m - 1| <= 0.10;  |theta3 fit / theta3 m - 1| <= 0.10,
theta3 = int_0^inf m(tau)^3 dtau (the equal-|m| triad weight; a proxy for theta).  Reports K per angle, and K for the
pure exponential dictionary (w = 0 and c'(0) != 0, i.e. e^{-a tau}) as the RMC-like contrast.
Screen only: scalar memory, not the operator legs; no kappa, I, P_tot or E."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.optimize import nnls
from lra_t.memory import S_GRID

d0 = np.load(os.path.join(HERE, "states_a6", "smoke_a5_n48_run.npz")); gtab = d0["gtab"]; Nt = len(gtab)
T = np.linspace(0, 40, 4001); h = T[1] - T[0]
integ = lambda f: float(np.sum(0.5 * (f[1:] + f[:-1])) * h)


def osc(a, r):
    if r == 0:
        return np.exp(-a * T) * (1 + a * T)
    w = r * a
    return np.exp(-a * T) * (np.cos(w * T) + (a / w) * np.sin(w * T))


A = np.geomspace(0.03, 10, 40)
D_osc = [(a, r, osc(a, r)) for a in A for r in (0, 0.25, 0.5, 1, 2)]
D_exp = [(a, -1, np.exp(-a * T)) for a in A]


def greedy(m, D, kmax=8):
    chosen = []; best = None
    for K in range(1, kmax + 1):
        trial = []
        for i in range(len(D)):
            if i in chosen:
                continue
            idx = chosen + [i]; M = np.array([D[j][2] for j in idx]).T
            c, _ = nnls(M, m); f = M @ c; trial.append((np.sum((f - m) ** 2), i, c, f))
        err, i, c, f = min(trial, key=lambda t: t[0]); chosen.append(i)
        ok = (np.abs(f - m).max() <= 0.03 and abs(integ(f) / integ(m) - 1) <= 0.10
              and abs(integ(f ** 3) / integ(m ** 3) - 1) <= 0.10)
        best = (K, np.abs(f - m).max(), integ(f) / integ(m), integ(f ** 3) / integ(m ** 3), ok)
        if ok:
            return best
    return best


print("fp94 (SKETCH GRADE): OU-stage embedding of the a5 n48 scalar memory m(tau); rule: sup <= 0.03, int and theta3 within 10%")
for j in range(Nt // 2 + 1):
    m = np.interp(T, S_GRID, gtab[j])
    Ko = greedy(m, D_osc); Ke = greedy(m, D_exp)
    print(f"   phi = {np.pi * j / Nt:.3f}: oscillator stages K {Ko[0]} (2K = {2 * Ko[0]} aux dims; sup {Ko[1]:.3f}, int ratio "
          f"{Ko[2]:.3f}, theta3 ratio {Ko[3]:.3f}, met {Ko[4]}); exponential-only K {Ke[0]} (sup {Ke[1]:.3f}, int {Ke[2]:.3f}, "
          f"theta3 {Ke[3]:.3f}, met {Ke[4]})")
