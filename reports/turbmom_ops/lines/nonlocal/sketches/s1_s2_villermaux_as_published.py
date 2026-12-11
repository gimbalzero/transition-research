"""Sketches S1 and S2 of line `nonlocal` (SCREEN-GRADE: nothing here is evidence).

Villermaux (2025, C. R. Mecanique 353, 879-899, doi 10.5802/crmeca.316) tested as published.
S1: wall form, eqs (71)-(72), against committed channel and pipe DNS (drag, centreline velocity).
S2: free-shear form with one constant, l = c * delta_omega, the paper's transfer velocity per flow.
Declared in ../STATE.md before this script was run.
"""
import sys, pathlib
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

ROOT = pathlib.Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import load_all  # noqa: E402

K = 6 ** -0.5


def prof71(xi, Rs):
    """u+ of eqs (71)-(72); xi = y/R."""
    g = lambda x: np.sqrt(1 - x * x) - np.arctanh(np.sqrt(1 - x * x))
    u1 = 5.2 - g(1.0 / Rs) / K
    return u1 + g(xi) / K, u1


print("S1  Villermaux wall form (71)-(72), kappa = 6^-1/2 = %.4f, u+(y+=1) = 5.2" % K)
print("%-14s %8s %8s %8s %8s %8s" % ("case", "Ub DNS", "Ub mod", "drag%", "Uc DNS", "Uc mod"))
worst = 0
for p in load_all():
    if p.geometry not in ("channel", "pipe"):
        continue
    Rs = p.Re_tau
    w = (lambda x: 2 * (1 - x)) if p.geometry == "pipe" else (lambda x: 1.0)
    f = lambda x: prof71(x, Rs)[0] * w(x)
    # below y+ = 1 the paper gives no profile: use u+ = y+ there (contributes < 1e-3 of U_b)
    ub = quad(f, 1 / Rs, 1, limit=400, points=[10 / Rs, 100 / Rs] if Rs > 200 else None)[0] + 0.5 / Rs ** 2 * 1
    drag = (p.bulk() / ub) ** 2 - 1
    worst = max(worst, abs(drag))
    print("%-14s %8.3f %8.3f %+8.1f %8.3f %8.3f" % (p.name, p.bulk(), ub, 100 * drag, p.U.max(), prof71(1.0, Rs)[1]))
print("S1 test (every row within +-3%% drag): %s (worst %.1f%%)\n" % ("PASS" if worst < 0.03 else "FAIL", 100 * worst))

# ---------------- S2 ----------------
print("S2  free shear, l = c*delta_omega, paper's transfer velocity per flow (reading P)")
# Jets (22),(25): u = exp(-eta^2/4a), l = a x. delta_omega = Us/|u'|max = sqrt(2 e a) x  ->  a = 2 e c^2.
# Wake (53) with v~ = Us (the centreline deficit, not the paper's u_inf (x/d)^-1/2): nu_t = c Us delta_omega,
#   Gaussian deficit, delta_omega = sigma sqrt(e);  S = (U_inf/Us) dy_half/dx = sqrt(2 ln2) * c * sqrt(e).
# Mixing layer (34),(45): delta_omega/x = pi c dU/U0; Pope's S = (Uc/Us) d(y.9 - y.1)/dx = (2*1.28155/sqrt(2 pi)) * pi c.
BANDS = dict(plane_jet=(0.100, 0.110), round_jet=(0.086, 0.102), wake=(0.060, 0.105), mix=(0.06, 0.11),
             wake_over_jet=(0.55, 1.05), round_over_plane=(0.82, 1.0))


def readingP(c):
    a = 2 * np.e * c * c
    Sj = np.sqrt(4 * np.log(2) * a)
    Sw = np.sqrt(2 * np.log(2)) * c * np.sqrt(np.e)
    Sm = 2 * 1.2815516 / np.sqrt(2 * np.pi) * np.pi * c
    return dict(plane_jet=Sj, round_jet=Sj, wake=Sw, mix=Sm, wake_over_jet=Sw / Sj, round_over_plane=1.0)


# numerical check of the closed forms for the jets: integrate 2a u' = -eta u  (plane) on the paper's closure
def jet_check(a):
    sol = solve_ivp(lambda e, u: -e * u / (2 * a), [0, 1], [1.0], dense_output=True, rtol=1e-10, atol=1e-12)
    eh = brentq(lambda e: sol.sol(e)[0] - 0.5, 1e-6, 1)
    e = np.linspace(0, 1, 200001); u = sol.sol(e)[0]
    return eh, 1.0 / np.abs(np.gradient(u, e)).max()


c0 = 1 / (10 * np.pi)
eh, dw = jet_check(2 * np.e * c0 * c0)
print("check: jet S numeric %.5f closed %.5f ; l/delta_omega numeric %.5f (c = %.5f)" %
      (eh, readingP(c0)["plane_jet"], 2 * np.e * c0 * c0 / dw, c0))


def show(tag, r):
    out = []
    for k, (lo, hi) in BANDS.items():
        out.append("%s %.4f %s" % (k, r[k], "ok" if lo <= r[k] <= hi else "OUT"))
    print("%-22s" % tag, " | ".join(out))
    return all(lo <= r[k] <= hi for k, (lo, hi) in BANDS.items())


show("c = 1/(10 pi) (paper)", readingP(c0))
any_pass = False
best = None
for c in np.linspace(0.015, 0.045, 3001):
    r = readingP(c)
    n = sum(lo <= r[k] <= hi for k, (lo, hi) in BANDS.items())
    if best is None or n > best[0]:
        best = (n, c)
    any_pass |= n == 6
show("best c = %.4f (%d/6)" % (best[1], best[0]), readingP(best[1]))
print("S2 test, reading P (one c with all six in band): %s" % ("PASS" if any_pass else "FAIL"))

# Reading U: one rule for v~ (the layer's velocity difference Us): nu_t = c Us delta_omega, constant across the layer.
# plane jet: f = sech^2(k eta), nu_t/(Us x) = 1/(4 k^2)... solved numerically for self-consistency with delta_omega.
def jetU(c, round_=False):
    # constant nu_t = N Us x. Plane: f = sech^2(eta/(2 sqrt N))  [f'' N*2... standard]; round: f = (1 + eta^2/(8N))^-2
    def S_of_N(N):
        if round_:
            eh = np.sqrt(8 * N * (np.sqrt(2) - 1)); e = np.linspace(0, 6 * eh, 400001); f = (1 + e * e / (8 * N)) ** -2
        else:
            k = 1 / (2 * np.sqrt(N)); eh = np.arccosh(np.sqrt(2)) / k; e = np.linspace(0, 6 * eh, 400001); f = np.cosh(k * e) ** -2
        dw = 1.0 / np.abs(np.gradient(f, e)).max()
        return eh, dw
    N = brentq(lambda N: N - c * S_of_N(N)[1], 1e-6, 1.0)
    return S_of_N(N)[0]


print("\nReading U (one rule for v~: nu_t = c Us delta_omega everywhere; Prandtl 1942)")
for c in (c0, 0.02):
    Sp, Sr = jetU(c), jetU(c, True)
    Sw = readingP(c)["wake"]; Sm = readingP(c)["mix"] * 2  # v~ = dU, not dU/2
    r = dict(plane_jet=Sp, round_jet=Sr, wake=Sw, mix=Sm, wake_over_jet=Sw / Sp, round_over_plane=Sr / Sp)
    show("c = %.4f" % c, r)
