"""Result 111: the frozen classification (R111.md, 'Frozen classification', with the coordinator rulings), the stop
rules 1-3 and the per-cell report.  Reads the R111 configuration JSONs and Result 106's committed JSONs; runs no solver.

    d(a, b)  as R106 (error rows: (1 + a)/(1 + b) - 1 on the stored fractional error)
    B'       I1;  Vf' = I2xy where run, else B' + (I2y - B') + (I2x - B')
    CAP'     |d(I1, I0)| > 2%, or a loop ends a step at its R1 cap in I1, I2y, I2x or I2xy while |d(I1, I0)| > 0.1%
    GRID-y'  |d(I2y, B')| > 2%;  GRID-x' |d(I2x, B')| > 2%;  GRID-xy' |d(Vf', B')| > 2% where neither applies
    KNOB     a solver-reported knob differs from the configured one, or I2y or I2x is bit-identical to B'
    EDGE'    as R106 with R0 taken as I0: a band edge lies between I0 and Vf', or is closer to Vf' than |Vf' - I0|
    I4y      reported only: d(I4y, I2y) and whether |d(I4y, I2y)| < |d(I2y, B')|

    python validation/turbmom_r111_verdict.py   -> .log, .json
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402
import turbmom_r106_classify_common as K  # noqa: E402
import turbmom_r111_common as Q  # noqa: E402

SC, V = C.SC, C.V
d, TOL = K.d, K.TOL
RUNS = ("I0", "I1", "I2y", "I2x", "I2xy", "I4y")
CAP_RUNS = ("I1", "I2y", "I2x", "I2xy")


def pct(x):
    return f"{100 * x:+.2f}%"


def fv(x):
    return "-" if x is None else f"{x:.3f}"


class Data:
    def __init__(self):
        self.J = {n: Q.load(n) for n in RUNS + ("Con", "Coff")}
        self.R106 = json.loads((V / "turbmom_r106_verdict.json").read_text())["cells"][Q.R61]
        self.R1 = C.load("R1")
        self.xy_rows = {k for v in self.J["I2xy"]["rows"].values() for k in v}

    def v(self, run, key, col=Q.R61):
        J = self.J[run]
        x = J["values"][col].get(key)
        return None if x is None else x[0]

    def note(self, run, key):
        x = self.J[run]["values"][Q.R61].get(key)
        return None if x is None else x[1]

    def jk(self, key):
        kind, case = C.job_of(key)
        return f"{Q.R61}|{kind}|{case}"

    def knob(self, key):
        out = []
        for run in RUNS:
            for kb in self.J[run]["knob"]:
                if kb[0] == self.jk(key):
                    out.append(f"{run} {kb[1]} {kb[2]}: configured {kb[3]}, solver {kb[4]}")
        b = self.v("I1", key)
        if self.v("I2y", key) == b:
            out.append("I2y bit-identical to B'")
        if self.v("I2x", key) == b:
            out.append("I2x bit-identical to B'")
        return out

    def cap_loops(self, key):
        out = []
        for run in CAP_RUNS:
            o = self.J[run]["jobs"].get(self.jk(key))
            if o is None:
                continue
            for r in o["records"]:
                if r["at_cap"] > 0:
                    out.append(f"{run} {r['loop']} ({r['at_cap']} at cap {r['cap']})")
        return sorted(set(out))

    def classify(self, key):
        i0, b, y, x = (self.v(n, key) for n in ("I0", "I1", "I2y", "I2x"))
        xy = self.v("I2xy", key) if key in self.xy_rows else None
        vf, src = (xy, "I2xy") if xy is not None else (b + (y - b) + (x - b), "B' + (I2y - B') + (I2x - B')")
        i4 = self.v("I4y", key)
        c = dict(I0=i0, B=b, I2y=y, I2x=x, I2xy=xy, Vf=vf, Vf_src=src, I4y=i4)
        if any(v is None or not math.isfinite(v) for v in (i0, b, y, x, vf)):
            c.update(label="INCOMPLETE", tags=[], notes=["a run has no finite value"], knob=[])
            return c
        tags, notes = [], []
        d10 = d(key, b, i0)
        cl = self.cap_loops(key)
        if abs(d10) > TOL or (cl and abs(d10) > 0.001):
            tags.append("CAP'")
        dy, dx, dvf = d(key, y, b), d(key, x, b), d(key, vf, b)
        if abs(dy) > TOL:
            tags.append("GRID-y'")
        if abs(dx) > TOL:
            tags.append("GRID-x'")
        if abs(dvf) > TOL and "GRID-y'" not in tags and "GRID-x'" not in tags:
            tags.append("GRID-xy'")
        row = SC.ROW[key]
        if any(min(i0, vf) <= e <= max(i0, vf) or abs(e - vf) <= abs(vf - i0) for e in (row.lo, row.hi)):
            notes.append("EDGE'")
        kb = self.knob(key)
        label = "NOT TESTED (KNOB)" if kb else ("NOT CONVERGED'" if tags else "CONVERGED'")
        d4 = d(key, i4, y) if i4 is not None else float("nan")
        star = bool(self.note("I1", key)) or bool(self.note("I2y", key))
        r6 = self.R106[key]
        c.update(label=label, tags=tags, notes=notes, knob=kb, cap_loops=cl, d_I1_I0=d10, d_I2y_B=dy, d_I2x_B=dx,
                 d_Vf_B=dvf, d_I4y_I2y=d4, I4y_shrinks=bool(abs(d4) < abs(dy)), star=star,
                 band=bool(row.lo <= vf <= row.hi), lo=row.lo, hi=row.hi,
                 committed=r6["committed"], committed_band=("✓" in r6["committed"]), committed_pass=r6["committed_pass"],
                 R106_label=r6["label"], R106_tags=r6["tags"], R106_Vf=r6["Vf"],
                 R106_Vf_band=bool(row.lo <= r6["Vf"] <= row.hi), d_Vf_R106Vf=d(key, vf, r6["Vf"]))
        c["pass_if_scored"] = label == "CONVERGED'" and c["band"] and not star
        return c


def main():
    D = Data()
    L = []
    P = lambda s="": (print(s), L.append(s))
    P("Result 111: classification of Result 61's ZPG and APG cells with the interpolated edge read (R111.md frozen rules)")
    P(f"base commit {Q.BASE_COMMIT}; inputs: validation/turbmom_r111_{{I0,I1,I2y,I2x,I2xy,I4y,Con,Coff}}.json,"
      " validation/turbmom_r106_verdict.json, validation/turbmom_r106_R1.json")
    P("values: C_f error % against the band (APG +-5% LES, ZPG +-3% DNS); d on 1 + e")
    P("")

    # ---------------------------------------------------------------- stop rules 1 and 2
    P("0. Stop rules")
    bad1, n1 = [], 0
    for col in C.COLS:
        if col == Q.R61:
            continue
        on, off = D.J["Con"]["values"][col], D.J["Coff"]["values"][col]
        for k in sorted(set(on) | set(off)):
            n1 += 1
            a, b = on.get(k, [None])[0], off.get(k, [None])[0]
            if not (a == b or (a is not None and b is not None and math.isnan(a) and math.isnan(b))):
                bad1.append(f"{col} {k}: on {a!r} off {b!r}")
    P(f"   stop rule 1 (C-all option on vs option absent, same machine, bit for bit): {n1 - len(bad1)}/{n1} identical"
      + (" -> OPTION LEAKED: STOP" if bad1 else " -> no leak"))
    for s in bad1:
        P(f"     DIFFER {s}")
    nr, maxr = 0, 0.0
    for col in C.COLS:
        if col == Q.R61:
            continue
        for k, (a, _) in D.J["Con"]["values"][col].items():
            b = D.R1["values"][col].get(k, [None])[0]
            if b is not None and a is not None and math.isfinite(a) and math.isfinite(b):
                nr += 1
                maxr = max(maxr, abs(a - b) / max(abs(a), abs(b), 1e-300))
    P(f"   C-all against Result 106's committed R1 (report only, not the stop comparison): {nr} cells, max relative"
      f" difference {maxr:.1e}")
    s2 = D.J["I1"]["stop2_differ"]
    P(f"   stop rule 2 (I1 vs turbmom_r106_Rn.json, relative 1e-9): {len(Q.R61_KEYS) - len(s2)}/{len(Q.R61_KEYS)} within"
      + ("" if not s2 else "; differ: " + ", ".join(s2)))
    P("")

    res = {k: D.classify(k) for k in Q.R61_KEYS}

    # ---------------------------------------------------------------- per-cell table
    P("1. Per cell (values in % C_f error; shifts d in %; Vf' source: 'xy' = I2xy, else B' + (I2y - B') + (I2x - B'))")
    P("| cell | I0 | B'=I1 | I2y | I2x | Vf' (src) | d(I1,I0) | d(I2y,B') | d(I2x,B') | d(Vf',B') | label | tags |"
      " notes | Vf' in band | committed | R106 label (tags) | R106 Vf | R106 Vf in band | I4y | d(I4y,I2y) | shrinks |")
    P("|" + "---|" * 21)
    for k in Q.R61_KEYS:
        c = res[k]
        P(f"| {k} | {fv(c['I0'])} | {fv(c['B'])} | {fv(c['I2y'])} | {fv(c['I2x'])} | {fv(c['Vf'])} "
          f"({'xy' if c['Vf_src'] == 'I2xy' else 'sum'}) | {pct(c['d_I1_I0'])} | {pct(c['d_I2y_B'])} | {pct(c['d_I2x_B'])} |"
          f" {pct(c['d_Vf_B'])} | {c['label']} | {' '.join(c['tags']) or '-'} | {' '.join(c['notes']) or '-'} |"
          f" {'yes' if c['band'] else 'no'} | {c['committed']} | {c['R106_label']} ({' '.join(c['R106_tags']) or '-'}) |"
          f" {fv(c['R106_Vf'])} | {'yes' if c['R106_Vf_band'] else 'no'} | {fv(c['I4y'])} | {pct(c['d_I4y_I2y'])} |"
          f" {'yes' if c['I4y_shrinks'] else 'no'} |")
    P("")

    # ---------------------------------------------------------------- counts
    lab = lambda s: [k for k in Q.R61_KEYS if res[k]["label"] == s]
    conv, nconv, knob = lab("CONVERGED'"), lab("NOT CONVERGED'"), lab("NOT TESTED (KNOB)")
    lost16 = [k for k in Q.R61_KEYS if k.startswith("apg") and D.R106[k]["committed_pass"]
              and D.R106[k]["label"] == "NOT CONVERGED"]
    node16 = [k for k in Q.R61_KEYS if D.R106[k]["tags"] == ["NODE"]]
    P("2. Counts")
    for nm, ks in (("all 34 cells", Q.R61_KEYS), ("ZPG (9)", [k for k in Q.R61_KEYS if k.startswith("zpg")]),
                   ("APG (25)", [k for k in Q.R61_KEYS if k.startswith("apg")]),
                   (f"the {len(lost16)} APG committed passes R106 labelled NOT CONVERGED (R109's lost passes)", lost16),
                   (f"the {len(node16)} cells R106 tagged NODE only", node16)):
        cc = sum(k in conv for k in ks); nc = sum(k in nconv for k in ks); kn = sum(k in knob for k in ks)
        ib = sum(res[k]["band"] for k in ks); both = sum(res[k]["band"] and k in conv for k in ks)
        P(f"   {nm}: CONVERGED' {cc}, NOT CONVERGED' {nc}, NOT TESTED (KNOB) {kn}; Vf' in band {ib}/{len(ks)};"
          f" CONVERGED' and in band {both}")
    for t in ("CAP'", "GRID-y'", "GRID-x'", "GRID-xy'"):
        ks = [k for k in Q.R61_KEYS if t in res[k]["tags"]]
        P(f"   tag {t}: {len(ks)}" + (f" ({', '.join(ks)})" if ks else ""))
    ks = [k for k in Q.R61_KEYS if "EDGE'" in res[k]["notes"]]
    P(f"   note EDGE': {len(ks)}" + (f" ({', '.join(ks)})" if ks else ""))
    ks = [k for k in Q.R61_KEYS if res[k]["cap_loops"]]
    P(f"   cells with a loop at its R1 cap in I1/I2y/I2x/I2xy: {len(ks)}")
    sh = [k for k in Q.R61_KEYS if res[k]["I4y_shrinks"]]
    P(f"   I4y (reported only): |d(I4y,I2y)| < |d(I2y,B')| in {len(sh)}/34 cells")
    P("")

    # ---------------------------------------------------------------- band membership changes
    P("3. Band membership of Vf' against the committed cell and against R106's Vf (node read)")
    for k in Q.R61_KEYS:
        c = res[k]
        ch = []
        if c["band"] != c["committed_band"]:
            ch.append(f"committed {'in' if c['committed_band'] else 'out'} -> Vf' {'in' if c['band'] else 'out'}")
        if c["band"] != c["R106_Vf_band"]:
            ch.append(f"R106 Vf {'in' if c['R106_Vf_band'] else 'out'} -> Vf' {'in' if c['band'] else 'out'}")
        if ch:
            P(f"   {k}: " + "; ".join(ch))
    P("")

    # ---------------------------------------------------------------- stop rule 3 / ruling 3 (report, not a stop)
    P("4. Stop rule 3 as ruling 3 (a report, not a stop): |d(Vf', Vf)| > 2%, Vf = R106's node-read final value;"
      " listed for the 9 ZPG cells (stop rule 3) and for every cell R106 labelled CONVERGED (ruling 3)")
    fl = [k for k in Q.R61_KEYS if (k.startswith("zpg") or res[k]["R106_label"] == "CONVERGED")
          and abs(res[k]["d_Vf_R106Vf"]) > TOL]
    for k in Q.R61_KEYS:
        if k.startswith("zpg") or res[k]["R106_label"] == "CONVERGED":
            c = res[k]
            P(f"   {k}: Vf' {c['Vf']!r} Vf {c['R106_Vf']!r} d {pct(c['d_Vf_R106Vf'])} R106 {c['R106_label']}"
              + ("  FLAG" if k in fl else ""))
    P(f"   flagged: {len(fl)}" + (f" ({', '.join(fl)})" if fl else ""))
    P("")

    # ---------------------------------------------------------------- details
    P("5. Details per NOT CONVERGED' / NOT TESTED cell")
    for k in nconv + knob:
        c = res[k]
        P(f"   {k}: {c['label']} {' '.join(c['tags'])}; I4y {c['I4y']!r}; cap loops: {', '.join(c['cap_loops']) or 'none'}"
          + (f"; knob: {'; '.join(c['knob'])}" if c["knob"] else ""))
    if not nconv + knob:
        P("   none")
    P("")

    # ---------------------------------------------------------------- reported separately
    r109 = json.loads((V / "turbmom_r109_rescore.json").read_text())["columns"][Q.R61]
    n = r109["n"]
    bl = sum(res[k]["pass_if_scored"] for k in Q.R61_KEYS)
    cS = dict(r109["counts"]["S"], bl=bl)
    tot = sum(cS[f] / n[f] for f in n) / len(n)
    P("6. Reported separately, NOT part of the verdict and NOT applied (R111.md): reading S for Result 61 if the"
      " interpolated read were the scored read")
    P(f"   34 cells relabelled: pass iff CONVERGED', Vf' in band and no scorer * in I1 or I2y; other cells as R109")
    P(f"   bl family {r109['counts']['S']['bl']}/{n['bl']} -> {bl}/{n['bl']}; total {100 * r109['totals']['S']:.1f}%"
      f" -> {100 * tot:.1f}% (families equally weighted; wall {cS['wall']}/{n['wall']}, free {cS['free']}/{n['free']},"
      f" sep {cS['sep']}/{n['sep']} as R109)")

    (V / "turbmom_r111_verdict.log").write_text("\n".join(L) + "\n")
    out = dict(cells=res, stop1_differ=bad1, stop2_differ=s2, ruling3_flagged=fl, lost16=lost16, node16=node16,
               counts=dict(converged=conv, not_converged=nconv, knob=knob),
               reading_S_interp=dict(bl=bl, total=tot))
    (V / "turbmom_r111_verdict.json").write_text(json.dumps(out, indent=0, default=str) + "\n")


if __name__ == "__main__":
    main()
