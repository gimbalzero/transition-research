"""Result 116: every band-edge candidate (validation/turbmom_r116_candidates.json, 133 cells) re-solved on a three-level
grid and step sequence; Richardson extrapolation with a GCI uncertainty (Celik et al. 2008) decides each cell DECIDED
IN, DECIDED OUT or UNDECIDED; per-column brackets [P^lo, P^hi]; the frozen verdict texts.

Frozen design: reports/turbmom_results/R116.md at a4e1b6f (§A-§I, amended by §GC (C1-C6, finding 7) and §GC2
(G1-G4); GC2 prevails over GC, GC over everything above).  This script
  0. builds, per candidate, its base L0 (GC C1/C2, GC2 G1/G2): the cfg overrides that produced its R106 B, R113 B'
     or R115 B', and l0_ref = {source, field, value};
  1. runs, per distinct (job, base): L0 (R1 caps), the y knob L1/L2 (GC C6 grids), the x knob L1/L2 (marched rows:
     the base step halved, halved again), and the iteration knob (L0 with every cap x10 beyond R1) when L0 ended any
     solve or step at its R1 cap;
  2. runs the defaults check (§E): every job of the candidate set with every option off (PRIMARY, the solvers'
     default caps, no F8, no level change) at main c6506c5 (a git worktree, this script copied in) and at this commit,
     compared bit for bit (sha256 of the raw result); a difference stops the result (verdict 1);
  3. per cell: reproduction check (L0 against l0_ref, 1e-9 relative), KNOB check (solver-reported grid n, first cell,
     step, cap against the level's setting; L2 bit-identical to L1 where L1 differs from L0), per knob e1, e2, p, c_k,
     U_k (§C, GC C3), U_it, V*, U, u, m and the decision (§D); kept tags (CYCLE, BRANCH, NODE, FREE, STOP, FLOOR,
     WALL-y1) fail at both ends; GRID/CAP tags lapse (§D, GC2 G4);
  4. per column and family: counts and scores (the weighted family total of R115 `new_total`, GC C5), current
     reading -> P^lo (scored marks) and P^hi (UNDECIDED and NOT TESTED as passes, GC C4, GC2 G4); the frozen verdict
     texts (§G as restated by GC C5 and GC2 G3).
Each solver run is one job (a subprocess of this script, `--job SPEC`), checkpointed as json under
validation/turbmom_r116_rescore.ckpt/ when CKPT=1 (tools/run_resumable.sh) and reloaded with RESUME=1 (a finished
job is reused only if its id, which holds every setting, and the code fingerprint match); a job over 8 h of
cumulative wall time across resumes is stopped and its cells are NOT TESTED (§F).  Without CKPT/RESUME everything is
recomputed in a temporary directory (tools/verify_logs.py).

    python validation/turbmom_r116_rescore.py [--jobs 4] [--session-stop]   -> .log (stdout), .json
`--session-stop` (§F session budget) writes every job not yet finished as NOT TESTED (session budget) and reports.
"""
import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import turbmom_r106_common as C  # noqa: E402

SC, V, ROOT = C.SC, C.V, C.ROOT
CK = HERE.with_suffix(".ckpt")
BASE_SHA = "c6506c5"                                            # main, §E defaults reference
BUDGET = 8 * 3600.0                                             # §F: per run, cumulative across resumes
LOOPS = C.R1_LOOPS
TOL_REPRO = 1e-9                                                # GC C1
KEPT = ("CYCLE", "BRANCH", "NODE", "FREE", "STOP", "FLOOR", "WALL-y1")     # §D: not discretisation tags
LAPSE = ("GRID-x", "GRID-y", "GRID-xy", "CAP")                  # §D: replaced by the decision
ELIGIBLE = ("Principle", "Result 61", "K1", "K2 c1.0", "K2B c1.0")         # GC C5
REFERENCE = ("k-w 2006", "S-A")
COLORDER = ELIGIBLE + REFERENCE
DECLARED_NT = {("Result 61", "S:round_jet"), ("Result 61", "ratio:round_plane")}   # GC C6
F4 = dict(kinf=1e-12, nutinf_rel=1.0)                           # Result 113 F4 setting of k-omega (R115 'F4')
RATIO_MEMBERS = {"ratio:wake_jet": ("S:plane_wake", "S:plane_jet")}        # GC C6, GC2 G2
# GC C6 grids, L0 -> L1 -> L2 (L0 = what PRIMARY passes)
GY = {0: dict(par_n_path={"sigma": 600, "r52": 600, "komega": 400, "sa": 400}, bl_n=320, klbl_n=320, kkh_n=1201,
              kl_n=1600, sim_n=1001),
      1: dict(par_n_path={"sigma": 1199, "r52": 1199, "komega": 799, "sa": 799}, bl_n=639, klbl_n=639, kkh_n=2401,
              kl_n=3199, sim_n=2001),
      2: dict(par_n_path={"sigma": 2397, "r52": 2397, "komega": 1597, "sa": 1597}, bl_n=1277, klbl_n=1277, kkh_n=4801,
              kl_n=6397, sim_n=4001)}
P_CLIP = (0.5, 4.0)
FS, FS3 = 1.25, 3.0                                             # §C safety factors


