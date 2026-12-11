"""D45 check script: the class bound on far-wake / jet spreading for local similarity closures.

Checks (no solver is run on any benchmark row; these are the similarity ODEs of src/turbmom/sigma.py):
  1. closed forms for uniform nu_t (sympy) and the ratios they give;
  2. exact consequence E2: 1/2 < theta(xi) < 1 for decreasing profiles (plane mean and disc mean), on test profiles;
  3. random members of class C, tau/U_s^2 = N(xi, f) |f'|^(m-1) f', solved by shooting at two tolerances, for the
     plane wake, the plane jet and the round jet: every ratio S_wake/S_jet and S_wake/S_round inside (1/4, 1/2);
     S_round/S_plane inside (1/2, 2);
  5. the edge-width mixing length (Schlichting's published form, outside C).
  4. the upper end 1/2 is approached (sharp steps in N near xi = 1); a family on the lower side (1/4 not claimed sharp).
Run: python validation/turbmom_d45_class_bound.py  (a few minutes, single thread)."""
import warnings
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

warnings.filterwarnings("ignore")
rng = np.random.default_rng(45)


# ---------- 1. closed forms (uniform nu_t = N U_s y_half) ----------
xi, Sy = sp.symbols("xi S", positive=True)
# wake: N f' = -S xi f  -> f = exp(-S xi^2 / 2N); f(1) = 1/2
Sw = sp.solve(sp.Eq(sp.exp(-Sy / 2), sp.Rational(1, 2)), Sy)[0]
# plane jet: N F'' = -S F F'/2 -> f = sech^2(a xi), a^2 = S/(4N) ... f(1) = 1/2 -> a = atanh(1/sqrt2)
a = sp.atanh(1 / sp.sqrt(2)); Sj = 4 * a**2
F = sp.tanh(a * xi) / a; f = sp.diff(F, xi)
assert sp.simplify(sp.diff(f, xi) + Sj * F * f / 2) == 0 and sp.simplify(f.subs(xi, 1) - sp.Rational(1, 2)) == 0
# round jet: N f' = -S G f/xi, G' = xi f -> f = (1 + c xi^2)^-2, c = sqrt2 - 1, S = 8c
c = sp.sqrt(2) - 1; fr = (1 + c * xi**2) ** -2; G = sp.integrate(fr * xi, (xi, 0, xi)); Sr = 8 * c
assert sp.simplify(sp.diff(fr, xi) + Sr * G * fr / xi) == 0 and sp.simplify(fr.subs(xi, 1) - sp.Rational(1, 2)) == 0
print("1. uniform nu_t closed forms (S / N):")
print(f"   plane wake 2 ln 2 = {float(Sw):.6f}; plane jet 4 atanh(1/sqrt2)^2 = {float(Sj):.6f}; round jet 8(sqrt2-1) = {float(Sr):.6f}")
print(f"   wake/plane jet {float(Sw/Sj):.5f}; wake/round jet {float(Sw/Sr):.5f}; round/plane jet {float(Sr/Sj):.5f}")


# ---------- 2. E2 on test profiles ----------
x = np.linspace(1e-6, 1, 4001)
tests = {"gaussian": np.exp(-np.log(2) * x**2), "sech2": 1 / np.cosh(float(a) * x) ** 2 * 1.0,
         "near top-hat": 1 - 0.5 * x**40, "linear": 1 - 0.5 * x, "near step": 0.5 + 0.5 * np.exp(-x / 0.01)}
print("2. E2: theta_plane = F/xi and theta_disc = 2G/xi^2 on (0, 1] for decreasing profiles with f(1) = 1/2:")
for k, p in tests.items():
    p = np.asarray(p, float)
    Fp = np.concatenate([[0], np.cumsum(0.5 * (p[1:] + p[:-1]) * np.diff(x))]) + x[0] * p[0]
    Gp = np.concatenate([[0], np.cumsum(0.5 * (p[1:] * x[1:] + p[:-1] * x[:-1]) * np.diff(x))]) + 0.5 * x[0]**2 * p[0]
    tp, td = Fp / x, 2 * Gp / x**2
    print(f"   {k:12s} theta_plane {tp.min():.4f}-{tp.max():.4f}  theta_disc {td.min():.4f}-{td.max():.4f}  "
          f"inside (1/2, 1]: {bool(tp.min() > 0.5 and td.min() > 0.5 and tp.max() <= 1 + 1e-9 and td.max() <= 1 + 1e-9)}")


