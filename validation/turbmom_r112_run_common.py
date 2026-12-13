"""Result 112: one harness pass of a configuration (R0, R1, R2y, R2x, Rn, R5, R2xy) over the Result 52 column.

A copy of validation/turbmom_r106_run_common.py (Result 106's procedure, unchanged) with three changes required by
R112.md (judge GATE conditions 7 and 9): it imports turbmom_r112_common (column Result 52 = model r52); every file it
reads or writes is validation/turbmom_r112_<config>.log/.json/_states.npz; and the Result 61 KKH alias is dropped
(there is no Principle column here, so Result 52's own KKH jobs are run: ruling 3, every job of the column is run).
The R106 files are not edited.  Progress goes to stderr only.
"""
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402

SC, V = C.SC, C.V


def jkey(col, kind, case):
    return f"{col}|{kind}|{case}"


def plan(name, cfg, select=None):
    """[(col, kind, case)] to run and {job key: job key it is identical to}."""
    run, alias, seen = [], {}, {}
    for col in C.COLS:
        m = SC.resolve(C.COLS[col])
        for kind, case in C.jobs_for(col):
            k = jkey(col, kind, case)
            if select is not None and not select(col, kind, case):
                continue
            sk = SC._key(m, kind, case, cfg)
            if sk in seen:
                alias[k] = seen[sk]
                continue
            seen[sk] = k
            run.append((col, kind, case))
    return run, alias


_ORDER = {"sim": 0, "mix": 1, "apg": 2, "zpg": 3, "wakemarch": 4, "kkh": 5, "parallel": 6}


def _work(args):
    col, kind, case, cfg, mult, init, save, freeze = args
    t = time.time()
    r, rec, st = C.run_job(col, kind, case, cfg, mult, init=init, save=save, freeze=freeze)
    return (col, kind, case), r, rec, st, time.time() - t


def run(name, jobs, alias, cfg, mult, processes=4, inits=None, save=False, freeze=None, est=None):
    """Run the jobs in a pool (longest first); returns {job key: dict(result, records, sec)} and saved states."""
    inits = inits or {}
    est = est or {}
    order = sorted(jobs, key=lambda j: (-est.get(jkey(*j), 0.0), _ORDER[j[1]]))
    args = [(c, k, a, cfg, mult, inits.get(jkey(c, k, a)), save, (freeze or {}).get(jkey(c, k, a))) for c, k, a in order]
    out, states = {}, {}
    t0 = time.time()
    with Pool(processes, maxtasksperchild=1) as pl:
        for (c, k, a), r, rec, st, sec in pl.imap_unordered(_work, args):
            key = jkey(c, k, a)
            out[key] = dict(result=C.jsonable(r), records=C.jsonable(rec), sec=round(sec, 1))
            if st:
                states[key] = st
            print(f"[{name}] done {key} {sec:.0f} s ({len(out)}/{len(args)}, {time.time() - t0:.0f} s)", file=sys.stderr,
                  flush=True)
    for a, b in alias.items():
        if b in out:
            out[a] = dict(out[b], alias_of=b)
    return out, states


def values(jobs_out):
    """{col: {row key: [value, note]}} through the scorer's own values() on each column's raw results."""
    V_ = {}
    for col in C.COLS:
        raw = {}
        for key, o in jobs_out.items():
            c, kind, case = key.split("|")
            if c != col:
                continue
            case = None if case == "None" else (float(case) if kind == "mix" else case)
            raw[(kind, case)] = o["result"]
        v = SC.values(raw)
        V_[col] = {k: [v[k][0], v[k][1]] for k in C.ROWKEYS if k in v}
    return V_


def save_states(path, states):
    """Flatten {job key: {loop: [state, ...]}} into an npz (scalars and arrays; None skipped)."""
    flat, meta = {}, {}
    for jk, d in states.items():
        for lp, lst in d.items():
            for i, st in enumerate(lst):
                for f, v in st.items():
                    if v is None:
                        continue
                    nm = f"{jk}||{lp}||{i}||{f}"
                    flat[f"a{len(flat)}"] = np.asarray(v, float)
                    meta[f"a{len(flat) - 1}"] = nm
    np.savez_compressed(path, __meta__=np.array(json.dumps(meta)), **flat)


