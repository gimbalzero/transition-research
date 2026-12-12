"""Screen-grade: the C_mono proof's ordering (X_round >= X_plane, R_round <= R_plane along q) at the plane jet's S,
for members whose N(xi, f) is non-increasing in xi."""
import numpy as np
from scipy.integrate import solve_ivp
from a4_round_plane import solve_S

def path(kind, S, N, m, qg):
    def rhs(t, y):
        fv, I = y
        w = 0.5 * I * fv if kind == "jet" else ((I * fv / t) if t > 0 else 0.0)
        return [-(S * max(w, 0.0) / N(t, fv)) ** (1.0 / m), fv * (t if kind == "round" else 1.0)]
    stop = lambda t, y: y[0] - 0.45        # the proof needs q <= 1/2 only; stop before the singular tail
    stop.terminal = True
    s = solve_ivp(rhs, (0, 1.6), [1, 0], rtol=1e-11, atol=1e-14, method="LSODA", events=stop, dense_output=True)
    t = np.linspace(0, s.t[-1], 20001); f, I = s.sol(t)
    R = np.where(t > 0, S * (0.5 * I if kind == "jet" else I / np.maximum(t, 1e-300)), 0.0)
    return np.interp(qg, 1 - f, t), np.interp(qg, 1 - f, R)

members = {"nu ~ 1/(1 + 2 xi)": (lambda x, f: 1 / (1 + 2 * x), 1.0),
           "nu ~ exp(-xi^2) f": (lambda x, f: np.exp(-x * x) * f, 1.0),
           "nu step down at xi 0.5 (x0.1)": (lambda x, f: 0.1 + 0.9 / (1 + np.exp((x - 0.5) / 0.02)), 1.0),
           "l ~ (1 - 0.5 xi)": (lambda x, f: max(1 - 0.5 * x, 0.05), 2.0),
           "nu ~ (1+xi)^-3 exp(2 f)": (lambda x, f: (1 + x) ** -3 * np.exp(2 * f), 1.0)}
qg = np.linspace(0.005, 0.5, 100)
for nm, (N, m) in members.items():
    S = solve_S("jet", N, m)
    Xp, Rp = path("jet", S, N, m, qg); Xr, Rr = path("round", S, N, m, qg)
    print(f"{nm:32s} max(R_r - R_p) {np.max(Rr - Rp):+.2e}  min(X_r - X_p) {np.min(Xr - Xp):+.2e}  X_r(1/2) {Xr[-1]:.4f}  "
          f"S_r/S_p {solve_S('round', N, m) / S:.5f}", flush=True)
