"""D79 check script (paper only): exact algebra of the k-omega (1988) skeleton's canonical states and the K1 table.

Frozen conditions: reports/turbmom_derivations.md D79 section 0 (commit f9f8110). No solver is run, the inner layer is
NOT integrated (K2 waits for the judge), no DNS column is used, no held-out data are read.

Parts
  P1  homogeneous shear: fixed point of the omega equation, its stability, a1, Sk/eps, P/eps, closed-form relaxation
  P2  exact identity P/eps = a1 * Sk/eps, checked on the theory logs (consistency of the source, not a test)
  P3  isotropic decay: k ~ t^(-beta*/beta) exactly
  P4  decay exponent from u^2 L^m = const with eps ~ u^3/L: Saffman (m 3) 6/5, Loitsyansky (m 5) 10/7
  P5  log layer: the constant-stress log solution and kappa^2 = (beta/beta* - alpha) sqrt(beta*)/sigma
  P6  smooth wall: omega = 6 nu/(beta y^2), k ~ y^m with m(m-1) = 6 beta*/beta, -uv ~ y^(m+2)
  K1  constants for every frozen window x invariant, admissibility, spreads
"""
import re
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
FP = ROOT / "reports" / "turbmom_ops" / "first_principles"
KAPPA = sp.Rational(384, 1000)   # measured, Lee & Moser 2015 (frozen in D79 section 0)
B_REQ = 4.27                     # measured, same fit (frozen); used here only to print the K2 band

a, b, bs, sig, S, t, y, kap, nu = sp.symbols("alpha beta beta_s sigma S t y kappa nu", positive=True)
w, k = sp.Function("w"), sp.Function("k")

print("D79 canonical-limit constants of the k-omega (1988) skeleton: exact algebra and K1 table")
print("frozen at f9f8110 (section 0); kappa = 0.384, B_req = 4.27 (Lee & Moser 2015); K2 not run\n")

# ---------------------------------------------------------------- P1 homogeneous shear
# dk/dt = (k/w) S^2 - bs k w ; dw/dt = a S^2 - b w^2   (alpha (w/k) nu_t S^2 = alpha S^2)
winf = S * sp.sqrt(a / b)
print("P1  fixed point residual a S^2 - b winf^2 =", sp.simplify(a * S**2 - b * winf**2))
lin = sp.diff(a * S**2 - b * sp.Symbol("W")**2, sp.Symbol("W")).subs(sp.Symbol("W"), winf)
print("P1  linearised rate at the fixed point = -2 S sqrt(alpha beta):", sp.simplify(lin + 2 * S * sp.sqrt(a * b)) == 0)
a1 = sp.simplify(S / winf)
Ske = sp.simplify(S / (bs * winf))
Pe = sp.simplify((S / winf) ** 2 / bs)
print("P1  residual a1 - sqrt(beta/alpha) =", sp.simplify(a1 - sp.sqrt(b / a)))
print("P1  residual Sk/eps - sqrt(beta/alpha)/beta* =", sp.simplify(Ske - sp.sqrt(b / a) / bs))
print("P1  residual P/eps - beta/(alpha beta*) =", sp.simplify(Pe - b / (a * bs)))
c0 = sp.Symbol("c0")
wsol = winf / sp.tanh(sp.sqrt(a * b) * S * t + c0)   # coth branch (w above the fixed point)
wsol2 = winf * sp.tanh(sp.sqrt(a * b) * S * t + c0)  # tanh branch (w below)
print("P1  closed-form relaxation, coth branch: ODE residual =",
      sp.simplify(sp.diff(wsol, t) - (a * S**2 - b * wsol**2)))
print("P1  closed-form relaxation, tanh branch: ODE residual =",
      sp.simplify(sp.diff(wsol2, t) - (a * S**2 - b * wsol2**2)))
# inverse map (two theory numbers -> beta/alpha, beta*)
A1, SKE = sp.symbols("a1 SkE", positive=True)
print("P1  inverse map: beta/alpha = a1^2, beta* = a1/(Sk/eps); residuals",
      sp.simplify(sp.sqrt(A1**2) - A1), sp.simplify((A1 / (A1 / SKE)) - SKE))

# ---------------------------------------------------------------- P2 source consistency
def parse_mean(path):
    txt = path.read_text()
    b12 = float(re.search(r"b12\s+(\S+)\s+\S+", txt).group(1))
    sq = float(re.search(r"Sq2_eps\s+(\S+)\s+\S+", txt).group(1))
    pe = float(re.search(r"P_eps\s+(\S+)\s+\S+", txt).group(1))
    return b12, sq, pe


def parse_row(path, st):
    for line in path.read_text().splitlines():
        m = re.match(r"\s*St\s+(\S+)\s+b12\s+(\S+).*P/eps\s+(\S+)\s+Sq2/eps\s+(\S+)", line)
        if m and abs(float(m.group(1)) - st) < 1e-9:
            return float(m.group(2)), float(m.group(4)), float(m.group(3))
    raise SystemExit(f"row St {st} not found in {path}")


