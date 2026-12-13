"""Result 111 (converged edge read for the pressure-gradient boundary layers): shared definitions.

Frozen design: reports/turbmom_results/R111.md (reservation, judge GATE conditions C1-C6 and the coordinator rulings).
Runs I0, I1, I2y, I2x, I2xy, I4y on Result 61's ZPG and APG jobs with the existing `bl_edge="interp"` option, and the
control C-all (I1's cfg, and the same cfg with the option absent, on every other column's ZPG and APG jobs).

This module imports Result 106's harness (turbmom_r106_common, turbmom_r106_run_common) and does not edit it.  Its
own writer puts the logs and JSONs at validation/turbmom_r111_<name>.{log,json}.  The knob check reuses
turbmom_r106_common.knob_check with the configured values of the R111 runs (expected() below, passed in by replacing
the module attribute inside this process only).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402
import turbmom_r106_run_common as RN  # noqa: E402

SC, V = C.SC, C.V
BASE_COMMIT = "39ff0f5a84ac181029787f44c915c13f6debf581"
R61 = "Result 61"
INTERP = dict(bl_edge="interp")
I4Y_N = 1279

# run name -> (cfg, cap multipliers, R106 configuration whose grid/step knobs it uses, extra knob overrides)
_DEF = {
    "I0": (dict(C.PRIMARY, **INTERP), {}, "R0", {}),
    "I1": (dict(C.PRIMARY, **INTERP), dict(C.R1_MULT), "R1", {}),
    "I2y": (dict(C.PRIMARY, **C.R2Y, **INTERP), dict(C.R1_MULT), "R2y", {}),
    "I2x": (dict(C.PRIMARY, **C.R2X, **INTERP), dict(C.R1_MULT), "R2x", {}),
    "I2xy": (dict(C.PRIMARY, **C.R2Y, **C.R2X, **INTERP), dict(C.R1_MULT), "R2xy", {}),
    "I4y": (dict(C.PRIMARY, bl_n=I4Y_N, **INTERP), dict(C.R1_MULT), "R1", {"bl_n": I4Y_N}),
    "Con": (dict(C.PRIMARY, **INTERP), dict(C.R1_MULT), "R1", {}),     # C-all, option on (I1's cfg)
    "Coff": (dict(C.PRIMARY), dict(C.R1_MULT), "R1", {}),               # C-all, option absent (base commit)
}
EDGE = {n: ("node" if n == "Coff" else "interp") for n in _DEF}


def config(name):
    cfg, mult, _, _ = _DEF[name]
    return dict(cfg), dict(mult)


_r106_expected = C.expected


def expected(name, col, kind):
    """Configured knob values of an R111 run (R106's expected() for its grid/step base, edge and bl_n set here)."""
    _, _, base, over = _DEF[name]
    g = _r106_expected(base, col, kind)
    g.update(over)
    g["bl_edge"] = EDGE[name]
    return g


def knob_check(name, col, kind, case, recs, mult):
    C.expected = expected                     # this process only; turbmom_r106_common.py is not edited
    try:
        return C.knob_check(name, col, kind, case, recs, mult)
    finally:
        C.expected = _r106_expected


def bl_jobs(col):
    return [(k, a) for k, a in C.jobs_for(col) if k in ("zpg", "apg")]


R61_KEYS = [k for k in C.ROWKEYS if k.startswith(("zpg:", "apg:"))]


def run_cfg(name, select, processes=4):
    """Plan (R106's planner: aliases for equal scorer keys) and run one configuration on the selected ZPG/APG jobs."""
    cfg, mult = config(name)
    sel = lambda c, k, a: k in ("zpg", "apg") and select(c, k, a)
    jobs, alias = RN.plan(name, cfg, select=sel)
    out, _ = RN.run(name, jobs, alias, cfg, mult, processes=processes, est=RN.r0_est())
    return cfg, mult, out


def write(name, cfg, mult, out, note, extra_lines=(), extra_json=None):
    """Log and JSON of one configuration: values at full precision (repr), loop records per job, knob check."""
    L = []
    P = lambda s="": (print(s), L.append(s))
    P(f"Result 111, configuration {name}: {note}")
    P(f"base commit {BASE_COMMIT}; scorecard cfg = scorecard_k PRIMARY (full mode) + "
      + json.dumps({k: v for k, v in cfg.items() if k not in C.PRIMARY or C.PRIMARY[k] != v}, sort_keys=True, default=str))
    P("cap multipliers: " + (json.dumps(mult, sort_keys=True) if mult else "none (solver defaults)"))
    P("")
    vals = RN.values(out)
    P("1. Row values (repr, the scorer's values() on this configuration's jobs; note = scorer note)")
    for col in C.COLS:
        ks = [k for k in R61_KEYS if k in vals[col]]
        if not ks:
            continue
        P(f"   {col}:")
        for k in ks:
            v, nt = vals[col][k]
            P(f"     {k:22s} {v!r}" + (f"   [{nt}]" if nt else ""))
    P("")
    P("2. Loops per job (cap, tolerance, solves or steps, at_cap = ended at the cap without meeting the stop test;"
      " iteration counts are solver-path numbers)")
    knob = []
    for key in sorted(out):
        o = out[key]
        if "alias_of" in o:
            P(f"   {key}: same computation as {o['alias_of']}")
            continue
        r = o["result"]
        if r is None:
            P(f"   {key}: no solver on this path (scorer returns None)")
            continue
        if "error" in r:
            P(f"   {key}: ERROR {r['error']}")
        recs = C.merge_records(o["records"])
        if not recs:
            P(f"   {key}: NO LOOP RECORDED")
        for rr in recs:
            P(f"   {key}: " + C.loop_line(rr))
        col, kind, case = key.split("|")
        for b in knob_check(name, col, kind, case, o["records"], mult):
            knob.append((key,) + b)
    P("")
    P("3. Knob check (solver-reported against configured: caps, grid n, first cell, dx_frac, edge function)")
    if knob:
        for k in knob:
            P(f"   MISMATCH {k[0]} {k[1]} {k[2]}: configured {k[3]}, solver {k[4]}")
    else:
        P("   every recorded loop reports the configured value")
    for ln in extra_lines:
        P(ln)
    (V / f"turbmom_r111_{name}.log").write_text("\n".join(L) + "\n")
    J = dict(config=name, cfg=cfg, mult=mult, jobs=out, values=vals, knob=[list(map(str, k)) for k in knob])
    if extra_json:
        J.update(extra_json)
    (V / f"turbmom_r111_{name}.json").write_text(json.dumps(J, indent=0, default=str) + "\n")
    return vals, knob


def load(name):
    p = V / f"turbmom_r111_{name}.json"
    return json.loads(p.read_text()) if p.exists() else None
