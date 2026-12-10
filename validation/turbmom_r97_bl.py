"""Result 97 Part B.3 (reports/turbmom_results/R97.md): K2 in the ZPG boundary layer, treatment (W) (klbl.march
wall="klwidth"), default constants, share option (Phi_inf 1/2, xi_h 0.175), Lambda_c = c T (T = klbl.width,
eps_cap c), c in 0.6 0.8 1.0 1.5. Result 95's inflow, domain, stations, targets and grids A, B, C.
Primary reading (Phi from the undamped Lambda); reading B: validation/turbmom_r97_bl_b.py.
    python validation/turbmom_r97_bl.py -> .log"""
import contextlib
import io
import sys
from multiprocessing import Pool
import numpy as np
import turbmom_r97_common as M
import turbmom_r95_common as B
from turbmom import klbl

CAPS = (0.6, 0.8, 1.0, 1.5)
COUNT = (15000, 27000, 50000)


def job(a):
    c, g, damped = a
    n, dx = B.GRIDS[g]
    klbl.width = B._w
    y, u, k = B.inflow(n)
    with np.errstate(all="ignore"):
        r = klbl.march(u, k, y, B.END, a1=None, dx_frac=dx, kinf=1e-8, wall="klwidth",
                       const=dict(eps_cap=c, phi_inf=M.PHI_INF, xi_h=M.XI_H, share_damped=damped))
    return a, dict(Rt=np.array(r["Re_theta"]), cf=np.array(r["cf"]), H=np.array(r["H"]), d99=np.array(r["d99"]),
                   it=int(np.max(r["it"])), y1=float(y[1]), ymax=float(y[-1]))


def zero(cs, es):
    for i in range(len(cs) - 1):
        if es[i] == 0 or es[i] * es[i + 1] < 0:
            return cs[i] - es[i] * (cs[i + 1] - cs[i]) / (es[i + 1] - es[i])
    return None


def main(path, damped):
    log = M.Log(path)
    with Pool(4) as pool:
        R = {(c, g): v for (c, g, _), v in pool.map(job, [(c, g, damped) for c in CAPS for g in ("A", "B", "C")])}
    rd = "B (Phi from the damped Lambda)" if damped else "primary (Phi from the undamped Lambda)"
    log(f"RESULT 97 Part B.3, boundary layer: K2 share Phi_inf {M.PHI_INF}, xi_h {M.XI_H}, reading {rd}; "
        "klbl treatment (W), C 0.1374, C_D 0.8371; Lambda_c = c T")
    out = {}
    ecfs, eHs = {}, {}
    for c in CAPS:
        key = f"c{c}"
        B.PAIRS[key] = (f"K2 Lambda_c = {c} T", 1.0, c)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ecf, eH, conv, yp1 = B.report(key, {g: R[(c, g)] for g in ("A", "B", "C")})
        for line in buf.getvalue().rstrip("\n").split("\n"):
            log(line)
        ecfs[c], eHs[c] = ecf, eH
        out[key] = dict(cf=[float(v) for v in ecf], H=[float(v) for v in eH],
                        conv_cf=[bool(v) for v in conv["cf"]], conv_H=[bool(v) for v in conv["H"]])
    log("")
    log("Summary, grid C, counted stations " + ", ".join(str(s) for s in COUNT) + " (C_f band +-1.5%, H +-2%):")
    idx = [B.STATIONS.index(s) for s in COUNT]
    for c in CAPS:
        log(f"  c {c:.1f}: C_f " + " ".join(f"{ecfs[c][i]:+6.2f}" for i in idx) + " | H " + " ".join(f"{eHs[c][i]:+6.2f}" for i in idx)
            + f" | inside C_f {sum(abs(ecfs[c][i]) <= 1.5 and out[f'c{c}']['conv_cf'][i] for i in idx)}/3,"
            f" H {sum(abs(eHs[c][i]) <= 2 and out[f'c{c}']['conv_H'][i] for i in idx)}/3")
    for i in idx:
        zc = zero(CAPS, [ecfs[c][i] for c in CAPS]); zh = zero(CAPS, [eHs[c][i] for c in CAPS])
        log(f"  needed Lambda_c/T at Re_theta {B.STATIONS[i]}: C_f {'none' if zc is None else f'{zc:.2f}'}, H {'none' if zh is None else f'{zh:.2f}'}")
        out[f"need{B.STATIONS[i]}"] = dict(cf=zc, H=zh)
    M.save_json(path, out)
    log.save()


if __name__ == "__main__":
    main(__file__, False)