# ---------- 3. random members of class C ----------
def shoot(kind, S, N, m, rtol):
    def rhs(t, y):
        fv, I = y
        w = {"jet": 0.5 * I * fv, "round": (I * fv / t) if t > 0 else 0.0, "wake": t * fv}[kind]
        return [-(S * max(w, 0.0) / N(t, fv)) ** (1.0 / m), fv * (t if kind == "round" else 1.0)]
    hit = lambda t, y: y[0] - 0.05
    hit.terminal = True
    s = solve_ivp(rhs, (0.0, 1.0), [1.0, 0.0], rtol=rtol, atol=1e-13, method="LSODA", events=hit)
    return s.y[0, -1] if s.t[-1] >= 1.0 else 0.05 - (1.0 - s.t[-1])


def solve_S(kind, N, m, rtol):
    return np.exp(brentq(lambda l: shoot(kind, np.exp(l), N, m, rtol) - 0.5, -40.0, 40.0, xtol=1e-12))


def smooth(amp):
    A = rng.normal(size=5) * amp; k = rng.integers(1, 5, size=4); ph = rng.uniform(0, 2 * np.pi, size=4)
    return lambda t, fv: np.exp(np.clip(A[0] * np.sin(k[0] * np.pi * t + ph[0]) + A[1] * np.sin(k[1] * np.pi * fv + ph[1])
                                        + A[2] * np.sin(k[2] * np.pi * t * fv + ph[2]) + A[3] * np.cos(k[3] * np.pi * (t - fv) + ph[3])
                                        + A[4] * t, -30, 30))


def member(i):
    t = i % 5
    m = [1.0, 2.0, rng.uniform(0.5, 3.0)][i % 3]
    if t == 0:
        return "smooth", smooth(rng.uniform(0.3, 2.5)), m
    if t == 1:
        p, e = rng.uniform(0.3, 3.0), rng.uniform(1e-3, 0.2)
        return "front(f)", (lambda tt, fv: (max(fv - 0.5, 0.0) + e) ** p), m
    if t == 2:
        p, e = rng.uniform(-3.0, 3.0), rng.uniform(1e-3, 0.3)
        return "axis power", (lambda tt, fv: (tt + e) ** p), m
    if t == 3:
        x0, w, r = rng.uniform(0.1, 0.9), rng.uniform(0.01, 0.1), 10 ** rng.uniform(-3, 3)
        return "step(xi)", (lambda tt, fv: 1.0 + (r - 1.0) / (1.0 + np.exp(-(tt - x0) / w))), m
    f0, w, r = rng.uniform(0.55, 0.95), rng.uniform(0.005, 0.05), 10 ** rng.uniform(-3, 3)
    return "step(f)", (lambda tt, fv: 1.0 + (r - 1.0) / (1.0 + np.exp(-(fv - f0) / w))), m


NMEM = 60
print(f"3. {NMEM} random members of class C (seed 45), two tolerances (rtol 1e-9 and 1e-7):")
res = []; fails = 0
for i in range(NMEM):
    lab, N, m = member(i)
    try:
        r9 = {k: solve_S(k, N, m, 1e-9) for k in ("wake", "jet", "round")}
        r7 = {k: solve_S(k, N, m, 1e-7) for k in ("wake", "jet", "round")}
    except Exception:
        fails += 1; continue
    q = (r9["wake"] / r9["jet"], r9["wake"] / r9["round"], r9["round"] / r9["jet"])
    q7 = (r7["wake"] / r7["jet"], r7["wake"] / r7["round"], r7["round"] / r7["jet"])
    res.append((lab, m, q, max(abs(u / v - 1) for u, v in zip(q, q7))))
Q = np.array([r[2] for r in res]); D = np.array([r[3] for r in res])
print(f"   solved {len(res)}, solver failures {fails}, largest tolerance change of a ratio {D.max():.2e}")
for j, (nm, lo, hi) in enumerate((("wake/plane jet", .25, .5), ("wake/round jet", .25, .5), ("round/plane jet", .5, 2.))):
    out = int(np.sum((Q[:, j] <= lo) | (Q[:, j] >= hi)))
    print(f"   {nm:16s} min {Q[:, j].min():.4f}  max {Q[:, j].max():.4f}  bound ({lo:g}, {hi:g})  outside: {out}")
for lab in ("smooth", "front(f)", "axis power", "step(xi)", "step(f)"):
    b = np.array([r[2][0] for r in res if r[0] == lab])
    print(f"   {lab:11s} n {len(b):2d}  wake/plane jet {b.min():.4f}-{b.max():.4f}")


# ---------- 3b. named members ----------
print("3b. named members (ratios independent of the constant):")
for nm, N, m in (("uniform nu_t (Prandtl 1942, b = y_half)", lambda t, fv: 1.0, 1.0),
                 ("mixing length l = beta y_half (Prandtl 1925)", lambda t, fv: 1.0, 2.0),
                 ("nu_t ~ defect f (Goertler-type shape)", lambda t, fv: fv, 1.0)):
    S = {k: solve_S(k, N, m, 1e-9) for k in ("wake", "jet", "round")}
    print(f"   {nm:46s} wake/plane jet {S['wake']/S['jet']:.4f}  wake/round jet {S['wake']/S['round']:.4f}  "
          f"round/plane jet {S['round']/S['jet']:.4f}")


