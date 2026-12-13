"""Result 112 (numerics audit of Result 52 by Result 106's procedure, unchanged): shared definitions.

A copy of validation/turbmom_r106_common.py (frozen design reports/turbmom_results/R106.md, revision 5) with only the
changes that R112.md and its judge GATE conditions require:
  - one column, "Result 52" = scorecard model "r52" (R112.md, "What R106 needs to cover it");
  - COL_LOG["Result 52"] = the unified log, and the committed-value adapter `committed()` / `committed_cells()`
    (condition 5): Result 52's committed values are read from validation/turbmom_scorecard_unified.json, whose layout
    is {column: {"values": {row key: value}}} with no "models" key and no per-row note; its committed cell texts from
    the per-row table of validation/turbmom_scorecard_unified.log;
  - `load()` reads validation/turbmom_r112_<config>.json, never a turbmom_r106_* file (condition 7);
  - BASE_COMMIT stays c44ceff, Result 106's base, for the MACHINE OR DRIFT re-run (condition 4); R112_BASE is the
    commit this run was launched from.
Everything else (scope, PRIMARY, R1 caps, R2y/R2x/Rn grids, knob check, job runner) is R106's text unchanged.  Rw does
not apply to path r52 (R112.md).  It writes no log itself.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

V = Path(__file__).resolve().parent
ROOT = V.parent
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC, numerics as NUM  # noqa: E402

BASE_COMMIT = "c44ceff52451b27c264c4c5974ddaacc8789adc9"          # Result 106 base: MACHINE OR DRIFT re-run (condition 4)
R112_BASE = "91c1f5c726302dca0675c1fe889cd76c042b186f"            # this run's launch base

# ------------------------------------------------------------------------------------------------
# scope: the bar's rows (progress_benchmark.json row_prefixes) without the wall jet, the KKH moving-wall rows
# (excluded quantity) and the separated rows (no solver); columns as R106.md
# ------------------------------------------------------------------------------------------------
COLS = {"Result 52": "r52"}
COL_LOG = {"Result 52": "turbmom_scorecard_unified"}
UNIFIED_JSON = "turbmom_scorecard_unified.json"


def in_scope_rows():
    spec = json.loads((ROOT / "reports/turbmom_ops/progress_benchmark.json").read_text())
    fam = {}
    for f in spec["families"]:
        if f["key"] == "sep":
            continue
        for r in SC.ROWS:
            lab = f"{r.flow}, {r.case}"
            if any(lab.startswith(p) for p in f["row_prefixes"]) and not any(x in r.quantity for x in f.get("exclude_quantities", [])):
                if r.key in ("S:wall_jet", "ym:wall_jet"):
                    continue                                   # R105
                fam[r.key] = f["key"]
    return [r for r in SC.ROWS if r.key in fam], fam


ROWS, FAMILY = in_scope_rows()
ROWKEYS = [r.key for r in ROWS]

# the scorecard_k primary configuration (validation/turbmom_scorecard_k.py PRIMARY on mode full)
PRIMARY = dict(SC.FULL, **SC.KL_CFG, zpghi=True, mix_rm=True)

# job kind of each row; ratio rows are computed from the S rows
def job_of(key):
    k, a = key.split(":", 1)
    if k == "par":
        return ("parallel", a)
    if k == "kkh":
        return ("kkh", a.split(":")[0])
    if k == "zpg":
        return ("zpg", None)
    if k == "apg":
        return ("apg", a.split(":")[0])
    if key == "S:wake_march":
        return ("wakemarch", None)
    if key.startswith("S:mix"):
        return ("mix", float(key[5:]))
    if k == "S":
        return ("sim", a)
    return None                                                # ratio


MARCHED = ("zpg", "apg", "wakemarch", "mix")                   # 'mix' is marched on the sigma paths only


def is_marched(col, kind):
    p = SC.resolve(COLS[col])["path"]
    if kind in ("zpg", "apg", "wakemarch"):
        return True
    if kind == "mix":
        return p in ("sigma", "komega", "sa")                  # r52: unify.mixing_layer, kl: mixing_layer_kl (pseudo-time)
    return False


def jobs_for(col):
    """(kind, case) jobs this column runs on the in-scope rows (rows with no solver on the path are left out by the
    scorer itself: _job returns None)."""
    J = []
    for r in ROWS:
        j = job_of(r.key)
        if j and j not in J:
            J.append(j)
    return J


# ------------------------------------------------------------------------------------------------
# configurations
# ------------------------------------------------------------------------------------------------
# R1 cap multipliers (every listed loop x10; loop names as recorded by the solvers, src/turbmom/numerics.py)
R1_LOOPS = ("rans1d.solve", "komega.solve", "sa.solve", "sigma.parallel", "sigma.parallel_komega", "sigma.march",
            "bl.march", "klbl.march", "klwidth.solve", "cpflow.solve", "sigma.similarity", "unify.symmetric",
            "unify.mixing_layer", "sigma.mixing_layer_kl", "brentq")
R1_MULT = {k: 10 for k in R1_LOOPS}
# configured R1 caps (absolute, R106.md R1 list), by loop and, for the similarity, by closure
R1_CAPS = {"rans1d.solve": 2000, "komega.solve": 400000, "sa.solve": 4000000, "sigma.parallel": 2000000,
           "sigma.parallel_komega": 400000, "sigma.march": 500, "bl.march": 400, "klbl.march": 800,
           "klwidth.solve": 30000, "cpflow.solve": 60000, "unify.symmetric": 9000, "unify.mixing_layer": 4000000,
           "sigma.mixing_layer_kl": 2000000, "brentq": 1000,
           ("sigma.similarity", "principle"): 15000, ("sigma.similarity", "komega"): 30000,
           ("sigma.similarity", "sa"): 40000, ("sigma.similarity", "kl"): 30000}
# loops with a fixed count or a fixed cap that R1 does not vary (R106.md R1)
FIXED_LOOPS = ("sigma.similarity.bisection", "klbl.startup")

# R2y grids (same end points; R106.md R2y): grid parameter n passed to each grid function
R2Y = dict(par_n_path={"sigma": 1199, "r52": 1199, "komega": 799, "sa": 799}, bl_n=639, klbl_n=639,
           sim_n=2001, kkh_n=2401, r52_ml_n=2401, mix_n=1601, kl_n=3199, kl_sim_n=4001, kl_mix=(4801, 9601),
           r52_nxi=12000, r52_max_step=1e-3, wm_y=(601, 599))
R2X = dict(zpg_dx=0.01, apg_dx=0.01, wm_dx=0.005, mix_dx=0.005)
RW = dict(par_n_path={"komega": 799, "sa": 799}, par_yp1={"komega": 0.025, "sa": 0.025})
RN = dict(bl_edge="interp")

# primary grid parameters (what the scorer passes today; the knob check's reference for R0/R1)
PRIM_GRID = dict(par_n_path={"sigma": 600, "r52": 600, "komega": 400, "sa": 400}, bl_n=320, klbl_n=320,
                 sim_n=1001, kkh_n=1201, r52_ml_n=1201, mix_n=801, kl_n=1600, kl_sim_n=2001, kl_mix=(2401, 4801),
                 r52_nxi=6000, r52_max_step=2e-3, wm_y=(301, 300), zpg_dx=0.02, apg_dx=0.02, wm_dx=0.01, mix_dx=0.01,
                 par_yp1=0.05, bl_edge="node")


def config(name):
    """(cfg, mult): the scorecard cfg (PRIMARY plus the R106 options) and the cap multipliers."""
    if name == "R0":
        return dict(PRIMARY), {}
    if name == "R1":
        return dict(PRIMARY), dict(R1_MULT)
    if name == "R2y":
        return dict(PRIMARY, **R2Y), dict(R1_MULT)
    if name == "R2x":
        return dict(PRIMARY, **R2X), dict(R1_MULT)
    if name == "R2xy":
        return dict(PRIMARY, **R2Y, **R2X), dict(R1_MULT)
    if name == "Rn":
        return dict(PRIMARY, **RN), dict(R1_MULT)
    if name == "Rw":
        return dict(PRIMARY, **RW), dict(R1_MULT)
    if name == "R5":
        return dict(PRIMARY), dict(R1_MULT)
    raise ValueError(name)


def expected(name, col, kind):
    """Configured knob values for one job: dict(grid n per loop family, first-cell parameter, step, edge)."""
    path = SC.resolve(COLS[col])["path"]
    g = dict(PRIM_GRID)
    g["par_n"] = PRIM_GRID["par_n_path"].get(path)
    if name in ("R2y", "R2xy"):
        g.update({k: v for k, v in R2Y.items() if k != "par_n_path"}); g["par_n"] = R2Y["par_n_path"].get(path)
    if name in ("R2x", "R2xy"):
        g.update(R2X)
    if name == "Rw":
        g["par_n"] = RW["par_n_path"].get(path, g["par_n"]); g["par_yp1"] = RW["par_yp1"].get(path, 0.05)
    if name == "Rn":
        g["bl_edge"] = "interp"
    return g


# ------------------------------------------------------------------------------------------------
# job runner (in the worker)
# ------------------------------------------------------------------------------------------------
def run_job(col, kind, case, cfg, mult, init=None, save=False, freeze=None):
    """Run one scorer job (SC._call, so errors are reported, not hidden) with the R106 numerics options set in this
    process; returns (result dict, loop records, saved states)."""
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    NUM.reset(mult=mult, record=True, init=init, save=save, params=({"cpflow.freeze": freeze} if freeze else None))
    m = SC.resolve(COLS[col])
    _, r = SC._call(m, kind, case, cfg)
    rec, st = NUM.collect()
    NUM.reset()
    return r, rec, st


def _arr(x):
    if isinstance(x, np.ndarray):
        return x.tolist()
    if isinstance(x, (np.floating, np.integer)):
        return x.item()
    if isinstance(x, dict):
        return {k: _arr(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_arr(v) for v in x]
    return x


def jsonable(x):
    return _arr(x)


def row_values(col, raw):
    """Scorer's values() on the raw job results of one column: {row key: (value, note)}."""
    return SC.values(raw)


