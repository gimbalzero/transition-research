"""Result 113: baseline fixes behind options, the same audit on every audited column, and the re-read score.

Frozen design: reports/turbmom_results/R113.md (revision 2 + conditions C1-C8 of GATE 2, frozen at b2a3b96; F3 frozen
at 080c999).  This script
  1. runs the FREE and FLOOR tests on every column that has the row kind, and check M on the marched mixing layers;
  2. runs each fix (F1 step, F2 march, F3 similarity mixing layer, F4/F7 where a test triggers) with Result 106's
     refinements repeated at the fix's setting (R2y', R2x', R2xy'; R1 caps everywhere);
  3. labels every touched cell (tags, Vf'), merges with Result 109's reading S for untouched cells, and prints the
     old and new score per column.
Each solver run is one job (a subprocess of this script, `--job ID`), checkpointed as json under
validation/turbmom_r113_rescore.ckpt/ when CKPT=1 (tools/run_resumable.sh) and reloaded with RESUME=1; a job that
exceeds 3 h of cumulative wall time is stopped and its cells are NOT TESTED.  Without CKPT/RESUME everything is
recomputed (tools/verify_logs.py).

    python validation/turbmom_r113_rescore.py [--jobs 4]   -> .log (stdout), .json
"""
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import turbmom_r106_common as C  # noqa: E402

SC, V, ROOT = C.SC, C.V, C.ROOT
CK = HERE.with_suffix(".ckpt")
BUDGET = 3 * 3600.0
MULT = dict(C.R1_MULT, **{"sigma.mixing_layer_sim": 10})
APG = ("b1n", "b2n", "m13n", "m16n", "m18n")
SIM = ("plane_jet", "round_jet", "plane_wake")
MIXR = (0.0, 0.6, 0.9)
TOL = 0.02
VERDICT = json.loads((V / "turbmom_r106_verdict.json").read_text())["cells"]
BENCH = json.loads((ROOT / "reports/turbmom_ops/progress_benchmark.json").read_text())
NFAM = {f["key"]: sum(f["rows"].values()) for f in BENCH["families"]}
BAND = {r.key: (r.lo, r.hi) for r in SC.ROWS}


# ------------------------------------------------------------------------------------------------ jobs
def jid(tag, col, kind, case, over=None):
    """Job identity = what is computed (column, job, cfg overrides); the tag is a label only, so that a run needed by
    two tests (a base that is also another step's refinement) is made once."""
    return f"{col}|{kind}|{case}|{json.dumps(over or {}, sort_keys=True)}"


def run_one(spec):
    """One solver job in this process: scorecard job with cfg overrides at the R1 caps."""
    col, kind, case, over = spec["col"], spec["kind"], spec["case"], dict(spec["over"])
    r0 = over.pop("_r0", False)                                 # the same run at the solvers' default caps (Result 106's R0)
    cfg = dict(C.PRIMARY, **over)
    t = time.time()
    r, rec, _ = C.run_job(col, kind, case, cfg, {} if r0 else MULT)
    r = C.jsonable(r)
    vals = {}
    if r is not None and "error" not in r:
        vals = {k: [v[0], v[1]] for k, v in SC.values({(kind, case): r}).items()}
    capped = [dict(loop=q["loop"], at_cap=q["at_cap"], solves=q["solves"], spread_max=q.get("spread_max", 0.0))
              for q in rec if q.get("at_cap")]
    keep = {k: r[k] for k in ("S_prev", "S_B", "stop_met", "iters", "steps", "stall", "error", "conv") if r and k in r}
    return dict(values=vals, capped=capped, extra=keep, sec=round(time.time() - t, 1))


