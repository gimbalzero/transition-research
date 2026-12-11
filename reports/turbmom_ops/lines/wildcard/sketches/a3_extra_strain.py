"""Wildcard audition 3 (SKETCH LANE, screen-grade; nothing here is evidence).
nu_t = U_s y_half N0(xi, f) F(e), e = 2|dU/dx|/|dU/dy| (thin-layer form of sqrt(|S|^2/|Omega|^2 - 1)).
Similarity: plane jet e = 2 S |f/2 - xi p|/p, round jet e = 2 S |f - xi p|/p, small-deficit plane wake e = 0.
Picard on the profile: e from the previous iterate; shoot S for f(1) = 1/2; relax."""
import sys, warnings
import numpy as np
from scipy.optimize import brentq
warnings.filterwarnings("ignore")
L, n = 2.5, 1001
xi = np.linspace(0, L, n); h = xi[1] - xi[0]; i1 = int(round(1 / h))


def integrate(kind, S, N):
    f = np.empty(n); I = np.empty(n); f[0] = 1.0; I[0] = 0.0
    def rhs(k, fv, Iv, x):
        Nk = N[k] if isinstance(k, int) else 0.5 * (N[int(k)] + N[int(k) + 1])
        w = {"jet": 0.5 * Iv * fv, "round": (Iv * fv / x) if x > 0 else 0.0, "wake": x * fv}[kind]
        return -S * max(w, 0.0) / Nk, fv * (x if kind == "round" else 1.0)
    for k in range(n - 1):
        x = xi[k]
        a1, b1 = rhs(k, f[k], I[k], x)
        a2, b2 = rhs(k + 0.5, f[k] + 0.5 * h * a1, I[k] + 0.5 * h * b1, x + 0.5 * h)
        a3, b3 = rhs(k + 0.5, f[k] + 0.5 * h * a2, I[k] + 0.5 * h * b2, x + 0.5 * h)
        a4, b4 = rhs(k + 1, f[k] + h * a3, I[k] + h * b3, x + h)
        f[k + 1] = max(f[k] + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4), 0.0)
        I[k + 1] = I[k] + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
    return f


def shootS(kind, N, S0=0.1):
    g = lambda l: integrate(kind, np.exp(l), N)[i1] - 0.5
    l0, l1 = np.log(S0), np.log(S0) + 0.05; g0, g1 = g(l0), g(l1)
    for _ in range(30):
        if abs(g1) < 1e-11 or g1 == g0:
            break
        l0, l1, g0 = l1, l1 - g1 * (l1 - l0) / (g1 - g0), g1
        l1 = float(np.clip(l1, -8, 6)); g1 = g(l1)
    if abs(g1) > 1e-8:
        return np.exp(brentq(g, -8, 6, xtol=1e-10))
    return np.exp(l1)


def solve(kind, N0, Ff, a, iters=80, tol=1e-4):
    f = np.exp(-np.log(2) * xi**2); S = 0.1; Nold = None
    for it in range(iters):
        p = np.maximum(-np.gradient(f, h), 1e-12)
        if kind == "wake" or a == 0:
            e = np.zeros(n)
        else:
            b = 0.5 if kind == "jet" else 1.0
            e = 2 * S * np.abs(b * f - xi * p) / p
        N = np.maximum(C0 * N0(xi, f) * Ff(a * e), 1e-10)
        if Nold is not None:
            N = 0.5 * N + 0.5 * Nold
        Snew = shootS(kind, N, S); fn = integrate(kind, Snew, N)
        if abs(Snew / S - 1) < tol and it > 3:
            return Snew, fn, it, True
        S, f, Nold = Snew, fn, N
    return S, f, iters, False


C0 = 1.0   # base constant, set per N0 so that S_plane = 0.105 at a = 0 (e needs the physical S)
N0s = {"uniform": lambda x, f: np.ones_like(x), "nu~f": lambda x, f: np.maximum(f, 1e-3),
       "tophat A=100": lambda x, f: 1.0 + 99.0 * 0.5 * (1 + np.tanh(-(x - 0.9) / 0.01))}
Fs = {"1/(1+ae)": lambda z: 1 / (1 + z), "exp(-ae)": lambda z: np.exp(-np.minimum(z, 50))}
avals = [0, 1, 3, 10, 30]
print("rows: wake/plane >= 0.55 and round/plane 0.82-1.00 together (screen-grade sketch)")
anypass = False
for nn, N0 in N0s.items():
    for fn_, Ff in Fs.items():
        C0 = 1.0; C0 = 0.105 / solve("jet", N0, Ff, 0)[0]
        Sw = solve("wake", N0, Ff, 0)[0]
        for a in avals:
            Sj, fj, itj, cj = solve("jet", N0, Ff, a)
            Sr, fr, itr, cr = solve("round", N0, Ff, a)
            r1, r2 = Sw / Sj, Sr / Sj
            ok = r1 >= 0.55 and 0.82 <= r2 <= 1.0
            if ok:   # rescale the base constant so the plane jet sits at 0.105, and re-solve (e depends on S)
                C1 = C0; C0 = C0 * 0.105 / Sj
                Sj2, Sr2, Sw2 = solve("jet", N0, Ff, a)[0], solve("round", N0, Ff, a)[0], solve("wake", N0, Ff, 0)[0]
                print(f"    rescaled base: S_plane {Sj2:.4f} S_round {Sr2:.4f} S_wake {Sw2:.4f} "
                      f"wake/plane {Sw2/Sj2:.3f} round/plane {Sr2/Sj2:.3f}")
                ok = Sw2 / Sj2 >= 0.55 and 0.82 <= Sr2 / Sj2 <= 1.0; C0 = C1
            mono = bool(np.all(np.diff(fj[:i1 + 1]) <= 1e-12) and np.all(np.diff(fr[:i1 + 1]) <= 1e-12))
            front = min(xi[np.argmax(fj < 1e-6)] if (fj < 1e-6).any() else 9, xi[np.argmax(fr < 1e-6)] if (fr < 1e-6).any() else 9)
            anypass |= ok and mono and front > 1.8
            print(f"{nn:13s} {fn_:9s} a {a:5.1f}: S_plane {Sj:.4f} wake/plane {r1:.3f} round/plane {r2:.3f}  conv {cj and cr}  "
                  f"mono {mono} front {front:.2f}  {'PASS' if ok else ''}", flush=True)
print("VERDICT (screen-grade):", "KEEP" if anypass else "KILL")
