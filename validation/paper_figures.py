"""Figures for the paper, built only from cached results (no solver runs).

Usage: python validation/paper_figures.py [name ...]   (default: all)
Writes reports/figures/<name>.pdf and .png, and reports/figures/<name>.csv with the
plotted data (the table view of each figure).

Palette: the categorical slots below pass the colour-vision-deficiency checks
(worst adjacent CVD dE 11.8, normal-vision dE 20.5); slots 2-4 are below 3:1 contrast on white,
so every series carries a direct label and its own marker or line style.
"""
import csv
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "reports" / "figures"
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

C1, C2, C3, C4, C5, C6 = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
STATION = 0.038   # HWT-8 sensor spacing (m)

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.edgecolor": INK2, "axes.labelcolor": INK,
    "xtick.color": INK2, "ytick.color": INK2, "text.color": INK, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.6, "axes.spines.top": False,
    "axes.spines.right": False, "lines.linewidth": 1.5, "lines.markersize": 5,
    "legend.frameon": False, "savefig.dpi": 300, "figure.dpi": 100, "pdf.fonttype": 42,
})


def save(fig, name, rows=None, header=None):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight", dpi=200)
    plt.close(fig)
    if rows is not None:
        with open(OUT / f"{name}.csv", "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(header)
            w.writerows(rows)
    print(f"wrote reports/figures/{name}.pdf/.png" + (" + .csv" if rows is not None else ""))


def label_end(ax, x, y, text, color=INK, dx=4, dy=0, **kw):
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points", color=color,
                va="center", fontsize=8, **kw)


def _load(name):
    return json.loads((HERE / name).read_text())


def _rms_curve(res, s_grid):
    """Planar |p_w|(s) and azimuthal RMS of the oblique wave on a common s grid."""
    pl = [r for r in res if r["case"]["psi"] == 0.0][0]
    planar = np.interp(s_grid, pl["s"], pl["pw"])
    var = np.zeros_like(s_grid)
    for r in res:
        c = r["case"]
        if c["psi"] == 0.0:
            continue
        n = c["n_az"]
        a = np.interp(s_grid, r["s"], r["pw"], left=0.0, right=np.nan)
        w = 0.0 if n == 0 else (1.0 if n <= 30 else 2.0)
        var += (a**2 if n == 0 else 2 * w * a**2)
    return planar, np.sqrt(var)


# --------------------------------------------------------------------------- figures

def fig_planar_dns():
    """Planar slow wave from the stagnation point vs the Rn = 0.5 mm DNS (Schuabb Fig. 3b)."""
    import nose_hlns as nh
    res = [r for r in _load("nose_hlns_dns.json") if r["case"]["key"][1] == {}][0]
    ds = json.loads((ROOT / "data" / "schuabb2025_hwt8_dns.json").read_text())
    Ap = 0.0032
    dns = sorted((r["conditions"]["x_m"] * 1e3, r["value"] * 448.8 / Ap) for r in ds["records"]
                 if r["id"].startswith("fig3b/wall_pressure/f300/"))
    mf = nh.mean_flow("Rn0.5_long")
    xg = mf.geometry.x_w(np.array(res["s"]))
    pw = np.array(res["pw"])
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    m = xg >= 1.0
    ax.semilogy(xg[m], pw[m], color=C1, label="HLNS from the nose")
    ax.semilogy(xg[m], 2 * pw[m], color=C1, ls="--", lw=1.0, label="HLNS, peak convention (x2)")
    xd, yd = np.array(dns).T
    ax.semilogy(xd, yd, "o", color=INK, ms=4, mfc="white", mew=1.0, label="DNS (Schuabb et al. 2025)")
    ax.set_xlabel("axial distance from nose, x (mm)")
    ax.set_ylabel(r"$|p'_w| \,/\, |p'_{\infty}|$")
    ax.set_xlim(0, 245)
    ax.legend(loc="upper left")
    rows = [(f"{a:.3f}", f"{b:.5g}") for a, b in zip(xg[m][::4], pw[m][::4])]
    rows += [("DNS", "")] + [(f"{a:.1f}", f"{b:.5g}") for a, b in dns]
    save(fig, "planar_vs_dns_Rn0.5", rows, ["x_mm", "abs_pw_over_pinc"])


