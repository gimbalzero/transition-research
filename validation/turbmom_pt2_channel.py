"""principle-pt2 implementation cross-check, periodic channel Re_tau = 550 (derivation D87 section 15.3, P87b1-P87b3;
requirement R11). Implementation checks only: not a scored row, not evidence for the law, no held-out case.

Three solvers run the same rule (D87 section 4 as amended by sections 12-15, constants principle-c1, g* = 2/3):
  1-D   `sigma.parallel(..., closure='principle')`: PT2's 1-D reduction, bit-identical to the field operator on the 26
        parallel rows (D87 R1, validation/turbmom_d87_field_operator.log);
  2-D   rans2d with the closure `rans2d.PT2` (cell-centre finite volumes, l refreshed every 10 outer iterations);
  SU2   8.5.0 patched 0001 + 0002 + 0003 (tools/su2_patches), NUM_METHOD_GRAD= GREEN_GAUSS (D87 12.6), route (a): chunks of 500 iterations alternate with
        `turbmom.pt2` writing l into the restart's Nu_Tilde column (tools/su2_pt2_run.py); 2-D slab (4 cells in x, G1 =
        64 and G2 = 128 cells per half, first cell y1+ = 0.5 and 0.25) and its 3-D extrusion (G1, 4 cells in z).
The SU2 numbers are read from the committed files in reports/turbmom_ops/pt2_su2/ (CI has no SU2); the 1-D and rans2d
numbers are computed here. Bands (D87 15.3): P87b1 two-grid change of C_f <= 2%; P87b2 3-D against 2-D on the same grid
<= 0.1% (a true extrusion); P87b3 finest grid SU2 against the 1-D in-house <= 0.5% (NO VERDICT where the row's P87b1
change exceeds 0.5%). The rans2d column has no band in D87: its two-grid change and its difference from SU2 are reported
against the same levels. All C_f = 2 / U_b+^2 with u_tau = 1 by the momentum balance.
    python validation/turbmom_pt2_channel.py -> .log
"""
import csv
import os
import sys
import time

import numpy as np

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from turbmom import pt2_fields as PF  # noqa: E402
from turbmom import rans1d, sigma as SG  # noqa: E402
from turbmom import rans2d as R  # noqa: E402
from turbmom.scorecard import bulk_velocity  # noqa: E402

RE = 550.0
OUT = os.path.join(ROOT, "reports", "turbmom_ops", "pt2_su2")


def one_d(n, y1):
    yp = np.unique(np.concatenate([[0.0], np.geomspace(y1, RE, n)]))
    s = SG.parallel(yp, 1 - yp / RE, 1.0, "symmetry", None, closure="principle")
    return 2 / bulk_velocity("channel", yp, s["U"], RE) ** 2


def rans2d_cf(ny, y1p):
    yf = R.two_sided(-1, 1, ny, y1p / RE)
    s = R.Solver(np.linspace(0, 0.4, 5), yf, nu=1 / RE, S=R.Side.uniform(4, R.WALL), N=R.Side.uniform(4, R.WALL),
                 periodic_x=True, fx=1.0, closure=R.PT2(update_every=10))
    t = time.time()
    it = s.solve(iters=4000, tol=1e-9, anderson=0)
    print(f"[rans2d {ny} {y1p}] {it} it {time.time() - t:.0f} s", file=sys.stderr)
    return 2 / (np.sum(s.cell_u()[1] * s.dy) / 2) ** 2, it < 4000, s


def su2(dim, grid):
    p = os.path.join(OUT, f"pt2_channel550_{dim}d_{grid}.csv")
    return list(csv.DictReader(open(p)))[0]


def pc(a, b):
    return 100.0 * (a / b - 1.0)


print(f"principle-pt2 cross-check, periodic channel Re_tau = {RE:g}: C_f = 2/U_b+^2 (u_tau = 1 by the momentum balance)")
print("constants principle-c1 (kappa 0.401, A 25.2, p 0.639, q 0.352, c 1.118), g* = 2/3; implementation check, not a scored row")
c1a, c1b = one_d(400, 0.05), one_d(800, 0.025)
print(f"1-D PT2 (sigma.parallel, principle): C_f = {c1a:.7f} (n 400, y1+ 0.05), {c1b:.7f} (n 800, y1+ 0.025); two-grid change {pc(c1b, c1a):+.3f} %")
ref1 = c1b
(g1, ok1, s1), (g2, ok2, s2) = rans2d_cf(128, 0.5), rans2d_cf(256, 0.25)
print(f"rans2d PT2: C_f = {g1:.7f} (128 cells, y1+ 0.5), {g2:.7f} (256 cells, y1+ 0.25); stop test met: {ok1}, {ok2}")
a, b, c = su2(2, "G1"), su2(2, "G2"), su2(3, "G1")
for r, nm in ((a, "2-D G1"), (b, "2-D G2"), (c, "3-D G1")):
    print(f"SU2 {nm}: {int(r['cells'])} cells, {int(r['iterations'])} iterations, C_f = {float(r['cf']):.7f} (U_b {float(r['ub']):.7f}); "
          f"wall tau_w {float(r['tau_w']):.5f}; spanwise non-uniformity {float(r['nonuniform']):.1e}; stop: {r['stop'][:2]}")
