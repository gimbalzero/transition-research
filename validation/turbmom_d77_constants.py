"""D77 check script: can the Principle's fitted numbers (p, q, c; kappa, A) be derived? Paper only.

No solver is run. No benchmark row is scored. Three committed data files are read for SIGN observations only
(channel and pipe DNS centreline velocity; Klebanoff's intermittency fit), and one committed log line is read as a
SEEN consistency check of an exact closed form. Every number below is either exact algebra on the rule as coded
(src/turbmom/sigma.py), a quadrature of that algebra, or a labelled data reading.

Sections follow reports/turbmom_derivations.md, D77:
  P  the stress-ratio exponent p   (wall branch l = kappa D y tau^p; channel tau = 1 - eta)
  Q  the radius-ratio exponent q   ((r/R)^q; pipe r/R = 1 - eta)
  C  the edge multiple c           (Y = c x the 1% point; closed-form far plane wake of the edge branch)
  K/A  kappa and A
  Z  comparison with the fitted values (printed last, after every derivation)
"""
from pathlib import Path
import re

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
mp.mp.dps = 30
KAPPA, A_DAMP = 0.401, 25.2          # used only where a number needs a kappa (stated at each use)


def fmt(x, n=4):
    return f"{float(x):.{n}f}"


print("D77: derivability of the Principle's constants (paper only; no solver; no scoring)")
print()

# ---------------------------------------------------------------------------------------------------------------
print("P. stress-ratio exponent p")
eta, p, q, y, kap, ut, h, zeta = sp.symbols("eta p q y kappa u_tau h zeta", positive=True)
a = sp.Symbol("a", real=True)

# P1: overlap. Outer, inviscid local equilibrium: S = sqrt(tau)/l, l = kappa y tau^p  ->  kappa y S/u_tau = tau^(1/2-p)
F = (1 - eta) ** (sp.Rational(1, 2) - p)
ser = sp.series(F, eta, 0, 2).removeO()
print(f"P1  kappa*y*S/u_tau = (1-eta)^(1/2-p); series at eta->0: {sp.simplify(ser)}")
print(f"P1  residual of series - (1 + (p - 1/2) eta) = {sp.simplify(ser - (1 + (p - sp.Rational(1, 2)) * eta))}")
print("P1  matching fixes only the leading term (=1 for every p); the O(eta) coefficient p - 1/2 is an outer property")

# P2: P = eps with eps = tau^(3/2)/(kappa y) and S = sqrt(tau)/l  ->  l = kappa y  ->  p = 0
tau, l = sp.symbols("tau l", positive=True)
sol = sp.solve(sp.Eq(tau * sp.sqrt(tau) / l, tau ** sp.Rational(3, 2) / (kap * y)), l)
print(f"P2  P = eps with dissipation length kappa*y gives l = {sol[0]}  (p = 0)")

# P3: exact identity  int_0^1 ((1-eta)^a - 1)/eta d eta = -H_a ; global k budget with P2's eps gives
#     I_outer(p) = (u_tau^3/kappa) * (H_{3/2} - H_{3/2-p})
for av in (-0.5, 0.25, 1.5):
    num = mp.quad(lambda s: ((1 - s) ** av - 1) / s, [0, 1])
    print(f"P3  |int_0^1 ((1-s)^a - 1)/s ds + H_a| < 1e-12 at a = {av:+.2f}: {abs(num + mp.harmonic(av)) < 1e-12}")
Iout = lambda pv: mp.harmonic(1.5) - mp.harmonic(1.5 - pv)
print("P3  I_outer*kappa/u_tau^3 = H_{3/2} - H_{3/2-p} at p = -0.5, 0, 0.5, 1: "
      + ", ".join(fmt(Iout(v), 5) for v in (-0.5, 0.0, 0.5, 1.0)))
print("P3  zero only at p = 0 (H is increasing); a non-zero near-wall surplus I_wall moves the root: p is then fixed by I_wall (measured)")

# P4: S = u_tau/(kappa y) wherever tau falls  ->  sqrt(tau)/l = u_tau/(kappa y)  ->  l = kappa y sqrt(tau_hat): p = 1/2
print("P4  resilient mean shear S = u_tau/(kappa y): l = kappa y tau_hat^(1/2), p = 1/2")

# P5: regularity at the plane. -uv odd, S odd, nu_t even (smooth statistics). Inviscid local equilibrium with
#     l ~ zeta^e (zeta = 1 - eta = tau_hat):  S ~ zeta^(1/2 - e),  nu_t = l sqrt(tau) ~ zeta^(e + 1/2)
adm = []
for twice in range(-12, 13):
    e = sp.Rational(twice, 2)
    sexp, nexp = sp.Rational(1, 2) - e, e + sp.Rational(1, 2)
    s_ok = sexp.is_integer and sexp > 0 and sexp % 2 == 1
    n_ok = nexp.is_integer and nexp >= 0 and nexp % 2 == 0
    if s_ok and n_ok:
        adm.append(e)
