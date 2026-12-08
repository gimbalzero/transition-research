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


def fig_sensitivity():
    """Onset shift at Re = 12.6e6/m for factor-of-2-type changes of each model input."""
    import hwt8_onset_prediction as H
    d = _load("hwt8_onset_prediction_results_nose0.05.json")
    tab = H.Table(json.loads(H.CACHE.read_text())["rows"])
    C, ac = d["C_psi70"], d["A_crit_p1"]
    xs = np.linspace(0.08, H.X_MAX, 300)
    re = 12.6

    def x_on(C=C, pr=0.04, a=ac, se=0.0):
        return H.onset(lambda x: H.amplitude(tab, C, re, x, pr, se), a, xs)
    x0 = x_on()
    cases = [("receptivity C  x2 / ÷2", x_on(C=2 * C), x_on(C=C / 2)),
             ("onset amplitude  x2 / ÷2", x_on(a=2 * ac), x_on(a=ac / 2)),
             ("noise p'rms  5% / 3%", x_on(pr=0.05), x_on(pr=0.03)),
             ("spectrum  ~Re^0.2 / fixed", x_on(se=0.2), x0)]
    fig, ax = plt.subplots(figsize=(3.5, 1.9))
    rows = []
    for i, (lab, a, b) in enumerate(cases[::-1]):
        da, db = (a - x0) / STATION, (b - x0) / STATION
        ax.barh(i, da, color=C1, height=0.55)
        ax.barh(i, db, color=C2, height=0.55)
        rows.append((lab, f"{a:.4f}", f"{b:.4f}", f"{da:+.2f}", f"{db:+.2f}"))
    ax.set_yticks(range(len(cases)), [c[0] for c in cases[::-1]])
    ax.axvline(0, color=INK2, lw=0.8)
    ax.set_xlabel(f"onset shift (sensor stations of {STATION * 1e3:.0f} mm)")
    ax.grid(axis="y", visible=False)
    ax.set_title(f"HWT-8, Re = {re}e6/m: baseline onset {x0:.3f} m; blue = first change, orange = second",
                 fontsize=7, color=INK2, loc="left")
    save(fig, "onset_sensitivity", rows[::-1], ["input", "onset_first_m", "onset_second_m",
                                                "shift_first_st", "shift_second_st"])


def fig_method():
    """Schematic of the prediction chain."""
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
    steps = [("Noise", "S(f), p'rms,\nslow acoustic,\ndirection ψ"),
             ("Bow shock", "linearised\nRankine–Hugoniot,\nshock-fitted"),
             ("Nose region", "NS mean flow;\nHLNS from the\nstagnation point"),
             ("Receptivity", "C(f, ψ): wall\namplitude per unit\nincident pressure"),
             ("Growth", "PSE N-factors\nfrom branch I"),
             ("Onset", "A = C p' e$^N$\nover the spectrum\nreaches A$_{crit}$")]
    fig, ax = plt.subplots(figsize=(7.0, 1.7))
    ax.set_axis_off()
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 1)
    w, h = 0.86, 0.62
    for i, (t, sub) in enumerate(steps):
        x0 = i + 0.07
        col = C1 if i in (1, 2, 3) else INK2
        ax.add_patch(FancyBboxPatch((x0, 0.2), w, h, boxstyle="round,pad=0.0,rounding_size=0.04",
                                    fc="white", ec=col, lw=1.2))
        ax.text(x0 + w / 2, 0.71, t, ha="center", va="center", fontsize=7.5, weight="bold", color=INK)
        ax.text(x0 + w / 2, 0.43, sub, ha="center", va="center", fontsize=6, color=INK2, linespacing=1.25)
        if i < len(steps) - 1:
            ax.add_patch(FancyArrowPatch((x0 + w + 0.005, 0.51), (x0 + 1.0 - 0.005, 0.51),
                                         arrowstyle="-|>", mutation_scale=8, color=INK2, lw=1.0))
    ax.annotate("", xy=(3.93, 0.1), xytext=(1.07, 0.1),
                arrowprops=dict(arrowstyle="-", color=C1, lw=1.2))
    ax.text(2.5, 0.0, "computed here from first principles (blue)", ha="center", va="bottom", fontsize=6.5, color=C1)
    ax.text(5.5, 0.0, "nothing fitted to the case predicted", ha="center", va="bottom", fontsize=6.5, color=INK2)
    save(fig, "method_chain")