ca, cb, cc = float(a["cf"]), float(b["cf"]), float(c["cf"])
print()
print("Bands (D87 15.3)")
d1 = pc(cb, ca)
print(f"P87b1  SU2 2-D two-grid change of C_f (G2 against G1) = {d1:+.3f} %  (band 2 %)  -> {'PASS' if abs(d1) <= 2 else 'FAIL'}")
d2 = pc(cc, ca)
print(f"P87b2  SU2 |C_f(3-D G1) - C_f(2-D G1)|/C_f = {abs(d2):.4f} %  (band 0.1 %)  -> {'PASS' if abs(d2) <= 0.1 else 'FAIL'}")
d3 = pc(cb, ref1)
v3 = "NO VERDICT (P87b1 change above 0.5 %)" if abs(d1) > 0.5 else ("PASS" if abs(d3) <= 0.5 else "FAIL")
print(f"P87b3  SU2 2-D G2 against the 1-D PT2 (n 800) = {d3:+.3f} %  (band 0.5 %, field owner rule as D87 15.1)  -> {v3}")
print(f"       (SU2 G1 against 1-D n 400: {pc(ca, c1a):+.3f} %)")
w1 = list(csv.DictReader(open(os.path.join(OUT, "wls_variant", "pt2_channel550_2d_G1.csv"))))[0]
w2 = list(csv.DictReader(open(os.path.join(OUT, "wls_variant", "pt2_channel550_2d_G2.csv"))))[0]
print(f"gradient sensitivity (SU2 WEIGHTED_LEAST_SQUARES instead of D87's GREEN_GAUSS, same runs): C_f G1 {float(w1['cf']):.7f}, G2 {float(w2['cf']):.7f}; "
      f"Green-Gauss against WLS: {pc(ca, float(w1['cf'])):+.3f} % (G1), {pc(cb, float(w2['cf'])):+.3f} % (G2)")
print()
print("rans2d (no band in D87; same levels)")
print(f"rans2d two-grid change = {pc(g2, g1):+.3f} %  (level 2 %)  -> {'within' if abs(pc(g2, g1)) <= 2 else 'outside'}")
print(f"rans2d against SU2 on the same cell counts: 128 cells {pc(g1, ca):+.3f} %, 256 cells {pc(g2, cb):+.3f} %; finest against 1-D (n 800): {pc(g2, ref1):+.3f} %")
print()
# the l column: SU2's converged profile against the 1-D PT2 on the same nodes (D87 12.8: reported, no band)
rows = list(csv.DictReader(open(os.path.join(OUT, "pt2_channel550_2d_G2_prof.csv"))))
y = np.array([float(r["y"]) for r in rows]); l_su2 = np.array([float(r["l"]) for r in rows])
l1d, _ = PF.code_parallel(y, 1.0 - y, 1.0 / RE, "wall", None)
dl = np.abs(l_su2 - l1d)
jc = int(np.argmin(np.abs(y - 1.0)))
print(f"l column, SU2 2-D G2 ({len(y)} nodes) against the 1-D PT2 (sigma.length on the same nodes, exact forcing 1 - y):")
print(f"  max |l_SU2 - l_1D| / max l = {dl.max() / l1d.max():.3e} at y = {y[int(np.argmax(dl))]:.5f}; L1 relative = {dl.sum() / l1d.sum():.3e}")
print(f"  centre node (y = 1): l_SU2 = {l_su2[jc]:.3e}, l_1D = {l1d[jc]:.3e} (max l = {l1d.max():.4f}); l ~ tau_hat^p with tau_hat -> 0 there, "
      f"so it carries the 0.05 % wall-shear estimate (tau_w = {float(b['tau_w']):.5f}) as tau_hat = {abs(1.0 - float(b['tau_w'])):.1e}")
off = np.ones(len(y), bool); off[jc] = False
print(f"  without the centre node: max |dl|/max l = {dl[off].max() / l1d.max():.3e}")
print()
print("Implementation notes")
print("  - SU2 gradient: the evaluator's Green-Gauss copy reproduces SU2's |S| (mu_t = rho l^2 |S| to 1e-9 relative in the converged runs; see the _track.csv files).")
print("  - the 1-D rows' tau_w is the exact forcing (1.0); the 2-D/SU2 tau_w is read from the velocity gradient at the wall node.")
