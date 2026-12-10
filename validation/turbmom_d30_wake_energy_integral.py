"""D30: the dissipation length and the stress per energy that free shear layers actually have, from their own
integral energy balance (no budget data, no model).

Self-similar temporal layers (and spatial ones in the small-deficit limit).  With the measured growth rate and
mean profile, the momentum equation gives the shear stress exactly, and the integrated energy equation gives the
integrated dissipation exactly (transport integrates to zero):
  wake / temporal jet: U = U0 f(eta), eta = y/b, db/dt = beta U0, U0 b constant
      |uv| = beta U0^2 eta f ;  int eps dy = beta U0^3 (Phat + Khat),  Phat = int eta f |f'|,  Khat = int k/U0^2
  mixing layer: U = (dU/2) erf(y/s), d delta_m/dt = r dU, s = 2.507 delta_m
      |uv| = (r/2) dU^2 int_xi^inf x F' dx ;  int eps dy = dU^3 (Phat - r Khat)   (the layer's energy grows)
Then  Lambda = C_D int k^1.5 dy / int eps dy  is the dissipation length the flow has (C_D = 0.8371, committed),
and at the stress peak  a1 = |uv|/k,  C_eff = nu_t/(sqrt(k) Lambda),  P/eps with eps = C_D k^1.5/Lambda pointwise.
T is the repository's stress-weighted width: int|uv|dy/|uv|_max, one side for the wake and jet, the whole layer
for the mixing layer.
Data: Moser, Rogers & Ewing 1998 fig. 5 (plane wakes); Rogers & Moser 1994 fig. 14 (mixing layers);
van Reeuwijk & Holzner 2014 fig. 4 (temporal plane jet; k only, growth rate from Result 79's momentum balance).
Model rows: the committed k-L rule, Result 74's constants and K2's (C x 0.75), plane wake, n = 1001.
No constant is fitted here.
"""
import sys, csv, collections
from pathlib import Path
import numpy as np
from scipy.special import erf
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r74_kwidth as R
from turbmom import sigma as SG

CD = R.CD0
HDR = "%-28s %6s %7s %7s %6s %6s %6s %7s %7s %7s %7s" % ("case", "rate", "P/eps", "k_pk", "a1", "v2/k", "uv/v2",
                                                       "Lam/T", "C_eff", "P/e_pk", "Cmu*") + "  a1^2Lam/T"


def row(name, rate, y, uv, dU, k, v2, eps_int, T):
    """All quantities in the layer's own units; y covers the whole layer or one side (then sides=2 upstream)."""
    i = int(np.argmax(uv))
    lam = CD * np.trapezoid(k**1.5, y) / eps_int
    P = np.trapezoid(uv * np.abs(dU), y)
    a1 = uv[i] / k[i]
    ceff = uv[i] / abs(dU[i]) / (np.sqrt(k[i]) * lam)
    pe = uv[i] * abs(dU[i]) / (CD * k[i]**1.5 / lam)
    s = "%-28s %6.3f %7.3f %7.4f %6.3f " % (name, rate, P / eps_int, k[i], a1)
    s += ("%6.3f %6.3f " % (v2[i] / k[i], uv[i] / v2[i])) if v2 is not None else "%6s %6s " % ("-", "-")
    print(s + "%7.3f %7.3f %7.3f %7.3f %9.3f" % (lam / T, ceff, pe, a1**2 / pe, a1**2 * lam / T))
    return dict(lam=lam, a1=a1, T=T, ceff=ceff)


def load(path):
    d = collections.defaultdict(list)
    with open(ROOT / path) as fh:
        for r in csv.reader(l for l in fh if not l.startswith("#")):
            if r[0] not in ("component", "panel"):
                d[tuple(r[:-2])].append((float(r[-2]), float(r[-1])))
    return {k: np.array(sorted(v)) for k, v in d.items()}


def interp(a, x):
    return np.interp(x, a[:, 0], a[:, 1], left=a[0, 1], right=0.0)


# ---- plane wakes -------------------------------------------------------------------------------------------
A = 4 * np.log(2.0)
eta = np.linspace(0.0, 1.5, 3001)
f = np.exp(-A * eta**2); fp = -2 * A * eta * f
g = eta * f
print("wake identities: Phat (both sides) = %.4f; peak eta f = %.4f at eta %.3f; T/b = %.3f" % (
    2 * np.trapezoid(g * np.abs(fp), eta), g.max(), eta[g.argmax()], np.trapezoid(g, eta) / g.max()))
print()
print("plane wakes (units U0, b = full width; rate = beta = (1/U0) db/dt; S = beta/2)")
print(HDR)
wk = load("data/plane_wake_moser1998/fig5_normal_stresses.csv")
res = {}
for c, name, beta in (("unf", "wake DNS unforced", 0.12), ("wm", "wake exp. Weygandt-Mehta", 0.18),
                      ("wf", "wake DNS weakly forced", 0.21)):
    u2, v2, w2 = (interp(wk[(q, c)], eta) for q in ("u2", "v2", "w2"))
    k = 0.5 * (u2 + v2 + w2)
    uv = beta * g
    eps = beta * (np.trapezoid(g * np.abs(fp), eta) + np.trapezoid(k, eta))      # one side
    res[c] = row(name, beta, eta, uv, fp, k, v2, eps, np.trapezoid(g, eta) / g.max())
    res[c]["k"] = k
print()