def _ratios():
    """Refinement ratio of every y-knob parameter, r = (n_fine - 1)/(n_coarse - 1) (§B), and of the step halving."""
    rs = set()
    for k, v0 in GY[0].items():
        if isinstance(v0, dict):
            for p in v0:
                rs |= {(GY[1][k][p] - 1) / (v0[p] - 1), (GY[2][k][p] - 1) / (GY[1][k][p] - 1)}
        else:
            rs |= {(GY[1][k] - 1) / (v0 - 1), (GY[2][k] - 1) / (GY[1][k] - 1)}
    return rs


R_Y = _ratios()
assert R_Y == {2.0}, R_Y                                        # GC finding 7: every ratio exactly 2
R = 2.0


# ------------------------------------------------------------------------------------------------ inputs (lazy: the
# defaults job runs this file inside a worktree of main c6506c5, where the R116 inputs do not exist)
def inputs():
    cand = json.loads((V / "turbmom_r116_candidates.json").read_text())
    ver = json.loads((V / "turbmom_r106_verdict.json").read_text())["cells"]
    r113 = json.loads((V / "turbmom_r113_rescore.json").read_text())
    r115 = json.loads((V / "turbmom_r115_rescore.json").read_text())
    bench = json.loads((ROOT / "reports/turbmom_ops/progress_benchmark.json").read_text())
    nfam = {f["key"]: sum(f["rows"].values()) for f in bench["families"]}
    return cand, ver, r113, r115, nfam


BAND = {r.key: (r.lo, r.hi) for r in SC.ROWS}


def is_err(k):
    return k.startswith(("zpg", "apg", "par", "kkh"))


def d(a, b, k):
    """Result 106's distance: error rows (1 + a)/(1 + b) - 1 (values in percent), other rows a/b - 1."""
    return (1 + a / 100) / (1 + b / 100) - 1 if is_err(k) else a / b - 1


def edges(k):
    return [e for e in BAND[k] if e is not None and math.isfinite(e)]


def inside(v, k):
    lo, hi = BAND[k]
    return v is not None and math.isfinite(v) and lo <= v <= hi


# ------------------------------------------------------------------------------------------------ bases (GC C1/C2, G1/G2)
def base_of(c, ver, r113, r115):
    """[(member key, job (col, kind, case), base cfg overrides, l0_ref)] of one candidate."""
    col, k, src = c["column"], c["key"], c["src"]
    keys = RATIO_MEMBERS.get(k, (k,))
    out = []
    for kk in keys:
        kind, case = C.job_of(kk)
        jcol = "Principle" if (col == "Result 61" and kind == "kkh") else col      # R61 KKH = the principle (R106)
        if src == "R109" or k in RATIO_MEMBERS:                 # GC C1: R106 B; GC2 G2: each member's R106 B
            over, ref = {}, dict(source="R106", field=f"turbmom_r106_verdict.json cells[{col}][{kk}].B",
                                 value=ver[col][kk]["B"])
        elif src.startswith("R113 F1"):                         # GC2 G1: the JSON step governs
            t = r113["touched"][f"{col}|{kk}"]
            over = {"zpg_dx" if kind == "zpg" else "apg_dx": t["step"]}
            ref = dict(source="R113", field=f"turbmom_r113_rescore.json touched[{col}|{kk}].B (step {t['step']})",
                       value=t["B"])
        elif src == "R115":
            on = r115["cells"][f"{col}|{kk}"]["on"]
            over = dict(apg_clip=True, apg_dx=on["step"])
            if on["setting"] == "F4":
                over["kw_free"] = dict(F4)
            ref = dict(source="R115", field=f"turbmom_r115_rescore.json cells[{col}|{kk}].on.B (step {on['step']}, "
                                            f"setting {on['setting']})", value=on["B"])
        else:
            raise ValueError(src)
        out.append(dict(key=kk, job=(jcol, kind, case), over=over, ref=ref))
    return out


def dxkey(kind):
    return {"zpg": "zpg_dx", "apg": "apg_dx"}.get(kind)


def levels(kind, over):
    """{(knob, level): cfg overrides} at the R1 caps; the iteration knob is added after L0 (it depends on L0)."""
    L = {("0", 0): dict(over)}
    for lv in (1, 2):
        L[("y", lv)] = dict(over, **GY[lv])
    dk = dxkey(kind)
    if dk:
        s = over.get(dk, C.PRIM_GRID[dk])
        L[("x", 1)] = dict(over, **{dk: s / 2})
        L[("x", 2)] = dict(over, **{dk: s / 4})
    return L


# ------------------------------------------------------------------------------------------------ jobs
def jid(col, kind, case, over, mult, tree="head"):
    return f"{col}|{kind}|{case}|{json.dumps(over, sort_keys=True)}|m{mult}" + ("" if tree == "head" else f"|{tree}")


def spec(col, kind, case, over, mult, tree="head"):
    return dict(col=col, kind=kind, case=case, over=over, mult=mult, tree=tree)


