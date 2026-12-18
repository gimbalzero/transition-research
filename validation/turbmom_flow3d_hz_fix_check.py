"""Check of the hz_row option of flow3d_rans (RansParams.hz_row; Solver._hz, komega_step): a channel-safe implicit
x-z treatment of k and Lam for the D81 K2c channel jobs. Screen-grade numerics work: no physics, no constant and no
frozen K2c file is changed; hz_imp and the defaults are untouched.

Background (data/d81_k2c_diag/REPORT.md). The hz_imp option passes the increment of the column step through
(1 - a lap_h)^-1 with one global width a = dt max Gamma. Next to the wall Gamma ~ nu (0.4% of Gamma_max), so the
near-wall rows are smoothed over one to two z cells, which carries negative neighbour increments onto nodes with
almost no k: k is clipped at the first interior node (R1 72 clips per 10 time units, R2 about 1 per step).

Variant (paper argument, in the docstring of Solver._hz): hz_row uses a(y) = dt max_{x,z} Gamma(y), row by row, for
k and for Lam (both use the same Gamma, sigma = sigma* = 1). Stability: for frozen coefficients the explicit x-z
diffusion with the correction has amplification g = 1 - dt Gamma q^2 / (1 + a q^2); with a(y) >= dt Gamma on every
row, g lies in [0, 1] for every wavenumber q (no sign oscillation, which is what positivity needs), exactly the
argument of hz_imp applied row by row. Steady states: (1 - a lap_h)(f_new - f) = f_col - f has f_new = f whenever
f_col = f, for any a(y), so the fixed points are those of the column step; with nx = nz = 1 the operator is the
identity. The other candidate of the brief, implicit x-z diffusion with the row-mean coefficient and an explicit
remainder, needs Gamma <= 2 mean_z Gamma for |g| <= 1 and gives g < 0 (sign oscillation) where Gamma > mean_z Gamma;
on the checkpoints max_z Gamma / mean_z Gamma is 1.05 to 1.25 by row (it would be stable there, but not by
construction), and it is the same approximate factorisation with a smaller a, so it was not pursued.

Screen-grade runs before this check (scratch, not committed; disclosed): from the same checkpoints the variant gave
0 clips on R1 and R2, 0 unrealizable node-steps on R1 over 10 units, but unrealizable node-steps on R2 in the outer
layer (y -0.73 to -0.51, nu_t/nu_imp 0.4-0.55) from t+3.1; hz_imp itself at dt/4 also gave unrealizable node-steps
on R2 (from t+1.8, same band); and over 1 unit on R1 both hz_imp and hz_row differed from the hz-off dt/20 reference
by about 3% in k and 10% in v_rms, falling about linearly with dt. The criteria below were written after those
sketch numbers and before this check was run.

Cases: the t = 300 checkpoints of K2c jobs channel_D81_R1_a (N 128, nz 96) and channel_D81_R2_a (N 192, nz 144)
(data/d81_k2c_diag/*.npz; D81 rdt2, 2D-3C, Re_tau 2000), dt 0.005 and nu_imp of the checkpoint, held fixed (the
K2c controller is not run). "old" = hz_imp (the K2c setting), "row" = hz_row, "off" = neither (explicit x-z
diffusion; stable only at small dt). Realizability: smallest eigenvalue of R/2k = b + I/3 over the interior nodes
after every step; an unrealizable node-step is one with a negative value; "node-time" = node-steps x dt.

Acceptance (frozen before this check was run):
 (1) zero k clips with hz_row on the R1 and R2 checkpoints over 10 time units at dt 0.005.
 (2) realizability no worse than the time-accurate reference: over the reference window (R1: 10 units, reference
     hz off at dt/10; R2: 4 units, reference hz off at dt/20), the unrealizable node-time of hz_row at dt 0.005 is
     at most that of the reference. Printed for context, not judged: hz_imp at dt, hz_imp and hz_row at dt/4 on R2.
 (3) time accuracy: over 1 time unit from the R1 checkpoint, the z-mean profiles U(y), k(y) and v_rms(y) of hz_row
     at dt 0.005 agree with the hz-off reference at dt/20 within 1%: max_y |q - q_ref| / max_y |q_ref| <= 0.01 at
     t+1 for each q. The same numbers are printed for hz_imp, and, to separate the part of the error that hz is
     responsible for, hz_row, hz_imp and hz off at dt/10 (their differences from each other are the hz part).
 (4) steady states unchanged: the 1D C0 base (channel Re_tau 2000, N 128, turbmom_d81_k2c_pre.base) stepped 50
     steps with hz_row is identical bit for bit to the default and to hz_imp.
 (5) stable at dt 0.005 on R2: the 10-unit run of (1) ends with finite fields, max k < 1e3, no solver failure.
 (6) bit-identical resume: R1 with hz_row, 40 steps straight against 20 steps, save, load into a fresh solver,
     20 steps: every state array equal bit for bit, clip counters equal.
 (7) the C++ backend: komega_step is shared Python code (only the column solves and the stress model are in C++),
     so hz_row runs on both. R1 with hz_row, 200 steps: per field max |cpp - python| / max |python| at most 2x the
     largest round-off floor of the case (the Python path against itself with k moved one ulp), as in
     turbmom_flow3d_rans_fast_check; the 1-thread and 4-thread cpp runs equal bit for bit.

Runs in a pool of four single-threaded workers (the R2 reference at dt/20 takes about two to three hours).
    OMP_NUM_THREADS=1 python3 validation/turbmom_flow3d_hz_fix_check.py
"""
import ast
import os
import dataclasses
import multiprocessing as mp
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE.parent))
from turbmom import flow3d_rans as FR  # noqa: E402

