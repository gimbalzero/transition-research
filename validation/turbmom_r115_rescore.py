"""Result 115: the APG inflow clipped to Bobke's U_e above the LES (F8, scorecard option apg_clip), and Result 106's
step and grid tests repeated at that setting on all 25 APG cells of every audited column; re-read under Result 113's
convention.

Frozen design: reports/turbmom_results/R115.md at 8f9d918 (§A-§H, as amended by §GC and §GC2; §GC2 prevails).  This
script
  0. logs, per case, the nodes the clip changes (y < delta99, delta99 <= y < 1.3 delta99, y >= 1.3 delta99), the
     largest change and sigma, l, nu_t there (GC8);
  1. runs the implementation check: F8 at apg_dx 0.02 and 0.01 on b1n and m18n, the Principle and S-A, at the
     solvers' default caps (as D68 ran), against the D68 clipped rows to two decimals; a mismatch stops the script
     before any cell is read (§F outcome 1);
  2. per column, case and (k-omega) free-stream setting, with F8 on: the F1 sequence apg_dx 0.01, 0.005, 0.0025
     (GC2 C1), B' per cell, R2x' (B''s step halved), R2y' (bl_n 639), R2xy' (where |d_y| + |d_x| > 1%), CAP (with
     the default-cap run at B'), NODE (Result 61), FREE (k-omega; S-A logged only, GC7); with F8 off: the same step
     and grid tests only (the control, GC3/GC2 C4);
  3. labels the 100 APG cells, forms d_F8 = d(Vf'_on, Vf'_off), decides outcome 4 / #84 per column (GC2 C4/C5) and
     prints the APG passes and scores per column (Result 113 reading -> Result 115 reading).
Each solver run is one job (a subprocess of this script, `--job SPEC`) at Result 106's R1 caps, checkpointed as json
under validation/turbmom_r115_rescore.ckpt/ when CKPT=1 (tools/run_resumable.sh) and reloaded with RESUME=1; a job
that exceeds 3 h of cumulative wall time across resumes is stopped and its cells are NOT TESTED.  Without CKPT/RESUME
everything is recomputed in a temporary directory (tools/verify_logs.py).

    python validation/turbmom_r115_rescore.py [--jobs 4]   -> .log (stdout), .json
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import turbmom_r106_common as C  # noqa: E402

SC, V, ROOT = C.SC, C.V, C.ROOT
CK = HERE.with_suffix(".ckpt")
BUDGET = 3 * 3600.0
MULT = dict(C.R1_MULT)
APG = ("b1n", "b2n", "m13n", "m16n", "m18n")
XS = (600, 1500, 1800, 2100, 2300)
COLS = ("Principle", "k-w 2006", "S-A", "Result 61")
TOL = 0.02
REFUTE = 0.04                                                   # GC2 C4: the two sides' 2% tolerances added
SEQ = (0.01, 0.005, 0.0025, 0.00125)                            # GC2 C1: dx/2, dx/4, dx/8; dx/16 only as R2x'
F4 = dict(kw_free=dict(kinf=1e-12, nutinf_rel=1.0))             # Result 113 F4 setting of k-omega
FREE_TEST = {"F4": dict(kw_free=dict(kinf=1e-14, nutinf_rel=1.0)),   # GC2 C2
             "default": dict(kw_free=dict(nutinf_rel=0.1)),          # R113.md:189-190 (omega_inf x0.01)
             "S-A": dict(sa_nu_inf=0.03)}                            # logged only (GC7)
CLIP = dict(apg_clip=True)
VERDICT = json.loads((V / "turbmom_r106_verdict.json").read_text())["cells"]
R113 = json.loads((V / "turbmom_r113_rescore.json").read_text())
BENCH = json.loads((ROOT / "reports/turbmom_ops/progress_benchmark.json").read_text())
NFAM = {f["key"]: sum(f["rows"].values()) for f in BENCH["families"]}
BASELINE = {"Principle": 6, "k-w 2006": 1, "S-A": 12, "Result 61": 0}   # GC2 (from the JSON; checked below)


def key(case, x):
    return f"apg:{case}:{x}"


# ------------------------------------------------------------------------------------------------ Result 113 reading
def r113_cell(col, k):
    """Result 113's value, tags, pass and source of one APG cell (touched by R113 -> its reading; else R106/R109)."""
    t = R113["touched"].get(f"{col}|{k}")
    c = VERDICT[col][k]
    if t is not None:
        return dict(value=t["value"], tags=list(t["tags"]), passed=bool((not t["tags"]) and -5 <= t["value"] <= 5),
                    src=t["src"], label=("CONVERGED" if not t["tags"] else "NOT CONVERGED"))
    return dict(value=c["Vf"], tags=list(c["tags"]), passed=bool(c["label"] == "CONVERGED" and c["new_pass"]),
                src="R106", label=c["label"])


