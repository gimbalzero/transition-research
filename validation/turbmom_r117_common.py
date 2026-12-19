"""Result 117 (D86 item 9', model principle_lea): shared definitions for the R117 scripts. Writes no log itself.

Frozen design: reports/turbmom_results/R117.md (reservation at d77a195, amendment 1 §10). Levels follow Result 106
(validation/turbmom_r106_common.py): B = the scorer's FULL configuration (R0, no cap multipliers); R2y and R2x = FULL
with Result 106's refined grids and its R1 cap multipliers. Every job runs through scorecard._call (the scorer's own
recipe). A worker records, without changing any computation:
  - the anchor of every sigma.edges call made with anchor='lobe' (D3, A86.3), by comparing it with today's anchor
    on the same profile;
  - the (hist, final) pair each sigma.march returns (final profile for the bit comparison; history for D4);
  - the loop records of src/turbmom/numerics.py (Picard at-cap counts).
Checkpoints (env CKPT=1, set by tools/run_resumable.sh): one JSON per finished job under CKPT_DIR, keyed by the
source commit; a resumed run reuses only finished jobs of the same commit. Without CKPT every job is solved fresh.
"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

V = Path(__file__).resolve().parent
ROOT = V.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(V))
from turbmom import scorecard as SC, numerics as NUM, sigma as SG  # noqa: E402
import turbmom_r106_common as R106  # noqa: E402

C = SG.CONST["c"]
MODELS = {"L": "principle_lea", "T": "principle",
          "M": dict(path="sigma", closure="principle", const={"c": 2 * C - 1})}   # M = U: c' = 1.236, today's anchor
LEVELS = {"B": (dict(SC.FULL), {}),
          "R2y": (dict(SC.FULL, **R106.R2Y), dict(R106.R1_MULT)),
          "R2x": (dict(SC.FULL, **R106.R2X), dict(R106.R1_MULT)),
          "wjB": (dict(SC.FULL), {}),
          "wjR": (dict(SC.FULL, wj_dx=0.0025), dict(R106.R1_MULT)),
          "conv": (dict(SC.MODES["full_mlconv"]), {}),
          # audit correction 1 (judge/R117_audit.md): the bar's APG levels, F8 inflow clip on (Result 115 / 116)
          "F8x1": (dict(SC.FULL, apg_clip=True, apg_dx=0.005), {}),
          "F8x2": (dict(SC.FULL, apg_clip=True, apg_dx=0.0025), {}),
          "F8x3": (dict(SC.FULL, apg_clip=True, apg_dx=0.00125), {}),
          "F8y": (dict(SC.FULL, apg_clip=True, apg_dx=0.005, bl_n=639), {})}
S_COMMITTED = {0.6: 0.05803137143825671, 0.9: 0.0580013623819043}   # turbmom_r113_rescore.json Principle|mix|r|{}
CKPT_DIR = Path(os.environ.get("CKPTDIR", "/tmp/r117_ckpt"))


def commit():
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except Exception:
        return "unknown"


def src_hash():
    """Hash of src/turbmom, this module and the running script (not of the other R117 scripts, so that adding a
    script does not change an earlier log's provenance line)."""
    h = hashlib.sha256()
    files = sorted((ROOT / "src" / "turbmom").glob("*.py")) + [Path(__file__).resolve()]
    main = Path(sys.argv[0]).resolve() if sys.argv and sys.argv[0] else None
    if main is not None and main.exists() and main.suffix == ".py":
        files.append(main)
    for p in files:
        h.update(p.read_bytes())
    return h.hexdigest()[:16]


def _js(x):
    if isinstance(x, np.ndarray):
        return x.tolist()
    if isinstance(x, (np.floating, np.integer)):
        return x.item()
    if isinstance(x, dict):
        return {str(k): _js(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_js(v) for v in x]
    return x


def run_job(job):
    """job = (model key, kind, case, level). Returns a JSON-able dict: values, final profiles, anchor record, loop
    caps, D4 sub-window data for mixing layers."""
    mk, kind, case, lev = job
    tag = f"{mk}|{kind}|{case}|{lev}"
    ck = CKPT_DIR / (hashlib.sha1((tag + src_hash()).encode()).hexdigest() + ".json")
    if os.environ.get("CKPT") == "1" and ck.exists():
        return json.loads(ck.read_text())
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    cfg, mult = LEVELS[lev]
    m = SC.resolve(MODELS[mk])
    marches, anchors = [], dict(calls=0, differ=0, ndip=0, interior=0, extents=[])
    orig_edges, orig_march = SG.edges, SG.march

    def edges_rec(y, u, lower, U_lo, U_hi, c=C, anchor=None):
        out = orig_edges(y, u, lower, U_lo, U_hi, c, anchor=anchor)
        if anchor == "lobe" and out[1] is not None:
            today = orig_edges(y, u, lower, U_lo, U_hi, c)
            anchors["calls"] += 1
            anchors["differ"] += int(today != out)
            if lower == "stream":
                g = (u - U_lo) / (U_hi - U_lo)
                y5 = float(np.interp(0.5, g, y)) if g[-1] > g[0] else float(np.interp(0.5, g[::-1], y[::-1]))
                y1h = y5 + (today[1] - y5) / c; y1l = y5 + (today[0] - y5) / c
                w = y1h - y1l
                strict = (y1h - c * (y1h - y1l), y1l + c * (y1h - y1l))
                anchors["ndip"] += int(abs(out[0] - strict[0]) > 1e-9 * w or abs(out[1] - strict[1]) > 1e-9 * w)
                anchors["extents"].append([float(y[-1] - y[0]), float(out[1] - out[0])])
            else:
                y1 = y[0] + (today[1] - y[0]) / c
                a = (out[1] - c * y1) / (1 - c)
                anchors["interior"] += int(a > y[0] + 1e-12 * max(abs(y1), 1e-300))
                if today != out and len(anchors.setdefault("detail", [])) < 40:
                    ia = int(np.searchsorted(y, a))
                    anchors["detail"].append(dict(lower=lower, a_over_y1=float((a - y[0]) / (y1 - y[0])),
                                                  edge_change=float(out[1] / today[1] - 1),
                                                  u_at_a=float(np.interp(a, y, u)), U_s=float(U_hi),
                                                  dip=float(np.max(u[ia:]) - np.min(u[ia:])) if lower == "x" else None))
        return out

    def march_rec(*a, **k):
        res = orig_march(*a, **k)
        marches.append(res)
        return res
    SG.edges, SG.march = edges_rec, march_rec
    NUM.reset(mult=mult, record=True)
    try:
        _, r = SC._call(m, kind, case, cfg)
    finally:
        SG.edges, SG.march = orig_edges, orig_march
    rec, _ = NUM.collect()
    NUM.reset()
    atcap = sum(int(q.get("at_cap", 0)) for q in rec)
    out = dict(tag=tag, raw=_js(r), atcap=atcap, nrec=len(rec), anchors=anchors)
    if marches:
        hist, fin = marches[-1]
        out["final_u"] = _js(fin["u"]); out["final_y"] = _js(fin["y"])
        out["hist"] = [dict(x=q["x"], y01=q.get("y01"), y09=q.get("y09"), yh=q.get("yh")) for q in hist]
        out["umin_margin"] = float(np.min(fin["u"]) - 1e-2 * max(1.0, float(np.max(np.abs(fin["u"] - 1.0))))) \
            if kind in ("mix", "mixn") else None
    if os.environ.get("CKPT") == "1":
        CKPT_DIR.mkdir(parents=True, exist_ok=True)
        tmp = ck.with_suffix(".tmp"); tmp.write_text(json.dumps(out)); tmp.replace(ck)
    return out


def run_all(jobs, nproc=4):
    from multiprocessing import get_context
    with get_context("fork").Pool(nproc) as pool:
        res = pool.map(run_job, jobs, chunksize=1)
    return {r["tag"]: r for r in res}