def fig_receptivity_evolution():
    """Planar and oblique (psi = 70 deg, azimuthal RMS) wall response from the stagnation
    point, for both nose radii."""
    s = np.geomspace(0.05, 239.0, 600)
    fig, ax = plt.subplots(figsize=(3.5, 2.8))
    rows = []
    for rn, col in (("0.05", C1), ("0.5", C2)):
        res = _load(f"nose_hlns_oblique_Rn{rn}.json")
        pl, rms = _rms_curve(res, s)
        ax.loglog(s, pl, color=col, lw=1.5, label=f"planar, $R_n$ = {rn} mm")
        ax.loglog(s, rms, color=col, lw=1.5, ls="--", label=rf"oblique $\psi$ = 70° (RMS), $R_n$ = {rn} mm")
        rows += [(rn, f"{a:.4g}", f"{b:.4g}", f"{c:.4g}") for a, b, c in zip(s[::10], pl[::10], rms[::10])]
    ax.set_xlabel("surface distance from stagnation point, s (mm)")
    ax.set_ylabel(r"$|p'_w| \,/\, |p'_{\infty}|$")
    ax.set_xlim(0.05, 240)
    ax.set_ylim(0.1, 2e3)
    ax.legend(loc="upper center", fontsize=7)
    save(fig, "receptivity_from_nose", rows, ["Rn_mm", "s_mm", "planar", "rms_psi70"])


def fig_azimuthal_modes():
    """Azimuthal-mode content of the psi = 70 deg wave at 240 mm, relative to planar."""
    fig, ax = plt.subplots(figsize=(3.5, 2.4))
    rows = []
    for rn, col, mk in (("0.05", C1, "o"), ("0.5", C2, "s")):
        res = _load(f"nose_hlns_oblique_Rn{rn}.json")
        pl = [r for r in res if r["case"]["psi"] == 0.0][0]["p_wall"]["240"]
        d = sorted((r["case"]["n_az"], r["p_wall"]["240"] / pl) for r in res if r["case"]["psi"] == 70.0)
        n, a = np.array(d).T
        ax.semilogy(n, a, marker=mk, color=col, ms=4, lw=1.0, label=f"$R_n$ = {rn} mm")
        rows += [(rn, int(k), f"{v:.4g}") for k, v in d]
    ax.set_xlabel("azimuthal mode number, n")
    ax.set_ylabel(r"$|p'_{w,n}| \,/\, |p'_{w,\mathrm{planar}}|$ at 240 mm")
    ax.legend(loc="upper right")
    save(fig, "azimuthal_modes_240mm", rows, ["Rn_mm", "n", "ratio_to_planar"])


def fig_hwt8_onset():
    """Held-out HWT-8 onset vs unit Reynolds number."""
    d = _load("hwt8_onset_prediction_results_nose0.05.json")
    P = d["points"]
    re = np.array([p["Re"] for p in P])
    fig, ax = plt.subplots(figsize=(3.5, 2.8))
    ax.errorbar(re, [p["measured"] for p in P], yerr=STATION / 2, fmt="o", color=INK, ms=5,
                mfc=INK, capsize=2, lw=0.8, zorder=5, label="measured (Schuabb Fig. 15)")
    series = (("model", C1, "-", "D", "this model (nose receptivity)"),
              ("eN", C3, "--", "^", r"$e^N$, N from DNS"),
              ("pate", C2, ":", "v", "Pate correlation"),
              ("planar", C4, "-.", "s", "planar receptivity"))
    for key, col, ls, mk, lab in series:
        y = np.array([p[key] for p in P])
        ax.plot(re, y, color=col, ls=ls, marker=mk, ms=4, label=lab)
    ax.set_xlabel(r"unit Reynolds number ($10^6$/m)")
    ax.set_ylabel("transition onset, x (m)")
    ax.set_ylim(0.1, 0.55)
    ax.legend(loc="upper right", fontsize=7)
    rows = [(p["Re"], p["measured"], *(f"{p[k]:.4f}" for k in ("model", "eN", "pate", "planar"))) for p in P]
    save(fig, "hwt8_onset", rows, ["Re_1e6_per_m", "measured_m", "model_m", "eN_m", "pate_m", "planar_m"])


