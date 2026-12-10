"""Result 96, row 5 (reports/turbmom_results/R96.md): candidate K1 in the ZPG boundary layer, treatment (W)
(klbl.march wall="klwidth"), const C 0.12366 (C_D 0.8371; k+ and the log coefficient recomputed by klbl.consts),
eps_cap 1, W = lambda T with lambda = 1/sqrt2 (stress and turbulence end together at the free edge). Result 95's
inflow, domain, stations, targets and grids A (n 320, dx 0.02), B (640, 0.02), C (640, 0.01).
    python validation/turbmom_r96_bl.py -> .log"""
from multiprocessing import Pool
import numpy as np
import turbmom_r96_common as M
import turbmom_r95_common as B
from turbmom import klbl


def job(g):
    n, dx = B.GRIDS[g]
    klbl.width = lambda y, u, nut: M.LAM_EDGE * B._w(y, u, nut)
    y, u, k = B.inflow(n)
    with np.errstate(all="ignore"):
        r = klbl.march(u, k, y, B.END, a1=None, dx_frac=dx, kinf=1e-8, const=dict(C=M.C1, CD=M.CD1, eps_cap=1.0), wall="klwidth")
    return g, dict(Rt=np.array(r["Re_theta"]), cf=np.array(r["cf"]), H=np.array(r["H"]), d99=np.array(r["d99"]),
                   it=int(np.max(r["it"])), y1=float(y[1]), ymax=float(y[-1]))


if __name__ == "__main__":
    log = M.Log(__file__)
    with Pool(3) as pool:
        res = dict(pool.map(job, ("A", "B", "C")))
    B.PAIRS["K1"] = (f"K1 (C {M.C1:.5f}, lambda T = 0.707T for both lengths)", M.LAM_EDGE, 1.0)
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ecf, eH, conv, yp1 = B.report("K1", res)
    for line in buf.getvalue().rstrip("\n").split("\n"):
        log(line)
    log("")
    rows = {}
    for i, st in enumerate(B.STATIONS):
        okc = bool(conv["cf"][i] and abs(ecf[i]) <= 1.5); okh = bool(conv["H"][i] and abs(eH[i]) <= 2.0)
        rows[str(st)] = dict(cf=float(ecf[i]), H=float(eH[i]), cf_in=okc, H_in=okh)
        log(f"  5 boundary layer Re_theta {st:5d}: C_f {ecf[i]:+.2f}% ({'inside' if okc else 'OUTSIDE'} +-1.5%), "
            f"H {eH[i]:+.2f}% ({'inside' if okh else 'OUTSIDE'} +-2%)")
    M.save_json(__file__, rows)
    log.save()