WIN = {
    "W_mean": (parse_mean(FP / "fp31_edqnm_score_N48_kp6.log"), "fp31_edqnm_score_N48_kp6.log model column, St 8-14 mean"),
    "W_8": (parse_row(FP / "fp29_run_N48_kp6.log", 8.0), "fp29_run_N48_kp6.log row St 8.00"),
    "W_14": (parse_row(FP / "fp29_run_N48_kp6.log", 14.0), "fp29_run_N48_kp6.log row St 14.00"),
    "W_box": (parse_mean(FP / "fp31_edqnm_score.log"), "fp31_edqnm_score.log model column (N 32), St 8-14 mean"),
}
print()
for name, ((b12, sq, pe), src) in WIN.items():
    a1v, skv = 2 * abs(b12), sq / 2
    print(f"P2  {name:7s} a1 {a1v:.4f}  Sk/eps {skv:.4f}  a1*Sk/eps {a1v * skv:.4f}  logged P/eps {pe:.4f}  "
          f"rel diff {abs(a1v * skv - pe) / pe:.4f}   [{src}]")

# ---------------------------------------------------------------- P3 decay
T0 = sp.Symbol("t", positive=True)
wd = 1 / (b * T0)
kd = T0 ** (-bs / b)
print("\nP3  decay: residual dw/dt + beta w^2 =", sp.simplify(sp.diff(wd, T0) + b * wd**2))
print("P3  decay: residual dk/dt + beta* k w =", sp.simplify(sp.diff(kd, T0) + bs * kd * wd))

# ---------------------------------------------------------------- P4 invariants
m_, n_, p_ = sp.symbols("m n p", positive=True)
# u^2 = t^(-n), L = t^p ; u^2 L^m const -> -n + m p = 0 ; d(u^2)/dt ~ u^3/L -> -n - 1 = -3n/2 - p
sol = sp.solve([-n_ + m_ * p_, -n_ - 1 + sp.Rational(3, 2) * n_ + p_], [n_, p_], dict=True)[0]
nexpr = sp.simplify(sol[n_])
print("\nP4  n(m) =", nexpr, "; L ~ t^", sp.simplify(sol[p_]))
nS, nL = nexpr.subs(m_, 3), nexpr.subs(m_, 5)
print("P4  Saffman (m 3): n =", nS, "; residual n - 6/5 =", sp.simplify(nS - sp.Rational(6, 5)))
print("P4  Loitsyansky (m 5): n =", nL, "; residual n - 10/7 =", sp.simplify(nL - sp.Rational(10, 7)))

# ---------------------------------------------------------------- P5 log layer (wall units, nu = 1 neglected)
ut = 1
kl = ut**2 / sp.sqrt(bs)
wl = ut / (sp.sqrt(bs) * kap * y)
nut = kl / wl
Sl = ut / (kap * y)
print("\nP5  constant stress: residual nu_t S - 1 =", sp.simplify(nut * Sl - 1))
reskeq = nut * Sl**2 - bs * kl * wl + sp.diff(sp.Symbol("ss") * nut * sp.diff(kl, y), y)
print("P5  k equation residual =", sp.simplify(reskeq))
resw = a * Sl**2 - b * wl**2 + sp.diff(sig * nut * sp.diff(wl, y), y)
kap2 = sp.solve(sp.Eq(resw, 0), kap**2)
print("P5  omega equation solved for kappa^2:", kap2[0] if kap2 else None)
print("P5  residual kappa^2 - (beta/beta* - alpha) sqrt(beta*)/sigma =",
      sp.simplify(kap2[0] - (b / bs - a) * sp.sqrt(bs) / sig))
print("P5  log-layer a1 = nu_t S / k =", sp.simplify(nut * Sl / kl), "; k+ = 1/sqrt(beta*)")

# ---------------------------------------------------------------- P6 smooth wall
ww = 6 * nu / (b * y**2)
print("\nP6  residual nu w'' - beta w^2 for w = 6 nu/(beta y^2) =", sp.simplify(nu * sp.diff(ww, y, 2) - b * ww**2))
mm = sp.Symbol("mm", positive=True)
kk = y**mm
print("P6  residual of nu k'' - beta* k w for k = y^m, divided by y^(m-2):",
      sp.simplify((nu * sp.diff(kk, y, 2) - bs * kk * ww) / y ** (mm - 2)), "(zero iff m(m-1) = 6 beta*/beta)")
print("P6  same residual with beta* = beta m(m-1)/6 substituted =",
      sp.simplify(((nu * sp.diff(kk, y, 2) - bs * kk * ww) / y ** (mm - 2)).subs(bs, b * mm * (mm - 1) / 6)))
def mexp(nval):
    return (1 + sp.sqrt(1 + 24 * nval)) / 2
for lab, nval in (("Saffman", sp.Rational(6, 5)), ("Loitsyansky", sp.Rational(10, 7))):
    mv = mexp(nval)
    print(f"P6  {lab}: m = {float(mv):.4f}, -uv ~ y^(m+2) = y^{float(mv + 2):.4f}; R7 (exponent >= 3) holds: {bool(mv + 2 >= 3)}")

