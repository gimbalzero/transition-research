"""D55 revision 1 screens (screen-grade; no solver is run on any candidate law).
  A  boundary-layer outer region: exact q from E4(d) (V_x included), Coles ZPG profile
  B  material-acceleration measure a_m = l |d tau/dy| / |tau| (= l |DU/Dt| / (l^2 S^2) in thin free shear):
     plane jet, plane wake, mixing layer on closed-form shapes, length shape from the Principle's edges
  C  candidate N1 (n = a_n |tau|): a_n read from channel DNS; frozen-shape response on the Principle's own solved
     profile and the response amplification read from check F1 (validation/turbmom_d55_f1_ns.log)
"""
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402

print("PART A  [screen] exact E4(d) q in the ZPG boundary-layer outer region (Coles, Pi 0.55, delta' 0.014, n 0.85)")
kap, Pi, dp, nn = 0.41, 0.55, 0.014, 0.85
eta = np.linspace(1e-3, 1.0, 20001)
# defect F(eta) = U_e+ - U+ (outer, Coles): F = -(1/kap) ln eta + (Pi/kap)(2 - 2 sin^2(pi eta/2)); F' < 0
Fp = -1 / (kap * eta) - (Pi / kap) * np.pi * np.sin(np.pi * eta)
H = np.concatenate([[0], np.cumsum(0.5 * (eta[1:] * Fp[1:] + eta[:-1] * Fp[:-1]) * np.diff(eta))])  # H' = eta F'
QU = dp**2 * H * (1 - nn) / (nn * Fp)          # Q / U_y^2 (E4 d; U = U_e - u_tau F, so U_y = -u_tau F'/delta)
q = -2 * QU / (1 + QU * 0)                       # q = -2Q/(S:S + W:W), S:S + W:W = U_y^2 (1 + O(delta'^2))
for e in (0.3, 0.5, 0.8, 0.95):
    print(f"[screen]   eta {e}: q = {np.interp(e, eta, q):+.2e}")

print()
print("PART B  [screen] a_m = Lambda |w'|/|w| (thin free shear: DU/Dt = d tau/dy), Lambda from the Principle's edges")
al = np.arcsinh(1.0)
xi = np.linspace(1e-4, 1.6, 16001)
f = 1 / np.cosh(al * xi) ** 2; F = np.tanh(al * xi) / al
wj = f * F / 2
fw = np.exp(-np.log(2) * xi**2); ww = xi * fw
Lam = lambda x, xe: 0.401 * (xe + x) * (xe - x) / (2 * xe)
am_j = Lam(xi, 1.86) * np.abs(np.gradient(wj, xi)) / wj
am_w = Lam(xi, 2.9) * np.abs(np.gradient(ww, xi)) / ww
# mixing layer: tau ~ exp(-eta^2) in units of the vorticity thickness / sqrt(pi) (erf profile), edges at +-1.118*1.82
etm = np.linspace(-1.6, 1.6, 16001)
tm = np.exp(-etm**2)
Lm = 0.401 * (2.035 + etm) * (2.035 - etm) / (2 * 2.035)
am_m = Lm * np.abs(np.gradient(tm, etm)) / tm
for x in (0.25, 0.5, 0.75, 1.0, 1.5):
    print(f"[screen]   xi {x:.2f}: plane jet {np.interp(x, xi, am_j):.3f}   wake {np.interp(x, xi, am_w):.3f}   "
          f"mixing layer (eta {x:.2f}) {np.interp(x, etm, am_m):.3f}")

print()
print("PART C  [screen] candidate N1: n = a_n |tau| in the exact normal-stress term")
for Re in (550, 950, 2000):
    d = np.loadtxt(ROOT / "data" / "channel_dns" / f"hoyas_jimenez_Re{Re}.prof", comments="%")
    et, u, v, uv = d[:, 0], d[:, 3], d[:, 4], d[:, 10]
    m = (et >= 0.2) & (et <= 0.7)
    a = (u[m] ** 2 - v[m] ** 2) / np.abs(uv[m])
    print(f"observation channel Re_tau {Re}: (u'^2 - v'^2)/|u'v'| over y/h 0.2-0.7: mean {a.mean():.3f}, "
          f"range {a.min():.3f}-{a.max():.3f}")
d = np.loadtxt(ROOT / "data" / "channel_dns" / "hoyas_jimenez_Re2000.prof", comments="%")
et, u, v, uv = d[:, 0], d[:, 3], d[:, 4], d[:, 10]
m = (et >= 0.2) & (et <= 0.7)
A_N = float(((u[m] ** 2 - v[m] ** 2) / np.abs(uv[m])).mean())
print(f"a_n (declared: Re_tau 2000, y/h 0.2-0.7 mean) = {A_N:.3f}")

log = (ROOT / "validation" / "turbmom_d55_f1_ns.log").read_text()
pairs = [(float(a), float(b)) for a, b in re.findall(r"ratio (\d\.\d+), converged True\);  frozen-shape ratio (\d\.\d+)", log)]
pairs = [(s, fz) for s, fz in pairs if s < 1 and fz < 1]
amp = sorted({round(np.log(s) / np.log(fz), 2) for s, fz in pairs})
print(f"[screen] F1 response amplification p = ln(solved ratio)/ln(frozen ratio), sources with a cut: {amp}")


def frozen(kind, r, src):
    x, fv, xe = r["xi"], r["f"], r["xe"]; h = x[1] - x[0]; n = len(x)
    if kind == "plane_jet":
        Fv = np.concatenate([[0], np.cumsum(0.5 * (fv[1:] + fv[:-1]) * h)]); w = fv * Fv / 2; rb = 1.0
    else:
        Iv = np.concatenate([[0], np.cumsum(0.5 * (fv[1:] * x[1:] + fv[:-1] * x[:-1]) * h)])
        w = Iv * fv / np.maximum(x, 1e-12); rb = np.clip(x / xe, 0, 1)
    L = SG.length(np.full(n, np.inf), np.ones(n), np.full(n, np.inf), xe + x, np.maximum(xe - x, 0.0), 1.0, rb)
    mm = (x > 0) & (x <= 1)
    return lambda S_, a_: (np.trapezoid(np.sqrt(w[mm]) / L[mm], x[mm])
                           / np.trapezoid(np.sqrt(w[mm] * (1 + a_ * S_ * x[mm])) / L[mm], x[mm])) ** 2


for kind in ("plane_jet", "round_jet"):
    r0 = SG.similarity(kind, closure="principle", n=1001, iters=1500, init=None)
    R = frozen(kind, r0, None)
    out = []
    for a_ in (2.2, A_N, 3.5):
        for p in (1.0, min(amp), max(amp)):
            S_ = r0["S"]
            for _ in range(200):                           # S = S_P R(S)^p (fixed point; tau = S w on the own shape)
                S_ = 0.5 * S_ + 0.5 * r0["S"] * R(S_, a_) ** p
            out.append((a_, p, S_))
            print(f"[screen] {kind}: a_n {a_:.2f}, p {p:.2f}: S = {S_:.4f}")
    Ss = [o[2] for o in out if o[1] > 1]
    print(f"[screen] {kind}: amplified range S = {min(Ss):.4f}-{max(Ss):.4f}; frozen (p = 1) "
          f"{min(o[2] for o in out if o[1] == 1):.4f}-{max(o[2] for o in out if o[1] == 1):.4f}")
