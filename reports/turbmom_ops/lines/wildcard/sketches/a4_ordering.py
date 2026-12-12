"""Audition 4 (screen-grade): check the proof's ordering for defect-only members (N = N(f), no xi):
at the SAME S, X_round(q) >= X_plane(q) and Q_round <= Q_plane for every q = 1 - f, and S_round > S_plane."""
import numpy as np
from scipy.integrate import solve_ivp
from a4_round_plane import ratio, solve_S

def X_of_f(kind, S, N, m, fgrid):
    def rhs(t, y):
        fv, I = y
        w = 0.5 * I * fv if kind == "jet" else ((I * fv / t) if t > 0 else 0.0)
        return [-(S * max(w, 0) / N(t, fv)) ** (1 / m), fv * (t if kind == "round" else 1)]
    s = solve_ivp(rhs, (0, 1.5), [1, 0], rtol=1e-10, atol=1e-13, dense_output=True, method="LSODA")
    t = np.linspace(0, 1.5, 30001); f = s.sol(t)[0]
    return np.interp(fgrid, f[::-1], t[::-1])

members = {"uniform": (lambda x, f: 1.0, 1.0), "nu ~ f^3": (lambda x, f: f ** 3, 1.0),
           "nu ~ exp(8(f-1))": (lambda x, f: np.exp(8 * (f - 1)), 1.0), "mixing length const": (lambda x, f: 1.0, 2.0),
           "step(f) at 0.8": (lambda x, f: 1 + 99 / (1 + np.exp(-(f - 0.8) / 0.01)), 1.0),
           "step(f) at 0.8, reversed": (lambda x, f: 1 + 99 / (1 + np.exp((f - 0.8) / 0.01)), 1.0)}
fg = np.linspace(0.995, 0.5, 200)
for nm, (N, m) in members.items():
    Sj = solve_S("jet", N, m)
    Xj, Xr = X_of_f("jet", Sj, N, m, fg), X_of_f("round", Sj, N, m, fg)
    print(f"{nm:26s} at S = S_plane: min over f of X_round - X_plane {np.min(Xr - Xj):+.5f}; "
          f"X_round at f = 1/2 {Xr[-1]:.4f}; S_round/S_plane {ratio(N, m):.5f}")