# ---------------------------------------------------------------- P7 (revision 1, judge finding 4)
# With beta/alpha = a1^2, beta* = a1/(Sk/eps), beta = beta*/n and P/eps = a1 Sk/eps:
# beta/beta* - alpha = (1/n)(1 - eps/P), so admissibility of the log layer is just P/eps > 1.
Pn, nn = sp.symbols("PoverE n", positive=True)
bs_ = A1 / SKE
b_ = bs_ / nn
a_ = b_ / A1**2
gap_ = sp.simplify(b_ / bs_ - a_)
print("\nP7  residual (beta/beta* - alpha) - (1/n)(1 - eps/P) with P/eps = a1 Sk/eps =",
      sp.simplify(gap_ - (1 / nn) * (1 - 1 / (A1 * SKE))))

# ---------------------------------------------------------------- K1 table
print("\nK1  constants per frozen window x invariant (kappa 0.384 measured; sigma* 0.5 fitted, revision 1)")
print("K1  window   invariant      a1      Sk/eps   beta/alpha  beta*    beta     alpha    beta/beta*-alpha  sigma   "
      "logA1   k+     relax_St  admissible")
INV = {"Saffman": sp.Rational(6, 5), "Loitsyansky": sp.Rational(10, 7)}
rows = {}
for wname, ((b12, sq, pe), _) in WIN.items():
    a1v, skv = 2 * abs(b12), sq / 2
    for iname, nval in INV.items():
        nv = float(nval)
        ba = a1v**2
        bsv = a1v / skv
        bv = bsv / nv
        av = bv / ba
        gap = bv / bsv - av
        sigv = gap * bsv**0.5 / float(KAPPA) ** 2
        relax = 1 / (2 * (av * bv) ** 0.5)     # e-folding of the omega relaxation in St units (P1)
        mwall = float(mexp(nval)) + 2
        adm = all(x > 0 for x in (av, bv, bsv, sigv, gap)) and mwall >= 3
        rows[(wname, iname)] = dict(ba=ba, bs=bsv, b=bv, a=av, s=sigv, adm=adm)
        print(f"K1  {wname:7s}  {iname:12s}  {a1v:.4f}  {skv:.4f}   {ba:.5f}    {bsv:.5f}  {bv:.5f}  {av:.4f}   "
              f"{gap:.4f}            {sigv:.4f}  {bsv**0.5:.4f}  {1 / bsv**0.5:.3f}  {relax:.2f}      {adm}")

print("\nK1  spreads (max - min, and relative to the primary W_mean x Saffman)")
prim = rows[("W_mean", "Saffman")]
for key, lab in (("bs", "beta*"), ("b", "beta"), ("a", "alpha"), ("s", "sigma"), ("ba", "beta/alpha")):
    win_vals = [rows[(wn, "Saffman")][key] for wn in WIN]
    inv_vals = [rows[("W_mean", i)][key] for i in INV]
    print(f"K1  {lab:10s} primary {prim[key]:.5f}; over windows (Saffman) {min(win_vals):.5f}-{max(win_vals):.5f} "
          f"({(max(win_vals) - min(win_vals)) / prim[key] * 100:.1f}%); over invariants (W_mean) "
          f"{min(inv_vals):.5f}-{max(inv_vals):.5f} ({(max(inv_vals) - min(inv_vals)) / prim[key] * 100:.1f}%)")

print("\nK1  reading only (not used for any verdict): sigma at kappa 0.41 for the primary set =",
      f"{prim['s'] * float(KAPPA) ** 2 / 0.41 ** 2:.4f}; Wilcox 1988 for scale: alpha 0.5556 beta 0.075 beta* 0.09 sigma 0.5")
# Added after section 0 (prior-art report d79_before_and_charter3_kill_test.md): Speziale & Bernard 1992 and Baumert
# 2009 give an asymptotic decay t^-1 (n = 1). A reading only; it is not in the frozen kill rule.
for wname in ("W_mean",):
    (b12, sq, pe), _ = WIN[wname]
    a1v, skv = 2 * abs(b12), sq / 2
    bsv = a1v / skv; bv = bsv; av = bv / a1v**2; gap = 1 - av
    sigv = gap * bsv**0.5 / float(KAPPA) ** 2
    print(f"K1  reading added after section 0, n = 1 (t^-1 decay) at {wname}: beta {bv:.5f} alpha {av:.4f} "
          f"beta/beta*-alpha {gap:.4f} sigma {sigv:.4f}; near-wall m = {float(mexp(1)):.4f}; admissible {gap > 0 and sigv > 0}")
ok = all(r["adm"] for r in rows.values())
print(f"K1  all {len(rows)} window x invariant sets admissible: {ok}")
print(f"K1  verdict at K1: {'NOT KILLED (proceed to judge; K2 band B in [' + format(B_REQ - 0.3, '.2f') + ', ' + format(B_REQ + 0.3, '.2f') + '])' if ok else 'NEGATIVE AT K1'}")
