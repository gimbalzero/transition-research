"""A-priori test on the zero-pressure-gradient boundary layer (Schlatter & Orlu 2010).

The boundary layer is not parallel, so tau(y) is not known in closed form. Take tau(y) from
the DNS (= dU+/dy+ - <uv>+) and ask whether the stress-length closure, with its constants
frozen from channel flow, turns that stress into the right U+(y+) and skin friction.
This isolates the closure from the (separate) question of predicting tau.

    python validation/turbmom_bl_apriori.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all

K, A = 0.4066, 26.03                      # rounded fit, validation/turbmom_stress_length.log
lines = ["U_e from integrating dU+/dy+ = 2 tau/(1+sqrt(1+4 l+^2 tau)) to delta_99 with DNS tau",
         "drag error = (U_e,DNS/U_e,model)^2 - 1",
         f"{'case':8s} {'Re_th':>6s}  " + "  ".join(f"p={p:<4.2f} U_rms   drag" for p in (0, 2/3, 1))]
for pr in load_all(include_bl=True):
    if pr.geometry != "bl":
        continue
    m = pr.eta <= 1.5
    yp, eta, U, tau = pr.yp[m], pr.eta[m], pr.U[m], np.maximum(pr.tau[m], 0)
    i = np.searchsorted(eta, 1.0)
    row = []
    for p in (0.0, 2 / 3, 1.0):
        l = K * yp * tau**p * (1 - np.exp(-yp / A))
        S = 2 * tau / (1 + np.sqrt(1 + 4 * l**2 * tau))
        Um = np.concatenate([[0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(yp))])
        rms = np.sqrt(np.mean((Um[:i] - U[:i]) ** 2))
        row.append(f"     {rms:5.2f} {100*((U[i]/Um[i])**2-1):+6.1f}%")
    lines.append(f"{pr.name:8s} {pr.meta['Re_theta']:6.0f} " + "".join(row))
txt = "\n".join(lines); print(txt)
Path(__file__).with_suffix(".log").write_text(txt + "\n")
