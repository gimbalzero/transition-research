#!/usr/bin/env python3
"""HELPER, not a check and not part of the record: one start of one slow SST floor of
validation/turbmom_b1d_solver_sinkfloor.py, so that the two starts can run on different cores or machines.

    python tools/b1d_sinkfloor_halves.py FLOOR MULT [OUTDIR]        e.g.  1e-8 10

The start is taken through the common module's own both_starts (it is what calls b1d.records); the record it asked for is
written to OUTDIR/half_sst_<floor>_<mult>.json (floats in full).  Nothing committed is changed.  Run with one thread
(OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1).
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "validation"), str(ROOT / "src"), str(ROOT / "tools")]


class Got(BaseException):
    pass


def main(floor, want, outdir="."):
    import turbmom_b1d_solver_sinkfloor as m
    from turbmom import b1d
    real = b1d.records
    m.np.seterr(all="ignore")

    def only(case, model, mult, lim, **kw):
        if mult != want:
            return None                       # the other start; never read, both_starts is cut short
        raise Got(real(case, model, mult, lim, **kw))

    b1d.SINK_OMEGA_FLOOR = floor
    b1d.records = only
    t = time.time()
    try:
        m.both_starts(m.CASE, "sst")
        raise SystemExit("both_starts did not call records as expected")
    except Got as got:
        rec = got.args[0]
    finally:
        b1d.records = real
    path = Path(outdir) / f"half_sst_{floor:g}_{want:g}.json"
    path.write_text(json.dumps(rec, default=float))
    print(f"wrote {path} after {time.time() - t:.0f} s")


if __name__ == "__main__":
    main(float(sys.argv[1]), float(sys.argv[2]), *sys.argv[3:])
