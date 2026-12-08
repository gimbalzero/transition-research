"""March the zero-pressure-gradient boundary layer from the Schlatter & Orlu DNS profile at
Re_theta = 677 to 4061 with each closure, constants frozen (SA standard; stress length
from channel/pipe, validation/turbmom_stress_length.log), and compare c_f and U+ with the
DNS stations by Re_theta.

    python validation/turbmom_bl_march.py [dx_frac]  -> .log
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import bl

DX = float(sys.argv[1]) if len(sys.argv) > 1 else 0.01      # and 2*DX, Richardson to dx -> 0 (first order)
B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
y = bl.make_grid(); yp = y * ut
u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
nutd = -p0.uv / np.maximum(p0.meta["dUdy"], 1e-9); nutd[p0.eta > 1.3] = 0
nut0 = np.interp(yp, p0.yp, np.maximum(nutd, 0), right=0)
targets = [q.meta["Re_theta"] for q in B[1:]]
lines = [f"start: DNS Re_theta {p0.meta['Re_theta']:.0f}; steps {DX} and {2*DX} x 10 theta, c_f Richardson-extrapolated"
         " (2 c_f(dx) - c_f(2dx)); U+ from the finer march"]
for cl in ("sa", "stress_length"):
    r = bl.march(u0, nut0, y, 4100, closure=cl, dx_frac=DX, record=targets)
    r2 = bl.march(u0, nut0, y, 4100, closure=cl, dx_frac=2 * DX)
    lines.append(f"== {cl}")
    for q in B[1:]:
        t = q.meta["Re_theta"]; pr = r["profiles"].get(t)
        c1 = np.interp(t, r["Re_theta"], r["cf"]); c2 = np.interp(t, r2["Re_theta"], r2["cf"])
        cfm = 2 * c1 - c2
        msg = f"  Re_theta {t:5.0f}  cf DNS {q.meta['cf']:.5f} model {cfm:.5f} ({100*(cfm/q.meta['cf']-1):+5.1f}%; dx-error {100*(c1-cfm)/cfm:+4.1f}%)"
        if pr is not None:
            utm = np.sqrt(pr["cf"] / 2); m = (q.eta > 0) & (q.eta <= 1)
            Um = np.interp(q.yp[m], pr["y"] * utm, pr["u"] / utm)        # wall units, own u_tau
            msg += f"  U+ rms (y+ to delta99) {np.sqrt(np.mean((Um - q.U[m])**2)):.2f}"
        lines.append(msg)
txt = "\n".join(lines); print(txt); Path(__file__).with_suffix(".log").write_text(txt + "\n")
