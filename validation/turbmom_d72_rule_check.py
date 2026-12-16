"""D72 rev 2.1 algebra check (no data): the inner-branch-only rule (rev 2.1: the branch H(y, Y - y) sqrt(max(tau, 1)),
active only where tau > 1; rev 1 (y sqrt(tau) behind a tau > 1 switch) and rev 2 (H sqrt(tau) at every tau) are kept
for comparison)

    l = kappa D * max( L_P ,  1[y <= y_s and tau > 1] * H(y, Y - y) * sqrt(tau) ),   L_P = min(y tau^p, H(y, Y - y)),
    equivalently l = kappa D * L_P * sqrt(max(tau, 1)) below y_s (since L_P = H wherever tau > 1),
    y_s = 0.15 delta [1 + (beta/beta_c)^4]^(-1/4),  beta_c = 6.2 (Bi 2026 eq. 17),  delta = Y / c,

on synthetic profiles. Checks, each printed as a residual or a boolean:
  C1  below y_s with tau > 1: l / (kappa D H) = sqrt(tau) exactly, so l_U := l / sqrt(tau) = kappa D H (A72.1, rev 2);
  C2  above y_s: l equals the Principle's length bit for bit (middle and outer layers unchanged, A72.3);
  C3  where tau <= 1 at every point: l equals the Principle's length bit for bit (parallel flows, ZPG);
  C4  the jump at y_s: l(y_s-)/l(y_s+) printed (= sqrt(tau(y_s)); declared);
  C6  continuity at tau = 1: with tau = 1 + e (e = 1e-5, 1e-3) on a ZPG-like profile, max relative change of l against
      the Principle is printed (rev 1's switch: 1/(1 - y/Y) at once; rev 2: about e/2);
  C5  y_s(beta): 0.15 delta at beta = 0, and the factor at beta = 2, 3.3, 6.2, 20.
    python validation/turbmom_d72_rule_check.py
"""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402

K = SG.CONST
np.seterr(divide="ignore", invalid="ignore")      # y = 0 rows divide 0/0; they are masked or nan-skipped
BETA_C = 6.2


def ys_of(delta, beta):
    return 0.15 * delta * (1.0 + (max(beta, 0.0) / BETA_C) ** 4) ** -0.25


def principle(y, tau, Y, yplus):
    return SG.length(y, tau, yplus, y, np.maximum(Y - y, 0.0))


def d72(y, tau, Y, yplus, beta, rev1=False, rev2=False):
    lp = principle(y, tau, Y, yplus)
    t = np.maximum(np.asarray(tau, float), 1e-30)
    A = K["A"]
    D = 1.0 - np.exp(-yplus * np.sqrt(t) / A)
    ys = ys_of(Y / K["c"], beta)
    if rev1:
        inner = np.where((y <= ys) & (t > 1.0), D * K["kappa"] * y * np.sqrt(t), 0.0)
    elif rev2:
        Hy = y * np.maximum(Y - y, 0.0) / np.maximum(Y, 1e-300)
        inner = np.where(y <= ys, D * K["kappa"] * Hy * np.sqrt(t), 0.0)
    else:
        Hy = y * np.maximum(Y - y, 0.0) / np.maximum(Y, 1e-300)
        inner = np.where((y <= ys) & (t > 1.0), D * K["kappa"] * Hy * np.sqrt(t), 0.0)
    return np.maximum(lp, inner), ys, D


Y = 1.118 * 1000.0; ut_nu = 1.0                      # delta = 1000 (units of nu/u_tau), y+ = y
y = np.concatenate([[0.0], np.geomspace(0.3, 0.999 * Y, 600)])
yp = y * ut_nu
for name, tau, beta in (("APG-like", 1.0 + 0.01 * yp * np.exp(-yp / 400.0), 2.0),
                        ("strong APG", 1.0 + 0.03 * yp * np.exp(-yp / 300.0), 3.3)):
    l, ys, D = d72(y, tau, Y, yp, beta); lp = principle(y, tau, Y, yp)
    b = (y <= ys) & (y > 0) & (tau > 1)
    Hy = y[b] * (Y - y[b]) / Y
    r1 = float(np.max(np.abs(l[b] / (K["kappa"] * D[b] * Hy) / np.sqrt(tau[b]) - 1.0)))
    print(f"{name}: C1 max |l/(kappa D H sqrt(tau)) - 1| below y_s = {r1:.1e}")
    a = y > ys
    print(f"{name}: C2 above y_s bit-identical to the Principle: {bool(np.array_equal(l[a], lp[a]))}")
    j = int(np.searchsorted(y, ys))
    print(f"{name}: C4 jump at y_s = {ys:.1f}: l(y_s-)/l(y_s+) = {l[j - 1] / l[j]:.3f}")
for name, tau in (("channel-like 1 - y/h", 1.0 - y / Y), ("ZPG-like (<= 1)", np.minimum(1.0, 1.0 - 0.8 * (y / Y) ** 2)),
                  ("FPG-like, tau 0.5 near the wall (crosses tau^(p-1/2) < 1 - eta)", 0.5 + 0.0 * y),
                  ("ZPG + round-off (tau 1 - 1e-5 ... 1 + 1e-5)", 1.0 + 1e-5 * np.sin(y))):
    lp = principle(y, tau, Y, yp)
    l, ys, D = d72(y, tau, Y, yp, 1.0)
    l2, _, _ = d72(y, tau, Y, yp, 1.0, rev2=True)
    m = tau <= 1.0
    print(f"{name}: C3 rev 2.1 bit-identical where tau <= 1: {bool(np.array_equal(l[m], lp[m]))}; "
          f"max l/l_P - 1 where tau > 1: {float(np.max(l[~m & (y > 0)] / lp[~m & (y > 0)] - 1.0)) if (~m & (y > 0)).any() else 0.0:.1e}; "
          f"rev 2 max l/l_P - 1 where tau <= 1: {float(np.nanmax(l2[m & (y > 0)] / lp[m & (y > 0)] - 1.0)):.2e}")
print("C3b literal max(L_P, H sqrt(max(tau,1))) at tau 0.5 (not used): max l/l_P - 1 = "
      + f"{float(np.nanmax((np.maximum(principle(y, 0.5 + 0 * y, Y, yp), (1 - np.exp(-yp * np.sqrt(0.5) / K['A'])) * K['kappa'] * y * (Y - y) / Y * (y <= ys_of(Y / K['c'], 1.0))) / principle(y, 0.5 + 0 * y, Y, yp) - 1.0)[y > 0])):.2e}")
for e in (1e-5, 1e-3):
    tau = 1.0 + e * np.ones_like(y)
    for lab, kw in (("rev 1", dict(rev1=True)), ("rev 2", dict(rev2=True)), ("rev 2.1", {})):
        l, ys, D = d72(y, tau, Y, yp, 0.0, **kw); lp = principle(y, tau, Y, yp)
        print(f"C6 tau = 1 + {e:.0e}: {lab} max l/l_P - 1 = {float(np.max(l / np.maximum(lp, 1e-300) - 1.0)):.2e}")
print("C5 y_s/(0.15 delta) at beta 0, 2, 3.3, 6.2, 20: "
      + ", ".join(f"{ys_of(1.0, b) / 0.15:.3f}" for b in (0.0, 2.0, 3.3, 6.2, 20.0)))