def load(name):
    p = V / f"turbmom_r112_{name}.json"
    return json.loads(p.read_text()) if p.exists() else None


# ------------------------------------------------------------------------------------------------
# committed-value adapter (R112.md condition 5)
# ------------------------------------------------------------------------------------------------
def committed():
    """{column: {row key: committed value}} for the in-scope rows, from the unified JSON (top-level column key,
    field "values"; no "models" key).  Rows with no committed value (no solver on the path) are left out."""
    J = json.loads((V / UNIFIED_JSON).read_text())
    out = {}
    for c in COLS:
        vals = J[c]["values"]
        out[c] = {k: vals[k] for k in ROWKEYS if k in vals and vals[k] is not None}
    return out


def committed_cells():
    """{column: {row key: cell text}} from the per-row table ('| Row |' header naming the column) of COL_LOG[col]:
    the scorer's own cell strings, as R106's verdict reads them ('–' where the path has no solver)."""
    out = {}
    for col in COLS:
        lines = (V / f"{COL_LOG[col]}.log").read_text().splitlines()
        hdr = next(l for l in lines if l.startswith("| Row |") and col in l)
        j = [c.strip() for c in hdr.strip().strip("|").split("|")].index(col)
        start = lines.index(hdr)
        out[col] = {}
        for r in SC.ROWS:
            pre = f"| {r.flow}, {r.case} | {r.quantity} |"
            ln = [l for l in lines[start:] if l.startswith(pre)]
            if ln:
                out[col][r.key] = [c.strip() for c in ln[0].strip().strip("|").split("|")][j]
    return out


