"""v8, step 1: the wall rows in SU2 for S-A and k-omega 2006, cross-checked against today's in-house numbers
(reports/turbmom_ops/v8/plan.md; a cross-check, not a re-scoring).

Reads only committed files (CI has no SU2): reports/turbmom_ops/v8/su2_wall/*.csv (SU2 summaries written by
tools/su2_wall_run.py and tools/su2_zpg_run.py; in-house values written by tools/v8_inhouse_wall.py) and the
scorecard log validation/turbmom_scorecard_k.log.  Prints, per row and model:
  (a) the in-house reference: its primary-grid drag error against DNS, which must equal the committed scorecard cell
      to the printed digit (ties the reference to today's scoreboard), and its fine-grid value;
  (b) SU2 G1 and G2 (2-D; the pipe's wedge is 3-D) and their difference (plan: within 2 %);
  (c) d = C_f,SU2(G2) / C_f,in-house(fine) - 1 (KKH: Re_tau ratio; Couette at the Re_tau SU2 reached) and the verdict
      AGREE (|d| <= 0.5 %), CLOSE (<= 2 %), DIFFER (> 2 %) frozen in plan section 5;
  (d) 3-D against 2-D (relative difference, plan: 1e-6) and the spanwise non-uniformity max|u - u_avg|/u_tau (1e-8),
      on the rows the plan runs in 3-D.
Rows whose SU2 runs are not committed yet are printed as "pending".
"""
import csv
import math
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = os.path.join(ROOT, "reports/turbmom_ops/v8/su2_wall")
PAR = ["channel186", "channel550", "channel934", "channel2000", "channel4179",
       "pipe496", "pipe1132", "pipe1972", "pipe3027", "pipe6008", "pipe12055",
       "open_channel181", "open_channel541", "open_channel994", "open_channel1996", "open_channel3009",
       "open_channel6010", "couette170", "couette258", "couette509", "couette989", "couette1033", "couette1975"]
KKH = {"CP1": (1800, 148, 79.0), "CP2": (2640, 152, 49.0), "CP3": (3000, 154, 17.7)}
MODELS = {"sa": "S-A", "kw06": "k-w 2006"}
LABEL = {"channel": "channel, Re_tau", "pipe": "pipe, Re_tau", "open_channel": "open channel, Re_tau",
         "couette": "plane Couette, Re_tau"}


def rd(path):
    return list(csv.DictReader(open(path))) if os.path.exists(path) else []


def su2(model, row, dim, grid):
    r = rd(os.path.join(D, f"{model}_{row}_{dim}d_{grid}.csv"))
    return r[0] if r else None


def geom(row):
    for g in ("open_channel", "channel", "pipe", "couette"):
        if row.startswith(g):
            return g, row[len(g):]


def scorecard_cells():
    """{(label, model): printed drag error %} from the committed scorecard_k log, section 1."""
    out, head = {}, None
    for line in open(os.path.join(ROOT, "validation/turbmom_scorecard_k.log")):
        if line.startswith("| Row |"):
            head = [c.strip() for c in line.strip().strip("|").split("|")]
            continue
        if head and line.startswith("| ") and not line.startswith("|---"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) != len(head):
                continue
            key = c[0] + " | " + c[1]
            for m, lab in MODELS.items():
                v = c[head.index(lab)]
                mm = re.match(r"([+-]?\d+\.\d)%", v)
                if mm:
                    out.setdefault((key, m), float(mm.group(1)))
        if head and line.strip() == "" and out:
            break
    return out


def pct(v, nd=2):
    return "–" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{100 * v:+.{nd}f}%"


def verdict(d):
    if d is None:
        return "pending"
    a = abs(d)
    return "AGREE" if a <= 0.005 else ("CLOSE" if a <= 0.02 else "DIFFER")


def conv_ok(r):
    return r is not None and str(r["stop"]).startswith("S")


