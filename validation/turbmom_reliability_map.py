"""Reliability map of the principle: error range per flow, constants frozen (values from the
logs named in each row; see the plan, Results 2-26).
    python validation/turbmom_reliability_map.py -> reports/figures/turbmom_reliability_map.{pdf,png,csv}
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[1] / "reports" / "figures"; OUT.mkdir(parents=True, exist_ok=True)
C1, C2, C3 = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})

# (label, lo, hi, group, quantity, source log)
ROWS = [
    ("Channel, Re_τ 550–4179", -1.7, 0.6, "wall", "drag", "turbmom_scorecard.log"),
    ("Open channel, Re_τ 541–6010", 0.4, 1.5, "wall", "drag", "turbmom_scorecard.log"),
    ("Pipe, Re_τ 496–12055", 0.1, 1.9, "wall", "drag", "turbmom_scorecard.log"),
    ("Couette, Re_τ 170–1975", -7.0, -2.7, "wall", "drag", "turbmom_scorecard.log"),
    ("Boundary layer, zero pressure gradient (marched)", -5.2, 1.4, "wall", "drag", "turbmom_scorecard.log"),
    ("Boundary layer, adverse pressure gradient (marched)", -6.2, 6.5, "wall", "drag", "turbmom_apg_bl_localdamp.log"),
    ("Square duct, Re*_τ 227–1055", -9.2, -2.9, "wall", "drag", "turbmom_square_duct.log"),
    ("Curved channel, total drag (r_c/H ≥ 6)", -2.0, 4.8, "wall", "drag", "turbmom_curved_channel.log"),
    ("Annulus, inner radius ≥ ~50–100 wall units (Re_τ ≈ 160, held out)", 3.7, 6.3, "wall", "drag, both walls", "turbmom_annulus.log"),
    ("Supersonic channel and pipe, Re_τ* ≥ 335 (T predicted)", -3.3, 1.5, "wall", "drag", "turbmom_compressible.log"),
    ("Supersonic square duct, Re_τ* 342 (two axes combined)", -6.9, -6.9, "wall", "drag", "turbmom_supersonic_duct.log"),
    ("Channel, Re_τ 186 (read on its own grid, Result 37)", 1.7, 1.7, "wall", "drag", "turbmom_lowre_damping.log"),
    ("Supersonic channel, pipe and duct, Re_τ* ≈ 140–146", 8.0, 13.6, "wall", "drag", "turbmom_compressible.log; turbmom_supersonic_duct.log"),
    ("Annulus, thin inner cylinder (r_i⁺ < 50)", -18.5, 12.9, "wall", "drag, both walls", "turbmom_annulus.log"),
    ("Mixing layer, U₂/U₁ 0–0.97", 0.0, 0.0, "free", "spreading rate vs measured range", "turbmom_free_shear.log"),
    ("Plane wake", -7.3, -7.3, "free", "spreading rate vs measured range", "turbmom_free_shear.log"),
    ("Round jet (pipe axis factor)", 21.6, 21.6, "free", "spreading rate vs measured range", "turbmom_free_shear.log"),
    ("Wall jet inner layer, U⁺ at zero-stress height (held out)", 8.0, 16.5, "wall", "U⁺(y0)", "turbmom_wall_jet_inner.log"),
    ("Wall jet", 19.0, 31.0, "free", "spreading rate vs measured range", "turbmom_wall_jet.log"),
    ("Plane jet", 64.9, 64.9, "free", "spreading rate vs measured range", "turbmom_free_shear.log"),
    ("Curved channel, convex wall (no curvature term)", 13.0, 68.0, "curv", "wall friction", "turbmom_curved_channel.log"),
    ("Curved channel, convex wall (curvature term, β fitted on 1 case)", 4.3, 39.0, "curv", "wall friction", "turbmom_curved_channel_ri.log"),
    ("Curved channel, concave wall, held out (r_c ≥ 1.25 gap, β frozen)", -0.8, 4.3, "curv", "wall friction", "turbmom_azimuthal_annulus.log"),
    ("Curved channel, convex wall, held out at low Re (β frozen)", -3.8, 53.7, "curv", "wall friction", "turbmom_azimuthal_annulus.log"),
    ("Spanwise-rotating channel, Ro 0.15–0.45, held out (β frozen)", 3.7, 18.6, "curv", "Re_τ", "turbmom_rotating_channel.log"),
    ("Spanwise-rotating channel, Ro ≥ 0.9, held out (β frozen)", 11.4, 188.0, "curv", "Re_τ", "turbmom_rotating_channel.log"),
    ("Rotating pipe N ≤ 0.5 (β frozen)", -15.0, -1.0, "curv", "friction factor", "turbmom_rotating_pipe.log"),
    ("Rotating pipe N ≥ 1 (β frozen)", -78.0, -14.0, "curv", "friction factor", "turbmom_rotating_pipe.log"),
]
COL = dict(wall=C1, free=C2, curv=C3)
NAME = dict(wall="Wall-bounded, no streamline curvature: drag", free="Free and wall jets, wakes, mixing layers: spreading rate",
            curv="Streamline curvature and rotation: wall friction")

plt.rcParams.update({"font.size": 10})
GROUPS = ["wall", "free", "curv"]
HEAD = dict(wall="Wall-bounded flows without streamline curvature  ·  drag",
            free="Jets, wakes and mixing layers  ·  spreading rate against the measured range",
            curv="Streamline curvature and rotation  ·  wall friction")
XMAX = 80
# lay out rows group by group, with a heading line above each group
layout = []                                   # (kind, payload)
for g in GROUPS:
    layout.append(("head", g))
    layout += [("row", r) for r in ROWS if r[3] == g]
    layout.append(("gap", None))
layout.pop()
n = len(layout)
fig, ax = plt.subplots(figsize=(12, 0.34 * n + 1.4))
ax.axvspan(-5, 5, color="#eef0f3", lw=0, zorder=0)
ax.axvline(0, color=INK2, lw=0.8, zorder=1)
labels, ticks = [], []
for i, (kind, pay) in enumerate(layout):
    yv = n - 1 - i
    if kind == "head":
        ax.plot([-82], [yv], "s", ms=10, color=COL[pay], zorder=4, clip_on=False)
        ax.text(-79, yv, HEAD[pay], ha="left", va="center", fontsize=11, fontweight="bold", color=INK, zorder=4,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
        continue
    if kind == "gap":
        continue
    lab, lo, hi, g, q, src = pay
    ticks.append(yv); labels.append(lab)
    hi_c = min(hi, XMAX)
    if hi - lo < 0.6:
        ax.plot([lo], [yv], "o", ms=9, color=COL[g], mec="white", mew=1.5, zorder=3)
    else:
        ax.plot([lo, hi_c], [yv, yv], "-", lw=8, color=COL[g], solid_capstyle="round", zorder=3)
    if hi > XMAX:
        ax.annotate(f"to {hi:.0f}%  ▸", (XMAX, yv), xytext=(-4, 9), textcoords="offset points", ha="right",
                    fontsize=8.5, color=INK2)
ax.set_yticks(ticks); ax.set_yticklabels(labels, color=INK)
ax.tick_params(axis="y", length=0, pad=8)
ax.set_ylim(-0.8, n - 0.2)
ax.set_xlim(-85, XMAX)
ax.spines["left"].set_visible(False)
ax.set_xlabel("Error against DNS or measurement, constants frozen (%).  Shaded band: ±5%", color=INK2)
ax.grid(axis="x", color=GRID, lw=0.6)
fig.suptitle("Where the stress-length principle can be trusted", x=0.012, ha="left", color=INK, fontsize=14, y=0.995)
fig.tight_layout(rect=(0, 0, 1, 0.985))
for ext in ("pdf", "png"):
    fig.savefig(OUT / f"turbmom_reliability_map.{ext}", dpi=200)
with open(OUT / "turbmom_reliability_map.csv", "w") as f:
    f.write("flow,error_lo_pct,error_hi_pct,group,quantity,source_log\n")
    for r in ROWS:
        f.write(",".join(f'"{x}"' if isinstance(x, str) else str(x) for x in r) + "\n")
print("ok")
