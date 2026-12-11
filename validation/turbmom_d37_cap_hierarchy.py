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
  L   limits: wall, laminar/low-Re, high-Re trend of c_L, y_0 -> infinity, y_0 -> h; A9 == cpflow cap 'W' (2W = y_0)
  R   rival separation on the committed Couette-Poiseuille inventory (README values only; no CP data file is opened)
No solver is run.  Revised after the judge's DERIVATION report (UNSOUND): no prediction is frozen; the entry is OPEN.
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

# ---------------------------------------------------------------- L
section("L limits")
yv, Lc, y0s, hs, tw, Gs = sp.symbols("y L_c y_0 h tau_w G", positive=True)
lam_f = 1 / sp.sqrt(1 / (A * yv)**2 + 1 / Lc**2)
check("wall limit: Lambda/(2.86 y) -> 1 as y -> 0 for any finite cap", sp.limit(lam_f / (A * yv), yv, 0) == 1)
CLs = sp.Symbol("c_L", positive=True)
check("y_0 -> infinity (Couette limit of cap = c_L y_0): Lambda -> 2.86 y",
      sp.simplify(sp.limit(lam_f.subs(Lc, CLs * y0s), y0s, sp.oo) - A * yv) == 0)
check("y_0 -> h (channel): cap = c_L h", sp.simplify((CLs * y0s).subs(y0s, hs) - CLs * hs) == 0)
# laminar / low-Re limit: nu_t -> 0 at fixed eps gives Lambda_a -> 0 (r -> 0): the active cap is undefined there
check("laminar limit: Lambda_a = K (nu_t^3/eps)^(1/4) -> 0 as nu_t -> 0 (active cap undefined, not infinite)",
      sp.limit(K * (nut**3 / eps)**sp.Rational(1, 4), nut, 0) == 0)
# A9 (total-stress zero inside the region) is cpflow's cap 'W': W = int_0^{y_0} |tau| dy / tau_w = y_0/2, L_eps cap = 2W
W = sp.integrate(tw * (1 - yv / y0s), (yv, 0, y0s)) / tw
check("linear stress with an interior zero: cpflow cap 'W' = y_0/2, so the dissipation cap 2W = y_0 (A9 with c_L = 1)",
      sp.simplify(2 * W - y0s) == 0)
Wc = sp.integrate(tw, (yv, 0, hs)) / tw
check("plane Couette: cap 'W' gives 2W = 2h (the R_2h rival of test A); A9 gives no top", sp.simplify(2 * Wc - 2 * hs) == 0)
# Couette-type (same-sign) stress tau = tau_w (1 - y/y_ext), y_ext = tau_w/G > 2h: 'W' region [0, s_sp]
ye = sp.symbols("y_ext", positive=True)
t2 = 1 - 2 * hs / ye
ssp = 2 * hs / (1 + t2)
W_ct = sp.simplify(sp.integrate(1 - yv / ye, (yv, 0, ssp)))
print("Couette-type region of the larger-stress wall: 2W = %s ; A9-ext: y_ext ; A9-inf: none" % sp.simplify(2 * W_ct))
check("Couette-type: 2W -> 2h as y_ext -> infinity while A9-ext -> infinity (the two rules separate)",
      sp.limit(2 * W_ct, ye, sp.oo) == 2 * hs)

cl_rows = sorted((r["rt"], r["lc"]) for f, r in rows.values() if f == "channel")
x = np.log([a for a, _ in cl_rows])
cv = np.array([b for _, b in cl_rows])
slope, icpt = np.polyfit(x, cv, 1)
print("c_L (channel active cap / h) by Re_tau: " + ", ".join("%.0f: %.3f" % ab for ab in cl_rows))
print("trend: %+.4f per e-fold of Re_tau (5 cases, 2 codes); residual rms %.4f; values not monotonic" % (
    slope, float(np.sqrt(np.mean((cv - (icpt + slope * x))**2)))))
print("high-Re limit of c_L: NOT established (one case above Re_tau 2004); extrapolated 1e4: %.3f, 1e5: %.3f" % (
    icpt + slope * np.log(1e4), icpt + slope * np.log(1e5)))
lo_pair = abs(rows["El Khoury 180"][1]["lc"] / rows["Pirozzoli pipe 180"][1]["lc"] - 1)
hi_pair = abs(rows["El Khoury 1000"][1]["lc"] / rows["Pirozzoli pipe 1140"][1]["lc"] - 1)
print("measurement spread of an active cap between independent DNS: Re_tau 180 pipe pair %.3f; Re_tau 1000 pipe pair "
      "%.3f" % (lo_pair, hi_pair))
print("  the Re_tau 1000 pair differs in phi by %.2f and in eps l/u^3 (y/l 0.9) by %.2f: these cancel in the cap" % (
    abs(rows["El Khoury 1000"][1]["phi"] / rows["Pirozzoli pipe 1140"][1]["phi"] - 1),
    abs(rows["El Khoury 1000"][1]["epsl"] / rows["Pirozzoli pipe 1140"][1]["epsl"] - 1)))

# ---------------------------------------------------------------- R
section("R rival separation, committed Couette-Poiseuille inventory (README values; no CP data file opened)")
# KKH README: zero of total stress, zero of -<uv>, U maximum, all in delta from the fixed wall; gap = 2 delta
KKH = {"CP1": (1.556, 1.573, 1.471), "CP2": (1.813, 1.899, 1.659), "CP3": (1.974, None, 1.974)}
NEED = slope * 0 + (cv.max() / cv.min() - 1) + lo_pair + 0.02  # c_L range + low-Re measurement spread + numerical
print("smallest separation a cap test can resolve without any low-Re correction: %.3f "
      "(c_L range %.3f + spread %.3f + numerical 0.020)" % (NEED, cv.max() / cv.min() - 1, lo_pair))
print("case  A9 total-stress zero | uv zero (reading B) | U max | 2W (cap 'W') | gap 2d | half-gap d   (relative to A9)")
sep = {}
for c, (y0v, yuv, yum) in KKH.items():
    rel = {"uv": None if yuv is None else yuv / y0v - 1, "Umax": yum / y0v - 1, "2W": 0.0,
           "gap": 2 / y0v - 1, "half": 1 / y0v - 1}
    sep[c] = rel
    print("%s   %.3f | %s | %+.3f | %+.3f | %+.3f | %+.3f" % (
        c, y0v, "no zero -> no cap" if rel["uv"] is None else "%+.3f" % rel["uv"], rel["Umax"], rel["2W"],
        rel["gap"], rel["half"]))
ok_um = [c for c in KKH if abs(sep[c]["Umax"]) > NEED]
ok_gap = [c for c in KKH if abs(sep[c]["gap"]) > NEED]
print("separated from U max: %s; from the gap: %s; from cap 'W': none (same rule); from the half-gap: all" % (
    ok_um or "none", ok_gap or "none"))
print("reading B (zero of -<uv>) separated from A9: CP3 only (qualitative: finite cap vs none); CP2 by %+.3f" % sep["CP2"]["uv"])
check("no committed case separates A9 from U max or from cap 'W'", not ok_um)
print("other directories: Corenflos (hot-wire, no eps); CPQS (zero-stress plane at the wall by design, no eps); "
      "Cheng 2023, Zhang 2024 (tables only). None has budgets.")
print()
print("D37 status: OPEN. A9 with an interior zero is cpflow's cap 'W'; the rules differ only for same-sign stress "
      "(Couette-type), where no committed blind budget data exist.")
