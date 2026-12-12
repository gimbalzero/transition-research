"""D51 check script: the round jet spreads faster than the plane jet for every member of C_mono.

C_mono: the members of D45's class C with H2 dropped (not a subset of class C as D45 defines it) whose nu_t (or l)
does not increase outward at fixed defect (Phi non-decreasing in xi),
with a regular axis. Checks (similarity ODEs; no benchmark row is solved):
  1. axis asymptotics of proof step (i): X(q) (q/kappa)^(-1/beta) -> 1 and R(q) / ((S/2)(q/kappa)^(1/beta)) -> 1 as q -> 0;
  2. proof steps (ii)-(iii): at S_tilde = S_plane (1 + eps), X_round > X_plane and R_round < R_plane along q, for eps 1e-2
     and 0 (the limit), named members;
  3. 60 seeded random members of C_mono: S_round/S_plane > 1 at two tolerances;
  4. a member that violates (M) (non-monotone, from the D48 sketches) for contrast: not covered, value reported;
  5. whether the committed measured nu_t profiles meet (M) as functions of position (HCG 1994 round jet; Gutmark &
     Wygnanski 1976 plane jet, AGARD SHL31): reported, not assumed.
Run: python validation/turbmom_d51_cmono.py   (about 10 minutes, single thread).
"""
import warnings
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

warnings.filterwarnings("ignore")


def rhs_of(kind, S, N, m):
    def rhs(t, y):
        fv, I = y
        w = 0.5 * I * fv if kind == "plane" else ((I * fv / t) if t > 0 else 0.0)
        return [-(S * max(w, 0.0) / N(t, fv)) ** (1.0 / m), fv * (t if kind == "round" else 1.0)]
    return rhs


def shoot(kind, S, N, m, rtol):
    hit = lambda t, y: y[0] - 0.05
    hit.terminal = True
    s = solve_ivp(rhs_of(kind, S, N, m), (0.0, 1.0), [1.0, 0.0], rtol=rtol, atol=1e-13, method="LSODA", events=hit)
    return s.y[0, -1] if s.t[-1] >= 1.0 else 0.05 - (1.0 - s.t[-1])


def solve_S(kind, N, m, rtol=1e-9):
    return np.exp(brentq(lambda l: shoot(kind, np.exp(l), N, m, rtol) - 0.5, -40.0, 40.0, xtol=1e-12))


def path(kind, S, N, m, qg):
    stop = lambda t, y: y[0] - 0.45
    stop.terminal = True
    s = solve_ivp(rhs_of(kind, S, N, m), (0, 2.0), [1, 0], rtol=1e-11, atol=1e-14, method="LSODA", events=stop,
                  dense_output=True)
    t = np.linspace(0, s.t[-1], 20001); f, I = s.sol(t)
    R = np.where(t > 0, S * (0.5 * I if kind == "plane" else I / np.maximum(t, 1e-300)), 0.0)
    return np.interp(qg, 1 - f, t), np.interp(qg, 1 - f, R)


named = {"nu ~ 1/(1 + 2 xi)": (lambda x, f: 1 / (1 + 2 * x), 1.0),
         "nu ~ exp(-xi^2) (1 + f)": (lambda x, f: np.exp(-x * x) * (1 + f), 1.0),
         "nu step down x0.1 at xi 0.5": (lambda x, f: 0.1 + 0.9 / (1 + np.exp((x - 0.5) / 0.02)), 1.0),
         "l^2 ~ 1 - 0.5 xi (mixing length)": (lambda x, f: max(1 - 0.5 * x, 0.05), 2.0),
         "nu ~ (1 + xi)^-3 exp(2 f)": (lambda x, f: (1 + x) ** -3 * np.exp(2 * f), 1.0)}

# 1
print("1. axis asymptotics (proof step i): ratios to the leading-order forms at q = 1e-6, 1e-5, 1e-4\n   (values at q = 1e-6 are limited by the interpolation of X(q) on the solution grid; the trend is what is checked)")
qs = np.array([1e-6, 1e-5, 1e-4])
for nm, (N, m) in named.items():
    S = solve_S("plane", N, m); N0 = N(0.0, 1.0); beta = 1 + 1 / m; kap = (S / (2 * N0)) ** (1 / m) / beta
    for kind in ("plane", "round"):
        X, R = path(kind, S, N, m, qs)
        lead = (qs / kap) ** (1 / beta)
        print(f"   {nm:28s} {kind:5s} X/lead {np.round(X / lead, 4).tolist()}  R/((S/2) lead) {np.round(R / (S / 2 * lead), 4).tolist()}")

