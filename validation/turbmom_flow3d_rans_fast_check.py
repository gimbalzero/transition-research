"""Check of the optional C++ backend of flow3d_rans (Solver(..., backend="cpp"), src/turbmom/flow3d_fast.py and
src/turbmom/_flow3d_fast.cpp) against the default Python path, on the K2c cases of tools/d81_k2c_run.py.

The backend replaces three parts of a step and nothing else: the column-implicit k and Lam solves (the same linear
system per (x, z) column; the fixed rows eliminated exactly and the rest solved by LU with partial pivoting, where the
Python path calls LAPACK gesv on the full system), the stress model (rolls.b_model with R, b:A, P, pc formed in one
pass) and, for nx = 1, the length-1 x transform (irfft of one mode is its real part: bit-identical). Columns and points
are independent, so its results do not depend on the number of OpenMP threads.

Part A, agreement over 200 steps (channel_D81_R1_a and couette_D81_R1_a of tools/d81_k2c_run.py: D81 'rdt2', 2D-3C,
hz_imp on, nu_imp 1.5 max nu_t of the base, seed a; the driver's Job.build and Job.fresh): per field (v, phi, eta,
U, W, k, om) max |cpp - python| / max |python| after 200 steps, and the round-off floor of the case: the same
quantity for the Python path against itself started from k moved by one ulp (no code change at all). Criterion: the
largest cpp-python difference is at most 2 x the largest floor value of the same case. Also: the 1-thread and
4-thread fast paths are equal bit for bit after 200 steps.
Amendment (disclosed, coordinator decision 2026-12-18): the first criterion was max |cpp - python| / max |python|
<= 1e-10. It passed on Couette R1 (1.7e-12) and failed on channel R1 at 6.6e-10, in phi and eta only (U, k, om agree
to ~1e-12). The Python path against itself with k moved by one ulp differs by 8.1e-10 on that case, so 1e-10 lies
below the case's own round-off floor (the small perturbation fields phi, eta are normalised by their own maximum,
2-3 orders below the mean-flow scale, and inherit the round-off of the mean fields). No implementation that is not
bit-identical could meet it, so it was replaced by the relative criterion above; the 1e-10 reading is still printed.
Part B, resume through the driver's own checkpoint (tools/d81_k2c_run.py Job.run, backend chosen by the environment
variables TURBMOM_FLOW3D_BACKEND=cpp, TURBMOM_FLOW3D_THREADS, as a production run would): a short job uninterrupted
(4 threads) against the same job interrupted at a checkpoint and resumed by a fresh Job (1 thread); controller
hi = 0, so nu_imp is reset (and the implicit factors rebuilt) at every check. Criterion: written arrays, result fields
other than wall time, and final state equal bit for bit.
Part C, speed (readings, not compared by tools/verify_logs.py): wall time per step of the Python path and of the
fast path with 1 and 4 threads, on the two R1 cases (over the 200 steps of part A) and on channel_D81_R2_a (the
profiled case, N 192, nz 144; 20 steps).
"""
import copy
import json
import os
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import d81_k2c_run as K  # noqa: E402
from turbmom import flow3d_rans as FR  # noqa: E402

CASES = [("channel_D81_R1_a", "channel", "D81", "R1", "a", 1.0), ("couette_D81_R1_a", "couette", "D81", "R1", "a", 1.0)]
NSTEP, TOL, NTH = 200, 1e-10, 4
FIELDS = ("v", "phi", "eta", "U", "W", "k", "om")
# short driver windows for part B (as validation/turbmom_d81_k2c_resume_check.py, scaled to the time step)
KWB = {"channel": dict(T0=0.15, BLOCK=0.05, TEND=0.35, TEXT=0.55, ckpt_every=0.05, every=0.05, abort=40),
       "couette": dict(T0=0.3, BLOCK=0.1, TEND=0.7, TEXT=1.1, ckpt_every=0.1, every=0.1, abort=50)}