def fig_frequency_dependence():
    """Oblique/planar ratio and C(psi = 70) vs frequency, Rn = 0.05 mm."""
    pts = []
    for fk, tag in ((250, "_f250"), (300, ""), (400, "_f400")):
        f = HERE / f"nose_hlns_oblique_Rn0.05{tag}.json"
        if not f.exists():
            continue
        res = _load(f.name)
        pl = [r for r in res if r["case"]["psi"] == 0.0][0]["p_wall"]["240"]
        p70 = {r["case"]["n_az"]: r["p_wall"]["240"] for r in res if r["case"]["psi"] == 70.0}
        if len(p70) < 15:            # run still in progress
            continue
        ns = sorted(p70)
        w = np.array([0.0] + [1.0 if n <= 30 else 2.0 for n in ns[1:]])
        a = np.array([p70[n] for n in ns])
        rms = np.sqrt(a[0] ** 2 + 2 * np.sum(w * a**2))
        pts.append((fk, pl, rms, rms / pl, max(ns)))
    if len(pts) < 2:
        print("frequency_dependence: fewer than two frequencies cached; skipped")
        return
    fk, pl, rms, ratio, nmax = map(np.array, zip(*pts))
    fig, ax = plt.subplots(figsize=(3.5, 2.4))
    ax.plot(fk, ratio, "o-", color=C1, ms=5)
    for x, y, nm in zip(fk, ratio, nmax):
        label_end(ax, x, y, f"n ≤ {nm}", INK2, dx=5, dy=6)
    ax.set_xlabel("frequency (kHz)")
    ax.set_ylabel(r"RMS($\psi$ = 70°) / planar at 240 mm")
    ax.set_ylim(0, max(ratio) * 1.3)
    save(fig, "frequency_dependence_Rn0.05",
         [(int(a), f"{b:.4g}", f"{c:.4g}", f"{d:.4g}", int(e)) for a, b, c, d, e in pts],
         ["f_kHz", "planar_240", "rms70_240", "ratio", "n_max"])


def fig_larc_spectrum():
    """Measured LaRC 20-inch pitot spectrum vs the HWT-8 nozzle-DNS shape (premultiplied,
    unit variance over 0.3-180 kHz)."""
    import larc20_onset_prediction as L
    f = np.geomspace(1e3, 6e5, 400)
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    a = f * L.spectrum(f, "pitot")
    b = f * L.spectrum(f, "hwt8")
    b = np.where(b > 0, b, np.nan)        # HWT-8 shape is defined only over its DNS range
    ax.loglog(f / 1e3, a, color=C1, label="LaRC 20-inch, measured pitot (Chou et al. 2018)")
    ax.loglog(f / 1e3, b, color=C2, ls="--", label="HWT-8 nozzle DNS shape (Schuabb Fig. 28)")
    ax.axvspan(250, 350, color=GRID, lw=0, zorder=0)
    ax.text(240, 0.6, "second-mode band", fontsize=7, color=INK2, ha="right")
    ax.set_xlabel("frequency (kHz)")
    ax.set_ylabel(r"$f\,S(f)$ / variance")
    ax.set_ylim(1e-4, 1)
    ax.legend(loc="lower left", fontsize=7)
    save(fig, "larc20_spectrum", [(f"{x:.4g}", f"{y:.4g}", f"{z:.4g}") for x, y, z in zip(f[::8], a[::8], b[::8])],
         ["f_Hz", "fS_larc_pitot", "fS_hwt8"])


FIGS = dict(planar_dns=fig_planar_dns, evolution=fig_receptivity_evolution,
            modes=fig_azimuthal_modes, hwt8=fig_hwt8_onset, freq=fig_frequency_dependence,
            larc_spectrum=fig_larc_spectrum)

if __name__ == "__main__":
    for name in (sys.argv[1:] or FIGS):
        FIGS[name]()