def run_one(s):
    """One scorecard job: cfg = PRIMARY + overrides; mult 10 = Result 106's R1 caps, 100 = every cap x10 beyond R1,
    0 = the solvers' default caps (the defaults check)."""
    col, kind, case, over, mult = s["col"], s["kind"], s["case"], dict(s["over"]), s["mult"]
    cfg = dict(C.PRIMARY, **over)
    t = time.time()
    r, rec, _ = C.run_job(col, kind, case, cfg, {k: mult for k in LOOPS} if mult else {})
    r = C.jsonable(r)
    out = dict(sec=round(time.time() - t, 1))
    if s.get("tree", "head") != "head" or s.get("defaults"):
        rr = dict(r) if isinstance(r, dict) else r
        if isinstance(rr, dict):
            rr.pop("_sec", None)
        out["sha"] = hashlib.sha256(json.dumps(rr, sort_keys=True).encode()).hexdigest()
        out["error"] = (rr or {}).get("error") if isinstance(rr, dict) else ("no result" if rr is None else None)
        return out
    vals = {}
    if r is not None and "error" not in r:
        vals = {k: [v[0], v[1]] for k, v in SC.values({(kind, case): r}).items()}
    recs = C.merge_records(rec)
    out.update(values=vals, records=[{k: q.get(k) for k in ("loop", "closure", "cap", "n_y", "y1", "dx_frac", "edge",
                                                             "at_cap", "solves", "calls", "steps", "spread_max",
                                                             "n_xi_used")} for q in recs],
               capped=[dict(loop=q["loop"], at_cap=q["at_cap"]) for q in recs if q.get("at_cap")],
               error=(r or {}).get("error") if isinstance(r, dict) else ("no result" if r is None else None))
    return out


def est(s):
    """Rough seconds (order only: shortest first, so that restarts lose the least)."""
    W = {("S-A", "zpg"): 420, ("S-A", "apg"): 300, ("Result 61", "apg"): 40, ("k-w 2006", "sim"): 1500,
         ("Result 61", "sim"): 600, ("k-w 2006", "apg"): 3, ("Principle", "apg"): 1}
    w = W.get((s["col"], s["kind"]), 15 if s["kind"] == "zpg" else 2)
    o = s["over"]
    dk = dxkey(s["kind"])
    if dk:
        w *= 0.02 / o.get(dk, 0.02)
    n = o.get("bl_n") or o.get("sim_n") or o.get("kkh_n") or 0
    w *= {639: 1.3, 1277: 2.5, 2001: 2.0, 4001: 5.0, 2401: 2.0, 4801: 4.0}.get(n, 1.0)
    if s["mult"] == 100:
        w *= 10
    return w


def base_tree():
    """A worktree of main c6506c5 holding this script (the defaults reference); inside CK when checkpointing."""
    root = (CK if os.environ.get("CKPT") == "1" or os.environ.get("RESUME") == "1" else Path(tempfile.gettempdir())) / f"tree_{BASE_SHA}"
    if not (root / "src").is_dir():
        if root.exists():
            shutil.rmtree(root)
        root.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "worktree", "add", "--detach", "-f", str(root), BASE_SHA], cwd=ROOT, check=True,
                       capture_output=True)
    shutil.copy(HERE, root / "validation" / HERE.name)
    return root


class Runner:
    def __init__(self, nproc):
        self.n = nproc
        self.res = {}
        self.use_ck = os.environ.get("CKPT") == "1" or os.environ.get("RESUME") == "1"
        self.fp = fingerprint()
        if self.use_ck:
            CK.mkdir(exist_ok=True)
            self.dir = CK
            if os.environ.get("RESUME") == "1":
                for f in CK.glob("*.json"):
                    d_ = json.loads(f.read_text())
                    if d_.get("fp") == self.fp or d_.get("tree") == "base":
                        self.res[d_["id"]] = d_
                print(f"resumed from {CK.name}: {len(self.res)} jobs", file=sys.stderr)
        else:
            self.dir = Path(tempfile.mkdtemp(prefix="r116_"))
        self.tree = None

    def _path(self, i):
        return self.dir / (hashlib.sha1(i.encode()).hexdigest()[:16] + ".json")

    def stop_all(self, specs):
        for i, s in specs.items():
            if i not in self.res:
                d_ = dict(id=i, fp=self.fp, tree=s.get("tree", "head"), sec=0, values={}, records=[], capped=[],
                          error="NOT TESTED: session budget (14 h, §F)", sha=None)
                self.res[i] = d_
                self._path(i).write_text(json.dumps(d_))

    def run(self, specs):
        todo = sorted(((i, s) for i, s in specs.items() if i not in self.res), key=lambda q: (est(q[1]), q[0]))
        running = {}
        while todo or running:
            while todo and len(running) < self.n:
                i, s = todo.pop(0)
                el = self._path(i).with_suffix(".elapsed")
                used = float(el.read_text() or 0) if el.exists() else 0.0
                out = self._path(i).with_suffix(".out")
                script = HERE
                if s.get("tree", "head") == "base":
                    self.tree = self.tree or base_tree()
                    script = self.tree / "validation" / HERE.name
                p = subprocess.Popen([sys.executable, str(script), "--job", json.dumps(s), "--out", str(out)],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=str(script.parents[1]))
                running[i] = [p, time.time(), used, out, el, time.time()]
            time.sleep(1.0)
            for i, (p, t0, used, out, el, tw) in list(running.items()):
                now = used + time.time() - t0
                if p.poll() is not None:
                    d_ = json.loads(out.read_text()) if out.exists() else dict(values={}, records=[], capped=[],
                                                                                 error="job died", sec=0)
                elif now > BUDGET:
                    p.kill()
                    d_ = dict(values={}, records=[], capped=[], sha=None,
                              error="NOT TESTED: over 8 h of cumulative wall time (§F)", sec=round(now))
                else:
                    if time.time() - tw > 30:
                        el.write_text(str(now))
                        running[i][5] = time.time()
                    continue
                d_.update(id=i, fp=self.fp, tree=specs[i].get("tree", "head"), cum_sec=round(now, 1))
                self.res[i] = d_
                self._path(i).write_text(json.dumps(d_))
                for f_ in (out, el):
                    if f_.exists():
                        f_.unlink()
                del running[i]
                print(f"done {i} {d_['sec']} s ({len(self.res)} jobs)", file=sys.stderr, flush=True)