def rel(q, r):
    out = {}
    for f in FIELDS:
        a, b = getattr(q, f), getattr(r, f)
        out[f] = float(np.max(np.abs(a - b)) / np.max(np.abs(b)))
    return out


def equal(q, r):
    return all(np.array_equal(getattr(q, f), getattr(r, f)) for f in FIELDS)


def timed(S, s, n):
    t = time.perf_counter()
    for _ in range(n):
        S.step(s)
    return (time.perf_counter() - t) / n


def part_a(spec):
    J = K.Job(spec)
    J.build()
    s0, _, _ = J.fresh()
    p = J.S.p
    P = FR.Solver(copy.deepcopy(p), backend="python")
    Q1 = FR.Solver(copy.deepcopy(p), backend="cpp", threads=1)
    Q4 = FR.Solver(copy.deepcopy(p), backend="cpp", threads=NTH)
    sp, s1, s4, su = s0.copy(), s0.copy(), s0.copy(), s0.copy()
    su.k = np.nextafter(su.k, np.inf)                      # one ulp up, every node with k > 0 (walls stay 0)
    tp = t1 = t4 = 0.0
    for _ in range(NSTEP):
        tp += timed(P, sp, 1); t1 += timed(Q1, s1, 1); t4 += timed(Q4, s4, 1)
        P.step(su)
    return dict(d=rel(s1, sp), u=rel(su, sp), same14=equal(s1, s4), clips=((P.nclip_k, P.nclip_om),
                (Q1.nclip_k, Q1.nclip_om)), t=(tp / NSTEP, t1 / NSTEP, t4 / NSTEP), N=J.N, nz=J.nz, dt=J.dt)


def part_b(spec, td):
    geo = spec[1]
    kw = dict(KWB[geo]); abort = kw.pop("abort")
    kw.update(steady_from=1e9, hi=0.0, ckpt_wall=1e9)
    os.environ["TURBMOM_FLOW3D_BACKEND"] = "cpp"
    try:
        os.environ["TURBMOM_FLOW3D_THREADS"] = str(NTH)
        A = K.Job(spec, ckdir=td / "ckA", outdir=td / "outA", **kw)
        ra = A.run(log=lambda s: None)
        B = K.Job(spec, ckdir=td / "ckB", outdir=td / "outB", **kw)
        try:
            B.run(abort_at=abort, log=lambda s: None)
            interrupted = False
        except KeyboardInterrupt:
            interrupted = True
        os.environ["TURBMOM_FLOW3D_THREADS"] = "1"
        msgs = []
        B2 = K.Job(spec, ckdir=td / "ckB", outdir=td / "outB", **kw)
        rb = B2.run(resume=True, log=msgs.append)
        backend = (A.S.backend, A.S.threads, B2.S.backend, B2.S.threads)
    finally:
        os.environ.pop("TURBMOM_FLOW3D_BACKEND", None)
        os.environ.pop("TURBMOM_FLOW3D_THREADS", None)
    da = dict(np.load(td / "outA" / f"{spec[0]}.npz")); db = dict(np.load(td / "outB" / f"{spec[0]}.npz"))
    arr = set(da) == set(db) and all(np.array_equal(da[k], db[k]) for k in da if k != "result")
    fa = {k: v for k, v in json.loads(str(da["result"])).items() if k != "wall_s"}
    fb = {k: v for k, v in json.loads(str(db["result"])).items() if k != "wall_s"}
    sa, sb = A.final_state.arrays(), B2.final_state.arrays()
    st = set(sa) == set(sb) and all(np.array_equal(sa[k], sb[k]) for k in sa)
    return dict(ra=ra, rb=rb, interrupted=interrupted, msg=msgs[0] if msgs else "none", arr=arr, res=fa == fb,
                state=st, backend=backend)


def part_c_r2():
    spec = ("channel_D81_R2_a", "channel", "D81", "R2", "a", 1.0)
    J = K.Job(spec)
    J.build()
    s0, _, _ = J.fresh()
    out = []
    for be, th in (("python", 1), ("cpp", 1), ("cpp", NTH)):
        S = FR.Solver(copy.deepcopy(J.S.p), backend=be, threads=th)
        s = s0.copy()
        timed(S, s, 2)
        out.append(timed(S, s, 20))
    return out