GRID = {"R1": "channel_D81_R1_a", "R2": "channel_D81_R2_a"}
FIELDS = ("v", "phi", "eta", "U", "W", "k", "om")
SAMPLES = (0.25, 0.5, 1.0)
SMOKE = os.environ.get("HZFIX_SMOKE") == "1"   # 3 steps per run: tests the code path only, never a result
WINDOWS = (4.0, 10.0)            # node-time is recorded at these times (the windows of criterion 2)


def build(grid, var, dtf=1.0, backend="python", threads=1):
    d = np.load(ROOT / "data" / "d81_k2c_diag" / f"{GRID[grid]}.npz", allow_pickle=False)
    meta = dict(ast.literal_eval(str(d["meta"])))
    names = {f.name for f in dataclasses.fields(FR.RansParams)}
    kw = {k: v for k, v in meta.items() if k in names}
    kw["hz_imp"], kw["hz_row"] = var == "old", var == "row"
    meta.update(hz_imp=kw["hz_imp"], hz_row=kw["hz_row"])
    S = FR.Solver(FR.RansParams(**kw), backend=backend, threads=threads)
    S.set_nu_imp(float(d["nu_imp"]))
    S.set_dt(S.p.dt * dtf)
    st = {k[2:]: d[k].copy() for k in d.files if k.startswith("s_")}
    s = FR.RState(st["v"], st["phi"], st["eta"], st["U"], st["W"], float(d["t"]), int(d["step"]), meta,
                  st["k"], st["om"])
    return S, s


def diag(S, s):
    _, (u, v, w), A = S.gradients(s)
    _, b = S._stress(A, s.k, s.om)
    lm = np.linalg.eigvalsh(b + np.eye(3) / 3)[..., 0][1:-1]
    return lm, (u.mean(axis=(1, 2)), s.k.mean(axis=(1, 2)), np.sqrt((v**2).mean(axis=(1, 2))))