# 2
qg = np.linspace(0.002, 0.5, 120)
print("2. ordering along q (proof steps ii-iii): round at S_plane against plane at S_plane (1 + eps)\n   (the eps = 0 margins, 1e-6 to 1e-5, are at the interpolation resolution of the paths)")
for nm, (N, m) in named.items():
    S = solve_S("plane", N, m)
    Xr, Rr = path("round", S, N, m, qg)
    for eps in (1e-2, 0.0):
        Xp, Rp = path("plane", S * (1 + eps), N, m, qg)
        print(f"   {nm:28s} eps {eps:5.0e}: max(R_r - R_p) {np.max(Rr - Rp):+.2e}  min(X_r - X_p) {np.min(Xr - Xp):+.2e}")

# 3
rng = np.random.default_rng(49)
R9 = []; R7 = []
for i in range(60):
    m = [1.0, 2.0, rng.uniform(0.5, 3.0)][i % 3]; k = i % 3
    if k == 0:
        x0, w, r = rng.uniform(0.05, 1.0), rng.uniform(0.003, 0.1), 10 ** rng.uniform(-3, 0); g = rng.normal(size=2)
        N = lambda x, f, x0=x0, w=w, r=r, g=g: (r + (1 - r) / (1 + np.exp((x - x0) / w))) * np.exp(g[0] * f + g[1] * f * f)
    elif k == 1:
        p, e = rng.uniform(0, 4), rng.uniform(0.01, 1); g = rng.normal(size=2) * 2
        N = lambda x, f, p=p, e=e, g=g: (1 + x / e) ** (-p) * np.exp(g[0] * f + g[1] * np.sin(5 * f))
    else:
        a, b = np.sort(rng.uniform(0.05, 1.2, 2)); r1, r2 = 10 ** rng.uniform(-2, 0, 2)
        N = lambda x, f, a=a, b=b, r1=r1, r2=r2: 1 - (1 - r1) / (1 + np.exp(-(x - a) / 0.01)) - (r1 - r1 * r2) / (1 + np.exp(-(x - b) / 0.01))
    R9.append(solve_S("round", N, m) / solve_S("plane", N, m))
    R7.append(solve_S("round", N, m, 1e-7) / solve_S("plane", N, m, 1e-7))
R9, R7 = np.array(R9), np.array(R7)
print(f"3. 60 random members of C_mono (seed 49): S_round/S_plane min {R9.min():.5f} max {R9.max():.5f}; at or below 1: "
      f"{int((R9 <= 1).sum())}; largest tolerance change {np.max(np.abs(R9 / R7 - 1)):.1e}")

# 4
nodes = np.linspace(0, 1.6, 9); c = np.array([-7.6, 10.46, 12.0, -12.0, 12.0, -0.11, -12.0, 12.0, -12.0])
N = lambda x, f: np.exp(np.interp(x, nodes, c))
print(f"4. not covered (violates M: huge-tiny-huge in xi, the D48 sketch minimiser): S_round/S_plane "
      f"{solve_S('round', N, 1.0) / solve_S('plane', N, 1.0):.5f} (reported only)")

# 5
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
blocks, cur = {}, None
for line in open(ROOT / "data" / "free_shear_agard" / "SHL31_planejet.dat"):
    if line.startswith("# eta"):
        cur = line.split()[-1]; blocks[cur] = []
    elif not line.startswith("#") and line.strip() and cur:
        blocks[cur].append([float(v) for v in line.split()])
bk = {kk: np.array(v) for kk, v in blocks.items()}
xi = np.linspace(0, min(bk["U"][:, 1].max(), bk["u'v'"][:, 1].max()), 300)
U = np.interp(xi, bk["U"][:, 1], bk["U"][:, 2]); uv = np.abs(np.interp(xi, bk["u'v'"][:, 1], bk["u'v'"][:, 2]))
x = xi / np.interp(0.5, U[::-1], xi[::-1]); nut_p = uv / np.maximum(-np.gradient(U, x), 1e-9)
d = np.genfromtxt(ROOT / "data" / "round_jet_hcg1994" / "profiles_lda.csv", delimiter=",", names=True)
xr = d["eta"] / np.interp(0.5, d["U_Uc"][::-1], d["eta"][::-1]); pr = -np.gradient(d["U_Uc"], xr)
nut_r = np.where(pr > 1e-6, d["uv_Uc2"] / np.maximum(pr, 1e-12), np.nan)
print("5. measured nu_t / nu_t(xi = 1) as a function of position (condition M needs it non-increasing in xi):")
for nm, xx, nn in (("plane jet, Gutmark & Wygnanski 1976 (SHL31)", x, nut_p), ("round jet, HCG 1994 LDA fits", xr, nut_r)):
    i1 = np.argmin(np.abs(xx - 1)); g = [0.2, 0.3, 0.5, 0.7, 1.0, 1.3, 1.6]
    v = [nn[np.argmin(np.abs(xx - q))] / nn[i1] for q in g]
    rises = [f"{g[i]}->{g[i + 1]}" for i in range(len(g) - 1) if v[i + 1] > v[i]]
    print(f"   {nm:45s} " + " ".join(f"{q}:{w:.3f}" for q, w in zip(g, v)) + f"   rises: {rises or 'none'}")
