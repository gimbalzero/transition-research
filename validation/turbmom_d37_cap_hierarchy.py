"""D37 check script: what sets the outer cap L_c of the active dissipation length.

Checks, in order (entry D37 in reports/turbmom_derivations.md):
  E1  identity  Lambda_a = (2.86/kappa_0) (nu_t^3/eps)^(1/4) = (2.86/kappa_0) phi^(1/4) l_m   (sympy + numbers)
  E2  log-layer limit and the finite-cap condition phi^(1/4) l_m < kappa_0 y
  E3  centreline (channel/pipe) and Couette-centre limits of Lambda_a
  E4  geometric import factor at a symmetry axis/plane (1 + m)
  H1  attached-eddy hierarchy with a linear total stress: I(s) = s and lambda_top = y_0 (unique)
  H2  plane Couette-Poiseuille: two non-overlapping hierarchies reproduce the exact linear stress
  H3  plane Couette, symmetric overlapping decomposition gives lambda = 2h (and why A9 discards it)
  D   decomposition of Lambda_a/(2.86 y) into phi^(1/4), sqrt(tau/tau_w) and S_log/S on SEEN DNS (no prediction data)
  P   the frozen prediction for Kuroda-Kasagi-Hirata CP3 (CP1, CP2 secondary) (no CP data file is opened; y_0 is the README value)
No solver is run.  No constant is fitted beyond c_L (channel, designated) and the low-Re band (pipe, boundary layer).
"""
import sys
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_wall_budget_dns as M  # noqa: E402
from turbmom_d35_active_length_cap import C, CD, A, PTS, caps  # noqa: E402
from turbmom_midlayer_budget_trends import hoyas_jimenez_cases  # noqa: E402
from turbmom_d35_independent_active_caps import el_khoury_cases  # noqa: E402

F = 2.0
MID = slice(3, 6)  # y/l = 0.4, 0.5, 0.6


def section(t):
    print()
    print("== " + t)


def check(name, ok):
    print("%-72s %s" % (name, "OK" if ok else "FAIL"))
    if not ok:
        raise SystemExit("check failed: " + name)


# ---------------------------------------------------------------- E1, E2
section("E1/E2 identity and log-layer limit (sympy)")
nut, eps, S, y, kap, Cs, CDs, Fs = sp.symbols("nu_t epsilon S y kappa C C_D F", positive=True)
ka = sp.sqrt(Fs * nut * eps / (Cs * CDs))
lam_a = CDs * ka**sp.Rational(3, 2) / eps
K = CDs**sp.Rational(1, 4) * (Fs / Cs)**sp.Rational(3, 4)
check("Lambda_a == K (nu_t^3/eps)^(1/4), K = C_D^(1/4) (F/C)^(3/4)",
      sp.simplify(lam_a / (K * (nut**3 / eps)**sp.Rational(1, 4))) == 1)
phi = sp.symbols("phi", positive=True)  # P/eps, P = nu_t S^2
lm = sp.sqrt(nut / S)
eps_phi = nut * S**2 / phi
check("Lambda_a == K phi^(1/4) l_m with l_m = sqrt(nu_t/S), phi = P/eps",
      sp.simplify(lam_a.subs(eps, eps_phi) / (K * phi**sp.Rational(1, 4) * lm)) == 1)
Kn = float(K.subs({CDs: CD, Cs: C, Fs: F}))
kappa0 = A / Kn
print("constants C = %.4f, C_D = %.4f, F = %g:  K = %.4f,  kappa_0 = 2.86/K = %.4f" % (C, CD, F, Kn, kappa0))
check("kappa_0 within 0.38-0.42 (the log-law kappa the 2.86 y branch implies)", 0.38 < kappa0 < 0.42)
# log layer: nu_t = kappa y u_tau, eps = u_tau^3/(kappa y)  (u_tau = 1)
ll = sp.simplify((K * (nut**3 / eps)**sp.Rational(1, 4)).subs({nut: kap * y, eps: 1 / (kap * y)}))
check("log layer: Lambda_a = K kappa y (= 2.86 y iff kappa = kappa_0)", sp.simplify(ll - K * kap * y) == 0)
# finite cap condition: 1/Lc^2 = 1/Lambda_a^2 - 1/(A y)^2 > 0  <=>  phi^(1/4) l_m < kappa_0 y
l_, y_, p_ = sp.symbols("l y p", positive=True)
inv = 1 / (K * p_**sp.Rational(1, 4) * l_)**2 - 1 / (K * kap * y_)**2
check("1/L_c^2 = (1/K^2)[1/(phi^(1/2) l_m^2) - 1/(kappa_0 y)^2]",
      sp.simplify(inv - (1 / K**2) * (1 / (sp.sqrt(p_) * l_**2) - 1 / (kap * y_)**2)) == 0)

