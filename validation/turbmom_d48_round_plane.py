"""D48 check script: every defect-only local similarity closure spreads the round jet faster than the plane jet.

Class C_f: scaled stress g = T(f, -f'), no explicit position (D48 section 4). Checks (similarity ODEs of
src/turbmom/sigma.py; no solver is run on a benchmark row):
  1. uniform-nu_t closed forms (sympy): S_round/S_plane = 8(sqrt2-1)/(4 atanh(1/sqrt2)^2) = 1.0664;
  2. E3: theta_r > f on (0, 1] for decreasing test profiles;
  3. the proof's ordering at the plane jet's S, for named members: R_round < R_plane and X_round > X_plane along
     q = 1 - f, and X_round(1/2) > 1;
  4. S_round/S_plane > 1 for 60 seeded random members of C_f at two tolerances;
  5. the top-hat approach to 1 (N(f) large above f = 1 - delta);
  6. section 10: the plane and round small-deficit wakes reduce to the same equation g = S eta f (sympy).
Run: python validation/turbmom_d48_round_plane.py   (a few minutes, single thread)."""
import warnings
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

warnings.filterwarnings("ignore")

# ---------- 1 ----------
xi = sp.symbols("xi", positive=True)
a = sp.atanh(1 / sp.sqrt(2)); c = sp.sqrt(2) - 1
Sp, Sr = 4 * a**2, 8 * c
F = sp.tanh(a * xi) / a; fp = sp.diff(F, xi)
fr = (1 + c * xi**2) ** -2; G = sp.integrate(fr * xi, (xi, 0, xi))
assert sp.simplify(sp.diff(fp, xi) + Sp * F * fp / 2) == 0 and sp.simplify(sp.diff(fr, xi) + Sr * G * fr / xi) == 0
print(f"1. uniform nu_t: S/N plane {float(Sp):.6f}, round {float(Sr):.6f}, round/plane {float(Sr / Sp):.5f}")

# ---------- 2 ----------
x = np.linspace(1e-6, 1, 4001)
print("2. E3 (theta_r > f) on test profiles:")
for k, p in {"gaussian": np.exp(-np.log(2) * x**2), "sech2": 1 / np.cosh(float(a) * x) ** 2,
             "near top-hat": 1 - 0.5 * x**40, "linear": 1 - 0.5 * x}.items():
    Gp = np.concatenate([[0], np.cumsum(0.5 * (p[1:] * x[1:] + p[:-1] * x[:-1]) * np.diff(x))]) + 0.5 * x[0] ** 2
    d = 2 * Gp / x**2 - p
    ok = (1 - p) > 1e-3        # where the profile has started to fall (quadrature error dominates closer to the axis)
    print(f"   {k:12s} min (theta_r - f)/(1 - f) where 1 - f > 1e-3: {np.min(d[ok] / (1 - p[ok])):.4f}; positive: {bool(np.min(d[ok]) > 0)}")


# ---------- solvers (as D45) ----------
def shoot(kind, S, N, m, rtol):
    def rhs(t, y):
        fv, I = y
        w = 0.5 * I * fv if kind == "plane" else ((I * fv / t) if t > 0 else 0.0)
        return [-(S * max(w, 0.0) / N(fv)) ** (1.0 / m), fv * (t if kind == "round" else 1.0)]
    hit = lambda t, y: y[0] - 0.05
    hit.terminal = True
    s = solve_ivp(rhs, (0.0, 1.0), [1.0, 0.0], rtol=rtol, atol=1e-13, method="LSODA", events=hit)
    return s.y[0, -1] if s.t[-1] >= 1.0 else 0.05 - (1.0 - s.t[-1])


def solve_S(kind, N, m, rtol=1e-9):
    return np.exp(brentq(lambda l: shoot(kind, np.exp(l), N, m, rtol) - 0.5, -40.0, 40.0, xtol=1e-12))


def path(kind, S, N, m, qg):
    """X(q) and R(q) along q = 1 - f for one jet at spreading rate S."""
    def rhs(t, y):
        fv, I = y
        w = 0.5 * I * fv if kind == "plane" else ((I * fv / t) if t > 0 else 0.0)
        return [-(S * max(w, 0.0) / N(fv)) ** (1.0 / m), fv * (t if kind == "round" else 1.0)]
    t = np.linspace(0, 1.6, 40001)
    s = solve_ivp(rhs, (0, 1.6), [1, 0], rtol=1e-11, atol=1e-14, t_eval=t, method="LSODA")
    f, I = s.y
    R = np.where(t > 0, S * (0.5 * I if kind == "plane" else I / np.maximum(t, 1e-300)), 0.0)
    q = 1 - f
    return np.interp(qg, q, t), np.interp(qg, q, R)