def run(job):
    """One time-accurate run from a checkpoint: clips, realizability every step, z-mean profiles at SAMPLES."""
    grid, var, T, dtf = job
    np.seterr(over="ignore", invalid="ignore")
    t0 = time.time()
    S, s = build(grid, var, dtf)
    n = int(round(T / S.dt)) if not SMOKE else 3
    samp = {int(round(t / S.dt)): t for t in SAMPLES if t <= T}
    win = {int(round(t / S.dt)): t for t in WINDOWS if t <= T}
    out = dict(job=job, n=n, dt=S.dt, prof={}, nwin={}, blew=None, nneg=0, lmin=np.inf, lmin_y=None, first=None)
    out["prof"][0.0] = diag(S, s)[1]
    for i in range(1, n + 1):
        try:
            S.step(s)
        except np.linalg.LinAlgError:
            out["blew"] = i
            break
        if not (np.isfinite(s.k).all() and np.isfinite(s.om).all() and s.k.max() < 1e3):
            out["blew"] = i
            break
        lm, pr = diag(S, s)
        neg = int((lm < 0).sum())
        if neg and out["first"] is None:
            out["first"] = i * S.dt
        out["nneg"] += neg
        if lm.min() < out["lmin"]:
            out["lmin"] = float(lm.min())
            out["lmin_y"] = float(S.y[1 + np.unravel_index(np.argmin(lm), lm.shape)[0]])
        if i in samp:
            out["prof"][samp[i]] = pr
        if i in win:
            out["nwin"][win[i]] = out["nneg"] * S.dt
    if SMOKE:                                    # code-path test only (HZFIX_SMOKE=1): fill every sample with the end
        for t in SAMPLES:
            out["prof"][t] = diag(S, s)[1]
        for t in WINDOWS:
            out["nwin"][t] = out["nneg"] * S.dt
    out.update(clips=S.nclip_k, clips_om=S.nclip_om, maxk=float(s.k.max()), steps_done=i,
               node_time=out["nneg"] * S.dt, wall=time.time() - t0)
    print(f"  done {job}: {out['wall']:.0f} s", file=sys.stderr, flush=True)
    return out


def base_job(_):
    """(4) 1D C0 base, 50 steps with default, hz_imp and hz_row."""
    import turbmom_d81_k2c_pre as PRE
    S0, s0, _, _ = PRE.base("channel", 128)
    res = {}
    for name, kw in (("default", {}), ("hz_imp", dict(hz_imp=True)), ("hz_row", dict(hz_row=True))):
        p = dataclasses.replace(S0.p, **kw)
        S = FR.Solver(p)
        s = s0.copy()
        for _ in range(50 if not SMOKE else 2):
            S.step(s)
        res[name] = s.arrays()
    same = {n: all(np.array_equal(res[n][f], res["default"][f]) for f in res["default"]) for n in ("hz_imp", "hz_row")}
    return dict(same=same, nz=S0.nzp, nx=S0.nxp)


def resume_job(_):
    """(6) 40 steps straight against 20 + save/load + 20, hz_row, R1."""
    np.seterr(over="ignore", invalid="ignore")
    S, s = build("R1", "row")
    for _ in range(40):
        S.step(s)
    S2, s2 = build("R1", "row")
    for _ in range(20):
        S2.step(s2)
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "ck.npz"
        FR.save(s2, path)
        s3 = FR.load(path)
    S3, _ = build("R1", "row")
    S3.nclip_k, S3.nclip_om = S2.nclip_k, S2.nclip_om
    for _ in range(20):
        S3.step(s3)
    a, b = s.arrays(), s3.arrays()
    return dict(same=set(a) == set(b) and all(np.array_equal(a[f], b[f]) for f in a),
                t=(s.t, s3.t), clips=((S.nclip_k, S.nclip_om), (S3.nclip_k, S3.nclip_om)))


def cpp_job(_):
    """(7) 200 steps R1 hz_row: python, python with k one ulp up, cpp 1 thread, cpp 4 threads."""
    np.seterr(over="ignore", invalid="ignore")
    P, sp = build("R1", "row")
    _, su = build("R1", "row")
    Pu = FR.Solver(dataclasses.replace(P.p), backend="python")
    Pu.set_nu_imp(P.p.nu_imp); Pu.set_dt(P.dt)
    su.k = np.nextafter(su.k, np.inf)
    su.k[P.k_rows] = 0.0
    Q1, s1 = build("R1", "row", backend="cpp", threads=1)
    Q4, s4 = build("R1", "row", backend="cpp", threads=4)
    for _ in range(200):
        P.step(sp); Pu.step(su); Q1.step(s1); Q4.step(s4)
    rel = lambda q, r: {f: float(np.max(np.abs(getattr(q, f) - getattr(r, f))) / np.max(np.abs(getattr(r, f))))  # noqa: E731
                        for f in FIELDS}
    return dict(d=rel(s1, sp), u=rel(su, sp), same14=all(np.array_equal(getattr(s1, f), getattr(s4, f))
                                                        for f in FIELDS),
                clips=((P.nclip_k, P.nclip_om), (Q1.nclip_k, Q1.nclip_om)))


