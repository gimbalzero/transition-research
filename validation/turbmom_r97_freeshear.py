"""Result 97 Part A, rows 1-2 (reports/turbmom_results/R97.md): candidate K2 (no wall: C = 0.75 x 0.1374) in the free-shear similarity solver.
K2 without a wall: nu_t = 0.75 C0 sqrt(k) L, eps = C_D k^1.5/L, L = lambda G T (lambda 1), C0 0.1374 -> 0.10305,
C_D 0.8371, sigma_k 1; jets with the normal-stress term c_n 0.37 (Result 91); axisymmetric flows with the
self-consistent G (Result 90). Grids n 1001 / 2001.   python validation/turbmom_r96_freeshear.py -> .log"""
from multiprocessing import Pool
import numpy as np
import turbmom_r97_common as M
from turbmom import sigma as SG

DOM = {"plane_jet": 8.0, "round_jet": 20.0, "plane_wake": 8.0, "round_wake": 8.0}
SIM = dict(iters=3000, inner=100, tol=1e-10)
NS = (1001, 2001)
Q_RW = {"none": None, "disk": 1.13 * np.sqrt(1.25), "dns": 0.60 * np.sqrt(1.25)}   # Result 74's inputs


def kl_of(kind, q=None):
    d = dict(C=M.C1, CD=M.CD1, sk=M.SK)
    if kind in ("plane_jet", "round_jet"):
        d["cn"] = M.CN
    if kind in ("round_jet", "round_wake"):
        d["G"] = "self"
    if q is not None:
        d["q"] = q
    return d


def sim(job):
    kind, n, qk = job
    kl = kl_of(kind, Q_RW[qk])
    try:
        r = SG.similarity(kind, closure="kl", kl=kl, L=DOM[kind], n=n, **SIM)
    except Exception as e:  # noqa: BLE001  (a failed solve is a result: reported)
        return job, dict(error=repr(e)[:160])
    xi = r["xi"]; m = xi if kind in ("round_jet", "round_wake") else np.ones_like(xi)
    K, N, fp, W = r["K"], r["N"], r["fp"], r["W"]
    P = float(np.trapezoid(m * N * fp**2, xi)); E = float(np.trapezoid(m * M.CD1 * K**1.5 / W, xi))
    last = r["S_last"]
    return job, dict(S=float(r["S"]), conv=bool(r["converged"]), iters=int(r["iters"]), Smin=float(last.min()),
                     Smax=float(last.max()), q=float(np.sqrt(K.max())), Peps=P / E, W=float(W),
                     G=float(r.get("G", 1.0)), Gmin=float(r.get("G_last_min", 1.0)), Gmax=float(r.get("G_last_max", 1.0)))


def band(v, lo, hi):
    return "inside" if lo <= v <= hi else "OUTSIDE"


