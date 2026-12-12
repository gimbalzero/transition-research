"""Result 106, first log: the list of SEEN cells, written from the committed logs and JSONs at the base commit before
any R106 run (R106.md, 'Rule for what is seen' [gate 7], and the further seen items listed there).

Rule: a cell (row, column) of the in-scope columns is seen if it carries * or † in the committed tables of
validation/turbmom_scorecard_k.log or validation/turbmom_scorecard_k_r61.log, or appears in the not_grid_ok lists of
the matching JSON files, or appears in turbmom_scorecard_mlconv.json, turbmom_r61_free_converged.json or the
r61_gridcheck logs.  Further seen items named in R106.md (not covered by the rule) are added with their reason.
Every other in-scope cell that has a solver is blind.

    python validation/turbmom_r106_seen.py   -> .log
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402

SC = C.SC
V = C.V
L = []
P = lambda s="": (print(s), L.append(s))


LOOPS = [
    "wall rows (par:): Principle sigma.parallel (closure principle); Result 61 rans1d.solve; k-w komega.solve; S-A sa.solve;"
    " K1, K2, K2B klwidth.solve (channel, pipe, open channel); K1 cpflow.solve (plane Couette)",
    "Couette-Poiseuille fixed wall (kkh:): Principle (= Result 61, one computation) brentq + sigma.parallel; k-w brentq +"
    " sigma.parallel_komega; K1 cpflow.solve",
    "ZPG (zpg:): Principle, k-w sigma.march (per step); Result 61, S-A bl.march (per step); K1, K2, K2B klbl.startup"
    " (fixed cap 50, not varied) + klbl.march (per step)",
    "APG (apg:): Principle, k-w sigma.march; Result 61, S-A bl.march (per step)",
    "self-similar rows (S:plane_jet, S:round_jet, S:plane_wake): Principle, k-w, S-A, K-series sigma.similarity +"
    " sigma.similarity.bisection (fixed cap 80, not varied); Result 61 unify.symmetric + brentq",
    "marched wake (S:wake_march): Principle, k-w, S-A sigma.march (per step)",
    "mixing layers (S:mix): Principle, k-w, S-A sigma.march (per step); Result 61 unify.mixing_layer; K-series"
    " sigma.mixing_layer_kl (two solves, n pair)",
    "ratio rows: the loops of their two S rows",
    "fixed-count loops with no stop test (cannot end at a cap; not varied in R1): sigma.similarity inner sub-steps"
    " (range(20) at sigma.py:1281 and 'inner'), sigma.march 60-iteration start-up, bl.march S-A 60-iteration"
    " nu~ inversion, klbl start-up inner 30, cpflow ownership freeze (iteration 300; R5: 3000), klwidth.grid's"
    " stretching search; adaptive ODE integration in unify._shoot (solve_ivp, no iteration cap)",
]


def table_cells(log, col):
    """{row key: cell text} from the per-row table of a scorecard_k-format log."""
    lines = (V / f"{log}.log").read_text().splitlines()
    hdr = next(l for l in lines if l.startswith("| Row |"))
    cols = [c.strip() for c in hdr.strip().strip("|").split("|")]
    j = cols.index(col)
    out = {}
    for r in SC.ROWS:
        pre = f"| {r.flow}, {r.case} | {r.quantity} |"
        ln = [l for l in lines if l.startswith(pre)]
        if ln:
            out[r.key] = [c.strip() for c in ln[0].strip().strip("|").split("|")][j]
    return out


def main():
    P("Result 106: SEEN cells (written from committed files at the base commit before any R106 run)")
    P(f"base commit {C.BASE_COMMIT}")
    P(f"in-scope rows: {len(C.ROWS)} (bar rows without the wall jet, the KKH moving-wall rows and the separated rows);"
      f" columns: {', '.join(C.COLS)}")
    P("")
    seen = {c: {} for c in C.COLS}
    add = lambda c, k, why: seen[c].setdefault(k, []).append(why)
    JK = json.loads((V / "turbmom_scorecard_k.json").read_text())["models"]
    JR = json.loads((V / "turbmom_scorecard_k_r61.json").read_text())["models"]
    cells = {}
    for c in C.COLS:
        cells[c] = table_cells(C.COL_LOG[c], c)
        J = JR if c == "Result 61" else JK
        for k in C.ROWKEYS:
            t = cells[c].get(k, "–")
            if "*" in t:
                add(c, k, "* in committed table")
            if "†" in t:
                add(c, k, "† in committed table")
            if k in J[c]["not_grid_ok"]:
                add(c, k, f"not_grid_ok ({C.COL_LOG[c]}.json)")
    ML = json.loads((V / "turbmom_scorecard_mlconv.json").read_text())
    for c, mk in (("Principle", "principle"), ("k-w 2006", "komega"), ("Result 61", "r61")):
        for r in ML[mk]["rows"]:
            add(c, f"S:mix{float(r):g}", "turbmom_scorecard_mlconv.json")
    FC = json.loads((V / "turbmom_r61_free_converged.json").read_text())
    fmap = {"pj": "S:plane_jet", "rj": "S:round_jet", "pw": "S:plane_wake", "m0": "S:mix0", "m0.6": "S:mix0.6",
            "m0.9": "S:mix0.9", "wj_pj": "ratio:wake_jet", "rj_pj": "ratio:round_plane"}
    for k in FC["V"]:
        if k in fmap:
            add("Result 61", fmap[k], "turbmom_r61_free_converged.json")
        elif k not in ("wjS", "wjy"):
            add("Result 61", f"(unmapped key {k})", "turbmom_r61_free_converged.json")
    for g in ("turbmom_r61_gridcheck_sim", "turbmom_r61_gridcheck_sim_r05"):
        J = json.loads((V / f"{g}.json").read_text())
        for v in J.values():
            add("Result 61", f"S:{v['kind']}", f"{g} log")
    # ratio rows built from seen S rows are seen as well (their values are the ratios of seen cells)
    for c in C.COLS:
        for key, a, b in (("ratio:wake_jet", "S:plane_wake", "S:plane_jet"), ("ratio:round_plane", "S:round_jet", "S:plane_jet")):
            if (a in seen[c] or b in seen[c]) and key not in seen[c]:
                add(c, key, f"built from seen {a if a in seen[c] else b}")
    # further seen items named in R106.md (not covered by the rule)
    extra = [("Principle", "S:mix0", "R106.md: Principle mixing layer r = 0, 0.0769 -> 0.0702 at n 2401"),
             ("k-w 2006", "S:mix0", "R106.md: k-w mixing layer r = 0, 0.1338 -> 0.1315"),
             ("S-A", "S:plane_wake", "R106.md: S-A plane wake 0.311 primary vs 0.058 coarse")]
    extra += [("k-w 2006", f"S:{k}", "R106.md: every k-w similarity cell starred") for k in ("plane_jet", "round_jet", "plane_wake")]
    extra += [("Result 61", k, "R106.md: Result 61 boundary layers, primary vs coarse within 0.03%")
              for k in C.ROWKEYS if k.startswith(("zpg:", "apg:"))]
    extra += [("S-A", k, "R106.md scratch diagnostic: S-A bl.march at its cap on 99.9% of ZPG steps") for k in C.ROWKEYS if k.startswith("zpg:")]
    extra += [("Principle", k, "R106.md scratch diagnostic: Principle ZPG 80/3529 steps capped") for k in C.ROWKEYS if k.startswith("zpg:")]
    extra += [("k-w 2006", f"apg:m18n:{x}", "R106.md scratch diagnostic: k-w APG m18n 69/88 steps capped") for x in SC.APG_X]
    extra += [("k-w 2006", "S:mix0", "R106.md scratch diagnostic: k-w r = 0 mixing layer 107/149 steps capped")]
    for c, k, why in extra:
        add(c, k, why)
    P("1. Seen cells per column (reasons)")
    nseen = 0
    for c in C.COLS:
        P(f"   {c}:")
        for k in C.ROWKEYS + sorted(x for x in seen[c] if x not in C.ROWKEYS):
            if k in seen[c]:
                P(f"     {k:22s} [{cells[c].get(k, '-')}] " + "; ".join(dict.fromkeys(seen[c][k])))
                nseen += 1
    P("")
    P("2. Blind cells per column (in scope, with a committed value, not seen)")
    nblind = 0
    out = {}
    for c in C.COLS:
        bl = [k for k in C.ROWKEYS if k not in seen[c] and cells[c].get(k, "–") not in ("–", "")]
        nl = [k for k in C.ROWKEYS if cells[c].get(k, "–") in ("–", "")]
        nblind += len(bl)
        P(f"   {c}: {len(bl)} blind: " + (", ".join(bl) or "none"))
        if nl:
            P(f"   {c}: no solver on this path ('–'): " + ", ".join(nl))
        out[c] = dict(seen={k: list(dict.fromkeys(v)) for k, v in seen[c].items()}, blind=bl, no_solver=nl)
    P("")
    P(f"total: {nseen} seen cells, {nblind} blind cells")
    P("")
    P("3. Instrumented loops per row kind (src/turbmom/numerics.py records; R106.md [gate 10])")
    for ln in LOOPS:
        P("   " + ln)
    (V / "turbmom_r106_seen.log").write_text("\n".join(L) + "\n")
    (V / "turbmom_r106_seen.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