print(f"P5  exponents e in [-6, 6] (half-integer steps) with S odd-analytic and nu_t even-analytic: {adm}")
print(f"P5  admissible set equals [-1/2]: {adm == [sp.Rational(-1, 2)]}")
print("P5  so at the plane l ~ zeta^(-1/2); with l = kappa y tau_hat^p and tau_hat = zeta: p = -1/2 (nu_t -> kappa h u_tau)")

# P6: self-referential tau_hat: tau_hat^(1/2 - p) = kappa y S/u_tau  ->  d tau_hat/dS sign
S_ = sp.Symbol("S", positive=True)
th = (kap * y * S_ / ut) ** (1 / (sp.Rational(1, 2) - p))
dth = sp.simplify(sp.diff(th, S_) / th * S_)
print(f"P6  (S/tau_hat) d tau_hat/dS = {dth}: positive (well-posed) iff p < 1/2")
print(f"P6  residual (S/tau_hat) d tau_hat/dS + 2/(2p - 1) = {sp.simplify(dth + 2 / (2 * p - 1))}")

# P8: inviscid wake constant of the Principle in a channel: U_cl+ - (ln Re_tau/kappa + B) -> W(p) = -H_{1/2-p}/kappa
def W(pv, k=KAPPA):
    return -mp.harmonic(0.5 - pv) / k


def W_direct(pv, k=KAPPA, e0=1e-8):
    # defect U_cl - U(eta0) = (1/kappa) int_eta0^1 (1-s)^(1/2-p)/s ds ; W = defect - (-ln eta0)/kappa
    d = mp.quad(lambda s: (1 - s) ** (0.5 - pv) / s, [e0, 0.5, 1])
    return d / k + mp.log(e0) / k


for pv in (-0.5, 0.0, 0.5, 0.75, 1.0):
    print(f"P8  p = {pv:+.3f}: W = -H_(1/2-p)/kappa = {fmt(W(pv), 5)}   direct quadrature {fmt(W_direct(pv) + 0, 5)}  (kappa {KAPPA})")
print("P8  W > 0 iff p > 1/2; W finite iff 1/2 - p > -1, i.e. p < 3/2 (outer similarity)")


def B_of(A, k):
    f = lambda yy: 2.0 / (1.0 + np.sqrt(1.0 + 4.0 * (k * yy * (1.0 - np.exp(-yy / A))) ** 2))
    Y = 1e5
    I = quad(f, 0, 200, limit=400)[0] + quad(f, 200, Y, limit=400)[0]
    return I - np.log(Y) / k


def ucl(path, col_u, col_y=None):
    rows = [ln.split() for ln in path.read_text().splitlines() if ln.strip() and not ln.lstrip().startswith("%")]
    rows = [r for r in rows if re.match(r"^[-+0-9.]", r[0])]
    return float(rows[-1][col_u]), float(rows[-1][col_y]) if col_y is not None else None


Bm = B_of(A_DAMP, KAPPA)
uc_ch, ret_ch = ucl(ROOT / "data/channel_dns/hoyas_jimenez_Re2000.prof", 2, 1)
uc_pi, yp_pi = ucl(ROOT / "data/pipe_dns/Pipe_profiles_Retau2000.dat", 1, 0)
ret_pi = 1972.0                                                       # header of the pipe file
print(f"P8  data (sign only): B(A 25.2, kappa 0.401) of the damped wall law = {fmt(Bm)}")
print(f"P8  data (sign only): channel Hoyas-Jimenez Re_tau {ret_ch:.0f}: U_cl+ {fmt(uc_ch)}, "
      f"U_cl+ - (ln Re_tau/kappa + B) = {fmt(uc_ch - (np.log(ret_ch) / KAPPA + Bm))}")
print()

# ---------------------------------------------------------------------------------------------------------------
print("Q. radius-ratio exponent q")
print(f"Q1  pipe tau_hat(eta) - channel tau_hat(eta) = {sp.simplify((1 - eta) - (1 - eta))}  (both 1 - eta, exact)")
print("Q1  a rule l(y, tau_hat, y+) gives the same U+(eta) in pipe and channel at equal Re_tau; any difference needs r")
print(f"Q1  data (sign only): pipe Pirozzoli Re_tau {ret_pi:.0f}: last-node U+ {fmt(uc_pi)} at y+ {yp_pi:.0f}, "
      f"U_cl+ - (ln Re_tau/kappa + B) = {fmt(uc_pi - (np.log(ret_pi) / KAPPA + Bm))}")