def fingerprint():
    """Code fingerprint of a finished job: the solver package and the job runner it calls (not the report code)."""
    h = hashlib.sha256()
    for p in sorted((ROOT / "src" / "turbmom").rglob("*.py")) + [V / "turbmom_r106_common.py"]:
        h.update(p.read_bytes())
    return h.hexdigest()[:16]


# ------------------------------------------------------------------------------------------------ KNOB check
def knob_bad(col, kind, over, mult, recs):
    """(loop, field, configured, solver) that differ, as Result 106's knob check with this level's settings."""
    path = SC.resolve(C.COLS[col])["path"]
    g = dict(C.PRIM_GRID)
    for k_, v_ in over.items():
        if k_ in g:
            g[k_] = v_
    g["par_n"] = g["par_n_path"].get(path)
    bad = []
    for r in recs:
        lp = r["loop"]
        key = (lp, r.get("closure")) if lp == "sigma.similarity" else lp
        if key in C.R1_CAPS:
            ce = C.R1_CAPS[key] // 10 * (mult if mult else 1)
            if r["cap"] != ce:
                bad.append((lp, "cap", ce, r["cap"]))
        exp, got_n = {}, None
        if lp in ("rans1d.solve", "komega.solve", "sa.solve") or (lp == "sigma.parallel" and kind == "parallel"):
            exp = dict(n=g["par_n"], y1=g["par_yp1"]); got_n = r["n_y"] - 1
        elif lp in ("sigma.parallel", "sigma.parallel_komega") and kind == "kkh":
            exp = dict(n=g["kkh_n"]); got_n = r["n_y"]
        elif lp in ("sigma.march", "bl.march") and kind in ("zpg", "apg"):
            exp = dict(n=g["bl_n"], y1=C.GRID_Y1, dx=g[dxkey(kind)])
            if lp == "bl.march" and path == "r52":
                exp["edge"] = g["bl_edge"]
            got_n = r["n_y"]
        elif lp == "klbl.march":
            exp = dict(n=g["klbl_n"], y1=C.GRID_Y1, dx=g["zpg_dx"]); got_n = r["n_y"]
        elif lp in ("klwidth.solve", "cpflow.solve"):
            exp = dict(n=g["kl_n"]); got_n = r["n_y"]
        elif lp == "sigma.similarity":
            exp = dict(n=g["kl_sim_n"] if r.get("closure") == "kl" else g["sim_n"]); got_n = r["n_y"]
        for f_, e in exp.items():
            if f_ == "n" and got_n != e:
                bad.append((lp, "n", e, got_n))
            elif f_ == "y1" and (r.get("y1") is None or abs(r["y1"] - e) > 1e-12 * e):
                bad.append((lp, "first cell", e, r.get("y1")))
            elif f_ == "dx" and r.get("dx_frac") != e:
                bad.append((lp, "dx_frac", e, r.get("dx_frac")))
            elif f_ == "edge" and r.get("edge") != e:
                bad.append((lp, "edge", e, r.get("edge")))
    return bad


# ------------------------------------------------------------------------------------------------ plan
class Plan:
    def __init__(self, res):
        self.res, self.missing = res, {}

    def get(self, col, kind, case, over, mult, tree="head", defaults=False):
        i = jid(col, kind, case, over, mult, tree)
        if i in self.res:
            return self.res[i]
        s = spec(col, kind, case, over, mult, tree)
        if defaults:
            s["defaults"] = True
        self.missing[i] = s
        return None


def val(r, k):
    if r is None or k not in r.get("values", {}):
        return None
    v = r["values"][k][0]
    return v if (v is not None and math.isfinite(v)) else None


def groups(cand, ver, r113, r115):
    """Distinct (job, base) -> member keys, and each candidate's members."""
    G, members = {}, {}
    for c in cand:
        if (c["column"], c["key"]) in DECLARED_NT:
            continue
        ms = base_of(c, ver, r113, r115)
        members[(c["column"], c["key"])] = ms
        for m in ms:
            gk = (m["job"], json.dumps(m["over"], sort_keys=True))
            G.setdefault(gk, set()).add(m["key"])
    return G, members