# ------------------------------------------------------------------------------------------------
# knob check (R106.md KNOB rule): solver-reported caps, grid n, first cell, edge function, step parameter
# ------------------------------------------------------------------------------------------------
GRID_Y1 = 0.3                                                   # bl.make_grid / _kl_inflow first cell (y1)


def cap_expected(rec, mult):
    """Configured cap of a recorded loop: the R1 table when the cap multipliers are on, else the default (R1 / 10);
    loops not varied in R1 keep their own cap."""
    key = (rec["loop"], rec.get("closure")) if rec["loop"] == "sigma.similarity" else rec["loop"]
    if key not in R1_CAPS:
        return None
    c = R1_CAPS[key]
    return c if mult.get(rec["loop"]) else c // 10


def knob_check(name, col, kind, case, recs, mult):
    """List of (loop, field, configured, solver-reported) that differ."""
    g = expected(name, col, kind)
    bad = []
    for r in recs:
        lp = r["loop"]
        ce = cap_expected(r, mult)
        if ce is not None and r["cap"] != ce:
            bad.append((lp, "cap", ce, r["cap"]))
        exp = {}
        if lp in ("rans1d.solve", "komega.solve", "sa.solve") or (lp == "sigma.parallel" and kind == "parallel"):
            exp = dict(n=g["par_n"], y1=g["par_yp1"])
            got_n = r["n_y"] - 1                                    # rans1d.grid: n + 1 points
        elif lp in ("sigma.parallel", "sigma.parallel_komega") and kind == "kkh":
            exp = dict(n=g["kkh_n"]); got_n = r["n_y"]
        elif lp == "sigma.march":
            if kind in ("zpg", "apg"):
                exp = dict(n=g["bl_n"], y1=GRID_Y1, dx=g["zpg_dx" if kind == "zpg" else "apg_dx"])
            elif kind == "wakemarch":
                exp = dict(n=g["wm_y"][0] + g["wm_y"][1] - 1, dx=g["wm_dx"])
            else:
                exp = dict(n=g["mix_n"], dx=g["mix_dx"])
            got_n = r["n_y"]
        elif lp == "bl.march":
            exp = dict(n=g["bl_n"], y1=GRID_Y1, dx=g["zpg_dx" if kind == "zpg" else "apg_dx"])
            if SC.resolve(COLS[col])["path"] == "r52":
                exp["edge"] = g["bl_edge"]
            got_n = r["n_y"]
        elif lp == "klbl.march":
            exp = dict(n=g["klbl_n"], y1=GRID_Y1, dx=g["zpg_dx"]); got_n = r["n_y"]
        elif lp in ("klwidth.solve", "cpflow.solve"):
            exp = dict(n=g["kl_n"]); got_n = r["n_y"]
        elif lp == "sigma.similarity":
            exp = dict(n=g["kl_sim_n"] if r.get("closure") == "kl" else g["sim_n"]); got_n = r["n_y"]
        elif lp == "unify.symmetric":
            exp = dict(n=g["r52_nxi"], y1=g["r52_max_step"]); got_n = r["n_xi_used"]
        elif lp == "unify.mixing_layer":
            exp = dict(n=g["r52_ml_n"]); got_n = r["n_y"]
        elif lp == "sigma.mixing_layer_kl":
            exp = dict(n=tuple(g["kl_mix"])); got_n = r["n_y"]
        for f, e in exp.items():
            if f == "n":
                ok = (got_n in e) if isinstance(e, tuple) else (got_n == e)
                if not ok:
                    bad.append((lp, "n", e, got_n))
            elif f == "y1":
                if lp == "unify.symmetric":
                    if r["y1"] != e:
                        bad.append((lp, "max_step", e, r["y1"]))
                elif abs(r["y1"] - e) > 1e-12 * e:
                    bad.append((lp, "first cell", e, r["y1"]))
            elif f == "dx":
                if r.get("dx_frac") != e:
                    bad.append((lp, "dx_frac", e, r.get("dx_frac")))
            elif f == "edge":
                if r.get("edge") != e:
                    bad.append((lp, "edge", e, r.get("edge")))
    return bad


