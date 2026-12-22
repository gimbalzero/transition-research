"""Frozen evaluation of D90's rule on a channel whose two walls differ in roughness (reports/turbmom_derivations.md, D90).

Written and committed before any friction value of the intended source (Wilkie et al. 1967) was opened. Without an
argument it runs a self-test on made-up inputs, which is what the committed log holds.

  python validation/turbmom_d90_asymmetric_eval.py                    # self-test
  python validation/turbmom_d90_asymmetric_eval.py runs.csv           # evaluate a source

runs.csv has the header  kind,surface_lo,surface_hi,re_b,cf  with
  re_b = U_b H / nu   U_b the mean over the gap, H the full gap between the two zero planes
  cf   = tau_mean / (0.5 rho U_b^2),  tau_mean = G H / 2 (mean of the two wall stresses, from the pressure drop)
  kind = sym   the same surface on both walls; used to fix that surface's k_s/h (h = H/2)
  kind = asym  two different surfaces ('smooth' is one); cf is what the prediction is compared with

Frozen choices: the zero plane of a ribbed wall is its volume-mean height; the channel is plane (side walls ignored);
k_s/h of a surface is the median of the values that make the rule's symmetric channel give each sym run's cf, using
only runs with k_s+ >= 70; a surface with no such run cannot be used. An asym prediction is computed from re_b alone.
Fail line: |cf predicted / cf measured - 1| larger than the source's stated uncertainty or 0.05, whichever is greater.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma  # noqa: E402

KAPPA = sigma.CONST["kappa"]
BS = 8.5


def grid(top, n):
    return np.expm1(np.linspace(0.0, np.log1p(top), n))


def integrate(y, S):
    return np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])


def layer(top, n=400001):
    y = grid(top, n)
    l = sigma.length(y, np.ones_like(y), y, y, np.inf)
    return y, integrate(y, 2.0 / (1.0 + np.sqrt(1.0 + 4.0 * l**2)))


Y0, U0 = layer(2e5, 800001)
B0 = U0[-1] - np.log(Y0[-1]) / KAPPA - 1.0 / (2.0 * KAPPA**2 * Y0[-1])


def delta_plus(ks):
    if ks == 0:
        return 0.0
    return float(np.interp(np.log1p(np.exp(-KAPPA * (BS - B0)) * ks) / KAPPA, U0, Y0))


def side(Re, ks, n=200001):
    """Half channel in wall units: (centre velocity, integral of U+ over the half height)."""
    y = grid(Re, n)
    d = y + delta_plus(ks)
    th = 1.0 - y / Re
    l = sigma.length(d, th, d, d, np.inf)
    U = integrate(y, 2.0 * th / (1.0 + np.sqrt(1.0 + 4.0 * l**2 * th)))
    return U[-1], np.trapezoid(U, y)


def channel(Restar, k_lo, k_hi, n=200001):
    """h = 1, G = 1, nu = 1/Restar; k_lo, k_hi = k_s/h (0 smooth). Returns (re_b, cf, tau_lo/tau_hi)."""
    def one(hi, k):
        u = np.sqrt(hi)
        uc, integral = side(hi * u * Restar, k * u * Restar, n)
        return u * uc, integral / Restar          # centre velocity and flow of this side (units h = G = 1)

    if k_lo == k_hi:
        h_lo = 1.0
    else:
        h_lo = brentq(lambda x: one(x, k_lo)[0] - one(2.0 - x, k_hi)[0], 0.3, 1.7, xtol=1e-10)
    ub = 0.5 * (one(h_lo, k_lo)[1] + one(2.0 - h_lo, k_hi)[1])
    return 2.0 * ub * Restar, 2.0 / ub**2, h_lo / (2.0 - h_lo)


def predict(re_b, k_lo, k_hi, n=200001):
    """(cf, tau_lo/tau_hi) at a given bulk Reynolds number."""
    x = brentq(lambda s: channel(np.exp(s), k_lo, k_hi, n)[0] - re_b, np.log(re_b / 80.0), np.log(re_b / 4.0),
               xtol=1e-10)
    return channel(np.exp(x), k_lo, k_hi, n)[1:]


def ks_from_symmetric(re_b, cf):
    """k_s/h that makes the symmetric channel give cf at re_b, and k_s+; None if outside (1e-4, 0.2)."""
    Restar = re_b * np.sqrt(cf / 2.0) / 2.0        # u_tau h / nu
    f = lambda k: channel(Restar, k, k)[0] - re_b
    if f(1e-4) * f(0.2) > 0:
        return None
    k = brentq(f, 1e-4, 0.2, xtol=1e-10)
    return k, k * Restar


def evaluate(path):
    rows = list(csv.DictReader(open(path)))
    ks = {"smooth": 0.0}
    for name in sorted({r["surface_lo"] for r in rows if r["kind"] == "sym"} - {"smooth"}):
        got = [ks_from_symmetric(float(r["re_b"]), float(r["cf"]))
               for r in rows if r["kind"] == "sym" and r["surface_lo"] == name]
        used = [g[0] for g in got if g is not None and g[1] >= 70.0]
        if used:
            ks[name] = float(np.median(used))
            print(f"surface {name}: k_s/h {ks[name]:.5f} from {len(used)} of {len(got)} runs")
        else:
            print(f"surface {name}: no fully rough symmetric run, cannot be used")
    for r in rows:
        if r["kind"] != "asym" or r["surface_lo"] not in ks or r["surface_hi"] not in ks:
            continue
        cf, ratio = predict(float(r["re_b"]), ks[r["surface_lo"]], ks[r["surface_hi"]])
        print(f"{r['surface_lo']}/{r['surface_hi']} re_b {float(r['re_b']):.0f}: cf {cf:.6f} measured "
              f"{float(r['cf']):.6f} error {cf / float(r['cf']) - 1:+.4f}  tau_lo/tau_hi {ratio:.4f}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        evaluate(sys.argv[1])
    else:
        print("self-test on made-up inputs")
        re_b, cf, ratio = channel(5000.0, 0.02, 0.02)
        k, kp = ks_from_symmetric(re_b, cf)
        print(f"  symmetric k_s/h 0.02: re_b {re_b:.0f} cf {cf:.6f}; recovered k_s/h {k:.5f} (k_s+ {kp:.1f})")
        re_b, cf, ratio = channel(5000.0, 0.02, 0.0)
        cf2, ratio2 = predict(re_b, 0.02, 0.0)
        print(f"  rough/smooth at Re* 5000: re_b {re_b:.0f} cf {cf:.6f} tau ratio {ratio:.4f}; "
              f"from re_b: cf {cf2:.6f} ratio {ratio2:.4f}; coarse grid cf {predict(re_b, 0.02, 0.0, 100001)[0]:.6f}")
