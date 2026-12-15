"""D64 a priori (data only, no solver): needed edge Y_needed = a_needed * x_e,P against the interface position
y_gamma50 (committed interface data). Required c = Y_needed / y_gamma50 per row; one c must serve all rows."""
import csv
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
rows = {r["case"]: r for r in csv.DictReader(open(ROOT / "data/intermittency_free_shear/interface_stats.csv"))}
yw = float(rows["MRE unforced DNS"]["mean_yI_over_halfwidth"]); ywf = float(rows["MRE forced DNS"]["mean_yI_over_halfwidth"])
yr = float(rows["Re 2000 water jet PIV/LIF"]["mean_yI_over_halfwidth"])
# mixing layer fronts from the committed W&F gamma curve, rescaled by the same figure's <U> erf fit (README)
g = [(float(a["xi"]), float(a["value"])) for a in csv.DictReader(open(ROOT / "data/intermittency_free_shear/gamma_ml_wf1970.csv")) if a["curve"] == "gamma"]
x = np.array([p[0] for p in g]); v = np.array([p[1] for p in g]); o = np.argsort(x); x, v = x[o], v[o]
im = int(np.argmax(v))
lo = float(np.interp(0.5, v[: im + 1], x[: im + 1])); hi = float(np.interp(0.5, v[im:][::-1], x[im:][::-1]))
centre, dw = 0.103, 1.88                         # README: erf fit of the same figure's <U>
f_lo, f_hi = (centre - lo) / dw, (hi - centre) / dw
print(f"mixing layer gamma = 0.5 fronts: {-f_lo:+.3f} and {f_hi:+.3f} delta_omega from the U = 0.5 point (mean {0.5 * (f_lo + f_hi):.3f})")
xe_ml = 1.118 * 0.928                            # Principle edges on an erf profile, delta_omega units
need = {"plane jet": (0.742, 0.779), "round jet": (0.833, 0.907), "plane wake": (0.929, 1.229), "mixing layer r 0.6": (1.017, 1.377)}
xe = {"plane jet": (1.86, 1.86), "round jet": (2.45, 2.45), "plane wake": (1.118 * 1.5, 1.118 * 2.0), "mixing layer r 0.6": (xe_ml, xe_ml)}
yg = {"plane jet": None, "round jet": (yr, yr), "plane wake": (ywf, yw), "mixing layer r 0.6": (min(f_lo, f_hi), max(f_lo, f_hi))}
cs = {}
for k in need:
    Yn = (need[k][0] * xe[k][0], need[k][1] * xe[k][1])
    if yg[k] is None:
        print(f"{k:20s}: Y_needed {Yn[0]:.2f}-{Yn[1]:.2f} y_1/2; interface MISSING")
        continue
    c = (Yn[0] / yg[k][1], Yn[1] / yg[k][0])
    cs[k] = c
    print(f"{k:20s}: Y_needed {Yn[0]:.2f}-{Yn[1]:.2f}; y_gamma50 {yg[k][0]:.2f}-{yg[k][1]:.2f}; c needed {c[0]:.2f}-{c[1]:.2f}")
lo_c = max(c[0] for c in cs.values()); hi_c = min(c[1] for c in cs.values())
print(f"common c interval over round jet, wake, mixing layer: {'EMPTY' if lo_c > hi_c else f'{lo_c:.2f}-{hi_c:.2f}'}")
cr = cs["round jet"]
print(f"plane-jet interface needed if c from the round jet ({cr[0]:.2f}-{cr[1]:.2f}): y_gamma50 = "
      f"{need['plane jet'][0] * 1.86 / cr[1]:.2f}-{need['plane jet'][1] * 1.86 / cr[0]:.2f} y_1/2")