print(f"Q1  pipe minus channel wake at Re_tau ~2000 = "
      f"{fmt((uc_pi - np.log(ret_pi) / KAPPA) - (uc_ch - np.log(ret_ch) / KAPPA))}  (> 0: within tau_hat^(p+q), q > 0)")
print("Q2  regularity at the axis (as P5, r = R zeta): p + q = -1/2; with P5 (p = -1/2): q = 0")
flux = sp.simplify((1 - eta) * (1 - eta) - (1 - eta) ** 2)          # (r/R) * tau_hat - tau_hat^2, pipe r/R = 1 - eta
print(f"Q3  (r tau)/(R tau_w) - tau_hat^2 = {flux}: flux ratio = tau_hat^2, so l = kappa y tau_hat^(2p): q = p")
for pv, label in ((0.5, "p 1/2, q 0"), (0.991, "fitted p + q"), (1.278, "fitted p with q = p")):
    print(f"Q3  inviscid pipe wake W(p+q) for p + q = {pv:.3f} ({label}): {fmt(W(pv), 4)}")
r, R, beta = sp.symbols("r R beta", positive=True)
yy = R - r
area_annular = beta * yy / R * (R**2 - r**2) / 2
area_planar = beta * yy**2
fac = sp.sqrt(sp.simplify(area_annular / area_planar))
print(f"Q4  sector-area size factor sqrt(A_annular/A_planar) = {sp.simplify(fac)}  (= sqrt((1 + r/R)/2))")
e_ = sp.Symbol("e", positive=True)
f_area = sp.sqrt(1 - e_ / 2)
print(f"Q4  pipe (r/R = 1 - eta): area factor series {sp.series(f_area, e_, 0, 2).removeO()}; "
      "first-order equivalent q: area 1/4, geometric mean of radial and top extents 1/2, smaller extent 1")
print("Q4  three size measures, three values: the construction does not select one")
print("Q5  round jet: l ~ xi^q at the axis, S ~ xi, nu_t = l^2|S| ~ xi^(2q+1): even-analytic and finite non-zero "
      "iff q = -1/2; even-analytic and vanishing iff q = 1/2, 3/2, ...; plane jet (q = 0): nu_t ~ |xi| (kink)")
print()

# ---------------------------------------------------------------------------------------------------------------
print("C. edge multiple c (far plane wake, edge branch Lambda = kappa (Y^2 - xi^2)/(2Y); the code's similarity form)")
xi, Y, sig, kk = sp.symbols("xi Y sigma kappa", positive=True)
G = sp.sqrt(Y) / kk * (sp.atanh(sp.sqrt(xi / Y)) - sp.atan(sp.sqrt(xi / Y)))
Lam = kk * (Y**2 - xi**2) / (2 * Y)
print(f"C1  dG/dxi - sqrt(xi)/(2 Lambda) = {sp.simplify(sp.diff(G, xi) - sp.sqrt(xi) / (2 * Lam))}")
fsol = (1 - sp.sqrt(sig) * G) ** 2
res = sp.simplify(sp.expand(sig * xi * fsol - Lam**2 * sp.diff(fsol, xi) ** 2))
print(f"C1  sigma xi f - Lambda^2 f'^2 for f = (1 - sqrt(sigma) G)^2: {res}")
uu = sp.Symbol("u", positive=True)
print(f"C1  lim u->1- of artanh(u) - arctan(u) is infinite: {sp.limit(sp.atanh(uu) - sp.atan(uu), uu, 1, '-') == sp.oo}; "
      "G diverges at Y, so the front xi_f (f = 0) lies strictly inside Y; Y = xi_f has no solution")

g = lambda u: np.arctanh(u) - np.arctan(u)
RAT = 0.9 / (1 - 1 / np.sqrt(2))                # sqrt(f): 1 -> 0.1 at the 1% point, 1 -> 1/sqrt(2) at xi = 1


def wake(c, thr=0.01):
    u1 = 1 / np.sqrt(c)
    uh = brentq(lambda u: g(u1) / g(u) - (1 - np.sqrt(thr)) / (1 - 1 / np.sqrt(2)), 1e-6, u1 * (1 - 1e-14))
    Yv = 1 / uh**2
    uf = brentq(lambda u: g(u) - g(u1) / (1 - np.sqrt(thr)), u1, 1 - 1e-15)
    s_k2 = ((1 - np.sqrt(thr)) / (np.sqrt(Yv) * g(u1))) ** 2
    return Yv, Yv / c, uf**2 * Yv, s_k2


for cv in (1.001, 1.01, 1.05, 1.2, 1.5, 2.0):
    Yv, x1, xf, sk = wake(cv)
    print(f"C2  c {cv:.3f}: Y {fmt(Yv)}  xi_1% {fmt(x1)}  xi_f {fmt(xf)}  xi_f/xi_1% {fmt(xf / x1)}  sigma/kappa^2 {fmt(sk)}")