def loop_line(r):
    """One printed line per loop record (iteration counts follow the word 'iters' so that verify_logs does not
    compare them; they depend on the processor)."""
    s = (f"{r['loop']:27s} cap {r['cap']:>8d} tol {r['tol']:.0e} calls {r['calls']:>3d} solves {r['solves']:>6d}"
         f" at_cap {r['at_cap']:>6d} iters {r['it_max']}")
    extra = []
    for k in ("n_y", "y1", "dx_frac", "steps", "edge", "closure", "freeze", "warm"):
        if r.get(k) is not None:
            extra.append(f"{k} {r[k]}")
    if r["at_cap"]:
        extra.append(f"spread_at_cap {r['spread_max']:.2e}")
    return s + ("  " + ", ".join(extra) if extra else "")


def merge_records(recs):
    """Aggregate the records of one job per loop (a job may call a solver several times)."""
    out = {}
    for r in recs:
        k = (r["loop"], r.get("closure"), r.get("n_y"))
        if k not in out:
            out[k] = dict(r)
            continue
        o = out[k]
        o["calls"] += r["calls"]; o["solves"] += r["solves"]; o["at_cap"] += r["at_cap"]
        o["it_max"] = max(o["it_max"], r["it_max"]); o["it_sum"] += r["it_sum"]
        o["spread_max"] = max(o["spread_max"], r["spread_max"])
        if "steps" in r:
            o["steps"] = o.get("steps", 0) + r["steps"]
    return list(out.values())


def row_marks_unified(families, col="Result 52"):
    """tools/progress.py row_marks, applied to the per-row table of the unified log.  progress.row_marks stops at the
    first table under the first '| Row |' header, which in the unified log is the grouped summary; this copy starts at
    the per-row table (the '| Row |' header after '2. Every row').  Same definition: {(family key, row, quantity):
    passed}, a pass is a ✓ without * or †; excluded quantities are not counted."""
    lines = (V / f"{COL_LOG[col]}.log").read_text().splitlines()
    i0 = next(i for i, l in enumerate(lines) if l.startswith("2. Every row"))
    marks, j = {}, None
    for ln in lines[i0:]:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if ln.startswith("| Row |"):
            j = cells.index(col)
            continue
        if j is None or not ln.startswith("|") or ln.startswith("|---"):
            if j is not None and not ln.startswith("|"):
                break
            continue
        for f in families:
            if any(cells[0].startswith(pfx) for pfx in f.get("row_prefixes", [])):
                if any(x in cells[1] for x in f.get("exclude_quantities", [])):
                    break
                c = cells[j]
                marks[(f["key"], cells[0], cells[1])] = "✓" in c and "*" not in c and "†" not in c
                break
    return marks
