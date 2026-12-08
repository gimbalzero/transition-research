"""Pipe rotating about its axis (Xiao, Ceci, Orlandi & Pirozzoli 2024 DNS, JFM 996 A24; 30
cases, Re_b 5300-133000, N = Omega R/u_b = 0-4): a transfer test of the curvature term of
Result 17, beta = 2.30 frozen from ONE curved-channel case.

The swirl curves the streamlines; Bradshaw's (1969) Richardson number for swirling flow,
    Ri = 2 (V/r^2) d(rV)/dr / [ (dU/dr)^2 + (r d(V/r)/dr)^2 ],   l -> l / (1 + beta Ri),
with the principle's pipe length otherwise unchanged (kappa, A, p, q = 0.352, s = 1/2).
Three swirl inputs:
  none   beta = 0 (the principle without the curvature term: no drag change with rotation)
  solid  V = Omega r, the swirl an isotropic eddy viscosity itself predicts (no net azimuthal
         stress, so the fluid co-rotates with the wall)
  dns    the DNS swirl profile (an input, not a prediction; it is close to (r/R)^2)
Each case is solved at the DNS bulk Reynolds number (Re_tau found from 2 Re_tau U_b+ = Re_b).
    python validation/turbmom_rotating_pipe.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import rans1d
from turbmom.principle import length
from turbmom.data import _numeric_rows

D = Path(__file__).resolve().parents[1] / "data" / "rotating_pipe_dns"
BETA, Q = 2.30, 0.352


def closure(swirl):
    """swirl: callable r/R -> V/u_b, or None. Ub+ of the current solution is needed to put V in
    wall units: ctx['Ubp'] (updated between outer iterations)."""
    def f(yp, eta, S, ctx):
        l = length(yp, ctx["tau"], "pipe", eta, None, dict(q=Q))
        if swirl is not None:
            Re = ctx["Re_tau"]; rr = np.maximum(1 - eta, 1e-6); r = rr * Re
            V = swirl(rr) * ctx["Ubp"]                                  # wall units
            dV = np.gradient(V, r)
            num = 2 * (V / r**2) * (V + r * dV)                         # 2 (V/r^2) d(rV)/dr
            den = S**2 + (dV - V / r) ** 2 + 1e-30                      # (dU/dr)^2 + (r d(V/r)/dr)^2
            Ri = num / den
            l = l / np.maximum(1 + BETA * Ri, 1e-3)
        return l**2 * np.abs(S)
    return f


def solve_at_Reb(Reb, swirl):
    def ub(Re):
        ctx_ub = 0.5 * Reb / Re                                          # guess Ub+ consistent with Re_b
        for _ in range(6):                                               # Ub+ enters V+: iterate
            def cl(yp, eta, S, ctx, u=ctx_ub):
                ctx["Ubp"] = u
                return closure(swirl)(yp, eta, S, ctx)
            s = rans1d.solve(cl, "pipe", Re, yp=rans1d.grid(Re, n=400))
            if abs(s["Ub"] - ctx_ub) < 1e-6 * s["Ub"]:
                break
            ctx_ub = s["Ub"]
        return s
    Re = brentq(lambda R: 2 * R * ub(R)["Ub"] - Reb, 40, Reb / 20, xtol=1e-6)
    return Re, ub(Re)


summ = {}
for row in _numeric_rows(D / "summary_all_cases.dat"):
    summ.setdefault((round(row[1]), row[2]), row)        # (Re_tau0 nominal, N); first row = Table 1 run
names = {180: 180, 495: 500, 1137: 1140, 1979: 2000, 3020: 3000}
lines = ["Re_tau0  N     Re_b    | DNS lambda*1e3  DR%  | none: lam err | solid swirl: lam err  DR% | DNS swirl: lam err  DR%"]
base = {}
for key in sorted(summ):
    Rt0, N = key
    if Rt0 not in names:
        continue
    row = summ[key]; Reb, lam_d, Ubp_d = row[8], row[11] * 1e-3, row[17]
    fn = D / f"stats_inn_Retau{names[Rt0]}_N{N:g}.dat"
    if not fn.exists():
        continue
    a = _numeric_rows(fn)
    Re_d = row[9]
    rr = 1 - a[:, 1] / Re_d
    Vd = a[:, 2] / Ubp_d + N * rr                                       # absolute swirl / u_b
    o = np.argsort(rr); rr_s, V_s = np.r_[0, rr[o], 1.0], np.r_[0, Vd[o], N]
    out = {}
    for name, sw in (("none", None), ("solid", (lambda r, N=N: N * r) if N > 0 else None),
                     ("dns", (lambda r, a=rr_s, b=V_s: np.interp(r, a, b)) if N > 0 else None)):
        Re, s = solve_at_Reb(Reb, sw)
        out[name] = 8 / s["Ub"] ** 2
    if Rt0 not in base:                       # model at N = 0 (the none column is rotation-independent)
        base[Rt0] = out["none"]
    dr = lambda lam: 100 * (1 - lam / base[Rt0])
    lines.append(f"{Rt0:6d}  {N:4.2f}  {Reb:7.0f} | {lam_d*1e3:7.3f}      {row[13]:5.1f} | {100*(out['none']/lam_d-1):+6.1f}%     | "
                 f"{100*(out['solid']/lam_d-1):+6.1f}%  {dr(out['solid']):5.1f}     | {100*(out['dns']/lam_d-1):+6.1f}%  {dr(out['dns']):5.1f}")
    print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