def setting_of(col, k):
    """GC1/GC2 C3: each k-omega cell at the free-stream setting under which Result 113 scored it."""
    if col != "k-w 2006":
        return "default"
    t = R113["touched"].get(f"{col}|{k}")
    return "F4" if (t is not None and t["src"] == "F4") else "default"


def groups():
    """(col, case, setting) -> keys: one march per setting (GC1)."""
    G = {}
    for col in COLS:
        for case in APG:
            for x in XS:
                k = key(case, x)
                G.setdefault((col, case, setting_of(col, k)), []).append(k)
    return G


# ------------------------------------------------------------------------------------------------ jobs
def jid(col, case, over):
    return f"{col}|apg|{case}|{json.dumps(over, sort_keys=True)}"


def run_one(spec):
    """One APG scorecard job with cfg overrides, at the R1 caps (or the default caps with _r0)."""
    col, case, over = spec["col"], spec["case"], dict(spec["over"])
    r0 = over.pop("_r0", False)
    cfg = dict(C.PRIMARY, **over)
    t = time.time()
    r, rec, _ = C.run_job(col, "apg", case, cfg, {} if r0 else MULT)
    r = C.jsonable(r)
    vals = {}
    if r is not None and "error" not in r:
        vals = {k: [v[0], v[1]] for k, v in SC.values({("apg", case): r}).items()}
    capped = [dict(loop=q["loop"], at_cap=q["at_cap"], solves=q["solves"], spread_max=q.get("spread_max", 0.0))
              for q in rec if q.get("at_cap")]
    steps = [dict(loop=q["loop"], steps=q.get("steps"), dx_frac=q.get("dx_frac"), n_y=q.get("n_y")) for q in rec]
    keep = {k: r[k] for k in ("error",) if r and k in r}
    return dict(values=vals, capped=capped, steps=steps, extra=keep, sec=round(time.time() - t, 1))


def cost(spec):
    """Rough run-time order (longest first): option-off bl.march marches sit on the floor step."""
    o = spec["over"]
    dx = o.get("apg_dx", 0.02)
    slow = spec["col"] in ("S-A", "Result 61") and not o.get("apg_clip")
    return -(1.0 / dx) * (20.0 if slow else 1.0) * (2.0 if o.get("bl_n") else 1.0)