if __name__ == "__main__":
    log = M.Log(__file__)
    jobs = [(k, n, "none") for k in ("plane_wake", "plane_jet", "round_jet", "round_wake") for n in NS]
    jobs += [("round_wake", n, q) for q in ("disk", "dns") for n in NS]
    with Pool(4) as pool:
        R = dict(pool.map(sim, jobs))
    log(f"RESULT 97, free shear: candidate K2 (no wall: C = 0.75 x 0.1374), C {M.C1:.5f}, C_D {M.CD1}, sigma_k {M.SK}, c_n {M.CN} (jets), G self (axisymmetric)")
    log("case            | S n1001  S n2001  change | conv (iters) | last-10 S min/max (n2001) | q=sqrt(k)max/u_s | P/eps | W | G (last min/max)")
    out = {}
    for kind, qk in [(k, "none") for k in ("plane_wake", "plane_jet", "round_jet", "round_wake")] + [("round_wake", "disk"), ("round_wake", "dns")]:
        a, b = R[(kind, NS[0], qk)], R[(kind, NS[1], qk)]
        lab = kind + ("" if qk == "none" else f" q={qk}")
        if "error" in a or "error" in b:
            log(f"{lab:15s} | solve failed: {a.get('error', '')} {b.get('error', '')}")
            continue
        ch = 100 * (b["S"] / a["S"] - 1)
        ok = abs(ch) <= 2 and a["conv"] and b["conv"]
        out[lab] = dict(S=b["S"], q=b["q"], Peps=b["Peps"], ok=ok, ch=ch)
        log(f"{lab:15s} | {a['S']:.5f}  {b['S']:.5f}  {ch:+6.2f}% | {a['conv']}/{b['conv']} ({a['iters']}/{b['iters']}) | "
            f"{b['Smin']:.6f}/{b['Smax']:.6f} | {a['q']:.4f}/{b['q']:.4f} | {a['Peps']:.3f}/{b['Peps']:.3f} | {b['W']:.4f} | "
            f"{b['G']:.4f} ({b['Gmin']:.4f}/{b['Gmax']:.4f})")
    log("")
    log("Rows (n 2001; a number counts only if the grids agree within 2% and both converged):")
    pw, pj, rj, rw = (out.get(k) for k in ("plane_wake", "plane_jet", "round_jet", "round_wake"))
    if pw:
        log(f"  1 plane wake S {pw['S']:.4f} (D29 band 0.060-0.105: {band(pw['S'], 0.060, 0.105)}; DNS 0.0715: {100*(pw['S']/0.0715-1):+.1f}%), "
            f"q {pw['q']:.3f} (DNS 0.35: {100*(pw['q']/0.35-1):+.1f}%), P/eps {pw['Peps']:.3f} (DNS 0.675); grids ok {pw['ok']}")
    if pj:
        log(f"  2 plane jet S {pj['S']:.4f} (band 0.100-0.110: {band(pj['S'], 0.100, 0.110)}; {100*(pj['S']/0.105-1):+.1f}% from 0.105); "
            f"q {pj['q']:.3f} (point 0.29: {100*(pj['q']/0.29-1):+.1f}%); P/eps {pj['Peps']:.3f} (0.79-0.80: {band(pj['Peps'], 0.79, 0.80)}); grids ok {pj['ok']}")
    if rj:
        log(f"  2 round jet S {rj['S']:.4f} (band 0.086-0.102: {band(rj['S'], 0.086, 0.102)}; {100*(rj['S']/0.094-1):+.1f}% from 0.094); "
            f"q {rj['q']:.3f} (point 0.30: {100*(rj['q']/0.30-1):+.1f}%); P/eps {rj['Peps']:.3f} (point 0.74: {100*(rj['Peps']/0.74-1):+.1f}%); grids ok {rj['ok']}")
    if pj and rj:
        rt = rj["S"] / pj["S"]
        log(f"  2 round/plane jet {rt:.3f} (band 0.78-1.02: {band(rt, 0.78, 1.02)}; measured 0.90)")
    if rw:
        log(f"  2 round wake, no input: S {rw['S']:.4f} (band 0.27-0.68: {band(rw['S'], 0.27, 0.68)}), q {rw['q']:.3f}, P/eps {rw['Peps']:.3f}; grids ok {rw['ok']}")
    for qk, tgt in (("disk", 0.679), ("dns", 0.267)):
        r = out.get(f"round_wake q={qk}")
        if r:
            log(f"    information, q imposed ({qk} {Q_RW[qk]:.3f}): S {r['S']:.4f} against {tgt} ({100*(r['S']/tgt-1):+.1f}%), P/eps {r['Peps']:.3f}; grids ok {r['ok']}")
    if pj and rj:
        dec = pj["ok"] and rj["ok"] and 0.100 <= pj["S"] <= 0.110 and 0.086 <= rj["S"] <= 0.102
        log("")
        log(f"DECISIVE (plane jet S in 0.100-0.110 AND round jet S in 0.086-0.102, both grids ok): {'PASS' if dec else 'FAIL'}")
    M.save_json(__file__, out)
    log.save()
