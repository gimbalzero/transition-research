"""D30 (part 2): the same energy-integral reading for spatial jets in still air.

Self-similar jet, eta = y/x (or r/x), U = Uc f, stresses in Uc^2.  Integrated energy equation (transport drops out):
  plane (Uc ~ x^-1/2):  int eps d eta   = int [uv |f'| + (u2 - v2)(f/2 + eta f')] d eta + (1/2) int f k d eta
  round (Uc ~ x^-1):    int eps eta d eta = int [uv |f'| + (u2 - v2)(f + eta f')] eta d eta + int f k eta d eta
(the last term is the streamwise loss of mean-flow-carried turbulence energy; the bracket is shear plus
normal-stress production).  Lambda/x = C_D int k^1.5 (eta) d eta / int eps (eta) d eta, C_D = 0.8371.
T = int|uv| d eta/|uv|max (plane, one side) or sqrt(2 int|uv| eta d eta/|uv|max) (round): the repository's widths.
Data: Gutmark & Wygnanski 1976 (AGARD SHL31, plane jet); Hussein, Capp & George 1994 LDA fits (round jet).
No constant is fitted here.
"""
import csv
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
CD = 0.8371


def out(name, eta, f, uv, u2, v2, w2, axi, a_decay, etamax):
    m = eta <= etamax
    eta, f, uv, u2, v2, w2 = (q[m] for q in (eta, f, uv, u2, v2, w2))
    k = 0.5 * (u2 + v2 + w2)
    fp = np.gradient(f, eta)
    wgt = eta if axi else np.ones_like(eta)
    Ps = np.trapezoid(uv * np.abs(fp) * wgt, eta)
    Pn = np.trapezoid((u2 - v2) * (a_decay * f + eta * fp) * wgt, eta)
    Ad = a_decay * np.trapezoid(f * k * wgt, eta)
    eps = Ps + Pn + Ad
    lam = CD * np.trapezoid(k**1.5 * wgt, eta) / eps
    i = int(np.argmax(uv))
    T = np.sqrt(2 * np.trapezoid(uv * eta, eta) / uv[i]) if axi else np.trapezoid(uv, eta) / uv[i]
    half = float(np.interp(0.5, f[::-1], eta[::-1]))
    pe = (uv[i] * abs(fp[i]) + (u2[i] - v2[i]) * (a_decay * f[i] + eta[i] * fp[i])) / (CD * k[i]**1.5 / lam)
    print("%-30s %6.3f %6.3f %6.3f %6.3f %7.4f %6.3f %6.3f %6.3f %7.3f %7.3f %7.3f %7.3f %9.3f" % (
        name, half, Ps / eps, Pn / eps, Ad / eps, k[i], uv[i] / k[i], v2[i] / k[i], uv[i] / v2[i], lam / T,
        lam / half, uv[i] / abs(fp[i]) / (np.sqrt(k[i]) * lam), pe,
        (uv[i] / k[i])**2 * lam / T))


print("%-30s %6s %6s %6s %6s %7s %6s %6s %6s %7s %7s %7s %7s" % (
    "case (integrated to eta_max)", "half", "Ps/e", "Pn/e", "adv/e", "k_pk", "a1", "v2/k", "uv/v2", "Lam/T",
    "Lam/y½", "C_eff", "P/e_pk") + "  a1^2Lam/T")

# plane jet: blocks of (eta, y/y_half, value) for U, u', v', w', u'v'
blocks, cur = [], []
for line in open(ROOT / "data/free_shear_agard/SHL31_planejet.dat"):
    p = line.split()
    try:
        cur.append([float(x) for x in p[:3]]) if len(p) >= 3 and not line.startswith("#") else (_ for _ in ()).throw(ValueError)
    except ValueError:
        if cur:
            blocks.append(np.array(cur)); cur = []
if cur:
    blocks.append(np.array(cur))
assert len(blocks) == 5, len(blocks)
e = np.linspace(0.0, min(b[-1, 0] for b in blocks), 2001)
U, up, vp, wp, uvp = (np.interp(e, b[:, 0], b[:, 2]) for b in blocks)
for em in (e[-1], 0.15):
    out("plane jet G&W (%.2f)" % em, e, U, np.abs(uvp), up**2, vp**2, wp**2, False, 0.5, em)

# round jet: LDA fits
rows = list(csv.DictReader(open(ROOT / "data/round_jet_hcg1994/profiles_lda.csv")))
col = lambda n: np.array([float(r[n]) for r in rows])
er = col("eta")
for em in (0.25, 0.20):
    out("round jet HCG LDA (%.2f)" % em, er, col("U_Uc"), np.abs(col("uv_Uc2")), col("uu_Uc2"), col("vv_Uc2"),
        col("ww_Uc2"), True, 1.0, em)
print()
print("columns: half = half-width in eta; Ps, Pn, adv = shear production, normal-stress production and streamwise")
print("energy-flux loss as fractions of the integrated dissipation; a1, v2/k, uv/v2, C_eff = nu_t/(sqrt(k) Lambda)")
print("and P/eps (pointwise eps = C_D k^1.5/Lambda) at the stress peak.")
