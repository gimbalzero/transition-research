"""Result 73, step 1 (a priori, data only): where do the principle's wall-flow drag residuals come from?

For each DNS/LES profile: the measured stress length l_DNS = sqrt(-uv)/|dU/dy| (wall units) against the
principle's l = kappa y+ (1 - exp(-y+ sqrt(tau)/A)) min(tau^p (r/R)^q, 1 - y/(c delta)).
Attribution: with the measured total stress tau(y) held fixed, the local balance S + l^2 S^2 = tau gives
S(l). The bulk-velocity (or wall-velocity / edge-velocity) change from swapping l_DNS -> l_model,
   dU = int [S(l_model) - S(l_DNS)] w(y) dy+,   w = (1-eta) channel/open channel, (1-eta)^2 pipe, 1 Couette/BL,
is split into bands; the implied drag error is -2 dU/U (C_f ~ U^-2). This is the a-priori, local-equilibrium
estimate of each band's share of the solved residual.
Run: python3 validation/turbmom_wall_residuals_r73.py  (writes the .log and .json alongside)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import data as D                       # noqa: E402
from turbmom.principle import CONST                  # noqa: E402

K = dict(CONST, q=0.352)
LOG = []


def out(s=""):
    print(s); LOG.append(s)


def l_model(yp, tau, eta, geometry, edge_eta=None):
    t = np.maximum(tau, 1e-12)
    F = t ** K["p"]
    if geometry == "pipe":
        F = F * np.maximum(1 - eta, 1e-12) ** K["q"]
    if edge_eta is not None:
        F = np.minimum(F, np.maximum(1 - eta / edge_eta, 0.0))
    return K["kappa"] * yp * (1 - np.exp(-yp * np.sqrt(t) / K["A"])) * F


def S_of_l(l, tau):
    t = np.maximum(tau, 0.0)
    return 2 * t / (1 + np.sqrt(1 + 4 * l**2 * t))


BANDS = [("damping y+<30", lambda yp, e: yp < 30), ("log 30<=y+, eta<0.2", lambda yp, e: (yp >= 30) & (e < 0.2)),
         ("mid 0.2-0.6", lambda yp, e: (e >= 0.2) & (e < 0.6)), ("outer eta>=0.6", lambda yp, e: e >= 0.6)]


def analyse(name, geometry, yp, U, uv, tau, Re, w, edge_eta=None, Uref=None):
    """yp, U, uv (=<u'v'>+ < 0), tau (total stress / tau_w) on the DNS grid; eta = yp/Re (outer coordinate)."""
    eta = yp / Re
    S = np.gradient(U, yp)
    with np.errstate(divide="ignore", invalid="ignore"):
        lD = np.sqrt(np.maximum(-uv, 0.0)) / np.abs(S)
    lM = l_model(yp, tau, eta, geometry, edge_eta)
    # S(l_DNS) reproduces S where tau = S - uv holds; use the measured S directly as the reference
    SM = S_of_l(lM, tau)
    dS = (SM - S) * w(eta)
    Ub = np.trapezoid(S * w(eta), yp) if Uref is None else Uref
    rec = dict(name=name, Re=float(Re), Ub=float(Ub), bands={}, ratio={})
    tot = 0.0
    for bn, f in BANDS:
        m = f(yp, eta)
        # integrate on the masked segment (trapezoid over contiguous points)
        dU = float(np.trapezoid(np.where(m, dS, 0.0), yp))
        rec["bands"][bn] = -200 * dU / Ub
        tot += dU
    rec["total"] = -200 * tot / Ub
    for tag, v in (("y+10", 10), ("y+20", 20), ("y+50", 50)):
        rec["ratio"][tag] = float(np.interp(v, yp, lM / lD))
    for e in (0.1, 0.2, 0.3, 0.5, 0.7, 0.85):
        rec["ratio"][f"eta{e}"] = float(np.interp(e * Re, yp, lM / lD))
        rec.setdefault("lD_over_y", {})[f"eta{e}"] = float(np.interp(e * Re, yp, lD / yp))
    b = rec["bands"]
    out(f"{name:>16s} Re {Re:7.0f} | drag err a-priori {rec['total']:+6.2f}% | " +
        " ".join(f"{v:+6.2f}" for v in b.values()) + " | lM/lD " +
        " ".join(f"{k}:{v:.2f}" for k, v in rec["ratio"].items()))
    return rec


def main():
    res = {}
    out("Result 73 step 1: a-priori drag error (%) by band = -2 dU/U from l_DNS -> l_principle at fixed DNS stress")
    out("bands: " + " | ".join(b for b, _ in BANDS) + "   (eta = y/h, y/R or y/delta99; BL edge c delta99)")
    out("lD/y at eta (kappa_eff): printed per group below")
    W = dict(channel=lambda e: 1 - e, open_channel=lambda e: 1 - e, pipe=lambda e: (1 - e) ** 2,
             couette=lambda e: np.ones_like(e))
    for p in D.load_all():
        m = p.yp > 0
        yp, U, uv = p.yp[m], p.U[m], p.uv[m]
        if p.geometry == "open_channel":
            tau = 1 - yp / p.Re_tau
        else:
            tau = p.tau[m]
        res[p.name] = analyse(p.name, p.geometry, yp, U, uv, tau, p.Re_tau, W[p.geometry])
    out()
    out("ZPG boundary layer (Schlatter & Orlu 2010), tau = measured total stress, edge c delta99; U ref = U_e+")
    for p in [q for q in D.load_all(include_bl=True) if q.geometry == "bl"]:
        m = p.yp > 0
        yp, U, uv, tau = p.yp[m], p.U[m], p.uv[m], p.meta["tau"][m]
        keep = yp <= p.Re_tau * 1.3
        res[f"zpg{p.meta['Re_theta']:.0f}"] = analyse(f"zpg Reth{p.meta['Re_theta']:.0f}", "bl", yp[keep], U[keep],
                                                      uv[keep], tau[keep], p.Re_tau, lambda e: np.ones_like(e),
                                                      edge_eta=K["c"], Uref=float(U[keep][-1]))
    out()
    out("APG layers (Bobke et al. 2017 LES), tau = nu dU/dy - uv (measured), normalised by tau_w; U ref = U_e+")
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        d = np.load(ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
        for X in (1500, 2300):
            j = int(np.argmin(np.abs(d["x"][d["idx"]] - X)))
            i = d["idx"][j]
            nu, ut, d99 = d["nu"][i], d["ut"][i], d["delta99"][i]
            y = d["y"][j].astype(float); u = d["U"][j].astype(float); uv = d["uv"][j].astype(float)
            yp = y * ut / nu; Up = u / ut; uvp = uv / ut**2
            Sp = np.gradient(Up, yp)
            tau = Sp - uvp
            Re = d99 * ut / nu
            keep = (yp > 0) & (yp <= 1.3 * Re)
            ue = float(np.interp(d99, y, u)) / ut
            res[f"{case}:{X}"] = analyse(f"{case} x{d['x'][i]:.0f} b{d['beta'][i]:.2f}", "bl", yp[keep], Up[keep],
                                         uvp[keep], tau[keep], Re, lambda e: np.ones_like(e), edge_eta=K["c"],
                                         Uref=ue)
    out()
    out("kappa_eff = l_DNS / y at eta (outer region):")
    for k, r in res.items():
        out(f"  {k:>18s} " + " ".join(f"{e}:{v:.3f}" for e, v in r["lD_over_y"].items()))
    (Path(__file__).with_suffix(".json")).write_text(json.dumps(res, indent=1))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
