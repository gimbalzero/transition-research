"""Result 97 Part B.2 (reports/turbmom_results/R97.md): K2 in the to-wall duct solver. klwidth form d7 (y* damping,
k to the wall, per-wall W of Result 87, pipe R/3), default constants, share option (Phi_inf 1/2, xi_h 0.175), cap
Lambda_c = c W (eps_cap c), c in 1.0 1.5 2.0 2.5; grids 800 / 1600. Primary: Phi from the undamped Lambda;
reading B: from the damped Lambda.   python validation/turbmom_r97_ducts.py -> .log (+ .json)"""
from multiprocessing import Pool
import numpy as np
import turbmom_r97_common as M
from turbmom import klwidth as K, data as DT

PROF = DT.by_name(DT.load_all())
CAPS = (1.0, 1.5, 2.0, 2.5)
GRIDS = (800, 1600)
READ = {"primary": False, "B": True}


def duct(a):
    nm, c, rd, n = a
    p = PROF[nm]
    o = K.solve(p.geometry, p.Re_tau, "tau", n=n, form="d7", nexp=2.0, eps_cap=c,
                share=dict(phi_inf=M.PHI_INF, xi=M.XI_H, damped=READ[rd]))
    return a, (100 * (o["Ub_plus"] / float(p.bulk()) - 1), bool(o["converged"]))


def zero(cs, es):
    for i in range(len(cs) - 1):
        if es[i] == 0 or es[i] * es[i + 1] < 0:
            return cs[i] - es[i] * (cs[i + 1] - cs[i]) / (es[i + 1] - es[i])
    return None


if __name__ == "__main__":
    log = M.Log(__file__)
    rows = [nm for nm, p in PROF.items() if p.geometry in ("channel", "pipe") and p.Re_tau >= 500]
    rows = [nm for nm in rows if PROF[nm].Re_tau >= 550]
    jobs = [(nm, c, rd, n) for rd in READ for nm in rows for c in CAPS for n in GRIDS]
    with Pool(4) as pool:
        R = dict(pool.map(duct, jobs))
    log(f"RESULT 97 Part B.2, ducts: K2 share Phi_inf {M.PHI_INF}, xi_h {M.XI_H}; klwidth d7, C 0.1374, C_D 0.8371, "
        "kappa 0.401, A 25.2; Lambda_c = c W (per-wall W, pipe R/3)")
    log("bulk-velocity error % at grid 1600 (grid 800 in brackets where it differs by > 0.01 point); band +-2%")
    out = {}
    for rd in READ:
        log("")
        log(f"reading {rd} (Phi from the {'damped' if READ[rd] else 'undamped'} Lambda)")
        log("row          Re_tau | " + " | ".join(f"c {c:.1f}" for c in CAPS) + " | grids ok | needed c")
        need, inside = [], {c: 0 for c in CAPS}
        for nm in rows:
            e = [R[(nm, c, rd, 1600)][0] for c in CAPS]
            e8 = [R[(nm, c, rd, 800)][0] for c in CAPS]
            ok = all(abs(a - b) <= 2 and R[(nm, c, rd, 800)][1] and R[(nm, c, rd, 1600)][1] for a, b, c in zip(e, e8, CAPS))
            z = zero(CAPS, e)
            need.append(z)
            for c, v in zip(CAPS, e):
                inside[c] += abs(v) <= 2
            cells = [f"{v:+6.2f}" + (f" [{w:+.2f}]" if abs(v - w) > 0.01 else "") for v, w in zip(e, e8)]
            log(f"{nm:12s} {PROF[nm].Re_tau:6.0f} | " + " | ".join(cells) + f" | {ok} | " + ("none" if z is None else f"{z:.2f}"))
            out[f"{rd}:{nm}"] = dict(err=e, err800=e8, ok=ok, need=z)
        log("inside +-2%: " + ", ".join(f"c {c:.1f}: {inside[c]}/{len(rows)}" for c in CAPS))
        zs = [z for z in need if z is not None]
        log(f"needed Lambda_c/W: {len(zs)}/{len(rows)} rows cross zero in the scan" +
            (f", range {min(zs):.2f}-{max(zs):.2f}, median {float(np.median(zs)):.2f}" if zs else ""))
        out[f"{rd}:need"] = zs
    M.save_json(__file__, out)
    log.save()