class Runner:
    def __init__(self, nproc):
        self.n = nproc
        self.res = {}
        self.use_ck = os.environ.get("CKPT") == "1" or os.environ.get("RESUME") == "1"
        if self.use_ck:
            CK.mkdir(exist_ok=True)
            self.dir = CK
            if os.environ.get("RESUME") == "1":
                for f in CK.glob("*.json"):
                    d_ = json.loads(f.read_text())
                    self.res[d_["id"]] = d_
                print(f"resumed from {CK.name}: {len(self.res)} jobs", file=sys.stderr)
        else:
            self.dir = Path(tempfile.mkdtemp(prefix="r115_"))     # a fresh run never touches the checkpoint directory

    def _path(self, i):
        return self.dir / (hashlib.sha1(i.encode()).hexdigest()[:16] + ".json")

    def run(self, specs):
        todo = sorted(((i, s) for i, s in specs.items() if i not in self.res), key=lambda q: (cost(q[1]), q[0]))
        running = {}
        while todo or running:
            while todo and len(running) < self.n:
                i, s = todo.pop(0)
                el = self._path(i).with_suffix(".elapsed")
                used = float(el.read_text() or 0) if el.exists() else 0.0
                out = self._path(i).with_suffix(".out")
                p = subprocess.Popen([sys.executable, str(HERE), "--job", json.dumps(dict(s, id=i)), "--out", str(out)],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                running[i] = [p, time.time(), used, out, el, time.time()]
            time.sleep(1.0)
            for i, (p, t0, used, out, el, tw) in list(running.items()):
                now = used + time.time() - t0
                if p.poll() is not None:
                    d_ = json.loads(out.read_text()) if out.exists() else dict(values={}, capped=[], steps=[],
                                                                                 extra=dict(error="job died"), sec=0)
                    d_["id"] = i
                elif now > BUDGET:
                    p.kill()
                    d_ = dict(id=i, values={}, capped=[], steps=[],
                              extra=dict(error="NOT TESTED: over 3 h of cumulative wall time"), sec=round(now))
                else:
                    if time.time() - tw > 30:
                        el.write_text(str(now))
                        running[i][5] = time.time()
                    continue
                self.res[i] = d_
                self._path(i).write_text(json.dumps(d_))
                for f_ in (out, el):
                    if f_.exists():
                        f_.unlink()
                del running[i]
                print(f"done {i} {d_['sec']} s ({len(self.res)} jobs)", file=sys.stderr, flush=True)


class Plan:
    def __init__(self, res):
        self.res, self.missing = res, {}

    def get(self, col, case, **over):
        i = jid(col, case, over)
        if i in self.res:
            return self.res[i]
        self.missing[i] = dict(col=col, case=case, over=over)
        return None


# ------------------------------------------------------------------------------------------------ helpers
def d(a, b):
    """Result 106's distance on error rows (values in percent): (1 + a)/(1 + b) - 1."""
    if a is None or b is None:
        return None
    return (1 + a / 100) / (1 + b / 100) - 1


def val(r, k):
    if r is None or k not in r["values"]:
        return None
    v = r["values"][k][0]
    return v if (v is not None and np.isfinite(v)) else None


def err_of(r):
    return None if r is None else r["extra"].get("error")


def audit(P, col, case, base, keys, cap):
    """F1 sequence and Result 106's refinements at each cell's B' (GC2 C1, GC4).  base: cfg overrides of the side
    (setting, F8).  Returns {key: cell dict} or None while jobs are missing."""
    S = [P.get(col, case, **dict(base, apg_dx=s)) for s in SEQ[:2]]
    if any(x is None for x in S):
        return None
    out = {}
    need3 = False
    for k in keys:
        v = [val(x, k) for x in S]
        if None in v:                                           # an errored or budget-stopped run: not tested
            out[k] = dict(seq={f"{SEQ[0]:g}": v[0], f"{SEQ[1]:g}": v[1]}, ib=-2, tags=[],
                          why="; ".join(e for e in map(err_of, S) if e))
            continue
        ib = 1 if abs(d(v[1], v[0])) <= TOL else None
        need3 |= ib is None
        out[k] = dict(seq={f"{SEQ[0]:g}": v[0], f"{SEQ[1]:g}": v[1]}, ib=ib, tags=[])
    if need3:
        s3 = P.get(col, case, **dict(base, apg_dx=SEQ[2]))
        if s3 is None:
            return None
        for k, o in out.items():
            if o["ib"] is None:
                v2, v3 = o["seq"][f"{SEQ[1]:g}"], val(s3, k)
                o["seq"][f"{SEQ[2]:g}"] = v3
                if v3 is None:
                    o["ib"], o["why"] = -2, err_of(s3) or "no value"
                else:
                    o["ib"] = 2 if abs(d(v3, v2)) <= TOL else -1
    pending = False
    for ib in (1, 2):
        ks = [k for k, o in out.items() if o["ib"] == ib]
        if not ks:
            continue
        st = SEQ[ib]
        B = P.get(col, case, **dict(base, apg_dx=st))
        Ry = P.get(col, case, **dict(base, apg_dx=st, bl_n=639))
        Rx = P.get(col, case, **dict(base, apg_dx=SEQ[ib + 1]))
        if B is None or Ry is None or Rx is None:
            pending = True
            continue
        want_xy = []
        for k in ks:
            o = out[k]
            b, ry, rx = val(B, k), val(Ry, k), val(Rx, k)
            o.update(step=st, B=b, R2y=ry, R2x=rx, R2xy=None, d_y=d(ry, b), d_x=d(rx, b))
            if None in (b, ry, rx):
                o["tags"].append("NOT TESTED"); o["Vf"] = None
                o["why"] = "; ".join(e for e in (err_of(B), err_of(Ry), err_of(Rx)) if e)
                continue
            if abs(o["d_y"]) + abs(o["d_x"]) > 0.01:
                want_xy.append(k)
        Rxy = None
        if want_xy:
            Rxy = P.get(col, case, **dict(base, apg_dx=SEQ[ib + 1], bl_n=639))
            if Rxy is None:
                pending = True
                continue
        for k in ks:
            o = out[k]
            if "Vf" in o:
                continue
            b, ry, rx = o["B"], o["R2y"], o["R2x"]
            if k in want_xy:
                o["R2xy"] = val(Rxy, k); o["Vf"] = o["R2xy"]
            else:
                o["Vf"] = b + (ry - b) + (rx - b)
            if o["Vf"] is None:
                o["tags"].append("NOT TESTED")
                continue
            if abs(o["d_y"]) > TOL:
                o["tags"].append("GRID-y")
            if abs(o["d_x"]) > TOL:
                o["tags"].append("GRID-x")
            if not o["tags"] and abs(d(o["Vf"], b)) > TOL:
                o["tags"].append("GRID-xy")
        if cap:
            runs = (B, Ry, Rx) + ((Rxy,) if Rxy is not None else ())
            if any(q["capped"] for q in runs):
                R0 = P.get(col, case, **dict(base, apg_dx=st, _r0=True))
                if R0 is None:
                    pending = True
                    continue
                for k in ks:
                    o = out[k]
                    dc = d(o["B"], val(R0, k))
                    o["d_cap"] = dc
                    if dc is None or abs(dc) > 0.001:
                        o["tags"].append("CAP")
    for k, o in out.items():
        if o["ib"] == -1:
            o.update(Vf=None, tags=["GRID-x"])
        elif o["ib"] == -2:
            o.update(Vf=None, tags=["NOT TESTED"])
    return None if pending else out


def extra_tests(P, col, case, setting, base, cells):
    """NODE (Result 61), FREE (k-omega; S-A logged only) at each cell's B' (§C, GC2 C2, GC7).  None while missing."""
    pending = False
    for ib in (1, 2):
        ks = [k for k, o in cells.items() if o["ib"] == ib and o.get("Vf") is not None]
        if not ks:
            continue
        st = SEQ[ib]
        if col == "Result 61":
            Rn = P.get(col, case, **dict(base, apg_dx=st, bl_edge="interp"))
            if Rn is None:
                pending = True
                continue
            for k in ks:
                dn = d(val(Rn, k), cells[k]["B"])
                cells[k]["d_node"] = dn
                if dn is None or abs(dn) > TOL:
                    cells[k]["tags"].append("NODE")
        if col in ("k-w 2006", "S-A"):
            ft = FREE_TEST[setting if col == "k-w 2006" else "S-A"]
            Rf = P.get(col, case, **dict(base, apg_dx=st, **ft))
            if Rf is None:
                pending = True
                continue
            for k in ks:
                df = d(val(Rf, k), cells[k]["B"])
                cells[k]["d_free"] = df
                if col == "k-w 2006" and (df is None or abs(df) > TOL):
                    cells[k]["tags"].append("FREE")
                if col == "S-A" and (df is None or abs(df) > TOL):
                    cells[k]["free_note"] = "S-A FREE over 2% (vacuous test, GC7: logged, no tag)"
    return None if pending else cells


def evaluate(res):
    P = Plan(res)
    rep = dict(on={}, off={})
    for (col, case, setting), keys in groups().items():
        sb = F4 if setting == "F4" else {}
        on = audit(P, col, case, dict(sb, **CLIP), keys, cap=True)
        if on is not None:
            on = extra_tests(P, col, case, setting, dict(sb, **CLIP), on)
        off = audit(P, col, case, dict(sb), keys, cap=False)
        for side, a in (("on", on), ("off", off)):
            if a is not None:
                for k, o in a.items():
                    rep[side][(col, k)] = dict(o, setting=setting)
    return P, rep


# ------------------------------------------------------------------------------------------------ checks
def clip_regions():
    """GC8: nodes the clip changes, by band, with the largest change and sigma, l, nu_t there."""
    print("0. Nodes the clip changes (GC8), per case and grid; change = (u_clipped - u)/U_e(x0); sigma, l, nu_t: largest value at the changed nodes")
    print("| case | grid n | band | nodes changed | largest change | max sigma | max l | max nu_t |")
    print("|---|---|---|---|---|---|---|---|")
    out = {}
    for case in APG:
        for n in (None, 639):
            d0, nu, x, x0, ue, ya, ua, sa, la, nut0 = SC._apg_inflow(case, n)
            uc = SC._apg_inflow(case, n, True)[6]
            ue0 = ue(0.0)
            i0 = int(d0["idx"][int(np.argmin(np.abs(x[d0["idx"]] - 347.0)))])
            d99 = float(d0["delta99"][i0]) / nu
            ch = uc != ua
            for nm, m in (("y < d99", ya < d99), ("d99 <= y < 1.3 d99", (ya >= d99) & (ya < 1.3 * d99)), ("y >= 1.3 d99", ya >= 1.3 * d99)):
                s = ch & m
                cnt = int(s.sum())
                big = float(np.max((ua - uc)[s]) / ue0) if cnt else 0.0
                mx = [float(np.max(q[s])) if cnt else 0.0 for q in (sa, la, nut0)]
                print(f"| {case} | {320 if n is None else n} | {nm} | {cnt} | {-big:+.4f} | {mx[0]:.3e} | {mx[1]:.3e} | {mx[2]:.3e} |")
                out[f"{case}|{320 if n is None else n}|{nm}"] = dict(count=cnt, largest=-big, sigma=mx[0], l=mx[1], nut=mx[2])
    print()
    return out


def d68_rows():
    """D68 clipped rows: {(case, dx): (Principle x600/1500/2300, S-A x600/1500/2300)} as printed in its log."""
    rows = {}
    for ln in (V / "turbmom_d68_apg_inflow.log").read_text().splitlines():
        m = re.match(r"(\w+) clipped dx ([\d.]+): Principle x600 (\S+) x1500 (\S+) x2300 (\S+) \| S-A x600 (\S+) x1500 (\S+) x2300 (\S+)", ln)
        if m:
            rows[(m.group(1), float(m.group(2)))] = (m.group(3, 4, 5), m.group(6, 7, 8))
    return rows


def impl_check(res):
    """§A implementation check (once, no retry): F8, default caps (as D68), apg_dx 0.02 and 0.01."""
    P = Plan(res)
    for case in ("b1n", "m18n"):
        for dx in (0.02, 0.01):
            for col in ("Principle", "S-A"):
                P.get(col, case, apg_dx=dx, apg_clip=True, _r0=True)
    if P.missing:
        return P, None
    ref = d68_rows()
    lines, ok = [], len(ref) == 4
    for case in ("b1n", "m18n"):
        for dx in (0.02, 0.01):
            got = []
            for col in ("Principle", "S-A"):
                r = P.get(col, case, apg_dx=dx, apg_clip=True, _r0=True)
                got.append(tuple(f"{val(r, key(case, x)):+.2f}" if val(r, key(case, x)) is not None else "none" for x in (600, 1500, 2300)))
            want = ref.get((case, dx))
            match = want is not None and tuple(got) == tuple(want)
            ok &= match
            lines.append(f"   {case} dx {dx}: Principle {' '.join(got[0])} | S-A {' '.join(got[1])}  D68: "
                         f"{' '.join(want[0]) if want else '-'} | {' '.join(want[1]) if want else '-'}  {'MATCH' if match else 'MISMATCH'}")
    return P, (ok, lines)


# ------------------------------------------------------------------------------------------------ report
def f(x, p=2):
    return "-" if x is None else f"{x:+.{p}f}"


def pc(x):
    return "-" if x is None else f"{100 * x:+.2f}%"


GRID = ("GRID-x", "GRID-y", "GRID-xy")


def report(res, rep, regions):
    out = dict(columns={}, cells={})
    print("2. F8 on: F1 sequence (apg_dx 0.01 / 0.005 / 0.0025), B' per cell, R2x' (B' step / 2), R2y' (bl_n 639), R2xy', "
          "CAP, NODE (Result 61), FREE (k-w 2006; S-A logged only). Values: C_f error, %")
    print("| Column | cell | setting | seq 0.01 / 0.005 / 0.0025 | B' step | B' | R2y' | R2x' | R2xy' | d_y | d_x | d_cap | d_node | d_free | Vf' | tags |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for col in COLS:
        for case in APG:
            for x in XS:
                k = key(case, x)
                o = rep["on"][(col, k)]
                sq = " / ".join(f(o["seq"].get(f"{s:g}")) for s in SEQ[:3])
                print(f"| {col} | {k} | {o['setting']} | {sq} | {o.get('step', '-')} | {f(o.get('B'))} | {f(o.get('R2y'))} | {f(o.get('R2x'))} | "
                      f"{f(o.get('R2xy'))} | {pc(o.get('d_y'))} | {pc(o.get('d_x'))} | {pc(o.get('d_cap'))} | {pc(o.get('d_node'))} | "
                      f"{pc(o.get('d_free'))} | {f(o.get('Vf'))} | {','.join(o['tags']) or '-'}{' (' + o['free_note'] + ')' if o.get('free_note') else ''} |")
    print()
    print("3. F8 off (control, GC3/GC2 C4): the same step and grid tests only; never scored")
    print("| Column | cell | setting | seq 0.01 / 0.005 / 0.0025 | B' step | B' | R2y' | R2x' | R2xy' | Vf'_off | tags_off |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for col in COLS:
        for case in APG:
            for x in XS:
                k = key(case, x)
                o = rep["off"][(col, k)]
                sq = " / ".join(f(o["seq"].get(f"{s:g}")) for s in SEQ[:3])
                print(f"| {col} | {k} | {o['setting']} | {sq} | {o.get('step', '-')} | {f(o.get('B'))} | {f(o.get('R2y'))} | {f(o.get('R2x'))} | "
                      f"{f(o.get('R2xy'))} | {f(o.get('Vf'))} | {','.join(o['tags']) or '-'} |")
    print()
    print("4. Per cell: Result 113 reading -> Result 115 reading; F8 together with step refinement (Vf'_on - R113) and the "
          "F8 effect at matched dx_frac, d_F8 = d(Vf'_on, Vf'_off)")
    print("| Column | cell | R113 value | R113 tags | R113 pass | Vf'_on | tags_on | R115 pass | d(Vf'_on, R113) | Vf'_off | d_F8 | band edge |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for col in COLS:
        P113 = P115 = 0
        G = 0
        nt = []
        nc = []
        dF = []
        undef = []
        off_pass = 0
        edge = []
        for case in APG:
            for x in XS:
                k = key(case, x)
                a, on, off = r113_cell(col, k), rep["on"][(col, k)], rep["off"][(col, k)]
                v = on.get("Vf")
                tags = sorted(set(on["tags"]))
                ok = (not tags) and v is not None and -5 <= v <= 5
                P113 += a["passed"]; P115 += ok
                if "NOT TESTED" in tags:
                    nt.append(k)
                elif tags:
                    G += 1; nc.append(f"{k} ({','.join(tags)})")
                offv = off.get("Vf")
                defined = (v is not None and offv is not None and not any(t in GRID for t in on["tags"])
                           and not any(t in GRID for t in off["tags"]) and "NOT TESTED" not in off["tags"] and "NOT TESTED" not in on["tags"])
                dF8 = d(v, offv) if defined else None
                if dF8 is None:
                    undef.append(k)
                else:
                    dF.append((abs(dF8), k))
                off_pass += (not off["tags"]) and offv is not None and -5 <= offv <= 5
                be = ok and min(abs(d(v, 5.0)), abs(d(v, -5.0))) <= TOL
                if be:
                    edge.append(k)
                dr = d(v, a["value"]) if (v is not None and a["value"] is not None) else None
                out["cells"][f"{col}|{k}"] = dict(r113=a, on=on, off=off, r115_pass=bool(ok), d_r113=dr, d_F8=dF8, band_edge=bool(be))
                print(f"| {col} | {k} | {f(a['value'])} | {','.join(a['tags']) or '-'} | {'yes' if a['passed'] else 'no'} | {f(v)} | "
                      f"{','.join(tags) or '-'} | {'yes' if ok else 'no'} | {pc(dr)} | {f(offv)} | {pc(dF8)} | {'yes' if be else ''} |")
        mx = max(dF)[0] if dF else None
        if not undef and mx is not None and mx <= TOL:
            n84 = "outcome 4 (no F8 effect): #84 not refuted by this test"
        elif mx is not None and mx > REFUTE:
            n84 = "#84 REFUTED"
        else:
            n84 = "#84 UNDECIDED"
        out["columns"][col] = dict(P113=P113, P115=P115, dP=P115 - P113, G=G, not_converged=nc, not_tested=nt,
                                   max_dF8=mx, max_dF8_cell=(max(dF)[1] if dF else None),
                                   over_refute=[k for a_, k in sorted(dF, reverse=True) if a_ > REFUTE],
                                   between=[k for a_, k in sorted(dF, reverse=True) if TOL < a_ <= REFUTE],
                                   undefined=undef, n84=n84, control_passes=off_pass, band_edge=edge)
    print()
    print("5. Per column: APG passes (R113 -> R115), G (cells NOT CONVERGED at F8), d_F8 and the #84 decision (GC2 C4/C5)")
    print("| Column | APG passes R113 | R115 | dP | G | NOT TESTED | largest defined abs d_F8 (cell) | cells d_F8 > 4% | cells 2-4% | d_F8 undefined | #84 | control passes (not scored) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for col, q in out["columns"].items():
        assert q["P113"] == BASELINE[col], (col, q["P113"])
        print(f"| {col} | {q['P113']} | {q['P115']} | {q['dP']:+d} | {q['G']} | {len(q['not_tested'])} | "
              f"{pc(q['max_dF8'])} ({q['max_dF8_cell']}) | {len(q['over_refute'])} | {len(q['between'])} | {len(q['undefined'])} | {q['n84']} | {q['control_passes']} |")
    for col, q in out["columns"].items():
        print(f"   {col}: NOT CONVERGED: {'; '.join(q['not_converged']) or 'none'}")
        if q["not_tested"]:
            print(f"   {col}: NOT TESTED (budget or error): {', '.join(q['not_tested'])}")
        if q["undefined"]:
            print(f"   {col}: d_F8 undefined: {', '.join(q['undefined'])}")
        if q["between"]:
            print(f"   {col}: d_F8 between 2% and 4%: {', '.join(q['between'])}")
        if q["over_refute"]:
            print(f"   {col}: d_F8 over 4%: {', '.join(q['over_refute'])}")
        if q["band_edge"]:
            print(f"   {col}: passes within 2% of the band edge (not distinguishable, §G): {', '.join(q['band_edge'])}")
    print()
    print("6. Scores per column (Result 113 reading -> Result 115 reading; only the APG cells change; family counts wall / bl / free / sep)")
    print("| Column | R113: wall / bl / free / sep | total | R115: wall / bl / free / sep | total |")
    print("|---|---|---|---|---|")
    tot = lambda c: sum(c[f_] / NFAM[f_] for f_ in NFAM) / len(NFAM)
    for col, q in out["columns"].items():
        o = dict(R113["scores"][col]["new"])
        n_ = dict(o); n_["bl"] += q["dP"]
        q.update(counts_r113=o, counts_r115=n_, total_r113=tot(o), total_r115=tot(n_))
        assert abs(tot(o) - R113["scores"][col]["new_total"]) < 1e-12
        print(f"| {col} | {o['wall']} / {o['bl']} / {o['free']} / {o['sep']} | {100 * tot(o):.1f}% | "
              f"{n_['wall']} / {n_['bl']} / {n_['free']} / {n_['sep']} | {100 * tot(n_):.1f}% |")
    print()
    G = {c: q["G"] for c, q in out["columns"].items()}
    nconv = sum(25 - q["G"] - len(q["not_tested"]) for q in out["columns"].values())
    o3 = [c for c, g in G.items() if g > 2]
    print("7. Outcome (§F as amended by GC6, GC2)")
    print(f"   outcome {'3 (repair incomplete)' if o3 else '2 (repaired)'}: {nconv} of 100 APG cells step- and grid-converged at F8; G = "
          + ", ".join(f"{c} {g}" for c, g in G.items()))
    for col, q in out["columns"].items():
        print(f"   {col}: APG passes {q['P113']} -> {q['P115']} (dP {q['dP']:+d}); score {100 * q['total_r113']:.1f}% -> {100 * q['total_r115']:.1f}%; {q['n84']}")
    nts = [f"{c}|{k}" for c, q in out["columns"].items() for k in q["not_tested"]]
    print("   outcome 5 (NOT TESTED): " + (", ".join(nts) if nts else "none"))
    print()
    errs = sorted(i for i, r_ in res.items() if r_["extra"].get("error"))
    print(f"   jobs: {len(res)}; with an error or NOT TESTED: {len(errs)}" + ("" if not errs else ": " + "; ".join(f"{i} ({res[i]['extra']['error'][:60]})" for i in errs)))
    cp = sorted(i for i, r_ in res.items() if r_["capped"])
    print(f"   jobs with a solve or step at its R1 cap: {len(cp)}" + ("" if not cp else ": " + "; ".join(cp)))
    out["regions"] = regions
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--job")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.job:
        Path(a.out).write_text(json.dumps(run_one(json.loads(a.job))))
        return
    print("Result 115: APG inflow clipped to U_e(x0) (F8, cfg apg_clip) and step/grid convergence on every APG cell")
    print("frozen: reports/turbmom_results/R115.md at 8f9d918 (§A-§H + GC1-GC8 + GC2 C1-C5; GC2 prevails)")
    print("all runs at Result 106's R1 caps unless stated; d as Result 106 on 1 + error; threshold 2%; #84 refutation line 4%")
    print()
    regions = clip_regions()
    R = Runner(a.jobs)
    while True:
        P, chk = impl_check(R.res)
        if not P.missing:
            break
        R.run(P.missing)
    ok, lines = chk
    print("1. Implementation check (§A): F8 at the default caps against the D68 clipped rows, C_f error % at x 600 / 1500 / 2300")
    for ln in lines:
        print(ln)
    print(f"   implementation check: {'PASS' if ok else 'FAIL'}")
    print()
    if not ok:
        print("Result 115 stopped before scoring: implementation check, numbers above. No cell is re-read.")
        return
    while True:
        P, rep = evaluate(R.res)
        if not P.missing:
            break
        R.run(P.missing)
    out = report(R.res, rep, regions)
    js = dict(convention="R115: R113 reading for every non-APG cell; the 100 APG cells by R115.md §C + GC + GC2 (F8 on, lapse rule GC5)",
              scores={c: dict(old=q["counts_r113"], new=q["counts_r115"], old_total=q["total_r113"], new_total=q["total_r115"])
                      for c, q in out["columns"].items()},
              columns=out["columns"], cells=out["cells"], regions=out["regions"],
              touched={k: dict(value=c["on"].get("Vf"), tags=sorted(set(c["on"]["tags"])), src="F8", step=c["on"].get("step"))
                       for k, c in out["cells"].items()},
              jobs={i: dict(values=r["values"], capped=r["capped"], steps=r.get("steps"), extra=r["extra"], sec=r["sec"])
                    for i, r in R.res.items()})
    HERE.with_suffix(".json").write_text(json.dumps(C.jsonable(js), indent=1, sort_keys=True, default=str))


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    main()
