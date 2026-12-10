"""Figures for the turbulent-momentum-transport programme (reads logs; one SA solve for the Re_tau 186 point).

    python validation/turbmom_figures.py -> reports/figures/turbmom_*.pdf/.png/.csv
"""
import re
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

V = Path(__file__).resolve().parent
OUT = V.parent / "reports" / "figures"; OUT.mkdir(parents=True, exist_ok=True)
C1, C2, C3 = "#257de0", "#f47230", "#00b894"           # validated categorical order (paper_figures.py)
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})


def parse_parallel(path, pat):
    d = {}
    for line in (V / path).read_text().splitlines():
        m = re.match(pat, line)
        if m:
            d[m.group(1)] = float(m.group(2))
    return d


def split(name):
    m = re.match(r"([a-z_]+?)(\d+)$", name)
    return m.group(1), float(m.group(2))


def scorecard():
    models = {
        "Stress-length principle": parse_parallel("turbmom_scorecard.log", r"^(\w+\d+)\s+([+-][\d.]+)%"),
        "Spalart–Allmaras": parse_parallel("turbmom_sa_baseline.log", r"^(\w+\d+)\s+U_rms\s+[\d.]+\s+U_max\s+[\d.]+\s+drag\s+([+-][\d.]+)%"),
        "k–ω (2006)": {},
    }
    for line in (V / "turbmom_komega_baseline.log").read_text().splitlines()[1:]:
        parts = re.findall(r"drag\s+([+-][\d.]+)%", line)
        if len(parts) == 2:
            models["k–ω (2006)"][line.split()[0]] = float(parts[1])
    # Result 37: the channel "180" file is at Re_tau = 186.3 (read on its own grid); the header reading made
    # every model's lowest channel point wrong. Replace it with the grid reading for all three models:
    # principle and k-omega from Result 50's unified log, Spalart-Allmaras solved here on the same profile.
    m186 = re.search(r"^\s*channel186\s+([+-][\d.]+)%\s+[+-][\d.]+%\s+([+-][\d.]+)%", (V / "turbmom_unify_sigma.log").read_text(), re.M)
    sys.path.insert(0, str(V.parent / "src"))
    from turbmom.data import load_all
    from turbmom import sa, rans1d
    p186 = [p for p in load_all(channel_re_from_grid=True) if p.name == "channel186"][0]
    sa186 = 100 * rans1d.compare(p186, sa.solve(p186.geometry, p186.Re_tau))["Cf_err"]
    for mname, val in (("Stress-length principle", float(m186.group(1))), ("k–ω (2006)", float(m186.group(2))),
                       ("Spalart–Allmaras", sa186)):
        models[mname].pop("channel180", None)
        models[mname]["channel186"] = val
    bl = {"Stress-length principle": re.findall(r"(\d+):([+-][\d.]+)%", (V / "turbmom_scorecard.log").read_text().split("ZPG boundary layer")[1].splitlines()[0]),
          "Spalart–Allmaras": re.findall(r"Re_theta\s+(\d+)\s+cf DNS [\d.]+ model [\d.]+ \(\s*([+-][\d.]+)%", (V / "turbmom_bl_march.log").read_text().split("== stress_length")[0])}
    panels = [("channel", "Channel"), ("open_channel", "Open channel"), ("pipe", "Pipe"), ("couette", "Couette"), ("bl", "Boundary layer (ZPG, marched)")]
    colors = dict(zip(models, (C1, C2, C3)))
    fig, axs = plt.subplots(1, 5, figsize=(11.5, 2.9), sharey=True)
    rows = []
    for ax, (g, title) in zip(axs, panels):
        ax.axhspan(-2, 2, color=GRID, lw=0, zorder=0)
        ax.axhline(0, color=INK2, lw=0.8, zorder=1)
        for mname, col in colors.items():
            if g == "bl":
                pts = [(float(a), float(b)) for a, b in bl.get(mname, [])]
            else:
                pts = sorted((split(n)[1], e) for n, e in models[mname].items() if split(n)[0] == g)
            if not pts:
                continue
            x, y = np.array(pts).T
            ax.plot(x, y, "-o", color=col, lw=2, ms=4.5, mec="white", mew=1.0, label=mname, zorder=3)
            rows += [(g, mname, xi, yi) for xi, yi in zip(x, y)]
        ax.set_xscale("log"); ax.set_title(title, fontsize=9, color=INK, loc="left")
        ax.set_xlabel(r"$Re_\theta$" if g == "bl" else r"$Re_\tau$")
        ax.grid(axis="y", color=GRID, lw=0.6); ax.set_ylim(-20, 18)
        ax.set_xticks([t for t in (200, 500, 1000, 2000, 4000, 10000) if ax.get_xlim()[0] <= t <= ax.get_xlim()[1]])
        ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
    axs[0].set_ylabel("Drag error vs DNS (%)")
    axs[0].legend(frameon=False, fontsize=8, loc="lower left")
    fig.suptitle("One set of constants, every flow: drag error of the stress-length principle and two transport models "
                 "(grey band ±2%)", fontsize=9, color=INK, x=0.01, ha="left")
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"turbmom_scorecard.{ext}", dpi=200)
    (OUT / "turbmom_scorecard.csv").write_text("flow,model,Re,drag_error_pct\n" + "\n".join(f"{a},{b},{c:g},{d:g}" for a, b, c, d in rows))


if __name__ == "__main__":
    scorecard()