RUNS = [("R2", "off", 4.0, 0.05), ("R1", "off", 10.0, 0.1), ("R2", "row", 4.0, 0.25), ("R2", "old", 4.0, 0.25),
        ("R2", "row", 10.0, 1.0), ("R2", "old", 10.0, 1.0), ("R1", "off", 1.0, 0.05), ("R1", "row", 10.0, 1.0),
        ("R1", "old", 10.0, 1.0), ("R1", "row", 1.0, 0.1), ("R1", "old", 1.0, 0.1)]


def task(x):
    kind, arg = x
    return {"run": run, "base": base_job, "resume": resume_job, "cpp": cpp_job}[kind](arg)


def perr(a, b):
    return [float(np.max(np.abs(x - y)) / np.max(np.abs(y))) for x, y in zip(a, b)]


def main():
    tasks = [("run", r) for r in RUNS] + [("cpp", None), ("base", None), ("resume", None)]
    with mp.get_context("fork").Pool(4) as pool:
        res = pool.map(task, tasks, chunksize=1)
    R = {r: o for r, o in zip(RUNS, res[:len(RUNS)])}
    cpp, base, resume = res[len(RUNS):]
    ok = {}

    print("D81 K2c channel: hz_row (row-wise Douglas-Dupont x-z width) against hz_imp; checkpoints t = 300, dt 0.005")
    print("\nRuns (node-time = unrealizable node-steps x dt; lam_min = smallest eigenvalue of R/2k, interior)")
    print(f"{'grid':4s} {'var':4s} {'T':>5s} {'dt':>8s} {'k clips':>8s} {'om clips':>8s} {'unreal':>7s} "
          f"{'node-time':>9s} {'first t':>7s} {'lam_min':>10s} {'at y':>7s} {'max k':>7s}  end")
    for r in RUNS:
        o = R[r]
        first = "-" if o["first"] is None else f"{o['first']:.3f}"
        aty = "-" if o["lmin_y"] is None else f"{o['lmin_y']:+.3f}"
        end = "ok" if o["blew"] is None else f"failed at step {o['blew']}"
        print(f"{r[0]:4s} {r[1]:4s} {r[2]:5.1f} {o['dt']:8.5f} {o['clips']:8d} {o['clips_om']:8d} {o['nneg']:7d} "
              f"{o['node_time']:9.4f} {first:>7s} {o['lmin']:10.3e} {aty:>7s} {o['maxk']:7.3f}  {end}")

    a, b = R[("R1", "row", 10.0, 1.0)], R[("R2", "row", 10.0, 1.0)]
    ok[1] = a["clips"] == 0 and b["clips"] == 0 and a["blew"] is None and b["blew"] is None
    print(f"\n(1) k clips with hz_row over 10 units: R1 {a['clips']}, R2 {b['clips']} "
          f"(hz_imp: R1 {R[('R1', 'old', 10.0, 1.0)]['clips']}, R2 {R[('R2', 'old', 10.0, 1.0)]['clips']}): "
          f"{'PASS' if ok[1] else 'FAIL'}")

    print("(2) realizability over the reference window (node-time; criterion hz_row <= reference):")
    ok[2] = True
    for g, T, dtf in (("R1", 10.0, 0.1), ("R2", 4.0, 0.05)):
        ref = R[(g, "off", T, dtf)]
        rw = R[(g, "row", 10.0, 1.0)]
        nt = rw["nwin"][T]
        good = nt <= ref["node_time"] + 1e-12
        ok[2] &= good
        print(f"    {g}: window {T:.0f} units, reference hz off dt {ref['dt']:.5f}: {ref['node_time']:.4f} "
              f"(lam_min {ref['lmin']:.3e}); hz_row dt 0.005: {nt:.4f}: {'PASS' if good else 'FAIL'}")
    print(f"    (2) {'PASS' if ok[2] else 'FAIL'}")

    ref = R[("R1", "off", 1.0, 0.05)]["prof"]
    print("(3) time accuracy, R1, z-mean profiles against hz off at dt/20: max_y |q - q_ref| / max_y |q_ref| "
          "(U, k, v_rms)")
    print(f"    {'run':22s} " + "  ".join(f"t+{t:<4.2f} U      k      v_rms " for t in SAMPLES))
    rows = (("hz_row dt", ("R1", "row", 10.0, 1.0)), ("hz_imp dt", ("R1", "old", 10.0, 1.0)),
            ("hz_row dt/10", ("R1", "row", 1.0, 0.1)), ("hz_imp dt/10", ("R1", "old", 1.0, 0.1)),
            ("hz off dt/10", ("R1", "off", 10.0, 0.1)))
    E = {}
    for lab, key in rows:
        E[lab] = {t: perr(R[key]["prof"][t], ref[t]) for t in SAMPLES}
        print(f"    {lab:22s} " + "  ".join("      " + " ".join(f"{e:.4f}" for e in E[lab][t]) for t in SAMPLES))
    chg = perr(ref[1.0], ref[0.0])
    print(f"    change of the reference over the unit: " + " ".join(f"{e:.4f}" for e in chg))
    off10 = R[("R1", "off", 10.0, 0.1)]["prof"][1.0]
    for lab, key in (("hz_row", ("R1", "row", 1.0, 0.1)), ("hz_imp", ("R1", "old", 1.0, 0.1))):
        e = perr(R[key]["prof"][1.0], off10)
        print(f"    hz part at dt/10 ({lab} - hz off, both dt/10, t+1): " + " ".join(f"{x:.4f}" for x in e))
    ok[3] = max(E["hz_row dt"][1.0]) <= 0.01
    print(f"    (3) hz_row at dt, t+1: max {max(E['hz_row dt'][1.0]):.4f} (hz_imp {max(E['hz_imp dt'][1.0]):.4f}): "
          f"{'PASS' if ok[3] else 'FAIL'}")

    ok[4] = all(base["same"].values())
    print(f"(4) 1D C0 base (nz {base['nz']}, nx {base['nx']}), 50 steps, identical to default: hz_imp "
          f"{base['same']['hz_imp']}, hz_row {base['same']['hz_row']}: {'PASS' if ok[4] else 'FAIL'}")
    o = R[("R2", "row", 10.0, 1.0)]
    ok[5] = o["blew"] is None and o["steps_done"] == o["n"]
    print(f"(5) R2 hz_row dt 0.005, {o['steps_done']} of {o['n']} steps, max k {o['maxk']:.3f}: "
          f"{'PASS' if ok[5] else 'FAIL'}")
    ok[6] = resume["same"] and resume["clips"][0] == resume["clips"][1]
    print(f"(6) resume R1 hz_row 20 + save/load + 20 against 40: arrays equal {resume['same']}, t {resume['t'][0]:.3f} "
          f"{resume['t'][1]:.3f}, clips {resume['clips']}: {'PASS' if ok[6] else 'FAIL'}")
    dmax, umax = max(cpp["d"].values()), max(cpp["u"].values())
    ok[7] = dmax <= 2 * umax and cpp["same14"]
    print("(7) cpp against python, R1 hz_row, 200 steps, per field max|d|/max|python|:")
    print("    cpp-python " + " ".join(f"{f} {cpp['d'][f]:.1e}" for f in FIELDS))
    print("    ulp floor  " + " ".join(f"{f} {cpp['u'][f]:.1e}" for f in FIELDS))
    print(f"    largest {dmax:.2e} against 2 x floor {2 * umax:.2e}; 1 vs 4 threads equal {cpp['same14']}; clips "
          f"{cpp['clips']}: {'PASS' if ok[7] else 'FAIL'}")
    print("\nSummary: " + ", ".join(f"({i}) {'PASS' if ok[i] else 'FAIL'}" for i in sorted(ok)))


if __name__ == "__main__":
    main()