print("C2  c <= 1 would put Y at or inside the 1% point while the front lies inside Y: contradiction; c > 1 is necessary")
print("C2  sigma -> 0 as c -> 1+; sigma/kappa^2 rises monotonically with c: the far-wake spreading is a function of (kappa, c)")
print("C3  momentum integral / deficit flux: built into the similarity form for every c (no condition on c)")
print("C4  similarity solution exists for every c > 1 (closed form above): self-similarity does not select c")
print("C5  BL: H(y, Y - y)/y = 1 - y/Y -> 1 at the wall for every Y: matching does not involve c")
print()
print("C6  the same physical edge under other thresholds (model's own far-wake profile; Y fixed by c at 1%):")
Yref, x1ref, _, _ = wake(1.118)
for thr in (0.005, 0.01, 0.02, 0.05):
    # xi_thr from sqrt(f) = sqrt(thr): G(xi_thr)/G(xi=1) = (1 - sqrt(thr))/(1 - 1/sqrt(2))
    uh = np.sqrt(1 / Yref)
    ut_ = brentq(lambda u: g(u) / g(uh) - (1 - np.sqrt(thr)) / (1 - 1 / np.sqrt(2)), uh, 1 - 1e-15)
    print(f"C6  threshold {thr:.3f}: xi_thr {fmt(ut_**2 * Yref)}, equivalent multiple Y/xi_thr {fmt(Yref / (ut_**2 * Yref))}")
print("C6  c and the 1% convention are one constant")

gam = np.loadtxt(ROOT / "data/zpg_klebanoff1955/gamma.csv", delimiter=",", skiprows=1)
yk, gk = gam[:, 0], gam[:, 1]
j = int(np.argmax(gk < 0.01))
y01 = float(np.interp(0.01, [gk[j], gk[j - 1]], [yk[j], yk[j - 1]]))
print(f"C7  data (measured input, NOT a derivation): Klebanoff fit gamma = 0.01 at y/delta = {fmt(y01, 3)} "
      "(delta in Klebanoff's convention; the 1% intermittency threshold is a choice)")
print()

# ---------------------------------------------------------------------------------------------------------------
print("K/A. kappa and A")
yp_, Ad = sp.symbols("y_plus A", positive=True)
lvd = kap * yp_ * (1 - sp.exp(-yp_ / Ad))
lead = sp.series(lvd**2, yp_, 0, 5).removeO()
print(f"A1  near-wall -uv+ = l+^2 (S+ = 1): leading term {sp.factor(lead)}; residual against kappa^2 y+^4/A^2 = "
      f"{sp.simplify(lead - kap**2 * yp_**4 / Ad**2)}: y^4 for every A (R7 met, A free)")
for Av in (20.0, 25.2, 26.0, 30.0):
    print(f"A2  B(A = {Av:.1f}, kappa 0.401) = {fmt(B_of(Av, KAPPA))}")
print("A2  B increases monotonically with A: A is equivalent to the measured additive constant B")
print("K1  overlap matching gives the log law with kappa free (no computation)")
print()

# ---------------------------------------------------------------------------------------------------------------
print("Z. AFTER the derivations: comparison with the fitted values")
print("Z   fitted p 0.639: inside the bracket 1/2 < p < 3/2 (P8 sign + outer similarity); P2 0, P4 1/2, P5 -1/2, P6 < 1/2")
print(f"Z   fitted p 0.639: inviscid channel wake W = {fmt(W(0.639), 4)}")
print("Z   fitted q 0.352: Q1 sign (> 0) agrees; Q2 0, Q3 0.639 (SEEN, R02), Q4 1/4 | 1/2 | 1, Q5 -1/2")
print(f"Z   fitted q 0.352: inviscid pipe wake W(p+q) = {fmt(W(0.991), 4)}")
Yv, x1, xf, sk = wake(1.118)
print(f"Z   fitted c 1.118: > 1 as C2 requires; far wake Y {fmt(Yv)}, xi_1% {fmt(x1)}, xi_f {fmt(xf)}, "
      f"sigma/kappa^2 {fmt(sk)}, sigma at kappa 0.401 {fmt(sk * KAPPA**2)}")
logl = (ROOT / "validation/turbmom_d59_compare.log").read_text()
mS = re.search(r"plane_wake: Principle S (\S+) / (\S+)", logl)
print(f"Z   SEEN consistency: committed solver log turbmom_d59_compare.log gives plane_wake Principle S {mS.group(1)} / {mS.group(2)}")
print("Z   fitted c 1.118 vs C7's 1.109: a measured input with a chosen threshold; recorded, not a derivation")
print("Z   kappa 0.401, A 25.2: not derived (K3, A4)")