def solve_groups(P, G):
    """Every level of every group; None entries while jobs are missing.  {gk: {(knob, lv): job result}}."""
    out = {}
    for gk in G:
        (col, kind, case), ov = gk
        over = json.loads(ov)
        L = levels(kind, over)
        runs = {kl: P.get(col, kind, case, o, 10) for kl, o in L.items()}
        r0 = runs[("0", 0)]
        if r0 is not None and any(q["loop"] in LOOPS and q["at_cap"] for q in r0.get("capped", [])):
            runs[("it", 1)] = P.get(col, kind, case, over, 100)
            L[("it", 1)] = over
        out[gk] = dict(runs=runs, L=L)
    return out


def defaults_jobs(P, G):
    """§E: every job of the candidate set with every option off (PRIMARY, default caps), at c6506c5 and here."""
    J = set()
    for (col, kind, case), ov in G:
        over = json.loads(ov)
        st = {"kw_free": over["kw_free"]} if "kw_free" in over else {}
        J.add((col, kind, case, json.dumps(st, sort_keys=True)))
        if st:
            J.add((col, kind, case, "{}"))
    J.add(("Result 61", "sim", "round_jet", "{}"))               # the declared NOT TESTED candidates' jobs
    J.add(("Result 61", "sim", "plane_jet", "{}"))
    out = {}
    for j in sorted(J):
        col, kind, case, st = j
        a = P.get(col, kind, case, json.loads(st), 0, "base", defaults=True)
        b = P.get(col, kind, case, json.loads(st), 0, "head", defaults=True)
        out[j] = (a, b)
    return out


# ------------------------------------------------------------------------------------------------ estimate (§C)
def knob_estimate(v0, v1, v2):
    """§C with GC C3: (case, p, c, U)."""
    e1, e2 = v1 - v0, v2 - v1
    tiny = 4 * sys.float_info.epsilon * max(1.0, abs(v0))
    if abs(e1) <= tiny and abs(e2) <= tiny:
        return dict(case="no effect", e1=e1, e2=e2, p=None, c=0.0, U=0.0)
    if e2 == 0:
        return dict(case="e2 = 0 (C3)", e1=e1, e2=e2, p=None, c=0.0, U=FS3 * abs(e1))
    if e1 * e2 > 0 and abs(e2) < abs(e1):
        p_raw = math.log(abs(e1 / e2)) / math.log(R)
        p = min(max(p_raw, P_CLIP[0]), P_CLIP[1])
        c = e2 / (R ** p - 1)
        return dict(case="monotone", e1=e1, e2=e2, p=p, p_raw=p_raw, c=c, U=FS * abs(c))
    why = "oscillating" if e1 * e2 < 0 else "diverging"
    return dict(case=why, e1=e1, e2=e2, p=None, c=0.0, U=FS3 * max(abs(e1), abs(e2)))


def member_estimate(m, S):
    """One member key on its group's sequences: dict with V0, knobs, V*, U, status."""
    k = m["key"]
    gk = (m["job"], json.dumps(m["over"], sort_keys=True))
    g = S[gk]
    runs, L = g["runs"], g["L"]
    col, kind, case = m["job"]
    o = dict(key=k, job="|".join(map(str, m["job"])), base=m["over"], l0_ref=m["ref"], knobs={}, nt=[])
    r0 = runs[("0", 0)]
    V0 = val(r0, k)
    o["V0"] = V0
    for kl, r in runs.items():
        if r is None or (r.get("error") and not r.get("values")):
            o["nt"].append(f"{kl[0]}L{kl[1]}: {(r or {}).get('error', 'missing')}")
            continue
        mult = 100 if kl[0] == "it" else 10
        for b in knob_bad(col, kind, L[kl], mult, r.get("records", [])):
            o["nt"].append(f"KNOB {kl[0]}L{kl[1]} {b[0]} {b[1]}: configured {b[2]}, solver {b[3]}")
    if V0 is None:
        o["nt"].append("L0: no value")
        return o
    ref = m["ref"]["value"]
    o["repro"] = (V0 - ref) / abs(ref) if ref else V0 - ref
    if abs(V0 - ref) > TOL_REPRO * abs(ref):
        o["nt"].append(f"reproduction: L0 {V0!r} against {ref!r}")
    Vstar, U2 = V0, 0.0
    for kn in ("y", "x"):
        if (kn, 1) not in runs:
            continue
        v1, v2 = val(runs[(kn, 1)], k), val(runs[(kn, 2)], k)
        if v1 is None or v2 is None:
            o["nt"].append(f"{kn}: no value at L1/L2")
            continue
        q = knob_estimate(V0, v1, v2)
        q.update(V1=v1, V2=v2, r21=R, r32=R)
        if v2 == v1 and v1 != V0:
            o["nt"].append(f"KNOB {kn}: L2 bit-identical to L1 where L1 differs from L0")
        o["knobs"][kn] = q
        Vstar += v2 - V0 + q["c"]
        U2 += q["U"] ** 2
    if ("it", 1) in runs:
        vi = val(runs[("it", 1)], k)
        if vi is None:
            o["nt"].append("iteration: no value")
        else:
            o["V_it"] = vi
            o["U_it"] = abs(vi - V0)
            U2 += o["U_it"] ** 2
    o["Vstar"], o["U"] = Vstar, math.sqrt(U2)
    return o