# ---------------------------------------------------------------- E3
section("E3 centreline and Couette-centre limits")
eta = sp.symbols("eta", positive=True)
a1, a3 = sp.symbols("a1 a3", positive=True)
# channel/pipe: tau = 1 - eta (exact), S even about the centre -> S = a1 (1-eta) + a3 (1-eta)^3 + ...
tau_c = 1 - eta
S_c = a1 * (1 - eta) + a3 * (1 - eta)**3
nut_c = sp.limit(tau_c / S_c, eta, 1)
P_c = sp.limit(tau_c * S_c, eta, 1)
check("channel/pipe centre: nu_t -> 1/a1 (finite), P -> 0", sp.simplify(nut_c - 1 / a1) == 0 and P_c == 0)
x = sp.symbols("x", positive=True)  # x = 1 - eta -> 0+
lm_c = sp.limit((sp.sqrt(tau_c) / S_c).subs(eta, 1 - x), x, 0, "+")
lam_c = sp.limit(((tau_c / S_c)**3 / sp.Symbol("eps_c", positive=True)).subs(eta, 1 - x), x, 0, "+")
check("channel/pipe centre: l_m -> infinity but nu_t^3/eps_c finite (Lambda_a finite, eps_c = import)",
      lm_c == sp.oo and lam_c.is_finite)
# Couette: tau = 1 everywhere (outer), S finite at centre: nu_t = 1/S, l_m = nu_t (u_tau = 1)
Sc = sp.symbols("S_c", positive=True)
check("Couette: l_m = sqrt(tau)/S = nu_t/u_tau  (tau = u_tau^2)", sp.simplify(sp.sqrt(1) / Sc - 1 / Sc) == 0)

# ---------------------------------------------------------------- E4
section("E4 transport import at a symmetry plane (m = 0) or axis (m = 1)")
r, f1 = sp.symbols("r f1")
for m in (0, 1):
    Fl = f1 * r  # flux odd about the centre, F ~ f1 r
    T = -sp.diff(r**m * Fl, r) / r**m
    print("m = %d: T(centre) = %s" % (m, sp.simplify(T)))
    check("import at the centre = -(1+m) dF/dr  (m = %d)" % m, sp.simplify(T + (1 + m) * f1) == 0)

# ---------------------------------------------------------------- H1-H3
section("H1 attached-eddy hierarchy with linear total stress (A9)")
s, lam, y0, yy = sp.symbols("s lambda y_0 y", positive=True)
Ifun = sp.Function("I")
# tau(y) = int_{y/lam}^1 I(s)/s ds;  d tau/dy = -I(y/lam)/y ;  set equal to -1/y_0
I_sol = sp.solve(sp.Eq(-Ifun(yy / lam) / yy, -1 / y0), Ifun(yy / lam))[0]  # = y/y_0 = s lam/y_0
lam_sol = sp.solve(sp.Eq(1 - lam / y0, 0), lam)[0]  # tau(lam) = 0 with tau linear
check("I(s) = s lambda/y_0 and tau(lambda) = 0 force lambda_top = y_0, I(s) = s",
      sp.simplify(I_sol - yy / y0) == 0 and lam_sol == y0)
tau_h = sp.integrate(sp.Integer(1), (s, yy / y0, 1))
check("with I(s) = s: tau/tau_w = 1 - y/y_0 exactly", sp.simplify(tau_h - (1 - yy / y0)) == 0)

section("H2 plane Couette-Poiseuille: two hierarchies meeting at the zero-stress plane")
d, tf = sp.symbols("delta tau_f", positive=True)
tm = tf * (2 * d - y0) / y0  # |tau_m| from the exact linear stress
lam_b, lam_t = y0, 2 * d - y0
exact = tf * (1 - yy / y0)
lower = tf * (1 - yy / lam_b)                      # fixed-wall hierarchy, 0 < y < y_0
upper = -tm * (1 - (2 * d - yy) / lam_t)           # moving-wall hierarchy, y_0 < y < 2 delta
check("y < y_0: fixed-wall hierarchy alone = exact stress", sp.simplify(lower - exact) == 0)
check("y > y_0: moving-wall hierarchy alone = exact stress", sp.simplify(upper - exact) == 0)

