"""SPEC section 8 check 1 for the SSG/LRR-omega column on annulus, open channel, Couette-Poiseuille and
injection/suction: laminar exact solutions, 400 cells, pass line 1e-4.

Run:  python validation/turbmom_b1d_ssglrr_laminar_other.py
Off-row inputs. The momentum equation alone is solved on the flow's own case; the driving value, where unknown, from two
solves (b1d_ssglrr_rows.laminar_values).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr_other as other  # noqa: E402


def poly_walls(nu, G, y0, u0, y1, u1):
    """u = -G/(2 nu) y^2 + a y + b through the two wall values; returns du/dy."""
    A = np.array([[y0, 1.0], [y1, 1.0]])
    a, b = np.linalg.solve(A, [u0 + G / (2 * nu) * y0**2, u1 + G / (2 * nu) * y1**2])
    return lambda y: -G / nu * y + a


def annulus(p):
    ri = p["alpha"] / (1 - p["alpha"])
    ro, nu = ri + 1, 1.0 / p["R_b"]
    ln = (ro**2 - ri**2) / np.log(ro / ri)
    f = 8 * nu / (ro**2 + ri**2 - ln)
    cf = [2 * nu * abs(f / (4 * nu) * (-2 * r + ln / r)) for r in (ri, ro)]
    return {"Cf_inner": cf[0], "Cf_outer": cf[1]}


def open_channel(p):
    return {"Ub_plus": 1 / np.sqrt(3 / p["Re_b"])}                # u = 3 (y - y^2/2), tau = 3 nu


def cp_kkh(p):
    nu = 1.0 / p["Re_w"]
    du = poly_walls(nu, p["P"], 0.0, 0.0, 2.0, 1.0)
    return {"Retau_fixed": np.sqrt(abs(nu * du(0.0))) / nu, "Retau_moving": np.sqrt(abs(nu * du(2.0))) / nu}


def cp_flowrate(p):
    nu, uw = 1.0 / p["Re_q"], p["Re_w"] / p["Re_q"]
    G = 12 * nu * (1 - uw / 2)                                     # mean u = uw/2 + G/(12 nu) = 1
    du = poly_walls(nu, G, 0.0, uw, 1.0, 0.0)
    return {"Retau_fixed": np.sqrt(abs(nu * du(1.0))) * 0.5 / nu, "Retau_moving": np.sqrt(abs(nu * du(0.0))) * 0.5 / nu}


def cp_cpqs(p):
    nu = 1.0 / p["Re"]
    du = poly_walls(nu, p["P"], -1.0, -1.0, 1.0, 1.0)
    return {"Retau_fpg": np.sqrt(abs(nu * du(-1.0))) / nu}


def cp_cheng(p):
    nu = 1.0 / p["Re"]
    # u = G/(2 nu) (4 y - y^2): u(2) = 2 G/nu, mean = 4 G/(3 nu); sqrt((U2/2)^2 + (mean - U2/2)^2) = 1
    g = 1 / np.hypot(1.0, 1.0 / 3.0)                               # g = G/nu
    return {"Retau_top": np.sqrt(2 * g * nu) / nu}                 # tau = nu du/dy(0) = 2 g nu


def injection(p):
    nu, v = 2.0 / p["Re_m"], p["v_over_Um"]
    e = np.expm1(2 * v / nu)
    f = v / (1 - 2 * (nu / (2 * v) - 1 / e))
    du = [f / v * (1 - 2 * (v / nu) * np.exp(v * y / nu) / e) for y in (0.0, 2.0)]
    return {"Cf_blown": 2 * nu * abs(du[0]), "Cf_suction": 2 * nu * abs(du[1])}


CASES = ((annulus, dict(alpha=0.3, R_b=2000)), (open_channel, dict(Re_b=2000)), (cp_kkh, dict(Re_w=1000, P=0.004)),
         (cp_flowrate, dict(Re_q=1500, Re_w=1000)), (cp_cpqs, dict(Re=1000, P=0.003)), (cp_cheng, dict(Re=1000)),
         (injection, dict(Re_m=4000, v_over_Um=0.002)))

if __name__ == "__main__":
    bad = 0
    np.seterr(invalid="ignore")                       # the Cheng condition's gradient at zero velocity, not used
    with other.installed() as base:
        for exact, p in CASES:
            flow = exact.__name__
            got = base.laminar_values(flow, base.build(dict(flow=flow, utau=0.05, **p)), 400)
            for name, want in exact(p).items():
                err = abs(got[name] / want - 1)
                bad += not err <= 1e-4
                print("%-13s %-13s computed %.8g exact %.8g error %.1e" % (flow, name, got[name], want, err))
    print("failed:", bad)
