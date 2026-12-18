"""D82 check script (paper only): the D81 host's numbers from canonical states.

Frozen rules: reports/turbmom_derivations.md D82 section 0 (commit a2962358). No solver is run. The prediction P82's
target files (channel DNS) are NOT opened here; this script only computes the prediction and its band.

Parts
  M1  inverse map of the k-omega skeleton's canonical states (D79 E1, E3, E5): beta*, beta, alpha, sigma from
      (a1, Sk/eps, n, kappa); symbolic residuals
  M2  the map reproduces the Baumert set from the canonical numbers it implies (n = 1, P/eps = 2, beta* = 1/pi^2)
  M3  log-layer admissibility: beta/beta* - alpha = (1/n)(1 - eps/P) (D79 P7), so sigma > 0 iff P/eps > 1
  H   homogeneous-shear DNS tables (measured): per-run window means, primary, spread
  C   the constants per invariant (primary and run extremes), kappa 0.384 (reading 0.41)
  P82 predicted log-layer a1 = sqrt(beta*) and its band
"""
import re
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
RM = ROOT / "data" / "homogeneous_shear_rogers_moin1987"
SK = ROOT / "data" / "agard_ar345_homogeneous" / "HOM24" / "velocity.dat"
ST_LO, ST_HI = 8.0, 12.0          # frozen window (D82 section 0)
KAPPA, KAPPA_READ = 0.384, 0.41   # measured (Lee & Moser 2015); reading only
INVARIANTS = (("Saffman", sp.Rational(6, 5)), ("Loitsyansky", sp.Rational(10, 7)))

print("D82 host constants from canonical states: exact inverse map and the homogeneous-shear DNS readings")
print("frozen at a2962358 (section 0); window 8 <= St <= 12; kappa 0.384; no solver; P82 target not opened\n")

# ---------------------------------------------------------------- M1 inverse map
a1, Ske, n, kap = sp.symbols("a1 Ske n kappa", positive=True)
bs = a1 / Ske
b = bs / n
al = 1 / (n * a1 * Ske)
sig = (b / bs - al) * sp.sqrt(bs) / kap**2
# forward relations of the skeleton (D79 E1, E3, E5)
print("M1  residual a1 - sqrt(beta/alpha) =", sp.simplify(a1 - sp.sqrt(b / al)))
print("M1  residual Sk/eps - sqrt(beta/alpha)/beta* =", sp.simplify(Ske - sp.sqrt(b / al) / bs))
print("M1  residual n - beta*/beta =", sp.simplify(n - bs / b))
print("M1  residual kappa^2 - (beta/beta* - alpha) sqrt(beta*)/sigma =",
      sp.simplify(kap**2 - (b / bs - al) * sp.sqrt(bs) / sig))
print("M1  residual alpha - 1/(n P/eps) with P/eps = a1 Sk/eps =", sp.simplify(al - 1 / (n * a1 * Ske)))
print("M1  residual log-layer a1 - sqrt(beta*) (D79 E5: a1_log = sqrt(beta*)) =",
      sp.simplify(sp.sqrt(bs) - sp.sqrt(a1 / Ske)))

# ---------------------------------------------------------------- M2 Baumert set reproduced
Pe_B, n_B, bs_B = 2, 1, 1 / sp.pi**2
a1_B = sp.sqrt(Pe_B * bs_B)  # P/eps = beta/(alpha beta*) and a1^2 = beta/alpha give a1^2 = P/eps * beta*
Ske_B = a1_B / bs_B
sub = {a1: a1_B, Ske: Ske_B, n: n_B, kap: 1 / sp.sqrt(2 * sp.pi)}
print("M2  Baumert implied canonical numbers: P/eps =", Pe_B, ", n =", n_B, ", a1 =", sp.nsimplify(a1_B),
      ", Sk/eps =", sp.nsimplify(sp.simplify(Ske_B)), "=", sp.N(Ske_B, 6))
print("M2  map returns: beta* - 1/pi^2 =", sp.simplify(bs.subs(sub) - 1 / sp.pi**2),
      "; beta - 1/pi^2 =", sp.simplify(b.subs(sub) - 1 / sp.pi**2),
      "; alpha - 1/2 =", sp.simplify(al.subs(sub) - sp.Rational(1, 2)),
      "; sigma - 1 =", sp.simplify(sig.subs(sub) - 1))