def decide(col, c, members):
    """Cell decision (§D, GC C4-C6, GC2 G2/G4)."""
    k = c["key"]
    tags = [t for t in c["tags"].split(",") if t]
    kept = [t for t in tags if t in KEPT]
    out = dict(column=col, key=k, family=c["family"], V=c["value"], old_pass=bool(c["passes"]), src=c["src"],
               tags=tags, kept=kept, band=list(BAND[k]))
    if (col, k) in DECLARED_NT:
        out.update(status="NOT TESTED", why=["declared in advance (GC C6: unify.symmetric nxi/max_step, no L2 setting)"],
                   members=[])
    else:
        ms = [member_estimate(m, members) for m in members_of[(col, k)]]
        out["members"] = ms
        nt = [f"{m['key']}: {w}" for m in ms for w in m["nt"]]
        if nt:
            out.update(status="NOT TESTED", why=nt)
        else:
            if len(ms) == 1:
                vs = ms[0]["Vstar"]
                u = ms[0]["U"] / (100 + vs) if is_err(k) else ms[0]["U"] / abs(vs)
            else:                                               # GC C6 ratio rule
                a, b = ms
                vs = a["Vstar"] / b["Vstar"]
                u = math.sqrt((a["U"] / abs(a["Vstar"])) ** 2 + (b["U"] / abs(b["Vstar"])) ** 2)
            m_ = min(abs(d(vs, e, k)) for e in edges(k))
            ins = inside(vs, k)
            st = "UNDECIDED" if m_ <= u else ("DECIDED IN" if ins else "DECIDED OUT")
            out.update(status=st, Vstar=vs, u=u, m=m_, inside=ins, why=[])
    st = out["status"]
    if kept:
        lo = hi = False
    elif st == "DECIDED IN":
        lo = hi = True
    elif st == "DECIDED OUT":
        lo = hi = False
    elif st == "UNDECIDED":
        lo, hi = False, True
    else:                                                       # NOT TESTED: GC C4; GC2 G4 for GRID/CAP tagged cells
        lo = False
        hi = inside(c["value"], k) if any(t in LAPSE for t in tags) else True
    out.update(lo=lo, hi=hi)
    return out


members_of = {}


# ------------------------------------------------------------------------------------------------ report
def g6(x):
    return "-" if x is None else f"{x:+.6g}"


def pc(x):
    return "-" if x is None else f"{100 * x:.3f}%"