# ---------- 3 ----------
named = {"uniform nu_t": (lambda f: 1.0, 1.0), "nu_t ~ f^3": (lambda f: f**3, 1.0),
         "nu_t ~ exp(8(f-1))": (lambda f: np.exp(8 * (f - 1)), 1.0), "mixing length l = beta y_half": (lambda f: 1.0, 2.0),
         "step up at f = 0.8": (lambda f: 1 + 99 / (1 + np.exp(-(f - 0.8) / 0.01)), 1.0),
         "step down at f = 0.8": (lambda f: 1 + 99 / (1 + np.exp((f - 0.8) / 0.01)), 1.0),
         "gradient power m = 3": (lambda f: 1.0, 3.0)}
qg = np.linspace(0.005, 0.5, 100)
print("3. ordering at the plane jet's S (proof steps iv-v):")
for nm, (N, m) in named.items():
    S = solve_S("plane", N, m)
    Xp, Rp = path("plane", S, N, m, qg); Xr, Rr = path("round", S, N, m, qg)
    print(f"   {nm:30s} max(R_round - R_plane) {np.max(Rr - Rp):+.2e}  min(X_round - X_plane) {np.min(Xr - Xp):+.2e}  "
          f"X_round(1/2) {Xr[-1]:.4f}  S_round/S_plane {solve_S('round', N, m) / S:.5f}")

# ---------- 4 ----------
rng = np.random.default_rng(48)
R9 = []; R7 = []; fails = 0
for i in range(60):
    m = [1.0, 2.0, rng.uniform(0.5, 3.0)][i % 3]
    if i % 2 == 0:
        A = rng.normal(size=4) * rng.uniform(0.3, 3.0); k = rng.integers(1, 6, size=3); ph = rng.uniform(0, 6.3, 3)
        N = lambda f, A=A, k=k, ph=ph: np.exp(np.clip(A[0] * np.sin(k[0] * np.pi * f + ph[0]) + A[1] * np.sin(k[1] * np.pi * f + ph[1])
                                                    + A[2] * np.cos(k[2] * np.pi * f + ph[2]) + A[3] * f, -30, 30))
    else:
        f0, w, r = rng.uniform(0.52, 0.98), rng.uniform(0.003, 0.05), 10 ** rng.uniform(-3, 3)
        N = lambda f, f0=f0, w=w, r=r: 1 + (r - 1) / (1 + np.exp(-(f - f0) / w))
    try:
        R9.append(solve_S("round", N, m) / solve_S("plane", N, m))
        R7.append(solve_S("round", N, m, 1e-7) / solve_S("plane", N, m, 1e-7))
    except Exception:
        fails += 1
R9, R7 = np.array(R9), np.array(R7)
print(f"4. 60 random members of C_f (seed 48): solved {len(R9)}, failures {fails}; S_round/S_plane min {R9.min():.5f} "
      f"max {R9.max():.5f}; at or below 1: {int((R9 <= 1).sum())}; largest tolerance change {np.max(np.abs(R9 / R7 - 1)):.1e}")

# ---------- 5 ----------
print("5. approach to 1 (N = 1 + (A-1) step at f = 1 - delta: the profile creeps from 1 to 1 - delta, then collapses to 1/2 near xi = 1):")
for A_, d in ((1e1, 0.2), (1e2, 0.1), (1e3, 0.05), (1e4, 0.02)):
    N = lambda f, A_=A_, d=d: 1 + (A_ - 1) / (1 + np.exp(-(f - 1 + d) / (0.1 * d)))
    print(f"   A {A_:7.0f} delta {d:4.2f}: S_round/S_plane {solve_S('round', N, 1.0) / solve_S('plane', N, 1.0):.5f}")
print("row: round/plane 0.82-1.00 (scorecard ratio:round_plane); theorem: every member of C_f gives > 1")

# ---------- 6 (section 10) ----------
xx, rr, Ui, Aa, Bb = sp.symbols("x r U_inf A B", positive=True)
ff = sp.Function("f")
print("6. small-deficit wakes: U_inf du/dx = r^-j d(r^j tau)/dr with u = U_s f(eta), tau = -U_s^2 S eta f(eta):")
for nm, ju, jb, j in (("plane wake", sp.Rational(-1, 2), sp.Rational(1, 2), 0), ("round wake", sp.Rational(-2, 3), sp.Rational(1, 3), 1)):
    Us = Aa * xx**ju; bw = Bb * xx**jb; Sw = sp.simplify(Ui / Us * sp.diff(bw, xx)); et = rr / bw
    res = sp.simplify(Ui * sp.diff(Us * ff(et), xx) - sp.diff(rr**j * Us**2 * (-Sw * et * ff(et)), rr) / rr**j)
    print(f"   {nm}: S = (U_inf/U_s) d(half-width)/dx = {Sw}; residual {res}")
