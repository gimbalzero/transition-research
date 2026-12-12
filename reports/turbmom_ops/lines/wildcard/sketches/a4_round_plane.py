"""Wildcard audition 4 (SKETCH LANE, screen-grade): is S_round/S_plane > 1 for every member of class C (D45)?
Usage: python a4_round_plane.py random N   |   python a4_round_plane.py min xi|f m seed"""
import sys, warnings
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize
warnings.filterwarnings("ignore")


def shoot(kind, S, N, m, rtol):
    def rhs(t, y):
        fv, I = y
        w = (0.5 * I * fv) if kind == "jet" else ((I * fv / t) if t > 0 else 0.0)
        return [-(S * max(w, 0.0) / N(t, fv)) ** (1.0 / m), fv * (t if kind == "round" else 1.0)]
    hit = lambda t, y: y[0] - 0.05
    hit.terminal = True
    s = solve_ivp(rhs, (0.0, 1.0), [1.0, 0.0], rtol=rtol, atol=1e-13, method="LSODA", events=hit)
    return s.y[0, -1] if s.t[-1] >= 1.0 else 0.05 - (1.0 - s.t[-1])


def solve_S(kind, N, m, rtol=1e-9):
    return np.exp(brentq(lambda l: shoot(kind, np.exp(l), N, m, rtol) - 0.5, -40.0, 40.0, xtol=1e-12))


def ratio(N, m, rtol=1e-9):
    return solve_S("round", N, m, rtol) / solve_S("jet", N, m, rtol)


def random_members(n, seed=7):
    rng = np.random.default_rng(seed); out = []
    for i in range(n):
        m = [1.0, 2.0, rng.uniform(0.5, 3.0)][i % 3]; t = i % 4
        if t == 0:
            A = rng.normal(size=5) * rng.uniform(0.3, 3); k = rng.integers(1, 5, size=4); ph = rng.uniform(0, 6.3, 4)
            N = lambda x, f, A=A, k=k, ph=ph: np.exp(np.clip(A[0]*np.sin(k[0]*np.pi*x+ph[0]) + A[1]*np.sin(k[1]*np.pi*f+ph[1])
                                                     + A[2]*np.sin(k[2]*np.pi*x*f+ph[2]) + A[3]*np.cos(k[3]*np.pi*(x-f)+ph[3]) + A[4]*x, -30, 30))
        elif t == 1:
            x0, w, r = rng.uniform(0.05, 0.95), rng.uniform(0.005, 0.1), 10 ** rng.uniform(-3, 3)
            N = lambda x, f, x0=x0, w=w, r=r: 1 + (r - 1) / (1 + np.exp(-(x - x0) / w))
        elif t == 2:
            f0, w, r = rng.uniform(0.52, 0.98), rng.uniform(0.003, 0.05), 10 ** rng.uniform(-3, 3)
            N = lambda x, f, f0=f0, w=w, r=r: 1 + (r - 1) / (1 + np.exp(-(f - f0) / w))
        else:
            p, e = rng.uniform(-3, 3), rng.uniform(1e-3, 0.3)
            N = lambda x, f, p=p, e=e: (x + e) ** p
        try:
            out.append((ratio(N, m), t, m))
        except Exception:
            pass
    r = np.array([o[0] for o in out])
    print(f"random members solved {len(r)} of {n}: S_round/S_plane min {r.min():.4f} median {np.median(r):.4f} max {r.max():.4f}; <= 1: {int((r <= 1).sum())}")
    for t in range(4):
        b = np.array([o[0] for o in out if o[1] == t]); print(f"  type {t}: n {len(b)} min {b.min():.4f} max {b.max():.4f}")


def minimise(var, m, seed):
    nodes = np.linspace(0, 1.6, 9) if var == "xi" else np.linspace(0.5, 1.0, 9)
    rng = np.random.default_rng(seed)
    def make(c):
        c = np.clip(c, -12, 12)
        return (lambda x, f: np.exp(np.interp(x, nodes, c))) if var == "xi" else (lambda x, f: np.exp(np.interp(f, nodes, c)))
    best = [np.inf, None]
    def obj(c):
        try:
            v = ratio(make(c), m, 1e-8)
        except Exception:
            v = 10.0
        if v < best[0]:
            best[:] = [v, c.copy()]
        return v
    c0 = rng.normal(size=len(nodes)) * 2
    r = minimize(obj, c0, method="Nelder-Mead", options=dict(maxiter=700, xatol=1e-3, fatol=1e-6))
    c = best[1]; v9 = ratio(make(c), m, 1e-10); v7 = ratio(make(c), m, 1e-7)
    print(f"min over N({var}), m {m}, seed {seed}: S_round/S_plane {v9:.5f} (rtol 1e-7: {v7:.5f}); log N nodes {np.round(np.clip(c,-12,12),2).tolist()}", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "random":
        random_members(int(sys.argv[2]))
    else:
        minimise(sys.argv[2], float(sys.argv[3]), int(sys.argv[4]))