# ---------------------------------------------------------------- M3 admissibility
print("M3  residual (beta/beta* - alpha) - (1/n)(1 - 1/(a1 Sk/eps)) =",
      sp.simplify((b / bs - al) - (1 - 1 / (a1 * Ske)) / n))
print()

# ---------------------------------------------------------------- H homogeneous-shear tables
def rows(path):
    out = []
    for line in path.read_text().splitlines():
        f = line.split()
        if f and re.fullmatch(r"[-+.\dE]+", f[0]):
            try:
                out.append([float(x) for x in f])
            except ValueError:
                pass
    return np.array(out)


runs = {}
for tag in ("u", "w", "x"):
    p = RM / f"hom23{tag}U.dat"
    S = float(re.search(r"SHEAR\s*=\s*([\d.]+)", p.read_text()).group(1))
    St, uu, vv, ww, uv, eps = rows(p)[:, :6].T
    k = 0.5 * (uu + vv + ww)
    runs[f"RM C128{tag.upper()}"] = (St, -uv / k, S * k / eps)
A = rows(SK)
runs["Sarkar HOM24"] = (A[:, 0], -2 * A[:, 5], A[:, 6])

print("H   run              rows  a1(win)   Sk/eps(win)  P/eps(win)  | late window St_max/2..St_max: a1, Sk/eps (reading)")
mean = {}
for name, (St, A1, SKE) in runs.items():
    m = (St >= ST_LO - 1e-9) & (St <= ST_HI + 1e-9)
    late = St >= St.max() / 2 - 1e-9
    mean[name] = (A1[m].mean(), SKE[m].mean())
    print(f"H   {name:15s} {m.sum():4d}  {A1[m].mean():.4f}    {SKE[m].mean():.4f}       {A1[m].mean()*SKE[m].mean():.4f}"
          f"      | St {St[late].min():.0f}-{St.max():.0f}: {A1[late].mean():.4f}, {SKE[late].mean():.4f}")
a1p = np.mean([v[0] for v in mean.values()])
skp = np.mean([v[1] for v in mean.values()])
print(f"H   primary (mean of 4 run means): a1 = {a1p:.4f}, Sk/eps = {skp:.4f}, P/eps (a1*Sk/eps) = {a1p*skp:.4f}")
print("H   P/eps > 1 in every run (log-layer admissible, M3):", all(v[0] * v[1] > 1 for v in mean.values()))
print()


# ---------------------------------------------------------------- C constants
def consts(A1, SKE, nn, kk):
    f = {a1: A1, Ske: SKE, n: nn, kap: kk}
    return [float(e.subs(f)) for e in (bs, b, al, sig)]


print("C   set                     n       beta*     beta      alpha     sigma(k .384)  sigma(k .41, reading)")
for iname, nn in INVARIANTS:
    vals = {"primary": (a1p, skp)}
    vals.update(mean)
    table = {}
    for name, (A1, SKE) in vals.items():
        c = consts(A1, SKE, nn, KAPPA)
        cr = consts(A1, SKE, nn, KAPPA_READ)
        table[name] = c
        print(f"C   {iname[:4]} {name:18s} {float(nn):.4f}  {c[0]:.5f}  {c[1]:.5f}  {c[2]:.4f}    {c[3]:.4f}         {cr[3]:.4f}")
    p = table["primary"]
    u = [max(abs(table[r][i] - p[i]) for r in mean) for i in range(4)]
    print(f"C   {iname}: primary beta* {p[0]:.5f} +- {u[0]:.5f}; beta {p[1]:.5f} +- {u[1]:.5f}; "
          f"alpha {p[2]:.4f} +- {u[2]:.4f}; sigma {p[3]:.4f} +- {u[3]:.4f}  (band = largest run departure)")
print()

# ---------------------------------------------------------------- P82
sq = {r: np.sqrt(v[0] / v[1]) for r, v in mean.items()}
pp = np.sqrt(a1p / skp)
u = max(abs(s - pp) for s in sq.values())
for r, s in sq.items():
    print(f"P82 sqrt(beta*) from {r:15s} = {s:.4f}")
print(f"P82 predicted log-layer a1 = sqrt(beta*) = {pp:.4f}, band +- {u:.4f}: [{pp-u:.4f}, {pp+u:.4f}]")
print(f"P82 implied log-layer k+ = 1/sqrt(beta*) = {1/pp:.3f} (reading)")
print("P82 target (channel DNS, y+ 100 to 0.2 Re_tau) NOT read by this script")
print()