def main():
    np.seterr(over="ignore", invalid="ignore")
    print("Check of the C++ backend of flow3d_rans (backend='cpp') against the Python path")
    print(f"Part A: agreement after {NSTEP} steps, max |cpp - python| / max |python| per field (criterion: <= 2 x ulp ctrl);")
    print("        'ulp ctrl': the same for the Python path from k moved by one ulp (the round-off floor of the case)")
    ok_a, ok_t, speed = {}, {}, []
    for spec in CASES:
        r = part_a(spec)
        name = spec[0]
        print(f"  {name}: N {r['N']}, nz {r['nz']}, dt {r['dt']}; clips (k, om) python {r['clips'][0]}, cpp {r['clips'][1]}")
        # round-off readings depend on the CPU class (the backend is built with -march=native): stderr, not the log
        print("    field       cpp-python     ulp ctrl", file=sys.stderr)
        for f in FIELDS:
            print(f"    {f:<8s} {r['d'][f]:12.2e} {r['u'][f]:12.2e}", file=sys.stderr)
        mx = max(r["d"].values()); mu = max(r["u"].values())
        ok_a[name] = mx <= 2.0 * mu
        print(f"    max      {mx:12.2e} {mu:12.2e}   ratio {mx / mu:.2f}", file=sys.stderr)
        print(f"    max over fields: cpp-python / ulp ctrl (criterion <= 2): "
              f"{'PASS' if ok_a[name] else 'FAIL'}; first bound 1e-10 (replaced): {'met' if mx <= TOL else 'not met'}")
        ok_t[name] = r["same14"]
        print(f"    fast path 1 thread and {NTH} threads equal bit for bit after {NSTEP} steps: {r['same14']}")
        speed.append((name, r["t"]))
    print("Part B: resume of the driver (tools/d81_k2c_run.py Job.run) on the cpp backend from its own checkpoint")
    ok_b = {}
    with tempfile.TemporaryDirectory() as td:
        for spec in CASES:
            r = part_b(spec, Path(td) / spec[1])
            ra, rb = r["ra"], r["rb"]
            ok_b[spec[0]] = r["interrupted"] and r["arr"] and r["res"] and r["state"] and ra["resets"] >= 2 and \
                r["backend"] == ("cpp", NTH, "cpp", 1)
            print(f"  {spec[0]}: backends (uninterrupted, resumed) {r['backend']}; uninterrupted t {ra['t']:.2f}, "
                  f"steps {ra['steps']}, resets {ra['resets']}, clips {ra['clips']}, bad '{ra['bad']}'")
            print(f"    interrupted: {r['interrupted']}; resume message: {r['msg']}; resumed steps {rb['steps']}")
            print(f"    written arrays equal: {r['arr']}; result fields equal: {r['res']}; final state equal: "
                  f"{r['state']}: {'PASS' if ok_b[spec[0]] else 'FAIL'}")
    print("Part C: speed (readings; one process, BLAS single-threaded)")
    speed.append(("channel_D81_R2_a", tuple(part_c_r2())))
    for name, (tp, t1, t4) in speed:
        print(f"  {name}: wall time per step python {tp:.4f} s, cpp 1 thread {t1:.4f} s (speed-up {tp / t1:.2f}), "
              f"cpp {NTH} threads {t4:.4f} s (speed-up {tp / t4:.2f})")
    print("Verdicts")
    for spec in CASES:
        n = spec[0]
        print(f"  {n}: agreement within 2 x round-off floor {'PASS' if ok_a[n] else 'FAIL'}; thread count independent "
              f"{'PASS' if ok_t[n] else 'FAIL'}; resume bit-identical {'PASS' if ok_b[n] else 'FAIL'}")
    return 0 if all(ok_a.values()) and all(ok_t.values()) and all(ok_b.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
