"""Resume check of the D81 K2c driver (tools/d81_k2c_run.py; derivation D81 §10.4; owner rule: long runs resume from
their own checkpoint, shown bit-identical in a committed check).

A small job with the driver's own code path: Couette Re_tau 509.5, shear-driven, D81 (rdt2), 2D-3C, N 48, nz 32,
seed a, dt 0.01, hz_imp on; window from t 0.3 in blocks of 0.1 to t 0.7 (extension to 1.1 if SE is above its bound),
controller checks every 0.1 with hi = 0 (it resets at every check, so resets happen before and after the interruption),
checkpoints every 0.1. Run A: uninterrupted. Run B: interrupted at the checkpoint of step 50 (inside the window, after
resets), then a fresh Job resumes from the checkpoint. Criterion: every array the job writes (block sums, counts,
series, spectra, profiles), the result fields other than wall time, and the final state are equal bit for bit.

Added 2026-12-17 with the wall-clock checkpoint option (the driver also saves at a whole time unit once CKPT_WALL
seconds have passed; containers were restarting every 30-40 minutes, while a channel R2 job needs up to 24 minutes
per 10 time units). Run C: checkpoints by the step count only every 0.5 (never before the end of the window) and
wall-clock saves at every whole unit (ckpt_wall 0); interrupted at the wall-clock save of step 30, resumed. Same
criterion against Run A, so when the driver saves does not change what it computes.
"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import d81_k2c_run as K  # noqa: E402

SPEC = ("couette_D81_test", "couette", "D81", "R1", "a", 1.0)
KW = dict(T0=0.3, BLOCK=0.1, TEND=0.7, TEXT=1.1, ckpt_every=0.1, grid=(48, 32), every=0.1, steady_from=1e9, hi=0.0, ckpt_wall=1e9)


def main():
    np.seterr(over="ignore", invalid="ignore")
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        A = K.Job(SPEC, ckdir=td / "ckA", outdir=td / "outA", **KW)
        ra = A.run(log=lambda s: None)
        B = K.Job(SPEC, ckdir=td / "ckB", outdir=td / "outB", **KW)
        try:
            B.run(abort_at=50, log=lambda s: None)
            interrupted = False
        except KeyboardInterrupt:
            interrupted = True
        msgs = []
        B2 = K.Job(SPEC, ckdir=td / "ckB", outdir=td / "outB", **KW)
        rb = B2.run(resume=True, log=msgs.append)
        KWC = dict(KW, ckpt_every=0.5, ckpt_wall=0.0)
        Cj = K.Job(SPEC, ckdir=td / "ckC", outdir=td / "outC", **KWC)
        try:
            Cj.run(abort_at=30, log=lambda s: None)
            interruptedC = False
        except KeyboardInterrupt:
            interruptedC = True
        msgsC = []
        C2 = K.Job(SPEC, ckdir=td / "ckC", outdir=td / "outC", **KWC)
        C2.run(resume=True, log=msgsC.append)

        def same(o, J):
            da = dict(np.load(td / "outA" / f"{SPEC[0]}.npz")); db = dict(np.load(td / o / f"{SPEC[0]}.npz"))
            arr = set(da) == set(db) and all(np.array_equal(da[k], db[k]) for k in da if k != "result")
            fa = {k: v for k, v in json.loads(str(da["result"])).items() if k != "wall_s"}
            fb = {k: v for k, v in json.loads(str(db["result"])).items() if k != "wall_s"}
            sa, sb = A.final_state.arrays(), J.final_state.arrays()
            return arr, fa == fb, all(np.array_equal(sa[k], sb[k]) for k in sa)
        same_arr, same_res, same_state = same("outB", B2)
        cA, cR, cS = same("outC", C2)
    print("Resume check of tools/d81_k2c_run.py (small D81 Couette job, driver code path)")
    print(f"   uninterrupted: t {ra['t']:.2f}, steps {ra['steps']}, x {ra.get('x', float('nan')):+.6f}, se "
          f"{ra.get('se', float('nan')):.6f}, Tend {ra['Tend']}, resets {ra['resets']}, clips {ra['clips']}, bad '{ra['bad']}'")
    print(f"   interrupted at step 50: {interrupted}; resume message: {msgs[0] if msgs else 'none'}")
    print(f"   resumed: t {rb['t']:.2f}, steps {rb['steps']}, resets {rb['resets']}")
    print(f"   written arrays equal: {same_arr}; result fields equal: {same_res}; final state equal: {same_state}")
    print(f"   run C (wall-clock saves) interrupted at step 30: {interruptedC}; resume message: {msgsC[0] if msgsC else 'none'}")
    print(f"   run C against A: written arrays equal: {cA}; result fields equal: {cR}; final state equal: {cS}")
    ok = (interrupted and same_arr and same_res and same_state and ra["resets"] >= 2
          and interruptedC and cA and cR and cS)
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
