"""fp51 (about two minutes): the alpha-quadrature of module 3b.
(a) Geometry and weights: for a smooth f on the plane, sum_H w [f(p) + f(k - p)] must equal int f d^2p.
    f = (1 + p_x) exp(-|p - c|^2 / s^2): exact pi s^2 (1 + c_x).
(b) Convergence of T(theta) on the fp49 test field (random solenoidal tables, not a physical field): two quadrature
    resolutions and two cut pairs. Bookkeeping test only; the physical tails are checked on the solved field."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import HalfLine
from lra_t.field import Field
from lra_t.assemble import ModeCache
from lra_t.ops import Ops
from lra_t.quad import alpha_quadrature, transfer_theta

print("fp51: alpha-quadrature")
c, s = np.array([0.3, -0.4]), 0.7
f = lambda P: (1 + P[:, 0]) * np.exp(-((P - c)**2).sum(1) / s**2)
ex = np.pi * s**2 * (1 + c[0])
for th in (0.0, 1.1):
    k = np.array([np.cos(th), np.sin(th)])
    for npsi, nrho in ((16, 24), (24, 32), (32, 48)):
        P, W = alpha_quadrature(th, npsi, nrho, rho_min=1e-4, rho_cap=1e2)
        val = np.sum(W * (f(P) + f(k[None] - P)))
        print(f"  (a) theta = {th}: npsi = {npsi}, nrho = {nrho}: rel error {abs(val - ex) / ex:.1e}")

n = 24; g = HalfLine(n); tg = HalfLine(8); Nt = 6
rng = np.random.default_rng(4)
def sol_basis(t):
    o = Ops(g, t); cols = []
    for j in (1, 2, 3):
        vv = g.xi**(j + 1) * np.exp(-g.xi); ee = g.xi**j * np.exp(-0.8 * g.xi)
        cols.append(o.solenoidal(vv, 0 * ee)); cols.append(o.solenoidal(0 * vv, ee))
    return np.array(cols).T
r, gop = [], []
for t0 in np.pi * np.arange(Nt) / Nt:
    B = sol_basis(t0)
    C = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
    r.append(B @ (C @ C.conj().T) @ B.conj().T)
    gl = []
    for t in tg.xi:
        C2 = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
        gl.append(B @ C2 @ B.conj().T * np.tile(g.w, 3)[None, :] * np.exp(-t))
    gop.append(gl)
cache = ModeCache(Field(g, tg, r, gop), tg.xi[:6]); wt = tg.w[:6]
W3 = np.tile(g.w, 3)
def T(npsi, nrho, rmin, rcap, th=0.4):
    nz, dp = transfer_theta(cache, th, alpha_quadrature(th, npsi, nrho, rmin, rcap), wt)
    return nz + dp
# A row at height xi is fed mainly by |p| ~ 1/xi, so the rho cuts must span [~0.1/xi_max, ~10/xi_1] (xi_1 = 4.3e-3
# at n = 24, xi_max = 233). Errors are reported on two height bands: the near-wall rows need the large-rho range.
band = np.tile((g.xi > 0.1) & (g.xi < 10), 3)
ref = T(24, 40, 1e-4, 1e4)
def err(A, sel):
    return np.abs((A - ref)[np.ix_(sel, sel)]).max() / np.abs(ref[np.ix_(sel, sel)]).max()
allr = np.ones(3 * n, bool)
for args in ((16, 32, 1e-4, 1e4), (24, 40, 1e-3, 1e4), (24, 40, 1e-4, 1e3), (24, 40, 1e-4, 1e2)):
    A = T(*args)
    print(f"  (b) npsi, nrho, rho_min, rho_cap = {args}: rel diff, 0.1 < xi < 10: {err(A, band):.1e};  all rows: {err(A, allr):.1e}")
