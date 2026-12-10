"""Result 90: blind test of D18's geometric factor with G computed from the solution's own stress at every
iteration (rule and criterion frozen in reports/turbmom_results/R90.md before solving).

    nu_t = C sqrt(k) L, eps = C_D k^1.5 / L, L = G W;  G = l_s(axi)/l_s(planar) of the current stress (round flows),
    G = 1 for plane flows (Result 74 unchanged).  C 0.1374, C_D 0.8371, sigma_k 1 (Result 74, plane wake).
Decisive: round jet S / plane jet S in 0.78-1.02, two grids (n 1001 / 2001) within 2%.
Information only (not blind): C x 0.8 (D17b).

    python3 -I validation/turbmom_r90_selfG.py -> .log alongside (timings on stderr only)
"""
import sys
import time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402

C0, CD0, SK = 0.1374, 0.8371, 1.0
DOM = {"plane_jet": 8.0, "round_jet": 20.0}
SIM = dict(iters=3000, inner=100, tol=1e-10)
NS = (1001, 2001)


def sim(job):
    kind, n, fC = job
    t0 = time.time()
    kl = dict(C=C0 * fC, CD=CD0, sk=SK, G="self")
    r = SG.similarity(kind, closure="kl", kl=kl, L=DOM[kind], n=n, **SIM)
    xi = r["xi"]; m = xi if kind == "round_jet" else np.ones_like(xi)
    K, N, fp, Lw = r["K"], r["N"], r["fp"], r["W"]          # r["W"] is L = G W when the option acts
    P = float(np.trapezoid(m * N * fp**2, xi)); E = float(np.trapezoid(m * kl["CD"] * K**1.5 / Lw, xi))
    last = np.array(r["S_last"])
    o = dict(S=float(r["S"]), conv=bool(r["converged"]), iters=int(r["iters"]), drift=float(r["S_drift"]),
             Smin=float(last.min()), Smax=float(last.max()), qmax=float(np.sqrt(K.max())), L=float(Lw),
             Peps=P / E, G=r.get("G", 1.0), Gmin=r.get("G_last_min", 1.0), Gmax=r.get("G_last_max", 1.0))
    o["W"] = o["L"] / o["G"]
    # G re-evaluated on the converged stress at the same grid (consistency) and its planar-operator lengths
    o["G_post"] = SG.geom_factor(xi, r["w"]) if kind == "round_jet" else 1.0
    print(f"done {job} {time.time() - t0:.1f}s", file=sys.stderr, flush=True)
    return job, o


if __name__ == "__main__":
    lines = []

    def emit(s=""):
        lines.append(s); print(s, flush=True)

    jobs = [(k, n, f) for f in (1.0, 0.8) for k in ("plane_jet", "round_jet") for n in NS]
    jobs += [("round_jet", 4001, 1.0)]
    with Pool(4) as pool:
        R = dict(pool.imap_unordered(sim, jobs))
    emit("RESULT 90: Result 74 k-width closure with L = G W, G from the solution's own stress at every iteration")
    emit(f"constants C {C0} C_D {CD0} sigma_k {SK}; domains {DOM}; iters {SIM['iters']} inner {SIM['inner']} tol {SIM['tol']}")
    emit("measured: plane jet S 0.100-0.110 (q 0.29, P/eps 0.79-0.80); round jet S 0.086-0.102 (q 0.30, P/eps 0.74);"
         " ratio 0.094/0.105 = 0.90, pass band 0.78-1.02")
    emit()
    emit(f"{'C factor':8s} {'flow':10s} {'n':>5s} {'S':>8s} {'conv':>5s} {'iters':>5s} {'S last min/max':>17s} "
         f"{'G':>7s} {'G last min/max':>15s} {'G post':>7s} {'W':>7s} {'L':>7s} {'q':>6s} {'P/eps':>6s}")
    for job in jobs:
        o = R[job]
        emit(f"x{job[2]:<7.1f} {job[0]:10s} {job[1]:5d} {o['S']:8.5f} {str(o['conv']):>5s} {o['iters']:5d} "
             f"{o['Smin']:8.5f}/{o['Smax']:8.5f} {o['G']:7.4f} {o['Gmin']:7.4f}/{o['Gmax']:7.4f} {o['G_post']:7.4f} "
             f"{o['W']:7.4f} {o['L']:7.4f} {o['qmax']:6.3f} {o['Peps']:6.3f}")
    emit()
    for f in (1.0, 0.8):
        tag = "DECISIVE (committed constants)" if f == 1.0 else "information only, not blind (C x 0.8)"
        a, b = R[("plane_jet", 1001, f)], R[("plane_jet", 2001, f)]
        c, d = R[("round_jet", 1001, f)], R[("round_jet", 2001, f)]
        r1, r2 = c["S"] / a["S"], d["S"] / b["S"]
        gS = max(abs(b["S"] / a["S"] - 1), abs(d["S"] / c["S"] - 1))
        gG = abs(d["G"] / c["G"] - 1)
        conv = all(o["conv"] for o in (a, b, c, d))
        emit(f"{tag}:")
        emit(f"  round/plane jet S: n1001 {r1:.4f}  n2001 {r2:.4f}  (change {100 * (r2 / r1 - 1):+.2f}%)")
        emit(f"  max grid change of S {100 * gS:.2f}%, of G {100 * gG:.2f}%; all converged {conv}")
        if f == 1.0:
            e = R[("round_jet", 4001, 1.0)]
            emit(f"  round jet n4001: S {e['S']:.5f} G {e['G']:.4f} (change from n2001: S {100 * (e['S'] / d['S'] - 1):+.2f}%,"
                 f" G {100 * (e['G'] / d['G'] - 1):+.2f}%)")
            ok = conv and gS <= 0.02 and gG <= 0.02 and abs(r2 / r1 - 1) <= 0.02
            emit(f"  well-posed (converged, grids within 2%): {ok}")
            emit(f"  ratio {r2:.4f} in 0.78-1.02: {0.78 <= r2 <= 1.02}")
            emit(f"  VERDICT: {'PASS' if ok and 0.78 <= r2 <= 1.02 else ('FAIL' if ok else 'ILL-POSED AS STATED')}")
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
