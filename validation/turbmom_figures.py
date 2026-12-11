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
    panels = [("channel", "Channel"), ("open_channel", "Open channel"), ("pipe", "Pipe"), ("couette", "Plane Couette"),
              ("bl", "Boundary layer (ZPG, marched)")]
    colors = dict(zip(models, (C1, C2, C3)))
    plt.rcParams.update({"font.size": 10.5})
    fig, axg = plt.subplots(2, 3, figsize=(10.5, 6.4), sharey=True)
    axs = axg.ravel()
    rows = []
    for ax, (g, title) in zip(axs, panels):
        ax.axhspan(-2, 2, color="#eef0f3", lw=0, zorder=0)
        ax.axhline(0, color=INK2, lw=0.8, zorder=1)
        for mname, col in colors.items():
            if g == "bl":
                pts = [(float(a), float(b)) for a, b in bl.get(mname, [])]
            else:
                pts = sorted((split(n)[1], e) for n, e in models[mname].items() if split(n)[0] == g)
            if not pts:
                continue
            x, y = np.array(pts).T
            ax.plot(x, y, "-", color=col, lw=2, zorder=3, solid_capstyle="round")
            ax.plot(x, y, "o", color=col, ms=8, mec="white", mew=1.5, zorder=4)
            rows += [(g, mname, xi, yi) for xi, yi in zip(x, y)]
        ax.set_xscale("log"); ax.set_title(title, fontsize=11.5, color=INK, loc="left", pad=6)
        ax.set_xlabel(r"$Re_\theta$" if g == "bl" else r"$Re_\tau$", color=INK2)
        ax.grid(axis="y", color=GRID, lw=0.6); ax.set_ylim(-20, 12)
        ax.set_xticks([t for t in (200, 500, 1000, 2000, 4000, 10000) if ax.get_xlim()[0] <= t <= ax.get_xlim()[1]])
        ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
        ax.tick_params(length=3)
    for ax in (axs[0], axs[3]):
        ax.set_ylabel("Drag error vs DNS (%)")
    axs[4].text(0.97, 0.06, "k–ω not run on the\nmarched boundary layer", transform=axs[4].transAxes, ha="right",
                va="bottom", fontsize=9, color=INK2)
    # the sixth slot carries the legend and the reading key
    leg = axs[5]; leg.axis("off")
    for i, (mname, col) in enumerate(colors.items()):
        yv = 0.82 - 0.15 * i
        leg.plot([0.04, 0.16], [yv, yv], "-", color=col, lw=2, transform=leg.transAxes, clip_on=False)
        leg.plot([0.10], [yv], "o", color=col, ms=8, mec="white", mew=1.5, transform=leg.transAxes, clip_on=False)
        leg.text(0.21, yv, mname, transform=leg.transAxes, va="center", fontsize=11, color=INK)
    leg.add_patch(plt.Rectangle((0.04, 0.27), 0.12, 0.08, transform=leg.transAxes, color="#eef0f3", lw=0))
    leg.text(0.21, 0.31, "±2% of DNS", transform=leg.transAxes, va="center", fontsize=11, color=INK)
    leg.text(0.04, 0.10, "One set of constants for every flow;\nnothing refitted per case.", transform=leg.transAxes,
             fontsize=9.5, color=INK2, va="center")
    fig.suptitle("Drag error across five wall flows: the stress-length principle against two standard models",
                 fontsize=12.5, color=INK, x=0.012, ha="left", y=0.985)
    fig.tight_layout(rect=(0, 0, 1, 0.96), h_pad=2.2, w_pad=1.2)
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"turbmom_scorecard.{ext}", dpi=200)
    (OUT / "turbmom_scorecard.csv").write_text("flow,model,Re,drag_error_pct\n" + "\n".join(f"{a},{b},{c:g},{d:g}" for a, b, c, d in rows))


if __name__ == "__main__":
    scorecard()