def load_states(path):
    z = np.load(path)
    meta = json.loads(str(z["__meta__"]))
    out = {}
    for a, nm in meta.items():
        jk, lp, i, f = nm.split("||")
        v = z[a]
        out.setdefault(jk, {}).setdefault(lp, {}).setdefault(int(i), {})[f] = (float(v) if v.ndim == 0 else v)
    return {jk: {lp: [d[i] for i in sorted(d)] for lp, d in lps.items()} for jk, lps in out.items()}


def write(name, cfg, mult, jobs_out, extra_lines=(), extra_json=None, note=""):
    """Log and JSON of one configuration.  Values at full precision (repr); loop records per job; knob check."""
    L = []
    P = lambda s="": (print(s), L.append(s))
    P(f"Result 112 (Result 106 procedure on Result 52), configuration {name}: {note}")
    P(f"run base commit {C.R112_BASE}; scorecard cfg = scorecard_k PRIMARY (full mode) + "
      + json.dumps({k: v for k, v in cfg.items() if k not in C.PRIMARY or C.PRIMARY[k] != v}, sort_keys=True, default=str))
    P("cap multipliers: " + (json.dumps(mult, sort_keys=True) if mult else "none (solver defaults)"))
    P("")
    vals = values(jobs_out)
    P("1. Row values (repr, the scorer's values() on this configuration's jobs; note = scorer note)")
    for col in C.COLS:
        P(f"   {col}:")
        for k in C.ROWKEYS:
            if k in vals[col]:
                v, nt = vals[col][k]
                P(f"     {k:22s} {v!r}" + (f"   [{nt}]" if nt else ""))
    P("")
    P("2. Loops per job (cap, tolerance, solves or steps, at_cap = ended at the cap without meeting the stop test;"
      " iteration counts are solver-path numbers)")
    knob = []
    for key in sorted(jobs_out):
        o = jobs_out[key]
        if "alias_of" in o:
            P(f"   {key}: same computation as {o['alias_of']}")
            continue
        if o.get("from_R0"):
            P(f"   {key}: result taken from R0 (economy rule; loops as in the R0 log)")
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
        for b in C.knob_check(name, col, kind, case, o["records"], mult):
            knob.append((key,) + b)
    P("")
    P("3. Knob check (solver-reported against configured: caps, grid n, first cell, max_step, dx_frac, edge function)")
    if knob:
        for k in knob:
            P(f"   MISMATCH {k[0]} {k[1]} {k[2]}: configured {k[3]}, solver {k[4]}")
    else:
        P("   every recorded loop reports the configured value")
    for ln in extra_lines:
        P(ln)
    (V / f"turbmom_r112_{name}.log").write_text("\n".join(L) + "\n")
    J = dict(config=name, cfg={k: v for k, v in cfg.items()}, mult=mult, jobs=jobs_out, values=vals,
             knob=[list(map(str, k)) for k in knob])
    if extra_json:
        J.update(extra_json)
    (V / f"turbmom_r112_{name}.json").write_text(json.dumps(J, indent=0, default=str) + "\n")
    return vals, knob


def r0_est():
    J = C.load("R0")
    return {k: o.get("sec", 0.0) for k, o in (J or {}).get("jobs", {}).items()}


def has_solver(key, J0):
    o = J0["jobs"].get(key)
    return o is not None and o["result"] is not None


def run_config(name, select, note, save=False, processes=4, inits=None, freeze=None, extra_lines=(), extra_json=None,
               jobs_override=None):
    """Plan, run and write one configuration over the jobs `select` keeps (and that have a solver in R0)."""
    J0 = C.load("R0")
    cfg, mult = C.config(name)
    sel = lambda c, k, a: select(c, k, a) and has_solver(jkey(c, k, a), J0)
    jobs, alias = plan(name, cfg, select=sel)
    if jobs_override is not None:
        jobs = [j for j in jobs if jkey(*j) in jobs_override]
        alias = {a: b for a, b in alias.items() if b in jobs_override}
    out, states = run(name, jobs, alias, cfg, mult, processes=processes, inits=inits, save=save, freeze=freeze, est=r0_est())
    if save:
        save_states(V / f"turbmom_r112_{name}_states.npz", states)
    return write(name, cfg, mult, out, extra_lines=extra_lines, extra_json=extra_json, note=note)