def main():
    ih = {(r["model"], r["row"], r["grid"]): r for r in rd(os.path.join(D, "inhouse.csv"))}
    cm = {(r["model"], r["row"], r["dim"], r["grid"]): r for r in rd(os.path.join(D, "inhouse_couette_matched.csv"))}
    sc = scorecard_cells()
    tally = {}
    print(__doc__.strip().splitlines()[0])
    print("SU2 build: /opt/su2 patched-haswell (patches 0001 + 0002), serial, INC_RANS; see plan.md")
    print()
    print("1. Parallel rows. X = U_b+ (Couette U_c+); C_f ratio = (X_in / X_SU2)^2. In-house: primary (scorer) and fine grid.")
    print()
    print("| row | model | scorer cell | in-house primary | in-house fine | SU2 G1 | SU2 G2 | G1-G2 | d (SU2 G2 vs in-house fine) | verdict | SU2 vs DNS |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for row in PAR:
        g, n = geom(row)
        dim = 3 if g == "pipe" else 2
        for m in MODELS:
            p, f = ih.get((m, row, "primary")), ih.get((m, row, "fine"))
            key = f"{LABEL[g]} {n} | drag error %"
            cell = sc.get((key, m))
            pe = float(p["Cf_err_pct"])
            tie = "ok" if cell is not None and abs(round(pe, 1) - cell) < 1e-9 else f"MISMATCH ({cell})"
            xs = {}
            for gr in ("G1", "G2"):
                r = su2(m, row, dim, gr)
                if not conv_ok(r):
                    xs[gr] = None if r is None else float("nan")
                    continue
                if g == "couette":
                    tau = float(r["tau_lower"]); uw = float(r["u_wall"])
                    xs[gr] = (0.5 * uw / math.sqrt(tau), cm.get((m, row, str(dim), gr)))
                else:
                    xs[gr] = (float(r["ub"]), None)

            def ratio(gr):
                v = xs.get(gr)
                if not v or isinstance(v, float):
                    return None
                x, mt = v
                xin = float(mt["Uc_inhouse_fine"]) if g == "couette" and mt else (
                    None if g == "couette" else float(f["Ub"]))
                return None if xin is None else (xin / x) ** 2 - 1
            def xv(gr):
                v = xs.get(gr)
                return "pending" if v is None else ("NOT CONV" if isinstance(v, float) else f"{v[0]:.5f}")
            g12 = None
            if xs.get("G1") and xs.get("G2") and not isinstance(xs["G1"], float) and not isinstance(xs["G2"], float):
                g12 = (xs["G1"][0] / xs["G2"][0]) ** 2 - 1
            d = ratio("G2")
            v = verdict(d)
            tally[(m, v)] = tally.get((m, v), 0) + 1
            xin = float(f["Uc"] if g == "couette" else f["Ub"])
            dns = None if d is None else (1 + float(f["Cf_err_pct"]) / 100) * (1 + d) - 1
            print(f"| {row} | {MODELS[m]} | {cell:+.1f}% {tie} | {pe:+.2f}% | {xin:.5f} | {xv('G1')} | {xv('G2')} | "
                  f"{pct(g12)} | {pct(d)} | {v} | {pct(dns, 1)} |")
    print()
    print("Couette: SU2's upper wall moves at 2 U_c+ of the in-house fine solution; Re_tau is what SU2 reached, and the")
    print("in-house solver is re-run at that Re_tau (inhouse_couette_matched.csv). SU2 vs DNS for Couette uses the")
    print("in-house DNS error at the nominal Re_tau (the Re_tau shift is below 0.5 %, see section 4).")
    print()
    print("2. Couette-Poiseuille (KKH): R_f = sqrt(tau_fixed) Re, R_m = sqrt(|tau_moving|) Re. S-A has no in-house solver.")
    print()
    print("| case | model | quantity | DNS | in-house fine | SU2 G1 | SU2 G2 | G1-G2 | d (SU2 G2 / in-house - 1) | verdict | SU2 vs DNS |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for c, (Re, rf, rmv) in KKH.items():
        for m in MODELS:
            f = ih.get((m, c, "fine"))
            vals = {}
            for gr in ("G1", "G2"):
                r = su2(m, c, 2, gr)
                vals[gr] = None if not conv_ok(r) else (math.sqrt(float(r["tau_lower"])) * Re,
                                                         math.sqrt(abs(float(r["tau_upper"]))) * Re)
            for q, (k, dnsv) in enumerate((("Rf", rf), ("Rm", rmv))):
                fin = float(f[k]) if f else None
                a, b = vals["G1"], vals["G2"]
                g12 = None if (a is None or b is None) else a[q] / b[q] - 1
                d = None if (b is None or fin is None) else b[q] / fin - 1
                v = verdict(d) if fin is not None else ("no in-house" if b is not None else "pending")
                if q == 0 and fin is not None:
                    tally[(m, v)] = tally.get((m, v), 0) + 1
                fmt = lambda t: "pending" if t is None else f"{t[q]:.3f}"
                print(f"| {c} | {MODELS[m]} | {'fixed' if q == 0 else 'moving'} | {dnsv} | "
                      f"{'–' if fin is None else f'{fin:.3f}'} | {fmt(a)} | {fmt(b)} | {pct(g12)} | {pct(d)} | {v} | "
                      f"{pct(None if b is None else b[q] / dnsv - 1, 1)} |")
    print()
    print("Moving-wall R_m is not a counted row since benchmark v3 (it amplifies the fixed-wall error); shown for completeness.")
    print()
    zi = {(r["model"], r["variant"], r["Re_theta"]): r for r in rd(os.path.join(D, "inhouse_zpg.csv"))}
    print("3. ZPG boundary layer: C_f at the scored Re_theta, SU2 plate from the in-house inflow state at Re_theta 677.")
    print("   In-house: scorer cell (scorecard start) and the march from the inflow given to SU2 (S-A: the same).")
    print()
    print("| Re_theta | model | scorer cell | in-house (scorecard start) | in-house (matched) | SU2 G1 | SU2 G2 | G1-G2 | d (G2 vs matched) | verdict | SU2 vs DNS |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for m in MODELS:
        z = {gr: {r["Re_theta"]: r for r in rd(os.path.join(D, f"{m}_zpg_2d_{gr}.csv"))} for gr in ("G1", "G2")}
        for rt in [r["Re_theta"] for r in rd(os.path.join(D, "inhouse_zpg.csv")) if r["model"] == "sa" and r["variant"] == "scorecard"]:
            s0 = zi[(m, "scorecard", rt)]
            mt = zi.get((m, "matched" if m == "kw06" else "scorecard", rt))
            key = f"ZPG boundary layer (marched from Re_theta 677), Re_theta {round(float(rt))} | C_f error %"
            cell = sc.get((key, m))
            pe = float(s0["err_pct"])
            tie = "ok" if cell is not None and abs(round(pe, 1) - cell) < 1e-9 else f"MISMATCH ({cell})"
            c1 = z["G1"].get(rt); c2 = z["G2"].get(rt)
            c1 = float(c1["cf"]) if c1 and c1["stop"].startswith("S") else None
            c2 = float(c2["cf"]) if c2 and c2["stop"].startswith("S") else None
            cm_ = float(mt["cf"])
            d = None if c2 is None else c2 / cm_ - 1
            v = verdict(d)
            tally[(m, v)] = tally.get((m, v), 0) + 1
            g12 = None if (c1 is None or c2 is None) else c1 / c2 - 1
            dns = None if c2 is None else c2 / float(s0["cf_dns"]) - 1
            fz = lambda t: "pending" if t is None else f"{t:.6f}"
            print(f"| {float(rt):.0f} | {MODELS[m]} | {cell:+.1f}% {tie} | {float(s0['cf']):.6f} | {cm_:.6f} | {fz(c1)} | "
                  f"{fz(c2)} | {pct(g12)} | {pct(d)} | {v} | {pct(dns, 1)} |")
    print()
    print("4. 3-D against 2-D (G1), plan section 3 / su2_source_build.md section 5 checks 1-2.")
    print()
    print("| row | model | read-out | 2-D | 3-D | rel. diff | spanwise non-uniformity | check |")
    print("|---|---|---|---|---|---|---|---|")
    for row in ("channel550", "open_channel541", "couette509", "CP1", "zpg"):
        for m in MODELS:
            if row == "zpg":
                a = {r["Re_theta"]: r for r in rd(os.path.join(D, f"{m}_zpg_2d_G1.csv"))}
                b = {r["Re_theta"]: r for r in rd(os.path.join(D, f"{m}_zpg_3d_G1.csv"))}
                if not a or not b:
                    print(f"| zpg | {MODELS[m]} | C_f(Re_theta) | | | | | pending |")
                    continue
                rel = max(abs(float(b[k]["cf"]) / float(a[k]["cf"]) - 1) for k in a)
                nu = float(next(iter(b.values()))["nonuniform"])
                ok = rel <= 1e-6 and nu <= 1e-8
                print(f"| zpg | {MODELS[m]} | C_f at 9 stations (max) | | | {rel:.1e} | {nu:.1e} | {'PASS' if ok else 'FAIL'} |")
                continue
            a, b = su2(m, row, 2, "G1"), su2(m, row, 3, "G1")
            if not (conv_ok(a) and conv_ok(b)):
                print(f"| {row} | {MODELS[m]} | | | | | | pending |")
                continue
            k = "ub" if row.startswith(("channel", "open")) else "tau_lower"
            rel = abs(float(b[k]) / float(a[k]) - 1)
            nu = float(b["nonuniform"])
            ok = rel <= 1e-6 and nu <= 1e-8
            print(f"| {row} | {MODELS[m]} | {k} | {float(a[k]):.10g} | {float(b[k]):.10g} | {rel:.1e} | {nu:.1e} | "
                  f"{'PASS' if ok else 'FAIL'} |")
    print()
    print("5. Verdicts per model (parallel rows by C_f, KKH by the fixed-wall R_f where an in-house value exists, ZPG by station):")
    for m in MODELS:
        print(f"   {MODELS[m]}: " + ", ".join(f"{v} {tally.get((m, v), 0)}" for v in ("AGREE", "CLOSE", "DIFFER", "pending")))


if __name__ == "__main__":
    main()