def report(R_, cand, ver, r113, r115, nfam, S, D):
    js = dict(cells={}, columns={}, defaults={})
    print("0. Defaults check (§E): every job of the candidate set with every option off (PRIMARY, the solvers' default caps), "
          f"main {BASE_SHA} against this commit, sha256 of the raw result")
    diff, err = [], []
    for j, (a, b) in sorted(D.items()):
        same = a is not None and b is not None and a.get("sha") == b.get("sha") and a.get("sha") is not None
        if not same:
            diff.append("|".join(map(str, j)))
        if (a or {}).get("error") or (b or {}).get("error"):
            err.append("|".join(map(str, j)))
        js["defaults"]["|".join(map(str, j))] = dict(base=(a or {}).get("sha"), head=(b or {}).get("sha"), same=same)
    print(f"   jobs: {len(D)}; with an error in either tree: {len(err)}" + ("" if not err else " (" + ", ".join(err) + ")"))
    print(f"   jobs that differ: {len(diff)}" + ("" if not diff else " (" + ", ".join(diff) + ")"))
    stop = bool(diff)
    print("   verdict: " + ("NOT IDENTICAL" if stop else "BIT-IDENTICAL"))
    print()
    if stop:
        print("VERDICT 1. Result 116 stopped: the option-off comparison is not bit-identical "
              f"({', '.join(diff)}). No cell is re-read.")
        js["verdict"] = "1"
        return js
    print("1. Per candidate: base and reproduction (GC C1), levels per knob (y: GC C6 grids; x: base step / 2 / 4; "
          "it: R1 caps x10), estimate (§C, GC C3). Values as the row (error rows: % error)")
    print("| Column | cell | member | l0_ref (source) | V0 | repro | knob | V1 | V2 | e1 | e2 | case | p | c_k | U_k |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    cells = [c for c in cand]
    for c in cells:
        o = cellres[(c["column"], c["key"])]
        for m in o["members"]:
            head = f"| {c['column']} | {c['key']} | {m['key']} | {m['l0_ref']['value']:+.9g} ({m['l0_ref']['source']}) | {g6(m.get('V0'))} | " \
                   f"{'-' if m.get('repro') is None else f'{m['repro']:.1e}'} |"
            for kn, q in m["knobs"].items():
                print(f"{head} {kn} | {g6(q['V1'])} | {g6(q['V2'])} | {g6(q['e1'])} | {g6(q['e2'])} | {q['case']} | "
                      f"{'-' if q['p'] is None else f'{q['p']:.3f}'} | {g6(q['c'])} | {q['U']:.4g} |")
            if "U_it" in m:
                print(f"{head} it | {g6(m['V_it'])} | - | - | - | caps x10 | - | - | {m['U_it']:.4g} |")
            if not m["knobs"] and "U_it" not in m:
                print(f"{head} - | - | - | - | - | - | - | - | - |")
    print()
    print("2. Per candidate: estimate V*, U, u (Result 106 distance at V*), m (distance to the nearest edge), decision (§D)")
    print("| Column | family | cell | band | V (current) | old mark | V* | U | u | m | decision | kept tag | mark lo / hi | note |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for col in COLORDER:
        for c in cells:
            if c["column"] != col:
                continue
            o = cellres[(col, c["key"])]
            U = o["members"][0]["U"] if (len(o.get("members", [])) == 1 and "U" in o["members"][0]) else None
            note = "; ".join(o["why"]) if o["status"] == "NOT TESTED" else ""
            print(f"| {col} | {o['family']} | {o['key']} | [{o['band'][0]}, {o['band'][1]}] | {g6(o['V'])} | "
                  f"{'pass' if o['old_pass'] else 'fail'} | {g6(o.get('Vstar'))} | {'-' if U is None else f'{U:.4g}'} | "
                  f"{pc(o.get('u'))} | {pc(o.get('m'))} | {o['status']} | {','.join(o['kept']) or '-'} | "
                  f"{'pass' if o['lo'] else 'fail'} / {'pass' if o['hi'] else 'fail'} | {note} |")
            js["cells"][f"{col}|{o['key']}"] = o
    print()
    print("3. Per column and family: candidates, decisions, counts and scores (score = mean over wall, bl, free, sep of "
          "passes / benchmark rows; GC C5); current reading -> P^lo (scored marks) and P^hi (UNDECIDED and NOT TESTED as passes; GC C4, GC2 G4)")
    print("| Column | candidates | DECIDED IN | DECIDED OUT | UNDECIDED | NOT TESTED | kept-tag fail | counts current (wall/bl/free/sep) | lo | hi | score current | P^lo | P^hi |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    tot = lambda q: sum(q[f_] / nfam[f_] for f_ in nfam) / len(nfam)
    for col in COLORDER:
        src = r115["scores"][col] if col in r115["scores"] else r113["scores"][col]
        cur = dict(src["new"])
        assert abs(tot(cur) - src["new_total"]) < 1e-12, col
        lo, hi = dict(cur), dict(cur)
        os_ = [cellres[(c["column"], c["key"])] for c in cells if c["column"] == col]
        for o in os_:
            lo[o["family"]] += int(o["lo"]) - int(o["old_pass"])
            hi[o["family"]] += int(o["hi"]) - int(o["old_pass"])
        cnt = {s: [o["key"] for o in os_ if o["status"] == s] for s in ("DECIDED IN", "DECIDED OUT", "UNDECIDED", "NOT TESTED")}
        kept = [o["key"] for o in os_ if o["kept"]]
        q = dict(n=len(os_), counts=cnt, kept=kept, current=cur, lo=lo, hi=hi, total_current=tot(cur),
                 P_lo=tot(lo), P_hi=tot(hi), eligible=col in ELIGIBLE)
        js["columns"][col] = q
        f4 = lambda x: f"{x['wall']}/{x['bl']}/{x['free']}/{x['sep']}"
        print(f"| {col} | {len(os_)} | {len(cnt['DECIDED IN'])} | {len(cnt['DECIDED OUT'])} | {len(cnt['UNDECIDED'])} | "
              f"{len(cnt['NOT TESTED'])} | {len(kept)} | {f4(cur)} | {f4(lo)} | {f4(hi)} | {100 * tot(cur):.2f}% | "
              f"{100 * q['P_lo']:.2f}% | {100 * q['P_hi']:.2f}% |")
    print()
    jl = sorted(i for i, r in R_.items() if r.get("error"))
    print(f"   jobs: {len(R_)}; with an error or NOT TESTED: {len(jl)}" + ("" if not jl else ": " + "; ".join(f"{i} ({R_[i]['error'][:70]})" for i in jl)))
    print()
    verdicts(js)
    return js


def br(q):
    return f"{100 * q['P_lo']:.2f}%-{100 * q['P_hi']:.2f}%"


def verdicts(js):
    Q = js["columns"]
    el = [c for c in ELIGIBLE]
    lead = max(el, key=lambda c: (Q[c]["P_lo"], -el.index(c)))
    others = [c for c in el if c != lead]
    nxt = max(others, key=lambda c: Q[c]["P_hi"])
    print("4. Verdict (§G as restated by GC C5 and GC2 G3; frozen texts)")
    und = [f"{c}|{k}" for c in COLORDER for k in Q[c]["counts"]["UNDECIDED"]]
    if all(Q[lead]["P_lo"] > Q[c]["P_hi"] for c in others):
        v = (f"With every band-edge cell decided to within its discretisation uncertainty, {lead} reads highest: "
             f"{100 * Q[lead]['P_lo']:.2f}% against at most {100 * Q[nxt]['P_hi']:.2f}% for {nxt}. {len(und)} cells remain "
             f"UNDECIDED ({', '.join(und) or 'none'}) and do not change the order.")
        js["verdict"] = "2"
    else:
        ov = [lead] + [c for c in others if Q[c]["P_hi"] >= Q[lead]["P_lo"]]
        carry = [(c, k) for c in ov for k in Q[c]["counts"]["UNDECIDED"] + Q[c]["counts"]["NOT TESTED"]
                 if not js["cells"][f"{c}|{k}"]["kept"]]
        us = [js["cells"][f"{c}|{k}"].get("u") for c, k in carry]
        us = [x for x in us if x is not None]
        v = (f"The order of {', '.join(ov)} is not decided by numerics at this resolution: brackets "
             f"{', '.join(f'{c}: {br(Q[c])}' for c in ov)}. The UNDECIDED cells that carry the overlap are "
             f"{', '.join(f'{c}|{k}' for c, k in carry) or 'none'}; their u ranges "
             f"{(f'{100 * min(us):.3f}%-{100 * max(us):.3f}%') if us else '-'}. Distinguishing them needs a finer sequence than L2, "
             f"or a measurement-spread criterion (judge R115 finding 5), which this result does not supply.")
        js["verdict"] = "3"
    print("   " + v)
    pos = {}
    for rc in REFERENCE:
        if Q[rc]["P_lo"] > Q[lead]["P_hi"]:
            pos[rc] = "above"
        elif Q[rc]["P_hi"] < Q[lead]["P_lo"]:
            pos[rc] = "below"
        else:
            pos[rc] = "not separated"
    ref = (f"Reference columns: k-ω 2006 {br(Q['k-w 2006'])}, S-A {br(Q['S-A'])}; against the eligible leader {lead} "
           f"{br(Q[lead])}, k-ω 2006 is {pos['k-w 2006']} and S-A is {pos['S-A']}")
    print("   " + ref)
    js["verdict_text"], js["reference_text"], js["leader"] = v, ref, lead
    print()
    print("   Per column (verdict 4):")
    for c in COLORDER:
        q = Q[c]
        n = q["counts"]
        line = (f"{c}: {len(n['DECIDED IN'])} of {q['n']} candidates DECIDED IN, {len(n['DECIDED OUT'])} DECIDED OUT, "
                f"{len(n['UNDECIDED'])} UNDECIDED, {len(n['NOT TESTED'])} NOT TESTED, {len(q['kept'])} failing on a kept tag; "
                f"score {100 * q['total_current']:.2f}% → {100 * q['P_lo']:.2f}% (upper {100 * q['P_hi']:.2f}%).")
        print("   " + line)
        q["verdict4"] = line
    nts = [(c, k) for c in COLORDER for k in Q[c]["counts"]["NOT TESTED"]]
    if nts:
        why = {}
        for c, k in nts:
            w = js["cells"][f"{c}|{k}"]["why"]
            r_ = ("declared in advance" if any("declared" in x for x in w) else "KNOB" if any("KNOB" in x for x in w)
                  else "reproduction" if any("reproduction" in x for x in w) else "budget" if any("8 h" in x or "session" in x for x in w)
                  else "error")
            why.setdefault(r_, []).append(f"{c}|{k}")
        v5 = "; ".join(f"{', '.join(v_)} NOT TESTED ({r_})" for r_, v_ in why.items())
        v5 += ("; each counts as a pass at the high end and a fail at the low end of its column's bracket (GC C4), as an "
               "UNDECIDED cell does; kept-tag cells fail at both ends.")
        print()
        print("   Verdict 5: " + v5)
        js["verdict5"] = v5


cellres = {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--job")
    ap.add_argument("--out")
    ap.add_argument("--session-stop", action="store_true")
    a = ap.parse_args()
    if a.job:
        Path(a.out).write_text(json.dumps(run_one(json.loads(a.job))))
        return
    cand, ver, r113, r115, nfam = inputs()
    print("Result 116: band-edge cells decided by a discretisation-uncertainty re-read (three-level sequences, Celik et al. 2008)")
    print("frozen: reports/turbmom_results/R116.md at a4e1b6f (§A-§I + GC C1-C6 + GC2 G1-G4; GC2 prevails)")
    print(f"candidates: {len(cand)} (validation/turbmom_r116_candidates.json); declared NOT TESTED in advance: "
          + ", ".join(f"{c}|{k}" for c, k in sorted(DECLARED_NT)))
    print("levels: y " + "; ".join(f"L{lv} {json.dumps(GY[lv], sort_keys=True)}" for lv in (0, 1, 2))
          + "; x base step, /2, /4; it: R1 caps x10 (every R1 loop x100 of the solver default), run when L0 ended any solve or step at its R1 cap")
    print(f"refinement ratios (every y parameter, (n_fine - 1)/(n_coarse - 1); every step): {sorted(R_Y)}; p clipped to {list(P_CLIP)}; "
          f"safety factors {FS} (monotone), {FS3} (otherwise); reproduction tolerance {TOL_REPRO:g} relative")
    print()
    G, M = groups(cand, ver, r113, r115)
    members_of.update(M)
    R_ = Runner(a.jobs)
    while True:
        P = Plan(R_.res)
        S = solve_groups(P, G)
        D = defaults_jobs(P, G)
        if not P.missing:
            break
        if a.session_stop:
            R_.stop_all(P.missing)
            continue
        R_.run(P.missing)
    for c in cand:
        cellres[(c["column"], c["key"])] = decide(c["column"], c, S)
    js = report(R_.res, cand, ver, r113, r115, nfam, S, D)
    js["jobs"] = {i: {k: r.get(k) for k in ("sec", "cum_sec", "values", "capped", "error", "sha", "tree")} for i, r in R_.res.items()}
    HERE.with_suffix(".json").write_text(json.dumps(C.jsonable(js), indent=1, sort_keys=True, default=str))


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    main()
