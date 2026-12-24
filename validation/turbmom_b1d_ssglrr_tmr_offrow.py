"""SSG/LRR-RSM-w2012 second code: off-row cases of the other wall flows (b1d/SPEC.md section 8, item 3).

No scored row is solved and nothing is compared with a target or data. Writes the .log beside this file.

    python validation/turbmom_b1d_ssglrr_tmr_offrow.py
"""
from pathlib import Path

import numpy as np

import turbmom_b1d_ssglrr_tmr as base
from turbmom.b1d_ssglrr_tmr import Case

say = base.say

CASES = [("annulus alpha 0.3", "annulus", dict(alpha=0.3, R_b=8000, utau=0.06)),
         ("annulus alpha 0.01", "annulus", dict(alpha=0.01, R_b=8000, utau=0.06)),
         ("open_channel 30000", "open_channel", dict(Re_b=30000, utau=0.05)),
         ("open_channel 500000", "open_channel", dict(Re_b=500000, utau=0.04)),
         ("cp_kkh P 0.0025", "cp_kkh", dict(Re_w=2200, P=0.0025, utau=0.06)),
         ("cp_kkh P 0.0012", "cp_kkh", dict(Re_w=2200, P=0.0012, utau=0.06)),
         ("cp_flowrate", "cp_flowrate", dict(Re_q=6000, Re_w=5000, utau=0.05)),
         ("cp_cpqs", "cp_cpqs", dict(Re=8000, P=0.0036, utau=0.08)),
         ("cp_cheng", "cp_cheng", dict(Re=5000, utau=0.07)),
         ("injection", "injection", dict(Re_m=6000, v_over_Um=0.002, utau=0.06))]


def exact_laminar(flow, p):
    if flow == "annulus":                       # U = -G r^2/(4 nu) + A ln r + B, zero at both walls, area mean 1
        ri = p["alpha"] / (1 - p["alpha"])
        ro, nu = ri + 1, 1.0 / p["R_b"]
        L = np.log(ro / ri)
        s = ro ** 2 - ri ** 2
        mean = (ro ** 4 - ri ** 4 - s ** 2 / L) / (2 * s)   # area mean for G/(4 nu) = 1
        a = 1.0 / mean
        A = a * s / L
        return {"Cf_inner": 2 * nu * abs(-2 * a * ri + A / ri), "Cf_outer": 2 * nu * abs(-2 * a * ro + A / ro)}
    if flow == "open_channel":
        return {"Ub_plus": np.sqrt(p["Re_b"] / 3)}
    if flow == "cp_kkh":                        # U = y/2 + G y (2 - y)/(2 nu)
        nu = 1.0 / p["Re_w"]
        return {"Retau_fixed": np.sqrt(abs(nu * 0.5 + p["P"])) / nu,
                "Retau_moving": np.sqrt(abs(nu * 0.5 - p["P"])) / nu}
    if flow == "cp_flowrate":                   # U = Uw (1 - y) + G y (1 - y)/(2 nu), mean 1
        nu, Uw = 1.0 / p["Re_q"], p["Re_w"] / p["Re_q"]
        G = 12 * nu * (1 - Uw / 2)
        return {"Retau_fixed": np.sqrt(abs(-nu * Uw - G / 2)) * 0.5 / nu,
                "Retau_moving": np.sqrt(abs(-nu * Uw + G / 2)) * 0.5 / nu}
    if flow == "cp_cpqs":                       # nu U' = nu - G y
        nu = 1.0 / p["Re"]
        return {"Retau_fpg": np.sqrt(abs(nu + p["P"])) / nu}
    if flow == "cp_cheng":
        nu = 1.0 / p["Re"]
        G = 3 * nu / np.sqrt(10)
        return {"Retau_top": np.sqrt(2 * G) / nu}
    nu, V = 2.0 / p["Re_m"], p["v_over_Um"]     # injection: nu U'' - V U' + G = 0
    a = V / nu
    e = np.expm1(2 * a)
    G = V / (1 - (e / a - 2) / e)
    dU = [G / V * (1 - 2 * a * np.exp(a * y) / e) for y in (0.0, 2.0)]
    return {"Cf_blown": 2 * nu * abs(dU[0]), "Cf_suction": 2 * nu * abs(dU[1])}


def main():
    say("SSG/LRR-RSM-w2012 second code, off-row wall cases. Cross-diffusion max(.,0) as published, no floor on CD.")
    say("\nLaminar (stresses zero) against the exact solution, n = 800; largest relative error, limit 1e-4")
    for name, flow, p in CASES:
        c = Case(flow, 800, turb=False, **p)
        o, e = c.outputs(c.solve()), exact_laminar(flow, p)
        err = max(abs(o[k] / e[k] - 1) for k in o)
        say(f"  {name:20s} {base.fmt(o)}  error {err:.1e} {'ok' if err < 1e-4 else 'FAIL'}")
    for name, flow, p in CASES:
        base.case(name, flow, p)
    Path(__file__).with_suffix(".log").write_text("\n".join(base.OUT) + "\n")


if __name__ == "__main__":
    main()