section("H3 plane Couette (tau uniform): symmetric overlapping decomposition")
h = sp.symbols("h", positive=True)
lamC = sp.solve(sp.Eq((1 - yy / lam) + (1 - (2 * h - yy) / lam), 1), lam)
check("two same-sign hierarchies, equal tops: lambda = 2h (the only symmetric solution)", lamC == [2 * h])
print("A9 (no zero-stress plane -> no top) instead takes Couette as lambda_top -> infinity; "
      "the decomposition is not unique (one hierarchy with lambda -> infinity also gives tau = 1).")

# ---------------------------------------------------------------- D
section("D decomposition on SEEN DNS at y/l = 0.4, 0.5, 0.6 (u_tau = 1, wall units)")
print("Lambda_a/(2.86 y) = phi^(1/4) * sqrt(tau_t/tau_w) * S_log/S * (kappa/kappa_0 = 1);  S_log = 1/(kappa_0 y)")
print("%-24s %7s | %6s %6s %6s | %7s %8s %8s %8s %7s" % (
    "case", "Re_tau", "phi", "sq_tau", "Slog/S", "La/2.86y", "Lc_a", "eps_l", "nut/u l", "identity"))


def decompose(name, mean, bud):
    e, yp, k, tau, shear = mean
    rt = M.friction_reynolds(e, yp)
    tau_i, sh = (np.interp(PTS, e, q) for q in (tau, shear))
    ep = np.interp(PTS, bud[0], bud[1])
    yv = PTS * rt
    nu = tau_i / sh
    ph = tau_i * sh / ep
    lm_ = np.sqrt(nu / sh)
    la_id = Kn * ph**0.25 * lm_
    la_d35 = CD * np.sqrt(F * nu * ep / (C * CD))**1.5 / ep
    ratio = la_id / (A * yv)
    sq = np.sqrt(tau_i)
    slog = 1 / (kappa0 * yv * sh)
    ident = np.max(np.abs(la_id / la_d35 - 1))
    v = 1 / la_id**2 - 1 / (A * yv)**2
    lc = np.where(v > 0, 1 / np.sqrt(np.maximum(v, 1e-30)), np.inf) / rt
    lcm = float(np.mean(lc[MID])) if np.all(np.isfinite(lc[MID])) else np.inf
    out = dict(rt=rt, phi=ph[MID].mean(), sq=sq[MID].mean(), slog=slog[MID].mean(), ratio=ratio[MID].mean(),
               lc=lcm, epsl=float(ep[-1] * rt), nutc=float(nu[-1] / rt), ident=ident)
    print("%-24s %7.0f | %6.3f %6.3f %6.3f | %7.3f %8.3f %8.3f %8.4f %7.1e" % (
        name, rt, out["phi"], out["sq"], out["slog"], out["ratio"], out["lc"], out["epsl"], out["nutc"], ident))
    return out


rows = {}
gens = [("channel", M.lee_moser_cases()), ("channel", hoyas_jimenez_cases()),
        ("pipe", M.pirozzoli_pipe_cases(1)), ("pipe", el_khoury_cases(1)),
        ("bl", M.sillero_cases()), ("couette", M.pirozzoli_couette_cases(1))]
for fam, g in gens:
    for name, mean, bud in g:
        rows[name] = (fam, decompose(name, mean, bud))
check("identity E1 reproduces the D35 Lambda_a to 1e-10 in every case",
      all(r["ident"] < 1e-10 for _, r in rows.values()))
print("(eps_l and nut/u l are the y/l = 0.9 values: eps l/u_tau^3 and nu_t/(u_tau l), the nearest to the centre)")


def near(fam, lo, hi):
    return [r for f, r in rows.values() if f == fam and lo < r["rt"] < hi]


ch = near("channel", 900, 1100)
pi = near("pipe", 900, 1200)
cm = {q: np.mean([r[q] for r in ch]) for q in ("phi", "sq", "slog", "ratio", "epsl", "nutc")}
pm = {q: np.mean([r[q] for r in pi]) for q in ("phi", "sq", "slog", "ratio", "epsl", "nutc")}
print("channel/pipe at Re_tau ~ 1000 (%d channel, %d pipe cases): Lambda_a ratio %.3f = phi^(1/4) %.3f x sqrt(tau) %.3f "
      "x S_log/S %.3f" % (len(ch), len(pi), cm["ratio"] / pm["ratio"], (cm["phi"] / pm["phi"])**0.25,
                          cm["sq"] / pm["sq"], cm["slog"] / pm["slog"]))
print("channel/pipe at y/l = 0.9: eps l/u^3 ratio %.3f, nu_t/(u l) ratio %.3f" % (
    cm["epsl"] / pm["epsl"], cm["nutc"] / pm["nutc"]))
check("sqrt(tau) factor identical in channel and pipe (exact linear stress, viscous part < 1%)",
      abs(cm["sq"] / pm["sq"] - 1) < 0.01)

