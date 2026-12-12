"""Result 106 verdict: the frozen per-cell classification (R106.md) from the configuration JSONs (R0, R1, R2y, R2x,
R2xy, Rn, Rw, R5) and the seen list.  Reads only committed files; runs no solver (seconds).

Per cell (column x in-scope row): R0, B (= R1), R2y, R2x, Vf, label (CONVERGED / NOT CONVERGED / NOT TESTED (KNOB)),
tags (CAP, GRID-y, GRID-x, GRID-xy, CYCLE, BRANCH, NODE, WALL-y1), notes (STALL, MACHINE OR DRIFT, EDGE),
CLASSIFICATION CHANGES against the committed cell; seen and blind cells reported separately; the controls; the loop
statistics; and what the bar would read (REPORTED, NOT APPLIED).

    python validation/turbmom_r106_verdict.py   -> .log, .json
"""
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402
import turbmom_r106_classify_common as K  # noqa: E402

SC, V = C.SC, C.V
d = K.d
RUNS = ("R1", "R2y", "R2x", "R2xy", "Rn", "Rw")
MAIN_LOOP = {"sim": ("sigma.similarity", "unify.symmetric"), "mix": ("unify.mixing_layer", "sigma.mixing_layer_kl")}
L = []
P = lambda s="": (print(s), L.append(s))


def fmt(key, x):
    if x is None:
        return "-"
    if not math.isfinite(x):
        return "nan"
    return f"{x:+.3f}" if K.is_err(key) else f"{x:.5f}"


def pct(x):
    return "-" if x is None or not math.isfinite(x) else f"{100 * x:+.2f}%"


def committed_cells():
    out = {}
    for col in C.COLS:
        lines = (V / f"{C.COL_LOG[col]}.log").read_text().splitlines()
        hdr = next(l for l in lines if l.startswith("| Row |"))
        j = [c.strip() for c in hdr.strip().strip("|").split("|")].index(col)
        out[col] = {}
        for r in SC.ROWS:
            pre = f"| {r.flow}, {r.case} | {r.quantity} |"
            ln = [l for l in lines if l.startswith(pre)]
            if ln:
                out[col][r.key] = [c.strip() for c in ln[0].strip().strip("|").split("|")][j]
    return out


def marks(cell):
    return dict(band=("✓" in cell), star=("*" in cell), dagger=("†" in cell), solver=(cell not in ("–", "")))


