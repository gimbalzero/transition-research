"""Derivation D23 (reports/turbmom_derivations.md): the duct core with the wake's own pair of lengths.
Wake (Result 74): nu_t = C sqrt(k) W, eps = C_D k^1.5 / W  (transport and dissipation lengths equal).
D7 in ducts: transport length 1/L^2 = 1/(1.43 y)^2 + 1/W^2 and dissipation length 2 L everywhere (so 2 W in the core).
D23: the wall doubles the dissipation length relative to the transport length only near the wall,
     1/L_eps^2 = 1/(2.86 y)^2 + 1/W^2, so that far from the wall both lengths are W, exactly as in the wake.
A. bulk velocity in channel, open channel, pipe (grids 400 / 800) and Couette centreline velocity (W = h).
B. zero-pressure-gradient boundary layer (Result 88 solver, W = its stress width T), C_f and H errors."""
import sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import data as DT
from turbmom import klbl
import turbmom_d4_stage1_wall as M
import turbmom_r88_bl_march as R


def bl_job(a):
    cap, n, dxf = a
    y, u, k = R.inflow("0670", n)
    with np.errstate(all="ignore"):
        r = klbl.march(u, k, y, R.END, a1=None, dx_frac=dxf, kinf=1e-8, const=dict(eps_cap=cap))
    return a, dict(Rt=r["Re_theta"], cf=r["cf"], H=r["H"])


if __name__ == "__main__":
    M.CK = np.sqrt(2 / (M.C * M.CD)); M.LW = M.KAP / (M.C * np.sqrt(M.CK))
    W = dict(channel=0.5, open_channel=0.5, pipe=1 / 3, couette=1.0)
    prof = DT.by_name(DT.load_all())
    print("A. error %, grid 400 / 800:   D7 (L_eps = 2 L)      D23 (L_eps core = W)")
    for g in W:
        for nm, p in prof.items():
            if p.geometry != g or p.Re_tau < 500:
                continue
            gg = "channel" if g == "open_channel" else g
            out = []
            for cap in (None, W[g]):
                r = []
                for N in (400, 800):
                    y, U, _ = M.solve(gg, p.Re_tau, N, blend=2.0, width=W[g] / M.LW, eps_ratio=2.0, eps_cap=cap)
                    r.append(100 * ((U[-1] / float(np.interp(1.0, p.eta, p.U)) if g == "couette" else M.bulk(gg, y, U, p.Re_tau) / float(p.bulk())) - 1))
                out.append("/".join(f"{v:+.2f}" for v in r))
            print(f"   {g + ' ' + nm:30s} {out[0]:16s}      {out[1]}")
    print("\nB. boundary layer, error % at the DNS stations (dissipation cap in units of T; grid; step)")
    tgt = {s: R.dns(s)[1] for s in R.STATIONS}
    jobs = [(None, 320, 0.02), (1.0, 320, 0.02), (1.0, 640, 0.01)]
    with Pool(3) as pool:
        res = dict(pool.map(bl_job, jobs))
    print("   Re_theta                " + " ".join(f"{tgt[s]['Re_theta']:6.0f}" for s in R.STATIONS))
    for j in jobs:
        for q in ("cf", "H"):
            e = [100 * (float(np.interp(tgt[s]["Re_theta"], res[j]["Rt"], res[j][q])) / tgt[s][q] - 1) for s in R.STATIONS]
            print(f"   {'D7' if j[0] is None else 'D23':3s} n{j[1]} dx{j[2]} {q:2s}     " + " ".join(f"{v:+6.2f}" for v in e))