# ---------------------------------------------------------------- P
section("P frozen prediction: Kuroda-Kasagi-Hirata CP3 (CP1, CP2 secondary) (data/couette_poiseuille_kkh, NOT opened)")
cl = np.array([r["lc"] for f, r in rows.values() if f == "channel"])
print("c_L (designated: channel, all 5 cases, y/h 0.4-0.6): " + " ".join("%.3f" % v for v in cl)
      + "  mean %.3f  min %.3f  max %.3f" % (cl.mean(), cl.min(), cl.max()))


def lowre_factor(fam, target):
    """Cap at Re_tau = target over the family's cap at 550-1000 (log interpolation); pipe and BL only."""
    d = sorted((r["rt"], r["lc"]) for f, r in rows.values() if f == fam and np.isfinite(r["lc"]))
    x = np.log([a for a, _ in d])
    yv = np.array([b for _, b in d])
    ref = np.mean([b for a, b in d if 540 < a < 1050])
    return float(np.interp(np.log(target), x, yv) / ref)


# boundary-layer low-Re rows come from the D35 Schlatter set (SEEN)
for name, mean, bud in M.schlatter_cases():
    rt, res = caps(mean, bud, F)
    rows[name] = ("bl", dict(rt=rt, lc=res["ka"]))

Y0 = {"CP1": (1.556, 148.0), "CP2": (1.813, 152.0), "CP3": (1.974, 154.0)}  # README: y_0/delta, Re_tau,f
# measurement spread of the target, from committed data: the largest disagreement between independent DNS of the
# same active cap at near-matched Re (channel: Hoyas-Jimenez 934 vs Lee-Moser 1001; pipe: El Khoury 999 vs Pirozzoli 1137)
pairs = [("Hoyas–Jiménez 950", "Lee–Moser 1000"), ("El Khoury 1000", "Pirozzoli pipe 1140")]
spreads = [abs(rows[a][1]["lc"] / rows[b][1]["lc"] - 1) for a, b in pairs]
MEAS = max(spreads)
NUM = 0.02  # frozen bound on the reduction's numerical error (every-second-row thinning); above it: unevaluable
print("measurement spread (independent DNS, same quantity): " + ", ".join("%.4f" % v for v in spreads)
      + " -> +-%.3f" % MEAS)
print("numerical error of the later reduction: bound +-%.3f (thinning test; committed thinning changes < 0.001)" % NUM)
pred = {}
for case, (y0d, rtf) in Y0.items():
    y0p = y0d * rtf
    fp, fb = lowre_factor("pipe", y0p), lowre_factor("bl", y0p)
    fmax = max(1.0, fp, fb)
    lo, hi = cl.min(), cl.max() * fmax          # prediction interval (assumptions and constants only)
    cen = 0.5 * (lo + hi)
    flo, fhi = lo * (1 - MEAS - NUM), hi * (1 + MEAS + NUM)
    pred[case] = (cen, lo, hi, flo, fhi, y0d)
    print("%s: y_0 = %.3f delta, y_0+ = %.0f; low-Re factor pipe %.3f, BL %.3f -> x[1, %.3f]" % (
        case, y0d, y0p, fp, fb, fmax))
    print("     A9 prediction  L_c,a/y_0 = %.3f, prediction interval %.3f-%.3f; falsified outside %.3f-%.3f" % (
        cen, lo, hi, flo, fhi))
    print("     in delta: %.2f (interval %.2f-%.2f; falsified outside %.2f-%.2f)" % (
        cen * y0d, lo * y0d, hi * y0d, flo * y0d, fhi * y0d))
    print("     rival R1 (cap scales with half-gap delta): L_c,a/y_0 = %.3f-%.3f;  rival R2: no finite cap" % (
        lo / y0d, hi / y0d))

for case in Y0:
    cen, lo, hi, flo, fhi, y0d = pred[case]
    check("%s: A9 falsification band and rival R1 interval do not overlap" % case, hi / y0d * (1 + MEAS + NUM) < flo)
cen, lo, hi, flo, fhi, y0d = pred["CP3"]
print()
print("FROZEN (decisive): KKH CP3, fixed-wall side, mean over y/y_0 = 0.4, 0.5, 0.6 of the D35 active cap (F = 2):")
print("  L_c,a / y_0 = %.3f; prediction interval %.3f-%.3f; measurement spread +-%.3f; numerical error <= %.3f" % (
    cen, lo, hi, MEAS, NUM))
print("  falsified if the measured mean lies outside %.3f-%.3f y_0 (= %.2f-%.2f delta) or has no finite cap" % (
    flo, fhi, flo * y0d, fhi * y0d))
