"""Result 91: the normal-stress term -d(u^2 - v_n^2)/dx = -d(c_n k)/dx in the still-air jets (rule and decisive
criterion frozen in reports/turbmom_results/R91.md before solving).

Result 74 k-width closure (C 0.1374, C_D 0.8371, sigma_k 1) unchanged; sigma.similarity(closure="kl",
kl=dict(..., cn=c_n)); the term acts on plane_jet and round_jet only (wakes: zero by the rule). Grids n 1001 / 2001.
Decisive: plane jet S / plane wake S (c_n 0.37, committed constants) <= 1.83 pass, 1.83-1.95 partial, > 1.95 fail.
After: plane jet q and P/eps; round jet S, q, P/eps; c_n 0.33-0.41; for information C x 0.9 (C_D fixed, as D17b).

    python3 -I validation/turbmom_r91_normal_stress.py -> .log and .json alongside
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402

C0, CD0, SK = 0.1374, 0.8371, 1.0            # committed (R74.md)
CN = 0.37                                     # committed (R91.md)
DOM = {"plane_jet": 8.0, "round_jet": 20.0, "plane_wake": 8.0}
NS = (1001, 2001)
SIM = dict(iters=3000, inner=100, tol=1e-10)
CNS = (0.0, 0.33, 0.37, 0.41)
CF = (1.0, 0.9)


def sim(job):
    kind, n, cn, cf = job
    kl = dict(C=C0 * cf, CD=CD0, sk=SK)
    if cn:
        kl["cn"] = cn
    r = SG.similarity(kind, closure="kl", kl=kl, L=DOM[kind], n=n, **SIM)
    xi = r["xi"]; m = xi if kind == "round_jet" else np.ones_like(xi)
    K, N, fp, W, w = r["K"], r["N"], r["fp"], r["W"], r["w"]
    P = float(np.trapezoid(m * N * fp**2, xi)); E = float(np.trapezoid(m * CD0 * K**1.5 / W, xi))
    Ikx = float(np.trapezoid(xi * K, xi))
    last = r["S_last"]
    return job, dict(S=float(r["S"]), conv=bool(r["converged"]), iters=int(r["iters"]), drift=float(r["S_drift"]),
                     Smin=float(last.min()), Smax=float(last.max()), q=float(np.sqrt(K.max())), W=float(W),
                     Peps=P / E, Ikx=Ikx, tau_max=float(r["S"] * np.abs(w).max()), Nmax=float(N.max()))


if __name__ == "__main__":
    lines = []

    def emit(s=""):
        lines.append(s); print(s, flush=True)

    jobs = [("plane_wake", n, 0.0, cf) for cf in CF for n in NS]
    jobs += [(kd, n, cn, cf) for kd in ("plane_jet", "round_jet") for cn in CNS for cf in CF for n in NS]
    with Pool(4) as pool:
        R = dict(pool.map(sim, jobs))

    emit("RESULT 91: Result 74 k-width closure + normal-stress term -d(c_n k)/dx in the jets (wakes: zero)")
    emit(f"constants C {C0} (x factor), C_D {CD0}, sigma_k {SK}; committed c_n {CN}; grids n {NS[0]} / {NS[1]}")
    emit()
    emit(f"{'case':12s} {'C x':>4s} {'c_n':>5s} {'S n1001':>9s} {'S n2001':>9s} {'change':>7s} {'conv':>5s}"
         f" {'last S min/max (n2001)':>22s} {'q':>6s} {'P/eps':>6s} {'W/b':>6s} {'int xi k':>8s} {'tau_max':>8s}")
    S2 = {}; OK = {}
    for kd in ("plane_wake", "plane_jet", "round_jet"):
        for cf in CF:
            for cn in ((0.0,) if kd == "plane_wake" else CNS):
                a, b = R[(kd, NS[0], cn, cf)], R[(kd, NS[1], cn, cf)]
                ch = b["S"] / a["S"] - 1
                S2[(kd, cn, cf)] = b; OK[(kd, cn, cf)] = abs(ch) <= 0.02 and a["conv"] and b["conv"]
                emit(f"{kd:12s} {cf:4.1f} {cn:5.2f} {a['S']:9.5f} {b['S']:9.5f} {100 * ch:6.2f}% {str(a['conv'] and b['conv']):>5s}"
                     f" {b['Smin']:10.6f}/{b['Smax']:10.6f} {b['q']:6.3f} {b['Peps']:6.3f} {b['W']:6.3f} {b['Ikx']:8.4f}"
                     f" {b['tau_max']:8.4f}")
    emit()
    emit("DECISIVE: plane jet S / plane wake S, committed constants, c_n 0.37 (pass <= 1.83, partial 1.83-1.95, fail > 1.95)")
    rat = {n: R[("plane_jet", n, CN, 1.0)]["S"] / R[("plane_wake", n, 0.0, 1.0)]["S"] for n in NS}
    rat0 = {n: R[("plane_jet", n, 0.0, 1.0)]["S"] / R[("plane_wake", n, 0.0, 1.0)]["S"] for n in NS}
    gok = abs(rat[NS[1]] / rat[NS[0]] - 1) <= 0.02 and OK[("plane_jet", CN, 1.0)] and OK[("plane_wake", 0.0, 1.0)]
    v = rat[NS[1]]
    verdict = "PASS" if v <= 1.83 else ("PARTIAL" if v <= 1.95 else "FAIL")
    emit(f"  ratio n1001 {rat[NS[0]]:.4f}  n2001 {rat[NS[1]]:.4f}  (grids {100 * (rat[NS[1]] / rat[NS[0]] - 1):+.3f}%,"
         f" converged {gok})  without the term {rat0[NS[1]]:.4f}")
    emit(f"  DECISIVE: {verdict if gok else 'NOT CONVERGED'}")
    emit()
    emit("RATIOS AND CHANGES (n 2001)")
    for cf in CF:
        sw = S2[("plane_wake", 0.0, cf)]["S"]
        for kd in ("plane_jet", "round_jet"):
            s0 = S2[(kd, 0.0, cf)]["S"]
            row = "  ".join(f"c_n {cn:.2f}: S {S2[(kd, cn, cf)]['S']:.4f} ({100 * (S2[(kd, cn, cf)]['S'] / s0 - 1):+.1f}%,"
                            f" /wake {S2[(kd, cn, cf)]['S'] / sw:.3f})" for cn in CNS[1:])
            emit(f"  C x {cf:.1f} {kd:10s} wake S {sw:.4f}; no term S {s0:.4f} (/wake {s0 / sw:.3f}); {row}")
    emit()
    emit("FIXED-EDDY-VISCOSITY PART (closed form with each solution's own int xi k; plane jet, C x 1)")
    for cn in CNS[1:]:
        b = S2[("plane_jet", cn, 1.0)]
        emit(f"  c_n {cn:.2f}: int xi k {b['Ikx']:.4f}; 0.322/(0.322 + c_n int xi k) = {0.322 / (0.322 + cn * b['Ikx']):.4f};"
             f" solved S ratio {b['S'] / S2[('plane_jet', 0.0, 1.0)]['S']:.4f}")
    emit()
    emit("TARGETS: plane wake 0.060-0.105 (cal. 0.085), plane jet 0.100-0.110, q 0.29, P/eps 0.79-0.80;"
         " round jet 0.086-0.102, q 0.30, P/eps 0.74; jet/wake 1.40-1.83")
    json.dump(dict(ratio=rat, ratio_no_term=rat0, verdict=verdict, converged=gok,
                   raw={str(k): v for k, v in R.items()}), open(Path(__file__).with_suffix(".json"), "w"),
              indent=1, default=float)
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
