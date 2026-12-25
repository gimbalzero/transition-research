"""Exploration, screen-grade: memory time in a temporal wake, mixing layer and jet against the range fixed beforehand (0.15 to 0.26), reports/turbmom_ops/ideas/v2_memory_across_flows.md.
Loss of energy isn't on file for wake and mixing layer: it follows from the energy balance of the whole layer (exact for a self-similar temporal layer), and the layer's mean eps/k is used at the peak.
Wake and mixing-layer shear stress from the momentum balance with the measured growth rate (wake: also printed in the source)."""
import csv
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[1] / "data"


def read(path):
    return list(csv.DictReader(line for line in path.open() if not line.startswith("#")))


def curve(rows, case, comp, x):
    p = sorted((float(r[x]), float(r["value"])) for r in rows if r["case"] == case and r["component"] == comp)
    return np.array(p).T


def layer(rows, case, x, grid):
    u, v, w = (np.interp(grid, *curve(rows, case, c, x), right=0, left=0) for c in ("u2", "v2", "w2"))
    return v, (u + v + w) / 2


def show(name, S, vv, uv, growth, loss, k):
    """all in one set of units; growth = d ln(-uv)/dt at the peak"""
    T = 1 / (vv * S / uv - growth)
    print("%-28s T S %.2f   S k/eps %.1f   T eps/k %.3f" % (name, T * S, S / loss, T * loss), "  inside" if 0.15 <= T * loss <= 0.26 else "  OUTSIDE")
    return T * loss


out = []
rows = read(D / "plane_wake_moser1998/fig5_normal_stresses.csv")
y = np.linspace(0, 1.6, 321)
for case, beta, uv in (("unf", 0.12, 0.029), ("wf", 0.21, 0.054), ("wm", 0.18, 0.043)):
    vv, k = layer(rows, case, "y_over_b", y)
    U = np.exp(-4 * np.log(2) * y ** 2)
    i = np.argmin(abs(y - 0.45))
    M, KA = np.trapezoid(U ** 2 / 2, y), np.trapezoid(k, y)
    out.append(show("wake " + case, -np.gradient(U, y)[i], vv[i], uv, -2 * beta, beta * (M + KA) / KA, k[i]))
rows = read(D / "mixing_layer_rogers_moser1994/fig14_normal_stresses.csv")
x = np.linspace(-6, 6, 481)
for case, r in (("TBL", 0.014), ("FTBL", 0.014), ("GTBL", 0.017)):
    vv, k = layer(rows, case, "xi", x)
    KA = np.trapezoid(k, x)
    out.append(show("mixing layer " + case, 1 / 4.8, vv[240], r * 4.8 / (2 * np.pi), 0.0, r * (0.5 - KA) / KA, k[240]))
a = np.array([[float(r[c]) if r[c] else np.nan for c in ("z", "U", "u_rms", "v_rms", "w_rms", "phi13")] for r in read(D / "plane_jet_temporal/cimarelli2021_fig4.csv")])
i = np.nanargmax(a[:, 5])
k = (a[i, 2:5] ** 2).sum() / 2
b = np.interp(a[0, 1] / 2, a[::-1, 1], a[::-1, 0])
for rate in (0.06, 0.09):
    out.append(show("jet, centre loss, S %.2f" % rate, -np.gradient(a[:, 1], a[:, 0])[i], a[i, 4] ** 2, a[i, 5], -2 * rate * a[0, 1] / b, 1 / k, k))
print("range %.3f to %.3f; asked 0.15 to 0.26:" % (min(out), max(out)), "holds" if min(out) >= 0.15 and max(out) <= 0.26 else "FAILS")