class Cells(K.Data):
    def __init__(self):
        super().__init__()
        self.M = json.loads((V / "turbmom_r106_machine.json").read_text()) if (V / "turbmom_r106_machine.json").exists() else {}

    def jobs_of(self, col, key):
        ks = K.RATIO.get(key, (key,))
        return [self.job("R0", col, k)[0] for k in ks], ks

    def run_job(self, cfg, jk):
        J = self.J.get(cfg)
        if not J:
            return None, jk
        o = J["jobs"].get(jk)
        if o is None:
            return None, jk
        src = o.get("alias_of", jk)
        return J["jobs"].get(src, o), src

    def knob(self, col, key):
        bad = []
        jks, ks = self.jobs_of(col, key)
        for cfg in RUNS:
            J = self.J.get(cfg)
            if not J:
                continue
            for jk in jks:
                o, src = self.run_job(cfg, jk)
                if o is None or o.get("from_R0"):
                    continue
                for kb in J["knob"]:
                    if kb[0] == src:
                        bad.append(f"{cfg} {kb[1]} {kb[2]}: configured {kb[3]}, solver {kb[4]}")
        b = self.B(col, key)
        if self.v("R2y", col, key) is not None and self.v("R2y", col, key) == b:
            bad.append("R2y bit-identical to B")
        if self.marched(col, key) and self.v("R2x", col, key) is not None and self.v("R2x", col, key) == b:
            bad.append("R2x bit-identical to B")
        if self.v("Rw", col, key) is not None and self.v("Rw", col, key) == self.v("R2y", col, key):
            bad.append("Rw bit-identical to R2y")
        if self.v("Rn", col, key) is not None and self.v("Rn", col, key) == b:
            bad.append("Rn bit-identical to B")
        return bad

    def loops_at_cap(self, col, key):
        out = []
        jks, _ = self.jobs_of(col, key)
        for cfg in RUNS:
            for jk in jks:
                o, _ = self.run_job(cfg, jk)
                if o is None or o.get("from_R0"):
                    continue
                for r in o["records"]:
                    if r["at_cap"] > 0:
                        out.append(f"{cfg} {r['loop']} ({r['at_cap']} at cap {r['cap']})")
        return sorted(set(out))

    def cycle(self, col, key):
        """('CYCLE' | 'STALL' | None, detail) for a row with the scorer's stop-test flag."""
        if key in K.RATIO:
            res = [self.cycle(col, k) for k in K.RATIO[key]]
            if any(r[0] == "CYCLE" for r in res):
                return "CYCLE", "inherited: " + "; ".join(r[1] for r in res if r[0])
            if any(r[0] == "STALL" for r in res):
                return "STALL", "inherited: " + "; ".join(r[1] for r in res if r[0])
            return None, ""
        j = C.job_of(key)
        if j[0] not in MAIN_LOOP:
            return None, ""
        o, _ = self.run_job("R1", self.job("R0", col, key)[0])
        if o is None:
            return None, ""
        recs = [r for r in o["records"] if r["loop"] in MAIN_LOOP[j[0]]]
        flag = bool(self.note("R1", col, key))
        if not flag:
            return None, ""
        if recs and recs[0]["loop"] == "sigma.mixing_layer_kl":      # Richardson pair: per solve
            out = None; det = []
            for r in recs:
                if r["at_cap"] > 0:
                    t = "CYCLE" if r["spread_last"] > 1e-3 else "STALL"
                    det.append(f"n {r['n_y']} spread {r['spread_last']:.1e}")
                    out = "CYCLE" if (t == "CYCLE" or out == "CYCLE") else t
            return out, "; ".join(det)
        sp = max((r["spread_last"] for r in recs), default=float("nan"))
        return ("CYCLE" if sp > 1e-3 else "STALL"), f"R1 last-10 spread {sp:.1e}"

    def branch(self, col, key):
        if key in K.RATIO:
            return [b for k in K.RATIO[key] for b in self.branch(col, k)]
        r5 = self.v("R5", col, key)
        if r5 is None:
            return []
        j = C.job_of(key)
        out = []
        o5, _ = self.run_job("R5", self.job("R0", col, key)[0])
        o1, _ = self.run_job("R1", self.job("R0", col, key)[0])
        if j[0] == "mix" and o5 and o1 and "S_grids" in (o5["result"] or {}):  # K-series pair: each solve's own S
            for i, (a, b) in enumerate(zip(o5["result"]["S_grids"], o1["result"]["S_grids"])):
                if abs(a / b - 1) > 0.005:
                    out.append(f"{key} solve {i}: R5 {a:.6g} vs R1 {b:.6g}")
            return out
        if abs(d(key, r5, self.B(col, key))) > 0.005:
            out.append(f"{key}: R5 {fmt(key, r5)} vs R1 {fmt(key, self.B(col, key))}")
        return out

    def classify(self, col, key):
        r0, b = self.v("R0", col, key), self.B(col, key)
        y, x = self.v("R2y", col, key), self.v("R2x", col, key)
        vf, vsrc = self.Vf(col, key)
        c = dict(R0=r0, B=b, R2y=y, R2x=x, Vf=vf, Vf_src=vsrc, R5=self.v("R5", col, key), Rn=self.v("Rn", col, key),
                 Rw=self.v("Rw", col, key), R2xy=self.v("R2xy", col, key) if self.r2xy_row(col, key) else None)
        vals = [r0, b, y, vf] + ([x] if self.marched(col, key) else [])
        if any(v is None or not math.isfinite(v) for v in vals):
            c.update(label="INCOMPLETE", tags=[], notes=["a configuration has no finite value"], knob=[])
            return c
        tags, notes = [], []
        d10 = d(key, b, r0)
        cap_loops = self.loops_at_cap(col, key)
        if abs(d10) > K.TOL or (cap_loops and abs(d10) > 0.001):
            tags.append("CAP")
        dy, dx = d(key, y, b), self.dx(col, key)
        if abs(dy) > K.TOL:
            tags.append("GRID-y")
        if abs(dx) > K.TOL:
            tags.append("GRID-x")
        dvf = d(key, vf, b)
        if abs(dvf) > K.TOL and "GRID-y" not in tags and "GRID-x" not in tags:
            tags.append("GRID-xy")
        cy, cdet = self.cycle(col, key)
        if cy == "CYCLE":
            tags.append("CYCLE")
        elif cy == "STALL":
            notes.append("STALL (" + cdet + ")")
        br = self.branch(col, key)
        if br:
            tags.append("BRANCH")
        if c["Rn"] is not None and abs(d(key, c["Rn"], b)) > K.TOL:
            tags.append("NODE")
        if c["Rw"] is not None and abs(d(key, c["Rw"], y)) > K.TOL:
            tags.append("WALL-y1")
        kb = self.knob(col, key)
        mo = self.M.get("verdict", {}).get(col, {})
        comps = K.RATIO.get(key, (key,))
        if any(mo.get(k) == "MACHINE OR DRIFT" for k in comps + (key,)):
            notes.append("MACHINE OR DRIFT")
        row = SC.ROW[key]
        if any(min(r0, vf) <= e <= max(r0, vf) or abs(e - vf) <= abs(vf - r0) for e in (row.lo, row.hi)):
            notes.append("EDGE")
        label = "NOT TESTED (KNOB)" if kb else ("NOT CONVERGED" if tags else "CONVERGED")
        c.update(label=label, tags=tags, notes=notes, knob=kb, d_R1_R0=d10, d_R2y_B=dy, d_R2x_B=dx, d_Vf_B=dvf,
                 cap_loops=cap_loops, cycle=cdet, branch=br)
        return c