class Runner:
    def __init__(self, nproc):
        self.n = nproc
        self.res = {}
        self.use_ck = os.environ.get("CKPT") == "1" or os.environ.get("RESUME") == "1"
        if os.environ.get("RESUME") == "1" and CK.is_dir():
            for f in CK.glob("*.json"):
                d = json.loads(f.read_text())
                self.res[d["id"]] = d
            print(f"resumed from {CK.name}: {len(self.res)} jobs", file=sys.stderr)

    def _path(self, i):
        import hashlib
        return getattr(self, "dir", CK) / (hashlib.sha1(i.encode()).hexdigest()[:16] + ".json")

    def run(self, specs):
        """specs: {id: spec}; runs the missing ones, at most self.n at a time, each a subprocess with the 3 h budget."""
        todo = [(i, s) for i, s in specs.items() if i not in self.res]
        running = {}
        if self.use_ck:
            CK.mkdir(exist_ok=True)
            self.dir = CK
        elif not getattr(self, "dir", None):
            import tempfile
            self.dir = Path(tempfile.mkdtemp(prefix="r113_"))   # a fresh run never touches the checkpoint directory
        while todo or running:
            while todo and len(running) < self.n:
                i, s = todo.pop(0)
                used = 0.0
                el = self._path(i).with_suffix(".elapsed")
                if el.exists():
                    used = float(el.read_text() or 0)
                out = self._path(i).with_suffix(".out")
                p = subprocess.Popen([sys.executable, str(HERE), "--job", json.dumps(dict(s, id=i)), "--out", str(out)],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                running[i] = (p, time.time(), used, out, el)
            time.sleep(1.0)
            for i, (p, t0, used, out, el) in list(running.items()):
                now = used + time.time() - t0
                if p.poll() is not None:
                    d = json.loads(out.read_text()) if out.exists() else dict(values={}, capped=[], extra=dict(error="job died"), sec=0)
                    d["id"] = i
                elif now > BUDGET:
                    p.kill()
                    d = dict(id=i, values={}, capped=[], extra=dict(error="NOT TESTED: over 3 h of cumulative wall time"), sec=round(now))
                else:
                    if int(now) % 60 == 0:
                        el.write_text(str(now))
                    continue
                self.res[i] = d
                if self.use_ck:
                    self._path(i).write_text(json.dumps(d))
                for f in (out, el):
                    if f.exists():
                        f.unlink()
                del running[i]
                print(f"done {i} {d['sec']} s ({len(self.res)} jobs)", file=sys.stderr, flush=True)


class Plan:
    """Collects the jobs an evaluation pass needs; get() returns a finished job's result or None."""
    def __init__(self, res):
        self.res, self.missing = res, {}

    def get(self, tag, col, kind, case, **over):
        i = jid(tag, col, kind, case, over)
        if i in self.res:
            return self.res[i]
        self.missing[i] = dict(col=col, kind=kind, case=case, over=over)
        return None


# ------------------------------------------------------------------------------------------------ helpers
def is_err(key):
    return key.startswith(("zpg", "apg", "par", "kkh"))


def d(a, b, key):
    """Result 106's distance: error rows on 1 + error (values are in percent), others relative."""
    if a is None or b is None:
        return None
    return (1 + a / 100) / (1 + b / 100) - 1 if is_err(key) else a / b - 1


def val(r, key):
    if r is None or key not in r["values"]:
        return None
    v = r["values"][key][0]
    return v if np.isfinite(v) else None


def keys_of(col, kind, case):
    """Row keys (in the verdict JSON for this column) that the job computes."""
    out = []
    for k in VERDICT[col]:
        j = C.job_of(k)
        if j == (kind, case):
            out.append(k)
    return out


def capped(r, f3=False):
    """CAP for a new solve: a solve or step ended at its R1 cap (F3: unless the 10 stored samples spread <= 0.1%)."""
    if r is None:
        return False
    if f3:
        return not r["extra"].get("conv", True)
    return bool(r["capped"])


def audit(P, tagbase, col, kind, case, fix, marched, keys, x_over=None, y_over=None):
    """Result 106's refinements repeated at the fix's setting.  fix: cfg overrides of B'.  Returns per key
    dict(B, R2y, R2x, R2xy, Vf, tags) or None while jobs are missing."""
    y_over = dict(C.R2Y) if y_over is None else y_over
    x_over = dict(C.R2X) if x_over is None else x_over
    B = P.get(tagbase + ":B'", col, kind, case, **fix)
    Ry = P.get(tagbase + ":R2y'", col, kind, case, **dict(fix, **y_over))
    Rx = P.get(tagbase + ":R2x'", col, kind, case, **dict(fix, **x_over)) if marched else None
    if B is None or Ry is None or (marched and Rx is None):
        return None
    out = {}
    need_xy = False
    for k in keys:
        b, ry, rx = val(B, k), val(Ry, k), (val(Rx, k) if marched else None)
        dy, dx_ = d(ry, b, k), (d(rx, b, k) if marched else 0.0)
        o = dict(B=b, R2y=ry, R2x=rx, R2xy=None, d_y=dy, d_x=dx_, tags=[])
        if b is None or ry is None or (marched and rx is None):
            o["tags"].append("NOT TESTED")
            o["Vf"] = None
            out[k] = o
            continue
        if marched and abs(dy) + abs(dx_) > 0.01:
            need_xy = True
            o["want_xy"] = True
        out[k] = o
    Rxy = None
    if need_xy:
        Rxy = P.get(tagbase + ":R2xy'", col, kind, case, **{**fix, **y_over, **x_over})
        if Rxy is None:
            return None
    for k, o in out.items():
        if o.get("Vf", 0) is None:
            continue
        b, ry, rx = o["B"], o["R2y"], o["R2x"]
        if o.pop("want_xy", False):
            o["R2xy"] = val(Rxy, k)
            o["Vf"] = o["R2xy"]
        else:
            o["Vf"] = (b + (ry - b) + (rx - b)) if marched else ry
        if o["Vf"] is None:
            o["tags"].append("NOT TESTED")
            continue
        if abs(o["d_y"]) > TOL:
            o["tags"].append("GRID-y")
        if marched and abs(o["d_x"]) > TOL:
            o["tags"].append("GRID-x")
        if not o["tags"] and abs(d(o["Vf"], b, k)) > TOL:
            o["tags"].append("GRID-xy")
    # CAP as Result 106: a solve or step at its R1 cap in any of these runs counts only while the default-cap run of
    # the same setting (R0') differs from B' by more than 0.1% (or by more than 2% in any case)
    if any(capped(q) for q in (B, Ry, Rx, Rxy)):
        R0 = P.get(tagbase + ":R0'", col, kind, case, **dict(fix, _r0=True))
        if R0 is None:
            return None
        for k, o in out.items():
            dc = d(o["B"], val(R0, k), k)
            o["d_cap"] = dc
            if dc is None or abs(dc) > 0.001:
                o["tags"].append("CAP")
    return out


def test(P, name, col, kind, case, over, base_over=None):
    """One test run against its baseline at the same caps: {key: (base, test, d)} or None."""
    b = P.get("B" if not base_over else name + ":base", col, kind, case, **(base_over or {}))
    t = P.get(name, col, kind, case, **dict(base_over or {}, **over))
    if b is None or t is None:
        return None
    return {k: (val(b, k), val(t, k), d(val(t, k), val(b, k), k)) for k in keys_of(col, kind, case)}


def trig(tt):
    return tt is not None and any(x[2] is None or abs(x[2]) > TOL for x in tt.values())


# ------------------------------------------------------------------------------------------------ evaluation
FREE_SPEC = {  # (path kind) -> test override, fix override, independence override
    ("komega", "march"): (dict(kw_free=dict(nutinf_rel=0.1)), dict(kw_free=dict(kinf=1e-12, nutinf_rel=1.0)),
                          dict(kw_free=dict(kinf=1e-14, nutinf_rel=1.0))),
    ("komega", "sim"): (dict(sim_free=dict(Winf=1e-6)), dict(sim_free=dict(Winf=1e-6)), dict(sim_free=dict(Winf=1e-8))),
    ("sa", "bl"): (dict(sa_nu_inf=0.03), dict(sa_nu_inf=0.03), dict(sa_nu_inf=3e-4)),
    ("sa", "march"): (dict(sa_ntinf_rel=0.03), dict(sa_ntinf_rel=0.03), dict(sa_ntinf_rel=3e-4)),
    ("sa", "sim"): (dict(sim_free=dict(Kinf=1e-10)), dict(sim_free=dict(Kinf=1e-10)), dict(sim_free=dict(Kinf=1e-12))),
    ("kl", "any"): (dict(kl_kinf=1e-10), dict(kl_kinf=1e-10), dict(kl_kinf=1e-12)),
}


def free_jobs():
    J = []
    J += [("k-w 2006", "zpg", None, ("komega", "march"))] + [("k-w 2006", "apg", c, ("komega", "march")) for c in APG]
    J += [("k-w 2006", "wakemarch", None, ("komega", "march"))] + [("k-w 2006", "sim", s, ("komega", "sim")) for s in SIM]
    J += [("S-A", "zpg", None, ("sa", "bl"))] + [("S-A", "apg", c, ("sa", "bl")) for c in APG]
    J += [("S-A", "wakemarch", None, ("sa", "march")), ("S-A", "sim", "plane_jet", ("sa", "sim"))]
    for col in ("K1", "K2 c1.0", "K2B c1.0"):
        J += [(col, "zpg", None, ("kl", "any"))]
    for col in ("K1", "K2 c1.0"):                               # K2B's free-shear jobs are K2's (same scorer key)
        J += [(col, "sim", s, ("kl", "any")) for s in SIM] + [(col, "mix", r, ("kl", "any")) for r in MIXR]
    return J


def evaluate(res):
    """One pass: returns (plan with missing jobs, report dict).  Called until nothing is missing."""
    P = Plan(res)
    rep = dict(free=[], floor=[], checkM=[], f1={}, f2={}, f3={}, f4={}, touched={}, notes=[])
    touched = rep["touched"]                                    # (col, key) -> dict(value, tags, src, detail)

    def touch(col, key, value, tags, src, **detail):
        touched[(col, key)] = dict(value=value, tags=sorted(set(tags)), src=src, **detail)

    # ---- FREE on every column that has a free-stream setting (primary configuration)
    k2alias = SC._key(SC.resolve(C.COLS["K2 c1.0"]), "sim", "plane_jet", C.PRIMARY) == \
        SC._key(SC.resolve(C.COLS["K2B c1.0"]), "sim", "plane_jet", C.PRIMARY)
    rep["notes"].append(f"K2B c1.0 free-shear jobs share the scorer key with K2 c1.0: {k2alias} (tested once, applied to both)")
    free_trig = set()
    for col, kind, case, sk in free_jobs():
        tst, fix, ind = FREE_SPEC[sk]
        tt = test(P, "FREE", col, kind, case, tst)
        if tt is None:
            free_trig.add((col, kind, case))                    # unknown yet: do not plan dependent jobs
            continue
        if trig(tt):
            free_trig.add((col, kind, case))
        cols = [col] + (["K2B c1.0"] if (col == "K2 c1.0" and kind in ("sim", "mix") and k2alias) else [])
        rep["free"].append(dict(col="/".join(cols), kind=kind, case=case, setting=json.dumps(tst), cells=tt, trigger=trig(tt)))
        if trig(tt):
            marched = kind in ("zpg", "apg", "wakemarch") or (kind == "mix" and sk[0] != "kl")
            a = audit(P, "F4", col, kind, case, fix, marched, keys_of(col, kind, case))
            I = P.get("F4:IND", col, kind, case, **ind)
            fl = None
            if kind in ("wakemarch",):                          # FLOOR at the fix's setting (R2.4)
                fl = test(P, "F4:FLOOR", col, kind, case, dict(umin_rel=1e-3), base_over=fix)
            if a is None or I is None or (kind == "wakemarch" and fl is None):
                continue
            for k, o in a.items():
                if not (tt[k][2] is None or abs(tt[k][2]) > TOL):
                    continue                                    # T4 is per cell (AUDIT finding 1): this cell did not trigger
                di = d(val(I, k), o["B"], k)
                if di is None or abs(di) > TOL:
                    o["tags"].append("FREE")
                o["d_ind"] = di
                if fl is not None:
                    o["d_floor"] = fl[k][2]
                    if fl[k][2] is None or abs(fl[k][2]) > TOL:
                        o["tags"].append("FLOOR")
                for c_ in cols:
                    touch(c_, k, o["Vf"], o["tags"], "F4", **{q: o[q] for q in ("B", "R2y", "R2x", "R2xy", "d_ind") if q in o},
                          d_floor=o.get("d_floor"))
            rep["f4"][f"{col}|{kind}|{case}"] = a

    # ---- diagnostic outside the score (coordinator ruling 2026-12-15): the k-omega marched wake at kinf 1e-12,
    # nutinf_rel 1 (both k_inf and omega_inf lowered), which the frozen FREE test (omega_inf alone) does not reach
    fixd = FREE_SPEC[("komega", "march")][1]
    ad = audit(P, "DIAG", "k-w 2006", "wakemarch", None, fixd, True, ["S:wake_march"])
    Id = P.get("DIAG:IND", "k-w 2006", "wakemarch", None, **FREE_SPEC[("komega", "march")][2])
    fld = test(P, "DIAG:FLOOR", "k-w 2006", "wakemarch", None, dict(umin_rel=1e-3), base_over=fixd)
    if ad is not None and Id is not None and fld is not None:
        o = dict(ad["S:wake_march"])
        o["d_ind"] = d(val(Id, "S:wake_march"), o["B"], "S:wake_march")
        o["d_floor"] = fld["S:wake_march"][2]
        if o["d_ind"] is None or abs(o["d_ind"]) > TOL:
            o["tags"].append("FREE")
        if o["d_floor"] is None or abs(o["d_floor"]) > TOL:
            o["tags"].append("FLOOR")
        rep["diag"] = o

    # ---- FLOOR on the sigma.march free-shear rows (primary configuration) and check M on marched mixing layers
    for col in ("Principle", "k-w 2006", "S-A"):
        tt = test(P, "FLOOR", col, "wakemarch", None, dict(umin_rel=1e-3))
        if tt is not None:
            rep["floor"].append(dict(col=col, kind="wakemarch", case=None, cells=tt, trigger=trig(tt),
                                     note="at the primary configuration"))
            if trig(tt) and (col, "wakemarch", None) not in free_trig:
                fix = dict(umin_rel=1e-3)
                a = audit(P, "F7", col, "wakemarch", None, fix, True, ["S:wake_march"])
                I = P.get("F7:IND", col, "wakemarch", None, umin_rel=1e-4)
                if a is not None and I is not None:
                    o = a["S:wake_march"]
                    di = d(val(I, "S:wake_march"), o["B"], "S:wake_march")
                    if di is None or abs(di) > TOL:
                        o["tags"].append("FLOOR")
                    touch(col, "S:wake_march", o["Vf"], o["tags"], "F7", B=o["B"], R2y=o["R2y"], R2x=o["R2x"], R2xy=o["R2xy"], d_ind=di)

    # ---- F3: similarity mixing layers for S-A and k-omega (check once per closure at r = 0, n 4801)
    marched_mix_cols = ["Principle"]
    for col, cl, lo, hi, q in (("S-A", "sa", 0.1049, 0.1112, "S_B"), ("k-w 2006", "komega", 0.0945, 0.0984, "S_B")):
        chk = P.get("F3:n4801", col, "mix", 0.0, mix_sim=4801)
        if chk is None:
            continue
        sb = chk["extra"].get("S_B")
        ok = sb is not None and lo <= sb <= hi and chk["extra"].get("conv", False)
        rep["f3"][col] = dict(check_S_B=sb, band=[lo, hi], passed=bool(ok), stop_met=chk["extra"].get("stop_met"),
                              iters=chk["extra"].get("iters"), cells={})
        if not ok:
            marched_mix_cols.append(col)
            continue
        fr = [dict(mix_sim_kw=dict(Ninf=1e-10))] if cl == "sa" else [dict(mix_sim_kw=dict(Kinf=1e-12)), dict(mix_sim_kw=dict(Winf=1e-4))]
        for r in MIXR:
            k = f"S:mix{r:g}"
            b = P.get("F3:n4801", col, "mix", r, mix_sim=4801)
            a = P.get("F3:n2401", col, "mix", r, mix_sim=2401)
            fs = [P.get(f"F3:FREE{i}", col, "mix", r, mix_sim=4801, **f) for i, f in enumerate(fr)]
            if b is None or a is None or any(x is None for x in fs):
                continue
            tags = []
            vb, va = val(b, k), val(a, k)
            dy = d(va, vb, k)
            if vb is None or dy is None:
                tags.append("NOT TESTED")
            else:
                if abs(dy) > TOL:
                    tags.append("GRID-y")
                dfr = [d(val(x, k), vb, k) for x in fs]
                if any(x is None or abs(x) > TOL for x in dfr):
                    tags.append("FREE")
                if any(capped(x, f3=True) for x in [a, b] + fs):
                    tags.append("CAP")
            rep["f3"][col]["cells"][k] = dict(n4801=vb, n2401=va, d_grid=dy, d_free=(dfr if vb is not None else None),
                                              stop_met=[x["extra"].get("stop_met") for x in (a, b)], tags=tags)
            touch(col, k, vb, tags, "F3", n2401=va, d_grid=dy)

    # ---- marched mixing layers that stay marched: check M, FLOOR (and FREE for a closure whose F3 failed)
    for col in marched_mix_cols:
        if col != "Principle":
            rep["notes"].append(f"F3 FAILED its check for {col}: its marched mixing-layer cells need check M, FREE and FLOOR "
                                "(R113.md R2.3); FREE/F4 for them is not implemented here: STOP and report to the coordinator")
        for r in MIXR:
            k = f"S:mix{r:g}"
            m_ = test(P, "M400", col, "mix", r, dict(mix_stop=400))
            fl = test(P, "FLOOR", col, "mix", r, dict(umin_rel=1e-3))
            if m_ is None or fl is None:
                continue
            rep["checkM"].append(dict(col=col, r=r, x40=m_[k][0], x400=m_[k][1], d=m_[k][2], trigger=trig(m_)))
            rep["floor"].append(dict(col=col, kind="mix", case=r, cells=fl, trigger=trig(fl), note="at the primary configuration"))
            kept = [t for t in VERDICT[col][k]["tags"]]         # C1: a marched cell's Result 106 tags are kept
            if trig(m_):
                a = audit(P, "M", col, "mix", r, dict(mix_stop=400), True, [k])
                if a is None:
                    continue
                o = a[k]
                tags = kept + o["tags"] + (["FLOOR"] if trig(fl) else [])
                touch(col, k, o["Vf"], tags, "M", B=o["B"], R2y=o["R2y"], R2x=o["R2x"], R2xy=o["R2xy"], d_stop=m_[k][2])
            elif trig(fl):
                # F7 as frozen (AUDIT finding 3): umin_rel 1e-3 scored, Result 106's refinements there, independence 1e-4
                a = audit(P, "F7", col, "mix", r, dict(umin_rel=1e-3), True, [k])
                I = P.get("F7:IND", col, "mix", r, umin_rel=1e-4)
                if a is None or I is None:
                    continue
                o = a[k]
                di = d(val(I, k), o["B"], k)
                tags = [t_ for t_ in kept if not t_.startswith("GRID")] + o["tags"] + (["FLOOR"] if (di is None or abs(di) > TOL) else [])
                touch(col, k, o["Vf"], tags, "F7", B=o["B"], R2y=o["R2y"], R2x=o["R2x"], R2xy=o["R2xy"], d_floor=fl[k][2], d_ind=di,
                      d_cap=o.get("d_cap"))

    # ---- F1: marched boundary-layer cells with Result 106 tag GRID-x
    for col, kind, case, dxk, dx0 in (("Principle", "apg", "m16n", "apg_dx", 0.02), ("Principle", "apg", "m18n", "apg_dx", 0.02),
                                      ("S-A", "zpg", None, "zpg_dx", 0.02)):
        cells = [k for k in keys_of(col, kind, case) if "GRID-x" in VERDICT[col][k]["tags"]]
        seq = [dx0 / 2 ** i for i in range(1, 5)]              # dx/2, dx/4, dx/8, dx/16 (the last only as R2x')
        S = [P.get(f"F1:dx{s:g}", col, kind, case, **{dxk: s}) for s in seq[:2]]
        if any(x is None for x in S):
            continue
        info = {}
        want = set()
        for k in cells:
            v = [val(x, k) for x in S]
            ib = 1 if (None not in v and abs(d(v[1], v[0], k)) <= TOL) else None
            if ib is None:
                want.add(2)
            info[k] = dict(seq={f"{seq[0]:g}": v[0], f"{seq[1]:g}": v[1]}, ib=ib)
        if want:
            s3 = P.get(f"F1:dx{seq[2]:g}", col, kind, case, **{dxk: seq[2]})
            if s3 is None:
                continue
            for k in cells:
                if info[k]["ib"] is None:
                    v2, v3 = info[k]["seq"][f"{seq[1]:g}"], val(s3, k)
                    info[k]["seq"][f"{seq[2]:g}"] = v3
                    info[k]["ib"] = 2 if (None not in (v2, v3) and abs(d(v3, v2, k)) <= TOL) else -1
        pending = False
        for k in cells:
            ib = info[k]["ib"]
            if ib == -1:
                touch(col, k, None, [t for t in VERDICT[col][k]["tags"] if t != "GRID-x"] + ["GRID-x"], "F1", seq=info[k]["seq"])
                continue
            a = audit(P, f"F1@{seq[ib]:g}", col, kind, case, {dxk: seq[ib]}, True, [k],
                      x_over={dxk: seq[ib + 1]}, y_over=dict(bl_n=639))
            if a is None:
                pending = True
                continue
            o = a[k]
            kept = [t for t in VERDICT[col][k]["tags"] if t not in ("GRID-x", "GRID-y", "GRID-xy")]   # re-tested here
            touch(col, k, o["Vf"], kept + o["tags"], "F1", step=seq[ib], seq=info[k]["seq"], B=o["B"], R2y=o["R2y"],
                  R2x=o["R2x"], R2xy=o["R2xy"], d_cap=o.get("d_cap"))
        rep["f1"][f"{col}|{kind}|{case}"] = dict(cells=info, pending=pending)

    # ---- F2: S-A round jet and plane wake by the physical-coordinate march
    f2 = {}
    for case in ("round_jet", "plane_wake"):
        k = f"S:{case}"
        o0 = dict(dx=0.0025)
        fl = test(P, "F2:FLOOR", "S-A", "sim", case, dict(sim_march=dict(o0, umin_rel=1e-3)), base_over=dict(sim_march=o0))
        fr = test(P, "F2:FREE", "S-A", "sim", case, dict(sim_march=dict(o0, ntinf_rel=0.03)), base_over=dict(sim_march=o0))
        if fl is None or fr is None:
            continue
        fix, extra_tags, ind = dict(o0), [], []
        if trig(fl):
            fix["umin_rel"] = 1e-3
            ind.append(("FLOOR", dict(umin_rel=1e-4)))
        if trig(fr):
            fix["ntinf_rel"] = 0.03
            ind.append(("FREE", dict(ntinf_rel=3e-4)))
        tagb = "F2" + ("+F7" if trig(fl) else "") + ("+F4" if trig(fr) else "")
        a = audit(P, tagb, "S-A", "sim", case, dict(sim_march=fix), True, [k],
                  x_over=dict(sim_march=dict(fix, dx=0.00125)), y_over=dict(sim_march=dict(fix, n=1600)))
        inds = [(nm, P.get(f"{tagb}:IND-{nm}", "S-A", "sim", case, sim_march=dict(fix, **ov))) for nm, ov in ind]
        Bp = P.get(tagb + ":B'", "S-A", "sim", case, sim_march=fix)
        if a is None or Bp is None or any(x is None for _, x in inds):
            continue
        o = a[k]
        for nm, x in inds:
            di = d(val(x, k), o["B"], k)
            if di is None or abs(di) > TOL:
                extra_tags.append(nm)
        sp = Bp["extra"].get("S_prev")
        dM = None if (sp is None or o["B"] is None) else sp / o["B"] - 1
        if dM is None or abs(dM) > TOL:
            extra_tags.append("STOP")
        f2[case] = dict(fix=fix, floor=fl[k], free=fr[k], B=o["B"], R2y=o["R2y"], R2x=o["R2x"], R2xy=o["R2xy"], Vf=o["Vf"],
                        d_M=dM, tags=o["tags"] + extra_tags)
        touch("S-A", k, o["Vf"], o["tags"] + extra_tags, "F2", B=o["B"], R2y=o["R2y"], R2x=o["R2x"], R2xy=o["R2xy"], d_M=dM)
    rep["f2"] = f2
    return P, rep


# R2xy' of an F2 march needs both sim_march overrides merged (dict(fix, **y, **x) would keep only one): patch audit's
# merge for the nested option.
_orig_get = Plan.get


def _get(self, tag, col, kind, case, **over):
    if tag.endswith(":R2xy'") and "sim_march" in over:
        o = dict(over["sim_march"]); o.update(n=1600, dx=0.00125)
        over = dict(over, sim_march=o)
    return _orig_get(self, tag, col, kind, case, **over)


Plan.get = _get


# ------------------------------------------------------------------------------------------------ scoring
def in_band(key, v):
    lo, hi = BAND[key]
    return v is not None and np.isfinite(v) and lo <= v <= hi


def s_pass(col, key):
    c = VERDICT[col][key]
    return bool(c["label"] == "CONVERGED" and c["new_pass"])


def rescore(rep):
    touched = rep["touched"]
    out = {}
    moved = []
    for col in C.COLS:
        cnt_old = {f: 0 for f in NFAM}; cnt_new = {f: 0 for f in NFAM}
        newval = {}
        for key, c in VERDICT[col].items():
            fam = C.FAMILY[key]
            old = s_pass(col, key)
            new, why, v = old, "", c["Vf"]
            t = touched.get((col, key))
            if t is not None and not key.startswith("ratio"):
                v = t["value"]
                new = (not t["tags"]) and in_band(key, v)
                why = t["src"] + (" " + ",".join(t["tags"]) if t["tags"] else "")
            elif not key.startswith("ratio") and any("STALL" in n for n in c["notes"]) and c["label"] == "CONVERGED" and "*" in c["committed"]:
                new = in_band(key, c["Vf"])                     # T5 / F5: the stop flag of a STALL cell does not fail it
                why = "F5 (STALL)"
            newval[key] = (v, new, why)
            cnt_old[fam] += old
        for key, a, b in (("ratio:wake_jet", "S:plane_wake", "S:plane_jet"), ("ratio:round_plane", "S:round_jet", "S:plane_jet")):
            if key not in VERDICT[col]:
                continue
            c = VERDICT[col][key]
            src = [touched.get((col, x)) for x in (a, b)]
            stall = any("STALL" in n for n in c["notes"]) and c["label"] == "CONVERGED" and "*" in c["committed"]
            if any(s is not None for s in src):
                va, vb = newval[a][0], newval[b][0]
                tags = sorted({t for s in src if s for t in s["tags"]} |
                              {t for x, s in zip((a, b), src) if s is None for t in VERDICT[col][x]["tags"]})
                v = None if (va is None or vb is None) else va / vb
                # an untouched member must itself be free of a failing stop flag (CYCLE is a tag; STALL passes by F5)
                new = (not tags) and in_band(key, v)
                newval[key] = (v, new, "members " + "/".join((s["src"] if s else "R109") for s in src) + (" " + ",".join(tags) if tags else ""))
            elif stall:
                newval[key] = (c["Vf"], in_band(key, c["Vf"]), "F5 (STALL, inherited)")
        for key, (v, new, why) in newval.items():
            fam = C.FAMILY[key]
            cnt_new[fam] += bool(new)
            old = s_pass(col, key)
            if why:
                moved.append(dict(column=col, key=key, family=fam, old_value=VERDICT[col][key]["Vf"], old_label=VERDICT[col][key]["label"],
                                  old_tags=VERDICT[col][key]["tags"], old_pass=old, new_value=v, new_pass=bool(new), why=why,
                                  band=list(BAND[key])))
        tot = lambda cnt: sum(cnt[f] / NFAM[f] for f in NFAM) / len(NFAM)
        out[col] = dict(old=cnt_old, new=cnt_new, old_total=tot(cnt_old), new_total=tot(cnt_new))
    return out, moved


# ------------------------------------------------------------------------------------------------ report
def f(x, p=4):
    return "-" if x is None else (f"{x:.{p}f}" if isinstance(x, (int, float)) else str(x))


def pc(x):
    return "-" if x is None else f"{100 * x:+.2f}%"


def report(res, rep):
    sc, moved = rescore(rep)
    r109 = json.loads((V / "turbmom_r109_rescore.json").read_text())
    print("Result 113: baseline fixes behind options, the same audit on every audited column, re-read score")
    print("frozen: reports/turbmom_results/R113.md at b2a3b96 (revision 2 + conditions C1-C8); F3 frozen at 080c999")
    print("all runs at Result 106's R1 caps; d as Result 106 (error rows on 1 + error); threshold 2%")
    print()
    print("1. FREE test (free-stream turbulence setting x0.01, primary configuration), every column that has one")
    print("| Column | job | setting | cell | base | test | d | trigger |")
    print("|---|---|---|---|---|---|---|---|")
    for t in rep["free"]:
        for k, (b, v, dd) in t["cells"].items():
            print(f"| {t['col']} | {t['kind']} {t['case'] if t['case'] is not None else ''} | {t['setting']} | {k} | {f(b)} | {f(v)} | {pc(dd)} | {'yes' if (dd is None or abs(dd) > TOL) else 'no'} |")
    print()
    print("2. FLOOR test (umin_rel 1e-3 for 1e-2) on sigma.march free-shear rows, and check M (stop x400 for x40)")
    print("| Column | job | cell | base | test | d | trigger | note |")
    print("|---|---|---|---|---|---|---|---|")
    for t in rep["floor"]:
        for k, (b, v, dd) in t["cells"].items():
            if k.startswith("rm:"):
                continue
            print(f"| {t['col']} | {t['kind']} {t['case'] if t['case'] is not None else ''} | {k} | {f(b)} | {f(v)} | {pc(dd)} | {'yes' if (dd is None or abs(dd) > TOL) else 'no'} | FLOOR, {t['note']} |")
    for case, q in rep["f2"].items():
        for nm, x in (("FLOOR (umin_rel 1e-3), on the F2 march (C6)", q["floor"]), ("FREE (ntinf_rel 0.03), on the F2 march", q["free"])):
            print(f"| S-A | sim_march {case} | S:{case} | {f(x[0])} | {f(x[1])} | {pc(x[2])} | {'yes' if (x[2] is None or abs(x[2]) > TOL) else 'no'} | {nm} |")
    for t in rep["checkM"]:
        print(f"| {t['col']} | mix {t['r']:g} | S:mix{t['r']:g} | {f(t['x40'])} | {f(t['x400'])} | {pc(t['d'])} | {'yes' if t['trigger'] else 'no'} | check M |")
    print()
    print("3. F3 implementation check (once per closure, r = 0, n 4801) and cells")
    for col, q in rep["f3"].items():
        print(f"   {col}: S_B {f(q['check_S_B'], 5)} against [{q['band'][0]}, {q['band'][1]}]: {'PASS' if q['passed'] else 'FAIL'}"
              f" (stop test met: {q['stop_met']}, iters {q['iters']})")
        for k, c in q["cells"].items():
            print(f"      {k}: n 4801 {f(c['n4801'], 5)}, n 2401 {f(c['n2401'], 5)} (d {pc(c['d_grid'])}), free-stream runs d "
                  f"{[pc(x) for x in (c['d_free'] or [])]}, stop met {c['stop_met']}, tags {c['tags'] or 'none'}")
    print()
    print("4. Touched cells: base B' with the fix on, Result 106's refinements at that setting, tags, Vf'")
    print("| Column | cell | fix | B' | R2y' | R2x' | R2xy' | other | Vf' | tags | band | pass |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for (col, key), t in sorted(rep["touched"].items()):
        other = "; ".join(f"{q} {pc(t[q]) if q.startswith('d_') else t[q]}" for q in ("step", "d_ind", "d_floor", "d_M", "d_stop", "d_grid", "d_cap")
                          if t.get(q) is not None)
        if t.get("seq"):
            other += "; step sequence " + ", ".join(f"{a}: {f(b, 3)}" for a, b in t["seq"].items())
        lo, hi = BAND[key]
        ok = (not t["tags"]) and in_band(key, t["value"])
        print(f"| {col} | {key} | {t['src']} | {f(t.get('B'))} | {f(t.get('R2y'))} | {f(t.get('R2x'))} | {f(t.get('R2xy'))} | {other} | "
              f"{f(t['value'])} | {','.join(t['tags']) or '-'} | {lo:g}..{hi:g} | {'yes' if ok else 'no'} |")
    print()
    print("5. Cells whose reading changes or was re-examined (old = Result 109 S on Result 106's label and Vf)")
    print("| Column | cell | old value | old label | old pass | new value | new pass | why |")
    print("|---|---|---|---|---|---|---|---|")
    for m_ in moved:
        print(f"| {m_['column']} | {m_['key']} | {f(m_['old_value'])} | {m_['old_label']} {','.join(m_['old_tags'])} | {'yes' if m_['old_pass'] else 'no'} | "
              f"{f(m_['new_value'])} | {'yes' if m_['new_pass'] else 'no'} | {m_['why']} |")
    print()
    print("6. Passes per column and family (wall 26, boundary layers 34, free shear 11 incl. two wall-jet rows not re-read (C8), separated 5)")
    print("| Column | Result 109 S: wall / bl / free / sep | total | Result 113: wall / bl / free / sep | total | check vs r109 json |")
    print("|---|---|---|---|---|---|")
    lab = {v["label"]: k for k, v in r109["columns"].items()} if False else None
    for col, q in sc.items():
        ref = r109["columns"].get(col, {}).get("counts", {}).get("S")
        chk = "n/a" if ref is None else ("MATCH" if all(ref[f_] == q["old"][f_] for f_ in NFAM) else f"MISMATCH {ref}")
        o, n_ = q["old"], q["new"]
        print(f"| {col} | {o['wall']} / {o['bl']} / {o['free']} / {o['sep']} | {100 * q['old_total']:.1f}% | "
              f"{n_['wall']} / {n_['bl']} / {n_['free']} / {n_['sep']} | {100 * q['new_total']:.1f}% | {chk} |")
    print()
    alt = {}
    for col in C.COLS:
        cnt = dict(sc[col]["new"])
        for (c_, key), t_ in rep["touched"].items():
            if c_ == col and t_["src"] in ("F1", "F4", "F7") and (not t_["tags"]) and in_band(key, t_["value"]) \
                    and any(x.startswith("GRID") for x in VERDICT[col][key]["tags"]):
                cnt[C.FAMILY[key]] -= 1
        alt[col] = sum(cnt[f_] / NFAM[f_] for f_ in NFAM) / len(NFAM)
    print("   bracket, reading A of C1 (Result 106's GRID tags kept on F1/F4/F7 cells although re-tested): " +
          ", ".join(f"{c_} {100 * v:.1f}%" for c_, v in alt.items()))
    js_alt = alt
    print()
    dg = rep.get("diag")
    if dg:
        lo, hi = BAND["S:wake_march"]
        okd = (not dg["tags"]) and in_band("S:wake_march", dg["Vf"])
        print("7. Diagnostic outside the score (coordinator ruling): k-w 2006 marched wake at kinf 1e-12, nutinf_rel 1")
        print(f"   B' {f(dg['B'])}, R2y' {f(dg['R2y'])}, R2x' {f(dg['R2x'])}, R2xy' {f(dg['R2xy'])}, Vf' {f(dg['Vf'])}, independence (kinf 1e-14) d {pc(dg['d_ind'])}, "
              f"floor (umin_rel 1e-3) d {pc(dg['d_floor'])}, tags {','.join(dg['tags']) or 'none'}; band {lo:g}..{hi:g}: {'inside' if in_band('S:wake_march', dg['Vf']) else 'outside'}")
        q = sc["k-w 2006"]
        up = dict(q["new"]); up["free"] += int(okd)
        tot = sum(up[f_] / NFAM[f_] for f_ in NFAM) / len(NFAM)
        print(f"   k-w 2006 total: frozen reading {100 * q['new_total']:.1f}% (the frozen FREE test scaled omega_inf alone and did not reach this setting); "
              f"with this cell at its diagnostic value {100 * tot:.1f}%"
              + ("" if okd else " (the diagnostic value is outside the band or tagged: the bracket is a single value)"))
        print("   no other column was checked with both k_inf and omega_inf scaled (S-A and the K-series have a single free-stream value, which FREE scaled)")
        print()
    for n_ in rep["notes"]:
        print("   note: " + n_)
    nt = sorted(i for i, r_ in res.items() if "error" in r_.get("extra", {}))
    print(f"   jobs: {len(res)}; with an error or NOT TESTED: {len(nt)}" + ("" if not nt else ": " + "; ".join(f"{i} ({res[i]['extra']['error'][:60]})" for i in nt)))
    cp = sorted(i for i, r_ in res.items() if r_["capped"])  # sorted: dict order follows job completion
    print(f"   jobs with a solve or step at its R1 cap: {len(cp)}" + ("" if not cp else ": " + "; ".join(cp)))
    return sc, moved


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--job")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.job:
        s = json.loads(a.job)
        if s["kind"] == "mix":
            s["case"] = float(s["case"])
        Path(a.out).write_text(json.dumps(run_one(s)))
        return
    R = Runner(a.jobs)
    while True:
        P, rep = evaluate(R.res)
        if not P.missing:
            break
        R.run(P.missing)
    sc, moved = report(R.res, rep)
    js = dict(convention="R113: R109 S for untouched cells; touched cells by R113.md R2.4 + C1-C8", scores=sc, moved=moved,
              touched={f"{c}|{k}": v for (c, k), v in rep["touched"].items()}, f3=rep["f3"], f2=rep["f2"],
              jobs={i: dict(values=r["values"], capped=r["capped"], extra=r["extra"], sec=r["sec"]) for i, r in R.res.items()})
    HERE.with_suffix(".json").write_text(json.dumps(C.jsonable(js), indent=1, sort_keys=True, default=str))


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    main()
