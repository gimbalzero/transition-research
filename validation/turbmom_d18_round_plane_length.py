"""D18 (reports/turbmom_derivations.md): one geometric factor for round against plane flows.
G = l_s(axisymmetric operator) / l_s(planar operator) on the same stress profile, with
l_s = int |tau| s dA / int s^2 dA and s = |div tau| (D12).  G multiplies the Result 74 width.
Part A: G for a pipe and for the round jet and round wake (uniform-eddy-viscosity shapes).
Part B: Result 74 model with L = G W, at the committed constant and with the constant x 0.8 (D17b); grids 1001/2001.
Part C: measured nu_t/(sqrt(k) W) in the round jet (Hussein, Capp & George, laser) for reference."""
import csv
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r74_kwidth as R  # noqa: E402

LOG = open(pathlib.Path(__file__).with_suffix(".log"), "w")


def out(s):
    print(s, flush=True)
    LOG.write(s + "\n")


def ls(y, tau, axi):
    m = y if axi else np.ones_like(y)
    s = np.abs(np.gradient(y * tau, y) / y) if axi else np.abs(np.gradient(tau, y))
    return np.trapezoid(m * np.abs(tau) * s, y) / np.trapezoid(m * s * s, y)


out("A. G = l_s(axisymmetric)/l_s(planar)")
yy = np.linspace(1e-6, 1, 100001)
out(f"  pipe (linear stress)            {ls(yy, yy, True) / ls(yy, yy, False):.4f}   (exact 2/3: width R/3 against h/2)")
G = {}
for npts in (200001, 400001):
    y = np.linspace(1e-4, 40, npts)
    for nm, f in (("round_jet", (1 + 0.4142 * y**2)**-2), ("round_wake", np.exp(-np.log(2) * y**2))):
        t = -np.gradient(f, y)
        G[nm] = ls(y, t, True) / ls(y, t, False)
        out(f"  {nm:11s} ({npts} points)      {G[nm]:.4f}")

out("B. Result 74 model, L = G W.  flow | grid | S  q  P/eps")
out("   measured: plane wake S 0.060-0.105; plane jet 0.100-0.110, q 0.29, P/eps 0.79-0.80; round jet 0.086-0.102, q 0.30, 0.74; round wake 0.27-0.68")
for s in (1.0, 0.8):
    res = {}
    for kind in ("plane_wake", "plane_jet", "round_jet", "round_wake"):
        for f in sorted({1.0, round(G.get(kind, 1.0), 4)}, reverse=True):
            for n in (1001, 2001):
                m = R.sim(kind, n, C=R.C0 * s * f, CD=R.CD0 / f)
                res[(kind, f)] = m["S"]
                out(f"  C x{s:.1f} {kind:11s} G {f:.4f} | {n} | {m['S']:.4f} {m['qmax']:.3f} {m['Peps']:.3f}")
    out(f"  C x{s:.1f} round jet / plane jet: without G {res[('round_jet', 1.0)] / res[('plane_jet', 1.0)]:.3f}, "
        f"with G {res[('round_jet', round(G['round_jet'], 4))] / res[('plane_jet', 1.0)]:.3f}   (measured 0.094/0.105 = 0.90; range 0.78-1.02)")

out("C. Round jet, measured nu_t/(sqrt(k) W), W = int uv dr / uv_max, at r/b = .4 .6 .8 1 1.2 1.5")
r = list(csv.DictReader(open(ROOT / "data/round_jet_hcg1994/profiles_lda.csv")))
g = lambda c: np.array([float(x[c]) for x in r])  # noqa: E731
eta, U, uv, k, nu = g("eta"), g("U_Uc"), g("uv_Uc2"), g("k_Uc2"), g("nut_over_Uc_x")
b = np.interp(0.5, U[::-1], eta[::-1])
W = np.trapezoid(uv, eta) / uv.max()
out("  " + " ".join(f"{np.interp(e * b, eta, nu) / (np.sqrt(np.interp(e * b, eta, k)) * W):.4f}" for e in (.4, .6, .8, 1, 1.2, 1.5))
    + f"   (model constant: {R.C0:.4f} committed, {0.8 * R.C0:.4f} at x0.8; times G = {0.8 * R.C0 * G['round_jet']:.4f})")
LOG.close()