def main():
    D = Cells()
    seen = json.loads((V / "turbmom_r106_seen.json").read_text())
    cc = committed_cells()
    missing = [n for n in ("R0", "R1", "R2y", "R2x", "Rn", "Rw") if not D.J.get(n)]
    P("Result 106 verdict: convergence audit of the scored rows (frozen classification of reports/turbmom_results/R106.md)")
    P(f"base commit {C.BASE_COMMIT}; configurations read: "
      + ", ".join(n for n in ("R0", "R1", "R2y", "R2x", "R2xy", "Rn", "Rw", "R5") if D.J.get(n))
      + (f"; MISSING: {', '.join(missing)}" if missing else ""))
    P("d(a, b): error rows (1 + a)/(1 + b) - 1, else a/b - 1; B = R1 (R0 where the economy rule took R1 as R0);"
      " Vf = R2xy where run, marched rows B + (R2y - B) + (R2x - B), otherwise R2y; d(R2x, B) = 0 for rows with no step knob")
    P("values: error rows in %, spreading rates and ratios as they are; comparisons use the full-precision JSON values")
    P("")
    res = {}
    for col in C.COLS:
        res[col] = {}
        for key in C.ROWKEYS:
            if D.v("R0", col, key) is None:
                continue
            c = D.classify(col, key)
            cell = cc[col].get(key, "–")
            m = marks(cell)
            if c["label"] != "INCOMPLETE":
                row = SC.ROW[key]
                vf = c["Vf"]
                new = dict(band=row.lo <= vf <= row.hi,
                           star=bool(D.note("R1", col, key)) or bool(D.note("R2y", col, key)),
                           dagger=abs(c["d_Vf_B"]) > K.TOL)
                ch = [f"{nm} {'yes' if m[nm] else 'no'} -> {'yes' if new[nm] else 'no'}" for nm in ("band", "star", "dagger")
                      if m[nm] != new[nm]]
                c["committed_pass"] = m["band"] and not m["star"] and not m["dagger"]
                c["new_pass"] = new["band"] and not new["star"] and not new["dagger"]
                c["changes"] = ch
                if "MACHINE OR DRIFT" in c["notes"]:                    # against the base-commit R0 as well
                    r0 = c["R0"]
                    m0 = dict(band=row.lo <= r0 <= row.hi, star=bool(D.note("R0", col, key)), dagger=False)
                    c["changes_vs_R0"] = [f"{nm} {'yes' if m0[nm] else 'no'} -> {'yes' if new[nm] else 'no'}"
                                          for nm in ("band", "star") if m0[nm] != new[nm]]
            c["committed"] = cell
            c["seen"] = key in seen[col]["seen"]
            res[col][key] = c
    # ------------------------------------------------------------------ per-cell tables
    def table(sel, title):
        P(title)
        P("| Column | Row | committed | R0 | B (R1) | R2y | R2x | Vf | d(Vf,B) | label | tags | notes | classification changes |")
        P("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        n = 0
        for col in C.COLS:
            for key, c in res[col].items():
                if not sel(c):
                    continue
                n += 1
                P(f"| {col} | {key} | {c['committed']} | {fmt(key, c['R0'])} | {fmt(key, c['B'])} | {fmt(key, c['R2y'])} | "
                  f"{fmt(key, c['R2x']) if D.marched(col, key) else '(no step knob)'} | {fmt(key, c['Vf'])} | "
                  f"{pct(c.get('d_Vf_B'))} | {c['label']} | {', '.join(c['tags']) or '-'} | {', '.join(c['notes']) or '-'} | "
                  f"{'; '.join(c.get('changes', [])) or '-'} |")
        P(f"({n} cells)")
        P("")
    table(lambda c: not c["seen"], "1. BLIND cells (not in the seen list, turbmom_r106_seen.log)")
    table(lambda c: c["seen"], "2. SEEN cells (reported as predicted, not as findings)")
    # ------------------------------------------------------------------ summaries
    P("3. Labels and tags by column (blind / seen)")
    P("| Column | cells | CONVERGED | NOT CONVERGED | NOT TESTED (KNOB) | INCOMPLETE | CAP | GRID-y | GRID-x | GRID-xy | CYCLE | BRANCH | NODE | WALL-y1 | STALL | EDGE | class. changes |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for col in C.COLS:
        for sv in (False, True):
            cs = [c for c in res[col].values() if c["seen"] == sv]
            cnt = lambda f: sum(1 for c in cs if f(c))
            P(f"| {col} ({'seen' if sv else 'blind'}) | {len(cs)} | {cnt(lambda c: c['label'] == 'CONVERGED')} | "
              f"{cnt(lambda c: c['label'] == 'NOT CONVERGED')} | {cnt(lambda c: c['label'].startswith('NOT TESTED'))} | "
              f"{cnt(lambda c: c['label'] == 'INCOMPLETE')} | "
              + " | ".join(str(cnt(lambda c, t=t: t in c['tags'])) for t in ("CAP", "GRID-y", "GRID-x", "GRID-xy", "CYCLE", "BRANCH", "NODE", "WALL-y1"))
              + f" | {cnt(lambda c: any(n.startswith('STALL') for n in c['notes']))} | {cnt(lambda c: 'EDGE' in c['notes'])} | "
              f"{cnt(lambda c: bool(c.get('changes')))} |")
    P("")
    P("4. Details per NOT CONVERGED / NOT TESTED cell (shifts; loops at their R1 cap; cycle; branch; knob)")
    for col in C.COLS:
        for key, c in res[col].items():
            if c["label"] in ("CONVERGED",):
                continue
            P(f"   {col} {key}: {c['label']} {','.join(c['tags'])}; d(R1,R0) {pct(c.get('d_R1_R0'))}, d(R2y,B) {pct(c.get('d_R2y_B'))},"
              f" d(R2x,B) {pct(c.get('d_R2x_B'))}, d(Vf,B) {pct(c.get('d_Vf_B'))} [Vf {c['Vf_src']}]"
              + (f"; Rn {fmt(key, c['Rn'])}" if c.get("Rn") is not None else "")
              + (f"; Rw {fmt(key, c['Rw'])}" if c.get("Rw") is not None else "")
              + (f"; R5 {fmt(key, c['R5'])}" if c.get("R5") is not None else "")
              + (f"; R2xy {fmt(key, c['R2xy'])}" if c.get("R2xy") is not None else ""))
            for s in c.get("cap_loops", []):
                P(f"       at R1 cap: {s}")
            if c.get("cycle"):
                P(f"       stop test: {c['cycle']}")
            for s in c.get("branch", []):
                P(f"       branch: {s}")
            for s in c.get("knob", []):
                P(f"       knob: {s}")
    P("")
    # ------------------------------------------------------------------ controls
    P("5. Controls (a failed control is reported with the inference it undercuts; it changes no tag by itself)")
    ML = json.loads((V / "turbmom_scorecard_mlconv.json").read_text())
    FC = json.loads((V / "turbmom_r61_free_converged.json").read_text())
    for r in ("0", "0.6", "0.9"):
        ref = ML["r61"]["rows"][r]["grids"][0]
        y = D.v("R2y", "Result 61", f"S:mix{float(r):g}")
        ok = y is not None and abs(y / ref - 1) <= 1e-3
        P(f"   knob (A1): Result 61 mixing layer r = {r}: R2y {y!r} vs mlconv n 2401 {ref!r}: {pct(None if y is None else y / ref - 1)}"
          f" -> {'PASS' if ok else 'FAIL (undercuts: R2y reaches unify.mixing_layer at n 2401)'}")
    for k, fk in (("S:plane_wake", "pw"), ("S:plane_jet", "pj")):
        ref = FC["V"][fk][0]
        y = D.v("R2y", "Result 61", k)
        ok = y is not None and abs(y / ref - 1) <= 1e-3
        P(f"   knob (A1): Result 61 {k}: R2y {y!r} vs g2 {ref!r}: {pct(None if y is None else y / ref - 1)}"
          f" -> {'PASS' if ok else 'FAIL (undercuts: R2y reaches unify.symmetric at nxi 12000, max_step 1e-3)'}")
    o, _ = D.run_job("R2y", "Result 61|sim|round_jet")
    if o:
        recs = [r for r in o["records"] if r["loop"] == "unify.symmetric"]
        rr = o["result"] or {}
        lo_, hi_ = rr.get("S_min"), rr.get("S_max")
        ok = lo_ is not None and 0.08554 <= lo_ and hi_ <= 0.08663
        P(f"   knob (A1): Result 61 round jet R2y last 10 iterates {lo_!r} .. {hi_!r} inside the g2 cycle 0.08554-0.08663"
          f" -> {'PASS' if ok else 'FAIL'}" + ("" if lo_ is not None else " (stop test met: no iterate band)"))
    for col, keys, tol in (("Principle", ("S:mix0.6", "S:mix0.9"), 1e-3), ("k-w 2006", ("S:mix0.6", "S:mix0.9"), 1e-3),
                           ("k-w 2006", ("S:mix0",), 0.02)):
        for k in keys:
            a, b = D.v("R2y", col, k), D.v("R0", col, k)
            dd = None if (a is None or b is None) else a / b - 1
            P(f"   mixing-layer control {col} {k}: R2y vs R0 {pct(dd)} (limit {100 * tol:g}%) -> "
              f"{'PASS' if dd is not None and abs(dd) <= tol else 'FAIL'}")
    J0 = D.J["R0"]
    P("   R0 against the committed JSON (relative 1e-9; Principle and Result 61 wall rows each against their own JSON):")
    for col in C.COLS:
        df = J0["machine_diff"].get(col, [])
        P(f"     {col}: " + ("all rows within 1e-9" if not df else "differ: " + ", ".join(df)))
    if D.M.get("rows"):
        P("   MACHINE OR DRIFT procedure: " + "; ".join(f"{c} {k} {D.M['verdict'][c][k]}" for c, k in D.M["rows"]))
    P("")
    # ------------------------------------------------------------------ loop statistics
    P("6. Loop statistics per configuration (records of the jobs run in it; at_cap = solves or steps ending at the cap)")
    for cfg in ("R0", "R1", "R2y", "R2x", "R2xy", "Rn", "Rw", "R5"):
        J = D.J.get(cfg)
        if not J:
            continue
        agg = {}
        for key, o in J["jobs"].items():
            if "alias_of" in o or o.get("from_R0") or not o["result"]:
                continue
            for r in o["records"]:
                a = agg.setdefault(r["loop"], [0, 0, 0, set()])
                a[0] += r["solves"]; a[1] += r["at_cap"]; a[2] += 1
                if r["at_cap"]:
                    a[3].add(key)
        P(f"   {cfg}: " + "; ".join(f"{lp} {a[1]}/{a[0]} at cap in {len(a[3])}/{a[2]} calls" for lp, a in sorted(agg.items())))
        nk = len(J.get("knob", []))
        P(f"      knob mismatches: {nk}" + ("" if not nk else " -> " + "; ".join(" ".join(k) for k in J["knob"][:20])))
    P("")
    # ------------------------------------------------------------------ bar (not applied)
    P("7. What the bar would read (REPORTED, NOT APPLIED): every NOT CONVERGED cell counted as failed, every CONVERGED"
      " cell scored on its Vf (band, the scorer's * from R1 or R2y); NOT TESTED (KNOB) and INCOMPLETE cells keep"
      " their committed mark; wall-jet rows (R105) and every out-of-scope row keep their committed mark; separated rows"
      " count as failed (no solver).")
    spec = json.loads((C.ROOT / "reports/turbmom_ops/progress_benchmark.json").read_text())
    fams = spec["families"]
    rules = [r for r in spec["rules"] if r.get("format") == "rows" and r["column"] in C.COLS]
    P("| Rule | " + " | ".join(f"{f['key']} now -> would" for f in fams) + " | total now -> would |")
    P("|---|" + "---|" * (len(fams) + 1))
    bar = {}
    for rule in rules:
        col = rule["column"]
        now, would = {}, {}
        for f in fams:
            n = sum(f["rows"].values())
            p_now = p_w = 0
            for r in SC.ROWS:
                lab = f"{r.flow}, {r.case}"
                if not any(lab.startswith(px) for px in f.get("row_prefixes", [])) or any(x in r.quantity for x in f.get("exclude_quantities", [])):
                    continue
                cell = cc[col].get(r.key, "–")
                m = marks(cell)
                cp = m["band"] and not m["star"] and not m["dagger"]
                p_now += cp
                c = res[col].get(r.key)
                if c is None or c["label"] in ("NOT TESTED (KNOB)", "INCOMPLETE"):
                    p_w += cp
                elif c["label"] == "NOT CONVERGED":
                    p_w += 0
                else:
                    p_w += bool(c.get("new_pass"))
            now[f["key"]] = (p_now, n); would[f["key"]] = (p_w, n)
        tn = sum(p / n for p, n in now.values()) / len(fams)
        tw = sum(p / n for p, n in would.values()) / len(fams)
        bar[col] = dict(now=now, would=would, total_now=tn, total_would=tw)
        P(f"| {rule['label']} | " + " | ".join(f"{now[f['key']][0]}/{now[f['key']][1]} -> {would[f['key']][0]}/{would[f['key']][1]}" for f in fams)
          + f" | {100 * tn:.0f}% -> {100 * tw:.0f}% |")
    P("")
    # added after the judge AUDIT (report 1, finding 1): the same table under the alternative convention, and the
    # passes lost only by the convention; reported, not applied, and not part of the verdict
    P("7b. Alternative convention (REPORTED, NOT APPLIED; judge AUDIT report 1, finding 1): every in-scope cell scored on"
      " its Vf whatever its label (inside the band and no scorer * in R1 or R2y); other rows as in 7. 'lost by"
      " convention' = committed passes that 7 counts as failed only because the cell is NOT CONVERGED while its Vf stays"
      " in the band.")
    P("| Rule | " + " | ".join(f"{f['key']} now -> Vf-scored" for f in fams) + " | total now -> Vf-scored | lost by convention |")
    P("|---|" + "---|" * (len(fams) + 2))
    for rule in rules:
        col = rule["column"]
        alt, lost = {}, []
        for f in fams:
            n = sum(f["rows"].values()); p_a = 0
            for r in SC.ROWS:
                lab = f"{r.flow}, {r.case}"
                if not any(lab.startswith(px) for px in f.get("row_prefixes", [])) or any(x in r.quantity for x in f.get("exclude_quantities", [])):
                    continue
                m = marks(cc[col].get(r.key, "–"))
                cp = m["band"] and not m["star"] and not m["dagger"]
                c = res[col].get(r.key)
                if c is None or c["label"] in ("NOT TESTED (KNOB)", "INCOMPLETE"):
                    p_a += cp
                    continue
                vb = r.lo <= c["Vf"] <= r.hi and not (D.note("R1", col, r.key) or D.note("R2y", col, r.key))
                p_a += vb
                if c["label"] == "NOT CONVERGED" and cp and vb:
                    lost.append(r.key)
            alt[f["key"]] = (p_a, n)
        ta = sum(p / n for p, n in alt.values()) / len(fams)
        now = bar[col]["now"]
        bar[col].update(alt=alt, total_alt=ta, lost_by_convention=lost)
        P(f"| {rule['label']} | " + " | ".join(f"{now[f['key']][0]}/{now[f['key']][1]} -> {alt[f['key']][0]}/{alt[f['key']][1]}" for f in fams)
          + f" | {100 * bar[col]['total_now']:.0f}% -> {100 * ta:.0f}% | {len(lost)} |")
    P("")
    # ------------------------------------------------------------------ claim
    allc = [c for col in C.COLS for c in res[col].values()]
    nconv = sum(c["label"] == "CONVERGED" for c in allc)
    nchg = sum(bool(c.get("changes")) for c in allc)
    P("8. Claim under test (every in-scope cell CONVERGED with no CLASSIFICATION CHANGES): "
      + ("HOLDS" if nconv == len(allc) and nchg == 0 else
         f"REFUTED ({len(allc) - nconv} of {len(allc)} cells not CONVERGED; {nchg} cells with a classification change)"))
    (V / "turbmom_r106_verdict.log").write_text("\n".join(L) + "\n")
    (V / "turbmom_r106_verdict.json").write_text(json.dumps(dict(cells=res, bar=bar), indent=1, default=str) + "\n")


if __name__ == "__main__":
    main()
