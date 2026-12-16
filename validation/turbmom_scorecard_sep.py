"""Result 114: separated-flow benchmark rows (progress family "sep") for the reference models S-A (SA-noft2) and Wilcox
k-omega 2006, assembled from the committed per-cell logs validation/turbmom_sep_<cell>.log. No solve and no cache:
this script only reads those logs (each is replayed by tools/verify_logs.py on its own cell script).

Bands: reports/turbmom_ops/progress_benchmark.json, family "sep" (read from the file). The table uses the scorecard_k
row format, so tools/progress.py can read it for the S-A and k-w 2006 columns.
Cell: primary-grid value; † = primary and coarse grids differ by more than 2%; * = a solve in either grid's cell did
not meet its stop test (or the primary was not run); ✓/✗ = inside/outside the band; – = no solver can run the row.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = os.path.join(HERE, "..", "reports", "turbmom_ops", "progress_benchmark.json")
MODELS = (("sa", "S-A"), ("kw", "k-w 2006"))
# benchmark row name -> (case, primary grid, coarse grid, quantity in the cell logs, flag)
RUN = {
    "backward-facing step x_r": ("step", "l2", "l3", "x_r/H", "S-A: CFL3D-checked; k-w: no 2-D ref."),
    "periodic hill x_reat": ("hill", "192", "96", "x_reat/H", "S-A, k-w: no code ref."),
    "NASA hump bubble length": ("hump", "409", "205", "L_b/c", "S-A: CFL3D-checked; k-w: no 2-D ref."),
}


# benchmark rows whose name does not start with the family's row prefix (progress.py matches rows by prefix)
LOGNAME = {"cylinder Re_D 3900 L_r": "circular cylinder Re_D 3900 L_r"}
# reference values printed beside a cell (judge R114_gate_1, C3 and C5(d)); they change no mark
REFS = {
    ("backward-facing step x_r", "sa"): (6.1107, "this code's S-A level 2 with the fast solver (turbmom_rans2d_backstep_l2.log)"),
    ("backward-facing step x_r", "kw"): (6.815, "CFL3D Wilcox2006-klim-m, time-accurate (data/tmr_backstep; same model variant not shown)"),
}


def read_cell(cell):
    p = os.path.join(HERE, f"turbmom_sep_{cell}.log")
    if not os.path.exists(p):
        return dict(status="not run", stop=False, value=float("nan"), text=[])
    t = open(p).read()
    st = re.search(r"^status: (.*)$", t, re.M)
    status = st.group(1) if st else "not finished"
    m = re.search(r"value \S+ ([-+0-9.naeinf]+)", t)
    val = float(m.group(1)) if m and status.startswith("ok") else float("nan")
    stop = "stop test met: yes" in t
    return dict(status=status, stop=stop, value=val, text=t.strip().splitlines()[1:])


def cell(prim, coarse, band):
    v, c = prim["value"], coarse["value"]
    if v != v:
        return "no value *"
    s = f"{v:.3f}"
    if not (c == c and abs(v / c - 1) <= 0.02):
        s += "†"
    if not (prim["stop"] and coarse["stop"]):
        s += "*"
    return s + (" ✓" if band[0] <= v <= band[1] else " ✗")


def main():
    fam = next(f for f in json.load(open(SPEC))["families"] if f["key"] == "sep")
    print("Separated-flow benchmark (family 'sep'): reference models on the frozen bands of"
          " reports/turbmom_ops/progress_benchmark.json (Result 114)")
    print("  S-A = Spalart-Allmaras SA-noft2; k-w 2006 = Wilcox (2006) k-omega with stress limiter; primary grid value")
    print("cell: value, * = a solver stop test was not met, † = primary and coarse differ by more than 2%,"
          " ✓/✗ = unrounded value inside/outside the band; – = the model/solver cannot run the row (see notes)")
    print("Flag: whether this code's model has a solver-vs-solver reference on the row (CFL3D-checked = this code's S-A"
          " reproduces CFL3D SA on the case: hump +0.09%/+0.10% at 409x109, step +0.7% at level 2 with the fast"
          " solver); k-w cells are this code's k-omega 2006, with no 2-D reference verification")
    print()
    print("| Row | Quantity | Target | Flag | S-A | k-w 2006 |")
    print("|---|---|---|---|---|---|")
    cells = {}
    for t in fam["targets"]:
        band = t["band"]
        if t["row"] in RUN:
            case, gp, gc, _, flag = RUN[t["row"]]
            row = []
            for m, _ in MODELS:
                p, c = read_cell(f"{case}_{m}_{gp}"), read_cell(f"{case}_{m}_{gc}")
                cells[(t["row"], m)] = (p, c)
                row.append(cell(p, c, band))
        else:
            flag, row = "no solver", ["–", "–"]
        name = t["row"] if any(t["row"].startswith(x) for x in fam["row_prefixes"]) else LOGNAME[t["row"]]
        print(f"| {name} | {t['quantity']} | {band[0]:.2f}-{band[1]:.2f} | {flag} | {row[0]} | {row[1]} |")
    print()
    print("Notes (per cell: primary grid first, then coarse; lines copied from the cell logs)")
    for (row, m), (p, c) in cells.items():
        ok = p["value"] == p["value"] and c["value"] == c["value"]
        chs = f"{p['value'] / c['value'] - 1:+.2%}" if ok else "n/a (no primary value)"
        print(f"  {row}, {dict(MODELS)[m]}: grid change primary vs coarse {chs}")
        if (row, m) in REFS and p["value"] == p["value"]:
            ref, what = REFS[(row, m)]
            print(f"      primary vs {what} {ref}: {p['value'] / ref - 1:+.2%} (information only; changes no mark)")
        for r in (p, c):
            for ln in r["text"] or [f"(no log: {r['status']})"]:
                print(f"      {ln}")
    print("  The benchmark row 'cylinder Re_D 3900 L_r' is printed as 'circular cylinder Re_D 3900 L_r' so that it")
    print("    matches the family's row prefix 'circular cylinder' in progress_benchmark.json.")
    print("  NACA 4412 and circular cylinder: '–' for both models. rans2d is Cartesian (no curved walls); rans2d_curv is")
    print("    one structured block without a C-grid branch cut or far-field boundary (needed for the airfoil) and is")
    print("    steady only (the cylinder's mean recirculation length is an average over vortex shedding). Both count as")
    print("    failed (benchmark rule).")
    print("  Step: Cartesian version of the TMR case (inflow at x/H = -110, incompressible), default linear solver; the")
    print("    band is the experiment's (Driver & Seegmiller 1985). CFL3D SA gives 6.066 on the second-finest TMR grid.")
    print("  Hump: incompressible equivalent of CFL3D's boundary conditions; CFL3D SA on 817x217 gives L_b/c 0.606.")
    print("  Hill: our own algebraic grid; no solver-vs-solver reference. Two-dimensional RANS.")
    print("  k-omega: Wilcox's wall omega held in the wall cells makes the solution depend on the first-cell height")
    print("    (rans2d.md); the grids are those of the S-A runs, not refined for k-omega.")


if __name__ == "__main__":
    main()
