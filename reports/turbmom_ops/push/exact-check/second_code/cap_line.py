"""Why the exchange of form 1c moves with the processor: the stopping line of the cap's solver (`few` in src/turbmom/v2_bench_cap.py, 1e-3 of the border).
Made-up net of validation/turbmom_exact_check_second.py, with M.  Runs itself for two sets of OpenBLAS routines and four factors on the line; about 5 minutes on 4 cores.
The committed solver isn't changed: the factor is put in from here only.
    python reports/turbmom_ops/push/exact-check/second_code/cap_line.py"""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[5]
FACTORS, KINDS, SETS = ("100", "1", "0.01", "0.0001"), ("Haswell", "SkylakeX"), (("16", (16, 0.004, 1.15, 6.0)), ("64", (64, 0.002, 1.07, 3.0)))


def single(factor, out):
    sys.path[:0] = [str(ROOT / "src"), str(ROOT / "validation")]
    import turbmom.v2_bench_cap as cap
    import turbmom_exact_check_second as v
    real, got = cap.few, {}
    cap.few = lambda r, E, extra=3, tol=1e-9, maxit=60: real(r, E, extra, tol * float(factor), maxit)
    for name, set_ in SETS:
        m = v.ec.Form1c()
        o = v.run(*set_, m)
        got |= {"T" + name: o["T"], "B" + name: o["B"], "maps" + name: m.cap.maps, "bad" + name: m.cap.bad, "nearest" + name: min(min(e) for e in m.cap.e.values())}
    np.savez(out, **got)


if __name__ == "__main__":
    if len(sys.argv) == 3:
        single(*sys.argv[1:])
        sys.exit()
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(4) as pool:
        def go(job):
            f, k = job
            subprocess.run([sys.executable, __file__, f, f"{t}/{f}_{k}.npz"], check=True, env=dict(os.environ, OPENBLAS_CORETYPE=k, OPENBLAS_NUM_THREADS="1"))
        list(pool.map(go, [(f, k) for f in FACTORS for k in KINDS]))
        r = {(f, k): dict(np.load(f"{t}/{f}_{k}.npz")) for f in FACTORS for k in KINDS}
    best = r["0.0001", "SkylakeX"]
    print("largest difference in T and B between the two sets of routines | from the tightest line; maps solved, uncertified, on both")
    for f in FACTORS:
        a, b = r[f, "Haswell"], r[f, "SkylakeX"]
        print(f"line x {f:>6}: " + "  ".join(f"{q}: {abs(a[q] - b[q]).max():.0e} | {abs(b[q] - best[q]).max():.0e}" for q in ("T16", "B16", "T64", "B64"))
              + f"  maps {a['maps16']}/{b['maps16']}, {a['maps64']}/{b['maps64']}  uncertified {a['bad16'] + b['bad16'] + a['bad64'] + b['bad64']}")
    print(f"motion of R nearest the border 1e-6: share {best['nearest64']:.1e}, so none is near it")
