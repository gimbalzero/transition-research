"""Jet profiles against measurements (AGARD AR-345 database, chapter 6, served at
torroja.dmt.upm.es/turbdata/agard): plane jet SHL31 (Gutmark & Wygnanski 1976, dy_1/2/dx = 0.10)
and round jet SHL30 (Hussein, Capp & George 1994, dr_1/2/dx = 0.094, curve fits).
  1. predicted self-similar profiles (src/turbmom/freeshear.py, constants frozen) vs measured
     U/U_c and uv/U_c^2 against xi = y/y_1/2;
  2. a priori: the measured mixing length l = sqrt(-uv)/|dU/dy| (units of y_1/2) against the
     principle's edge-to-edge length, with the edges placed from the MEASURED profile.
    python validation/turbmom_jet_profiles.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.freeshear import symmetric, lam_edges, C_EDGE

D = Path(__file__).resolve().parents[1] / "data" / "free_shear_agard"


def plane_data():
    blocks, cur = {}, None
    for line in open(D / "SHL31_planejet.dat"):
        if line.startswith("# eta"):
            cur = line.split()[-1]; blocks[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            blocks[cur].append([float(v) for v in line.split()])
    return {k: np.array(v) for k, v in blocks.items()}


def round_fit(name, eta):
    for line in open(D / "SHL30_roundjet.dat"):
        t = line.split()
        if t and t[0] == name and len(t) == 10:
            c = [float(v) for v in t[1:9]]; A = float(t[9])
            return sum(ci * eta**i for i, ci in enumerate(c)) * np.exp(-A * eta**2)
    raise KeyError(name)


lines = []
def emit(s):
    lines.append(s); print(s, flush=True)

# --- plane jet
pd = plane_data()
m = symmetric("plane_jet")
xi, f = m["xi"], m["f"]; F = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(xi))])
g = 0.5 * m["S"] * F * f
emit(f"PLANE JET  (predicted S = {m['S']:.4f}; measured 0.10)")
emit(" xi    U/Uc meas  pred  | uv/Uc^2 meas  pred")
Um = pd["U"]; uvm = pd["u'v'"]
for x in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5):
    emit(f" {x:4.2f}  {np.interp(x, Um[:,1], Um[:,2]):.3f}    {np.interp(x, xi, f):.3f} | {np.interp(x, uvm[:,1], np.abs(uvm[:,2])):.4f}      {np.interp(x, xi, g):.4f}")
# a priori length from measurements
xs = np.linspace(0.05, 2.4, 300)
Ui = np.interp(xs, Um[:, 1], Um[:, 2]); uvi = np.interp(xs, uvm[:, 1], np.abs(uvm[:, 2]))
dU = np.gradient(Ui, xs)
lam_meas = np.sqrt(uvi) / np.maximum(np.abs(dU), 1e-6)
x01 = np.interp(0.01, Ui[::-1], xs[::-1]) if Ui.min() < 0.01 else xs[np.argmin(Ui)] * 1.0
emit(f" measured 1% point xi = {x01:.2f} (model {m['x01']:.2f})")
xe = C_EDGE * x01
emit(" xi    l/y_1/2 measured   principle (edges)   ratio")
for x in (0.2, 0.4, 0.6, 0.8, 1.0, 1.3, 1.6):
    lm = float(lam_edges(x, xe))
    emit(f" {x:4.2f}  {np.interp(x, xs, lam_meas):.3f}              {lm:.3f}              {np.interp(x, xs, lam_meas)/lm:.2f}")

# --- round jet
emit("")
mr = symmetric("round_jet", q=0.352)
xi, f = mr["xi"], mr["f"]; G = np.concatenate([[0], np.cumsum(0.5 * (f[1:] * xi[1:] + f[:-1] * xi[:-1]) * np.diff(xi))])
g = mr["S"] * G * f / np.maximum(xi, 1e-9)
S_m = 0.094
emit(f"ROUND JET  (predicted S = {mr['S']:.4f}; measured 0.094)")
emit(" xi    U/Uc meas  pred  | uv/Uc^2 meas  pred")
for x in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
    eta = x * S_m
    emit(f" {x:4.2f}  {round_fit('U', eta):.3f}    {np.interp(x, xi, f):.3f} | {round_fit('uv', eta):.4f}      {np.interp(x, xi, g):.4f}")
xs = np.linspace(0.05, 0.22 / S_m, 300); eta = xs * S_m
Ui = round_fit("U", eta); uvi = np.abs(round_fit("uv", eta)); dU = np.gradient(Ui, xs)
lam_meas = np.sqrt(uvi) / np.maximum(np.abs(dU), 1e-6)
x01 = np.interp(0.01, Ui[::-1], xs[::-1])
xe = C_EDGE * x01
emit(f" measured 1% point xi = {x01:.2f} (model {mr['x01']:.2f})")
emit(" xi    l/r_1/2 measured   principle (edges, x axis factor)   ratio")
for x in (0.2, 0.4, 0.6, 0.8, 1.0, 1.3, 1.6, 2.0):
    lm = float(lam_edges(x, xe, q=0.352)); l0 = float(lam_edges(x, xe))
    emit(f" {x:4.2f}  {np.interp(x, xs, lam_meas):.3f}              {lm:.3f} (no axis factor {l0:.3f})   {np.interp(x, xs, lam_meas)/lm:.2f}")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")


# --- mixing layer (control case: the principle predicts its spreading inside the measured range)
def tecplot_curves(fn):
    curves, cur = [], None
    for line in open(fn):
        t = line.split()
        if "LEGEND" in line:
            cur = []; curves.append(cur)
        elif line.strip() == "END CURVE":
            cur = None
        elif cur is not None and len(t) == 2:
            try: cur.append([float(t[0]), float(t[1])])
            except ValueError: pass
    return [np.array(c) for c in curves if len(c) > 5]

emit("")
emit("MIXING LAYER (Bell & Mehta 1990, untripped, r = 0.6; SHL01 C01/C02, stations pooled)")
# C01 holds five blocks of curves, one per station: U* (with an erf reference as the 9th curve),
# u'^2, v'^2, w'^2, u'v' (all / U0^2, U0 = U1 - U2); the first station of each (0A) is upstream
allc = tecplot_curves(D / "SHL01_C01.dat")
cu, cs = allc[1:8], allc[34:41]
zs = np.linspace(-1.5, 1.55, 300)
Ui = np.mean([np.interp(zs, c[:, 0], c[:, 1]) for c in cu], axis=0)
uvi = np.mean([np.interp(zs, c[:, 0], np.abs(c[:, 1])) for c in cs], axis=0)
from scipy.ndimage import uniform_filter1d
Ui = uniform_filter1d(Ui, 9, mode='nearest')
emit(f" peak -u'v'/U0^2 = {uvi.max():.4f}")
dU = np.gradient(Ui, zs)
z01, z99 = np.interp(0.01, Ui[::-1], zs[::-1]), np.interp(0.99, Ui[::-1], zs[::-1])
z50 = np.interp(0.5, Ui[::-1], zs[::-1])
z10, z90 = np.interp(0.1, Ui[::-1], zs[::-1]), np.interp(0.9, Ui[::-1], zs[::-1])
w = z10 - z90
e_lo, e_hi = z50 + C_EDGE * (z99 - z50), z50 + C_EDGE * (z01 - z50)
emit(f" 1% / 99% points at zeta = {z01:.2f} / {z99:.2f}; width y0.1-y0.9 = {w:.2f} (units of zeta)")
emit(" (zeta-z50)/w   l/w measured   principle (edges)   ratio")
for f_ in (-0.6, -0.4, -0.2, 0.0, 0.2, 0.4, 0.6):
    z = z50 + f_ * w
    d1, d2 = max(z - e_lo, 0), max(e_hi - z, 0)
    lp = 0.401 * d1 * d2 / (d1 + d2) / w
    lm = np.sqrt(np.interp(z, zs, uvi)) / abs(np.interp(z, zs, dU)) / w
    emit(f"   {f_:+.1f}          {lm:.3f}          {lp:.3f}              {lm/lp:.2f}")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