# ---------------------------------------------------------------- R1 revision 1 (section 11, frozen at 7718854): window band
print("R1  revision 1 (section 11, fix 2): band u = max of run spread, window starts St_a in {4,6,10,12} to 12, late windows")


def window_means(lo, hi):
    out = {}
    for name, (St, A1, SKE) in runs.items():
        m = (St >= lo - 1e-9) & (St <= hi + 1e-9)
        out[name] = (A1[m].mean(), SKE[m].mean())
    return out


def numbers(A1, SKE, nn=sp.Rational(6, 5)):
    c = consts(A1, SKE, nn, KAPPA)
    return {"sqrt(beta*)": np.sqrt(c[0]), "beta*": c[0], "alpha": c[2], "sigma": c[3]}


prim = numbers(a1p, skp)
cands = {X: [] for X in prim}
for name, (A1, SKE) in mean.items():                       # (i) run spread in the primary window
    for X, v in numbers(A1, SKE).items():
        cands[X].append((abs(v - prim[X]), f"run {name}"))
for sa in (4.0, 6.0, 10.0, 12.0):                           # (ii) other window starts
    wm = window_means(sa, ST_HI)
    A1w = np.mean([v[0] for v in wm.values()]); SKw = np.mean([v[1] for v in wm.values()])
    nw = numbers(A1w, SKw)
    print(f"R1  window St {sa:.0f}-12: a1 {A1w:.4f}, Sk/eps {SKw:.4f}, sqrt(beta*) {nw['sqrt(beta*)']:.4f}, "
          f"beta* {nw['beta*']:.5f}, alpha {nw['alpha']:.4f}, sigma {nw['sigma']:.4f}")
    for X, v in nw.items():
        cands[X].append((abs(v - prim[X]), f"window St {sa:.0f}-12"))
for name, (St, A1, SKE) in runs.items():                    # (iii) late windows
    late = St >= St.max() / 2 - 1e-9
    nl = numbers(A1[late].mean(), SKE[late].mean())
    print(f"R1  late {name:15s} St {St[late].min():.0f}-{St.max():.0f}: sqrt(beta*) {nl['sqrt(beta*)']:.4f}, "
          f"beta* {nl['beta*']:.5f}, alpha {nl['alpha']:.4f}, sigma {nl['sigma']:.4f}")
    for X, v in nl.items():
        cands[X].append((abs(v - prim[X]), f"late {name}"))
for X, p in prim.items():
    u, src = max(cands[X])
    print(f"R1  {X:12s} primary {p:.5f}  u {u:.5f}  [{p-u:.5f}, {p+u:.5f}]  (largest from {src}; Saffman n for alpha, sigma)")
u = max(cands["sqrt(beta*)"])[0]
print(f"P82r predicted log-layer a1 = sqrt(beta*) = {prim['sqrt(beta*)']:.4f}, band +- {u:.4f}: "
      f"[{prim['sqrt(beta*)']-u:.4f}, {prim['sqrt(beta*)']+u:.4f}]; m = 0 (named missing); targets not read")
print()

# ---------------------------------------------------------------- S1 section 12: a stationary homogeneous shear state of the skeleton
W, Sh = sp.symbols("W Sh", positive=True)
al_, b_, bs_, sg_ = sp.symbols("alpha beta beta_s sigma", positive=True)
# stationary k: Sh^2/W - bs W = 0 ; stationary omega: al Sh^2 - b W^2 = 0
Wk = sp.solve(sp.Eq(Sh**2 / W, bs_ * W), W)[0]
print("S1  stationary k gives a1 = Sh/W = sqrt(beta*): residual", sp.simplify(Sh / Wk - sp.sqrt(bs_)))
cond = sp.simplify((al_ * Sh**2 - b_ * Wk**2) / Sh**2)
print("S1  stationary omega then requires alpha - beta/beta* = 0: residual", sp.simplify(cond - (al_ - b_ / bs_)))
print("S1  with beta = alpha beta*, log-layer kappa^2 = (beta/beta* - alpha) sqrt(beta*)/sigma =",
      sp.simplify(((al_ * bs_) / bs_ - al_) * sp.sqrt(bs_) / sg_))
