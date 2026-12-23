"""The low-Reynolds-number wall pattern in published models, constants untouched: ../carried_wall_pattern.md (line committed before this was written).
f(y+) = -ln(l/l_ref), l = sqrt(-uv)/(dU/dy), l_ref the same model's channel at Re_tau 5186. Solves as in f_omega.py, two grids, every solve through the row guard."""
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[3] / "tools")]
import f_omega as F  # noqa: E402
from b1d_row_guard import RowGuard  # noqa: E402

AT = np.array([5, 10, 15, 20, 30, 40.])
MEAN = [0, 1, 3, 4, 5]                      # y+ 5, 10, 20, 30, 40
CASES = (("channel", 5186.), ("channel", 109.4), ("channel", 140.), ("channel", 200.), ("pipe", 200.), ("couette", 2000.))     # Couette by Re_c


def length(job):
    model, kind, num, n = job
    notes = []
    guard = RowGuard("carried wall", log=notes.append)
    if kind == "couette":
        got = []

        def fixed(run, Rt, first):          # the plate speed is given; no search over Reynolds numbers
            s, rt = run(num)
            got.append(rt)
            return s, num * Rt / rt         # so that scale = Rt/Re is the friction velocity reached
        F.to_target = fixed
        with guard.solve("couette", Re_c=num if model != "v1" else 125. * (2.5 * np.log(125.) + 5)) as g:     # version 1: an estimate, its own number after
            r = F.solve(model, "couette", 125., n) if model != "v1" else None
            if model == "v1":               # version 1 by its own Re_tau; its Re_c is compared afterwards
                r = F.solve(model, "couette", 125., n)
                g.result(Re_c=125. * r["centre"])
            else:
                g.result(Re_c=num)
        rt = got[0] if got else 125.
        # f_omega takes nu and wall units from Rt = 125: rescale to the friction velocity reached
        q = rt / 125.
        y, S = r["y"] * q, r["S"] / q
        uv = r["uv"] if model in ("ssglrr", "v1") else r["uv"] / q          # there -uv is the viscosity ratio times S
        bal = float(np.max(np.abs(S + uv - 1)))
    else:
        pr = "plane" if kind == "channel" else "pipe"
        with guard.solve(pr, Re_tau=num) as g:
            r = F.solve(model, kind, num, n)
            g.result(Re_tau=num, Re_b=(2 if kind == "pipe" else 1) * num * r["Ub"])
        rt, y, S, uv, bal = num, r["y"], r["S"], r["uv"], r["balance"]
    guard.close()
    return job, rt, np.interp(AT, y, np.sqrt(uv) / S), notes, bal


if __name__ == "__main__":
    jobs = [(m, k, x, n) for m in F.MODELS for k, x in CASES for n in (200, 400)]
    with Pool(4) as pool:
        out = pool.map(length, jobs, chunksize=1)
    res = {j: (rt, l) for j, rt, l, _, _ in out}
    print("row guard: " + str(len(out)) + " solves compared, none stopped" if len(out) == len(jobs) else "row guard stopped a solve")
    near = sorted({n for *_, notes, _ in out for n in notes if "after" in n and "nearest" in n}, key=lambda t: (float(t.rsplit(", ", 1)[1].split("%")[0]), t))
    print("   nearest: " + near[0])
    print(f"largest miss of the total stress: {max(o[4] for o in out):.1e}\n")
    print("f = -ln(l/l_ref)        y+   " + "".join(f"{y:7.0f}" for y in AT) + "    mean  spread/mean   grid change of the mean")
    for m in F.MODELS:
        f = {}
        for k, x in CASES[1:]:
            a, b = (-np.log(res[m, k, x, n][1] / res[m, "channel", 5186., n][1]) for n in (200, 400))
            f[k, x] = b
            mean = b[MEAN].mean() if k != "couette" else b[:3].mean()
            old = a[MEAN].mean() if k != "couette" else a[:3].mean()
            sp = f"{np.ptp(b[MEAN]) / mean:9.2f}" if k != "couette" else "        -"
            print(f"{m:7s} {k:8s} {res[m, k, x, 400][0]:6.1f}        " + "".join(f"{v:7.3f}" for v in b) + f"  {mean:6.3f} {sp}       {abs(mean - old):.4f}")
        A = [f["channel", 109.4][MEAN].mean(), f["channel", 140.][MEAN].mean() * (140 / 150)**1.6]     # to Re_tau 150 by the simulations' own trend
        B = [np.ptp(f["channel", x][MEAN]) / f["channel", x][MEAN].mean() for x in (109.4, 140.)]
        C = f["pipe", 200.][MEAN].mean() / f["channel", 200.][MEAN].mean()
        D = f["couette", 2000.][:3].mean()
        ok = (.26 <= A[0] <= .42 and .15 <= A[1] <= .25, max(B) <= .40, 1.15 <= C <= 1.9, abs(D) <= .05)
        print(f"   {m}: A size {A[0]:.2f}/{A[1]:.2f} {'yes' if ok[0] else 'no'}; B evenness {B[0]:.2f}/{B[1]:.2f} {'yes' if ok[1] else 'no'}; C pipe/channel {C:.2f} {'yes' if ok[2] else 'no'}; "
              f"D Couette {D:+.3f} {'yes' if ok[3] else 'no'}  ->  {sum(ok)} of 4\n")