def fig_quasisteady():
    """30 kHz planar wave on the Rn = 0.5 mm cone against the quasi-steady limits."""
    import nose_hlns as nh
    from hyptran import nose_flow as nf
    from hyptran.taylor_maccoll import cone_edge
    mf = nh.mean_flow("Rn0.5_long")
    fs, gas = mf.freestream, mf.gas
    M, gm = fs["M1"], gas.gamma
    dlnM = -(1 / (gm * M) + (gm - 1) / (2 * gm))
    fc = lambda m: cone_edge(m, fs["p1"], fs["T1"], 7.0, gas).p / fs["p1"]
    k = (np.log(fc(M * 1.001)) - np.log(fc(M / 1.001))) / (2 * np.log(1.001))
    cone = (1 + k * dlnM) * fc(M)
    stag = (1 + 2 * dlnM) * nf.rayleigh_pitot(M, 1.0)
    res = {r["case"]["N"]: r for r in _load("nose_hlns_quasisteady.json")}
    fig, ax = plt.subplots(figsize=(3.5, 2.5))
    rows = []
    for N, col, ls in ((100, C1, "-"), (60, C2, "--")):
        r = res[N]
        ax.loglog(r["s"], r["pw"], color=col, ls=ls, label=f"HLNS, N = {N}")
        rows += [(N, f"{a:.4g}", f"{b:.4g}") for a, b in zip(r["s"], r["pw"])]
    ax.plot([0.02, 0.06], [stag, stag], color=INK, lw=2)
    label_end(ax, 0.06, stag, f"stagnation limit {stag:.1f}", INK)
    ax.plot([15, 60], [cone, cone], color=INK, lw=2)
    label_end(ax, 15, cone, f"cone limit {cone:.2f}", INK, dx=-4, dy=8)
    ax.set_xlabel("surface distance from stagnation point, s (mm)")
    ax.set_ylabel(r"$|p'_w| \,/\, |p'_{\infty}|$")
    ax.set_xlim(0.02, 60)
    from matplotlib.ticker import FixedLocator, NullFormatter, ScalarFormatter
    ax.yaxis.set_major_locator(FixedLocator([2, 5, 10, 20, 50]))
    ax.yaxis.set_major_formatter(ScalarFormatter())
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.legend(loc="lower left", title="N = 60 and 100 coincide", title_fontsize=7)
    save(fig, "quasisteady_check", rows, ["N", "s_mm", "abs_pw_over_pinc"])


def fig_direction():
    """Oblique/planar ratio vs wave direction psi (Rn = 0.05 mm, 300 kHz)."""
    import hwt8_onset_prediction as H
    R = H.direction_ratios()
    psi = np.array(sorted(R)); r = np.array([R[p] for p in psi])
    fig, ax = plt.subplots(figsize=(3.5, 2.5))
    ax.plot(psi, r, "o-", color=C1, ms=5, label="HLNS from the nose (azimuthal RMS / planar)")
    lim = np.degrees(np.arccos(1 / 8.08))
    ax.axvline(lim, color=INK2, lw=0.8, ls=":")
    ax.text(lim - 0.5, 0.02, "slow wave cannot\npropagate beyond", ha="right", fontsize=7, color=INK2)
    g = np.linspace(psi[0], psi[-1], 2001)
    R2 = np.interp(g, psi, r**2)
    notes = []
    for sig, ls in ((4, "--"), (8, ":")):
        w = np.exp(-0.5 * ((g - 70) / sig) ** 2)
        reff = np.sqrt(np.sum(w * R2) / np.sum(w))
        ax.plot([52, 76.5], [reff, reff], color=C2, ls=ls, lw=1.0)
        notes.append(f"{'dashed' if ls == '--' else 'dotted'}: spread σ = {sig}° about 70° → {reff:.3f}")
    ax.text(0.98, 0.97, "\n".join(notes), transform=ax.transAxes, ha="right", va="top", fontsize=7, color=C2)
    ax.set_xlabel(r"incidence direction of the slow wave, $\psi$ (deg)")
    ax.set_ylabel("ratio to planar at 240 mm")
    ax.set_ylim(0, 0.3)
    ax.set_xlim(52, 85)
    save(fig, "direction_dependence_Rn0.05", [(f"{a:g}", f"{b:.4g}") for a, b in zip(psi, r)], ["psi_deg", "ratio"])


FIGS = dict(planar_dns=fig_planar_dns, evolution=fig_receptivity_evolution,
            modes=fig_azimuthal_modes, hwt8=fig_hwt8_onset, freq=fig_frequency_dependence,
            larc_spectrum=fig_larc_spectrum, sensitivity=fig_sensitivity, method=fig_method, quasisteady=fig_quasisteady, direction=fig_direction)

if __name__ == "__main__":
    for name in (sys.argv[1:] or FIGS):
        FIGS[name]()
