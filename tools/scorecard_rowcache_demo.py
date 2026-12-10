"""Measure the scorecard row cache (src/turbmom/scorecard.py, run_many(row_cache=...)) on model 'r61', full mode:

  1. cold: every job solved, rows written to a fresh cache file;
  2. the same model again: every job reused;
  3. an option change that acts only on axisymmetric rows (axis 'none' instead of 'production': the axis factor
     enters through q, which is 0 in planar flows): only the round-jet similarity solve re-runs;
  4. mode 'full_mlconv' (mixing layers at n 2401/4801 + Richardson): only the mixing-layer grids run.
Checks that run 1 reproduces validation/turbmom_unify_r61_scorecard.log (verify_logs' tolerance) and that run 3
changes only the round-jet rows.  Timing tool, not a validation script (its numbers are wall-clock times):

    python tools/scorecard_rowcache_demo.py -> reports/turbmom_ops/rowcache_demo.log
"""
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "tools"))
os.environ.pop("UNIFY_FRESH", None)
from turbmom import scorecard as SC  # noqa: E402
import verify_logs as VL  # noqa: E402

OUT = ROOT / "reports" / "turbmom_ops" / "rowcache_demo.log"

if __name__ == "__main__":
    L = []
    P = lambda s="": (print(s, flush=True), L.append(s))
    cache = Path(tempfile.mkdtemp()) / "rows.cache.json"
    m61 = SC.MODELS["r61"]
    runs = [("1 cold (empty cache)", {"r61": "r61"}, "full"),
            ("2 same model again", {"r61": "r61"}, "full"),
            ("3 r61 with axis='none' (acts on axisymmetric rows only)", {"r61_axis_none": dict(m61, axis="none")}, "full"),
            ("4 r61, mode full_mlconv (mixing layers n 2401/4801 + Richardson)", {"r61": "r61"}, "full_mlconv")]
    res = {}
    P(f"Scorecard row cache on model r61 (full mode), 4 processes; cache file {cache.name} (fresh)")
    P(f"{'run':62s} {'jobs':>4s} {'solved':>6s} {'reused':>6s} {'wall s':>7s} {'reused jobs took s':>18s}")
    for name, models, mode in runs:
        t = time.time()
        res[name] = SC.score_many(models, mode=mode, row_cache=cache)
        lr = SC.LAST_RUN
        P(f"{name:62s} {lr['jobs']:4d} {lr['run']:6d} {lr['reused']:6d} {time.time() - t:7.1f} {lr['saved_sec']:18.1f}")
    P("")
    r1 = res[runs[0][0]]
    txt = SC.markdown(r1) + "\n\n" + SC.markdown(r1, detail=True)
    a, b = VL.norm((ROOT / "validation" / "turbmom_unify_r61_scorecard.log").read_text()), VL.norm(txt)
    bad = [(x, y) for x, y in zip(a, b) if not VL.same_line(x, y)]
    P(f"run 1 vs validation/turbmom_unify_r61_scorecard.log: {len(a)} vs {len(b)} lines, {len(bad)} differ beyond verify_logs' tolerance")
    for x, y in bad[:10]:
        P(f"  - {x}\n  + {y}")
    v1 = r1["r61"]["values"]; v3 = res[runs[2][0]]["r61_axis_none"]["values"]
    ch = [k for k in v1 if v1[k][0] != v3.get(k, (None,))[0]]
    P("run 3 rows that changed: " + ", ".join(f"{k} {v1[k][0]:.4f} -> {v3[k][0]:.4f}" for k in ch))
    v4 = res[runs[3][0]]["r61"]["values"]
    ch4 = [k for k in v1 if v1[k][0] != v4.get(k, (None,))[0]]
    P("run 4 rows that changed: " + ", ".join(f"{k} {v1[k][0]:.4f} -> {v4[k][0]:.4f}" for k in ch4))
    P(f"rows passed: run 1 {r1['r61']['passed']}/{r1['r61']['scored']}, run 3 {res[runs[2][0]]['r61_axis_none']['passed']}/"
      f"{res[runs[2][0]]['r61_axis_none']['scored']}, run 4 {res[runs[3][0]]['r61']['passed']}/{res[runs[3][0]]['r61']['scored']}")
    P("")
    P("unconverged solves of run 1 (min/max of the last iterates):")
    for l in SC.unconverged(r1):
        P("  " + l)
    OUT.write_text("\n".join(L) + "\n")