# ---------- 4. approach to the ends ----------
print("4. approach to the ends (eddy viscosity, m = 1); N = 1 + (A - 1) sigmoid, sigmoid width delta/10:")
sig = lambda z: 0.5 * (1.0 + np.tanh(z))
print("   upper end: N large on xi < 1 - delta, 1 beyond (profile flat, then falls near xi = 1; theta -> 1):")
for A, d in ((1e1, 0.2), (1e2, 0.1), (1e3, 0.05), (1e4, 0.02)):
    N = lambda t, fv, A=A, d=d: 1.0 + (A - 1.0) * sig(-(t - (1 - d)) / (0.1 * d))
    S = {k: solve_S(k, N, 1.0, 1e-9) for k in ("wake", "jet", "round")}
    T = {k: solve_S(k, N, 1.0, 1e-7) for k in ("wake", "jet", "round")}
    dt = max(abs(S['wake'] / S[k] / (T['wake'] / T[k]) - 1) for k in ("jet", "round"))
    print(f"     A {A:7.0f} delta {d:5.2f}: wake/plane jet {S['wake']/S['jet']:.4f}  wake/round jet {S['wake']/S['round']:.4f}"
          f"  tolerance change {dt:.1e}")
print("   lower side: N = 1 on xi < delta, large beyond (profile falls near the axis; the 1/4 end is not claimed sharp):")
for A, d in ((1e1, 0.2), (1e2, 0.1), (1e3, 0.05), (1e4, 0.02)):
    N = lambda t, fv, A=A, d=d: 1.0 + (A - 1.0) * sig((t - d) / (0.1 * d))
    S = {k: solve_S(k, N, 1.0, 1e-9) for k in ("wake", "jet", "round")}
    T = {k: solve_S(k, N, 1.0, 1e-7) for k in ("wake", "jet", "round")}
    dt = max(abs(S['wake'] / S[k] / (T['wake'] / T[k]) - 1) for k in ("jet", "round"))
    print(f"     A {A:7.0f} delta {d:5.2f}: wake/plane jet {S['wake']/S['jet']:.4f}  wake/round jet {S['wake']/S['round']:.4f}"
          f"  tolerance change {dt:.1e}")
# ---------- 5. edge-width mixing length (outside class C: a profile functional) ----------
def edge(kind, S, rtol=1e-11):
    def rhs(t, y):
        fv, I = y; fv = max(fv, 0.0)
        w = {"jet": 0.5 * I * fv, "round": (I * fv / t) if t > 0 else 0.0, "wake": t * fv}[kind]
        return [-np.sqrt(S * max(w, 0.0)), fv * (t if kind == "round" else 1.0)]
    ev = lambda t, y: y[0] - 1e-12
    ev.terminal = True
    return solve_ivp(rhs, (0.0, 10.0), [1.0, 0.0], rtol=rtol, atol=1e-14, events=ev).t_events[0][0]
print("5. edge-width mixing length l = beta b, b = the layer's full width (Schlichting's form; outside class C):")
one = lambda t, fv: 1.0
E = {}
for k in ("wake", "jet", "round"):
    Sk = solve_S(k, one, 2.0, 1e-11); E[k] = (Sk, edge(k, Sk))
    print(f"   {k:5s} S/l^2 (l in y_half units) {Sk:.5f}  edge b/y_half {E[k][1]:.5f}")
print(f"   Schlichting's wake (1 - eta^1.5)^2 gives b/y_half = {1 / (1 - 2 ** -0.5) ** (2 / 3):.5f}")
E7 = {k: (solve_S(k, one, 2.0, 1e-8),) for k in ("wake", "jet", "round")}
E7 = {k: (v[0], edge(k, v[0], 1e-8)) for k, v in E7.items()}
for k, nm in (("jet", "plane"), ("round", "round")):
    q = E['wake'][0] * E['wake'][1] ** 2 / (E[k][0] * E[k][1] ** 2)
    q7 = E7['wake'][0] * E7['wake'][1] ** 2 / (E7[k][0] * E7[k][1] ** 2)
    print(f"   wake/{nm} jet at one beta: {q:.4f}  (rtol 1e-8: {q7:.4f}, change {abs(q / q7 - 1):.1e})")
print("rows: plane jet 0.100-0.110, round jet 0.086-0.102, plane wake 0.060-0.105 -> a rule passing the wake with a jet")
print(f"needs wake/plane jet >= {0.060/0.110:.4f} or wake/round jet >= {0.060/0.102:.4f}; class C bound: < 0.5")
