"""Mean velocity-deficit profiles of the Moser, Rogers & Ewing temporal plane wakes (TAM 829 fig. 4).

Reads the hand-entered digitised points in fig4_digitised_raw.csv (nothing is read from the PDF), writes
fig4_mean_deficit.csv, and prints the checks that README.md quotes:
  - the two identities of the authors' normalisation: dU/U0 = -1 at y/b = 0 and dU/U0 = -0.5 at y/b = 0.5;
  - the pairwise maximum difference between the cases' mean profiles on a common similarity coordinate,
    in percent of the peak deficit U0.

Run from the repository root:  python data/plane_wake_moser1998/make_fig4_profiles.py > data/plane_wake_moser1998/make_fig4_profiles.log
"""
import csv
import itertools
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "fig4_digitised_raw.csv"
OUT = HERE / "fig4_mean_deficit.csv"

CASES = ["unforced", "weakly_forced", "strongly_forced", "weygandt_mehta"]
DNS = CASES[:3]
# Reading uncertainty (plus or minus, in units of U0) by method; see README.md, "Figure 4".
UNC = {"column": 0.010, "hand": 0.015, "coincident": 0.010, "dot": 0.006, "symbol": 0.010}
GRID = [round(0.05 * i, 2) for i in range(31)]   # common similarity coordinate y/b = 0, 0.05, ..., 1.50
MAX_SPAN = 0.07   # interpolate scattered points (dots, symbols) only between neighbours this close in y/b


def load():
    pts = {c: [] for c in CASES}
    with open(RAW) as f:
        rows = [l for l in f if not l.startswith("#")]
    for r in csv.DictReader(rows):
        pts[r["curve"]].append((float(r["y_over_b"]), float(r["dU_over_U0"]), r["method"]))
    for c in pts:
        pts[c].sort()
    return pts


def on_grid(p):
    """Value of one case at each grid station: the station reading itself, or a linear interpolation
    between two neighbouring points no more than MAX_SPAN apart. None where the case is not defined."""
    xs = [q[0] for q in p]
    out = {}
    for e in GRID:
        hit = [q for q in p if abs(q[0] - e) < 1e-9]
        if hit:
            out[e] = hit[0][1]
            continue
        for (x0, y0, _), (x1, y1, _) in zip(p, p[1:]):
            if x0 < e < x1 and x1 - x0 <= MAX_SPAN:
                out[e] = y0 + (y1 - y0) * (e - x0) / (x1 - x0)
        if e < xs[0] or e > xs[-1]:
            out.pop(e, None)
    return out


def main():
    pts = load()
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["case", "y_over_b", "y_over_yhalf", "dU_over_U0", "deficit_over_Us",
                    "readoff_unc_over_U0", "method"])
        for c in CASES:
            for y, v, m in pts[c]:
                w.writerow([c, f"{y:.4f}", f"{2 * y:.4f}", f"{v:.4f}", f"{-v:.4f}", f"{UNC[m]:.3f}", m])
    print(f"wrote {OUT.name}: " + ", ".join(f"{c} {len(pts[c])}" for c in CASES))

    grid = {c: on_grid(pts[c]) for c in CASES}
    print("\nidentity checks (authors' normalisation: dU/U0 = -1 on the centreline, -0.5 at y/b = 0.5)")
    for c in CASES:
        g = grid[c]
        y0 = pts[c][0]
        half = g.get(0.5)
        hs = f"{half:+.3f}" if half is not None else "  n/a"
        print(f"  {c:16s} first point y/b={y0[0]:.3f} dU/U0={y0[1]:+.3f}   dU/U0(0.5)={hs}")

    def compare(a, b):
        common = sorted(set(grid[a]) & set(grid[b]))
        d = [(abs(grid[a][e] - grid[b][e]), e) for e in common]
        mx, at = max(d)
        rms = (sum(x * x for x, _ in d) / len(d)) ** 0.5
        print(f"  {a:16s} vs {b:16s} n={len(common):2d}  y/b {common[0]:.2f}-{common[-1]:.2f}  "
              f"max |diff| = {100 * mx:5.1f}% of U0 at y/b={at:.2f}   rms {100 * rms:4.1f}%")

    print("\npairwise difference of the mean profiles on the common grid y/b = 0, 0.05, ..., 1.50 "
          "(stations where both are defined), percent of the peak deficit U0")
    for a, b in itertools.combinations(DNS, 2):
        compare(a, b)
    print("experiment (Weygandt & Mehta 1993 symbols, scattered) against the simulations:")
    for a in DNS:
        compare("weygandt_mehta", a)


if __name__ == "__main__":
    main()
