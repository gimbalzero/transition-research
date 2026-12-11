"""Wildcard audition 1 (SKETCH LANE, screen-grade: nothing printed here is evidence or a result).

Class C: the scaled shear stress is one fixed function of the local similarity state,
    tau/U_s^2 = T(xi, f, f') = N(xi, f) |f'|^(m-1) f',   N > 0, m > 0   (m = 1: eddy viscosity; m = 2: mixing length)
Similarity momentum, integrated once (src/turbmom/sigma.py):  T = -S w,
    plane jet  w = F f / 2 (F = int_0^xi f),   small-deficit plane wake  w = xi f,   f(0) = 1, f(1) = 1/2.
Paper claim: S_wake / S_jet lies strictly inside (1/4, 1/2) for every member.
Test declared in STATE.md before this was run: KILL if any converged member falls outside.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

rng = np.random.default_rng(20261211)


def shoot(kind, S, N, m, rtol):
    def rhs(xi, y):
        f, F = y
        w = 0.5 * F * f if kind == "jet" else xi * f
        return [-(S * max(w, 0.0) / N(xi, f)) ** (1.0 / m), f]
    hit = lambda xi, y: y[0] - 0.05
    hit.terminal = True
    s = solve_ivp(rhs, (0.0, 1.0), [1.0, 0.0], rtol=rtol, atol=1e-13, method="LSODA", events=hit)
    return s.y[0, -1] if s.t[-1] >= 1.0 else 0.05 - (1.0 - s.t[-1])


def solve_S(kind, N, m, rtol=1e-10):
    g = lambda lS: shoot(kind, np.exp(lS), N, m, rtol) - 0.5
    lo, hi = -40.0, 40.0
    return np.exp(brentq(g, lo, hi, xtol=1e-12))


def smooth(amp):
    a = rng.normal(size=6) * amp
    k = rng.integers(1, 5, size=6)
    ph = rng.uniform(0, 2 * np.pi, size=6)
    return lambda xi, f: (a[0] * np.sin(k[0] * np.pi * xi + ph[0]) + a[1] * np.sin(k[1] * np.pi * f + ph[1])
                          + a[2] * np.sin(k[2] * np.pi * xi * f + ph[2]) + a[3] * np.cos(k[3] * np.pi * (xi - f) + ph[3])
                          + a[4] * xi + a[5] * f)


def member(i):
    """Random member of class C; returns (label, N, m)."""
    t = i % 6
    m = [1.0, 2.0, rng.uniform(0.4, 4.0)][i % 3]
    if t == 0:
        s = smooth(rng.uniform(0.2, 3.0)); return "smooth", (lambda xi, f: np.exp(s(xi, f))), m
    if t == 1:      # front-like: N falls to (almost) zero toward the half-velocity point, positive on f >= 1/2
        a, e = rng.uniform(0.3, 3.0), rng.uniform(1e-3, 0.2)
        return "front(f)", (lambda xi, f: (max(f - 0.5, 0.0) + e) ** a), m
    if t == 2:      # small near the axis (top-hat tendency) or large near the axis
        a, e = rng.uniform(-3.0, 3.0), rng.uniform(1e-3, 0.3)
        return "axis power", (lambda xi, f: (xi + e) ** a), m
    if t == 3:      # sharp step in xi
        x0, w, r = rng.uniform(0.1, 0.9), rng.uniform(0.01, 0.1), 10 ** rng.uniform(-3, 3)
        return "step(xi)", (lambda xi, f: 1.0 + (r - 1.0) / (1.0 + np.exp(-(xi - x0) / w))), m
    if t == 4:      # sharp step in f
        f0, w, r = rng.uniform(0.55, 0.95), rng.uniform(0.005, 0.05), 10 ** rng.uniform(-3, 3)
        return "step(f)", (lambda xi, f: 1.0 + (r - 1.0) / (1.0 + np.exp(-(f - f0) / w))), m
    s = smooth(rng.uniform(1.0, 6.0)); return "rough", (lambda xi, f: np.exp(s(xi, f))), m


def main(n):
    # uniform nu_t check: closed forms S_jet = 4 atanh(1/sqrt2)^2 N, S_wake = 2 ln2 N
    one = lambda xi, f: 1.0
    sj, sw = solve_S("jet", one, 1.0), solve_S("wake", one, 1.0)
    print(f"uniform nu_t: S_jet/N {sj:.6f} (closed form {4*np.arctanh(2**-0.5)**2:.6f}), S_wake/N {sw:.6f} "
          f"(closed form {2*np.log(2):.6f}), ratio {sw/sj:.5f}")
    out = []; bad = 0
    for i in range(n):
        lab, N, m = member(i)
        try:
            r = solve_S("wake", N, m) / solve_S("jet", N, m)
            r2 = solve_S("wake", N, m, 1e-7) / solve_S("jet", N, m, 1e-7)      # tolerance check
        except Exception as e:                                               # noqa
            print(f"member {i} {lab} m={m:.2f}: solver failed ({type(e).__name__})"); continue
        conv = abs(r / r2 - 1) < 2e-3
        out.append((r, lab, m, conv))
        if conv and not (0.25 < r < 0.5):
            bad += 1; print(f"OUTSIDE: member {i} {lab} m={m:.2f} ratio {r:.5f}")
    a = np.array([o[0] for o in out if o[3]])
    print(f"members solved {len(out)}, converged (two tolerances within 0.2%) {len(a)}, outside (0.25, 0.5): {bad}")
    print(f"ratio min {a.min():.4f}, 5% {np.quantile(a,0.05):.4f}, median {np.median(a):.4f}, 95% {np.quantile(a,0.95):.4f}, max {a.max():.4f}")
    for lab in sorted(set(o[1] for o in out)):
        b = np.array([o[0] for o in out if o[1] == lab and o[3]])
        print(f"  {lab:11s} n {len(b):3d}  min {b.min():.4f}  max {b.max():.4f}")
    print("needed by the benchmark rows together: >= 0.060/0.110 = 0.545 (row band 0.55-1.05)")
    print("VERDICT (screen-grade):", "KEEP" if bad == 0 else "KILL")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