# ---- temporal plane jet ------------------------------------------------------------------------------------
print("temporal plane jet (units u_c, b = half-width; rate = S = (1/u_c) db/dt = 0.0715, Result 79)")
print(HDR)
tj = load("data/plane_jet_temporal/vrh2014_fig4.csv")
ej = np.linspace(0.0, 3.0, 3001)
cj = 0.146
fj = np.exp(-(np.log(2.0) - cj) * ej**2 - cj * ej**4)
fjp = np.gradient(fj, ej)
gj = ej * fj
kj = interp(tj[("e",)], ej)**2
Sj = 0.0715
row("temporal jet DNS (vR&H)", Sj, ej, Sj * gj, fjp, kj, None,
    Sj * (np.trapezoid(gj * np.abs(fjp), ej) + np.trapezoid(kj, ej)), np.trapezoid(gj, ej) / gj.max())
uvd = interp(tj[("c",)], ej)
print("  check: digitised peak -uv/u_c^2 = %.4f at y/b %.2f; identity gives %.4f at %.2f" % (
    uvd.max(), ej[uvd.argmax()], Sj * gj.max(), ej[gj.argmax()]))
print()

# ---- temporal mixing layers --------------------------------------------------------------------------------
print("mixing layers (units dU, delta_m; rate = r = (1/dU) d delta_m/dt)")
print(HDR)
ml = load("data/mixing_layer_rogers_moser1994/fig14_normal_stresses.csv")
s = 2.0 / (np.sqrt(2.0 / np.pi))            # erf(y/s): delta_m = s sqrt(2/pi)/2  ->  s = 2.507
xi = np.linspace(-6.0, 6.0, 4801)
dF = np.exp(-(xi / s)**2) / (np.sqrt(np.pi) * s)        # dU/dy for U = erf(y/s)/2
gm = 0.5 * s * np.exp(-(xi / s)**2) / np.sqrt(np.pi)    # |uv|/(r dU^2) = (1/2) int_xi^inf x F' dx, F = erf
for c, name, r in (("TBL", "mixing DNS unforced", 0.014), ("FTBL", "mixing DNS weakly forced", 0.014),
                   ("BM", "mixing exp. Bell-Mehta", 0.016), ("GTBL", "mixing DNS strongly forced", 0.017)):
    u2, v2, w2 = (np.interp(xi, ml[(q, c)][:, 0], ml[(q, c)][:, 1]) for q in ("u2", "v2", "w2"))
    k = 0.5 * (u2 + v2 + w2)
    uv = r * gm
    eps = np.trapezoid(uv * dF, xi) - r * np.trapezoid(k, xi)
    row(name, r, xi, uv, dF, k, v2, eps, np.trapezoid(gm, xi) / gm.max())
print("  (T = delta_omega = %.3f delta_m for the error-function profile)" % (np.trapezoid(gm, xi) / gm.max()))
print()

# ---- model plane wake --------------------------------------------------------------------------------------
print("model plane wake (same quantities from the solved profiles; b = 2 half-widths)")
for tag, fac in (("Result 74 constants", 1.0), ("K2 (C x 0.75)", 0.75)):
    q = SG.similarity("plane_wake", closure="kl", kl=dict(C=fac * R.C0, CD=CD, sk=1.0), L=R.DOM["plane_wake"],
                      n=1001, **R.SIM)
    x, ffp, K, N, W = q["xi"], q["fp"], q["K"], q["N"], float(q["W"])
    uv = N * np.abs(ffp); i = int(uv.argmax())
    P = np.trapezoid(uv * np.abs(ffp), x); E = CD * np.trapezoid(K**1.5, x) / W
    pe = uv[i] * abs(ffp[i]) / (CD * K[i]**1.5 / W)
    print("  %-20s S %.4f  P/eps %.3f  k_pk %.4f  a1 %.3f  Lam/T 1 (imposed)  T/b %.3f  C_eff %.3f  P/e_pk %.3f"
          "  Cmu* %.4f" % (tag, q["S"], P / E, K[i], uv[i] / K[i], W / 2, fac * R.C0, pe, (uv[i] / K[i])**2 / pe))
print()

# ---- sensitivity -------------------------------------------------------------------------------------------
print("sensitivity of the wake's growth rate (unforced DNS shapes held; two integral constraints):")
print("  energy: beta (Phat + I kappa) = C_D J kappa^1.5/(Lambda/b);  stress: beta g_pk = a1 kappa")
ip = int(g.argmax()); k = res["unf"]["k"]
PH = np.trapezoid(g * np.abs(fp), eta)
I = np.trapezoid(k, eta) / k[ip]; J = np.trapezoid(k**1.5, eta) / k[ip]**1.5


def beta_of(a1, lam):
    # PH + c beta = d sqrt(beta); the smaller root tends to P = eps when the decay term vanishes
    cc = I * g.max() / a1; dd = CD * J * (g.max() / a1)**1.5 / lam
    disc = dd * dd - 4 * cc * PH
    return float("nan") if disc < 0 else ((dd - np.sqrt(disc)) / (2 * cc))**2


a0, l0 = res["unf"]["a1"], res["unf"]["lam"]
print("  a1 %.3f  Lambda/b %.3f  ->  S %.4f   (the unforced DNS itself; check 0.060)" % (a0, l0, beta_of(a0, l0) / 2))
for da, dl in ((0.95, 1.0), (1.05, 1.0), (1.0, 0.95), (1.0, 1.05)):
    print("  a1 x %.2f  Lambda x %.2f  ->  S %.4f  (%+.0f%%)" % (da, dl, beta_of(a0 * da, l0 * dl) / 2,
                                                             100 * (beta_of(a0 * da, l0 * dl) / beta_of(a0, l0) - 1)))
