"""SSG/LRR-omega: every equation's residual at the converged solution, scaled locally by its own largest term.

Run:  python validation/turbmom_b1d_ssglrr_residual.py
A check against false convergence (turbulence smaller than the finite-difference step giving a meaningless Jacobian, so
that "the change is small" passes while the equations are not satisfied). Off-row inputs: Couette-Poiseuille in the CPQS
definition at Re 4500, P 0.0041 with starting wall values 0.09/0.09 and 0.09/0.003, and a strongly rotating channel
(Re_b 20000, Ro 1.5). Both starts, grids 100 to 3200 along the SPEC sequence (b1d_ssglrr_rows.solve_on).

Terms: stresses: production, pressure-strain (the rest of the source), dissipation, Coriolis, transport; a shear
component is scaled by at least the local k-budget's dissipation. Momentum: viscous and Reynolds-stress divergences and
the forcing. omega^(-1/2): diffusion, its gradient square, production, destruction, cross diffusion. Printed: the largest
scaled residual, its equation and its distance from the lower wall in cells, and the same at converged cells whose
largest term is above 1e-12 of the equation's largest anywhere (below that an equation is zero to round-off).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_walls as walls  # noqa: E402

NAMES = ("U", "W", "R11", "R22", "R33", "R12", "R13", "R23", "s")


def terms(sol, q):
    """(residual, largest term) per cell and unknown, for a plane case."""
    c, n = sol.case, sol.n
    assert not sol.cyl and c.V == 0
    res = sol.residual(q)
    x, gf, ends = sol.extended(q)
    gc = sol.cell_grad(x)
    src = sol.sources(q, gf, gc)
    R, k, s, co = src["R"], src["k"], src["s"], src["co"]
    yf, yc, dy = sol.yf, sol.yc, sol.dy
    t = (yf[1:-1] - yc[:-1]) / (yc[1:] - yc[:-1])

    def to_faces(v):
        out = np.empty(n + 1)
        out[1:-1] = (1 - t) * v[:-1] + t * v[1:]
        return out

    def div(flux):
        return (flux[1:] - flux[:-1]) / dy

    big = np.zeros((n, m.NV))
    for col, comp, force in ((0, 3, c.f), (1, 5, 0.0)):
        visc = c.nu * gf[:, col]
        rey = to_faces(q[:, comp])
        rey[0], rey[-1] = ends["lo"][comp], ends["hi"][comp]
        big[:, col] = np.max([np.abs(div(visc)), np.abs(div(rey)), np.full(n, abs(force))], axis=0)
    G, Om = sol.tensors(q, gc)
    Pij = -(R @ np.swapaxes(G, 1, 2) + G @ np.swapaxes(R, 1, 2))
    Fij = -2 * (Om @ R + R @ Om.T)
    eps = m.CMU * k / s**2
    Pi = src["src"] - Pij - Fij + (2.0 / 3.0) * eps[:, None, None] * np.eye(3)
    all_terms = [m.pack(np.abs(Pij)), m.pack(np.abs(Pi)), m.pack(np.abs(Fij))]
    transport = np.abs(res[:, 2:8] - m.pack(src["src"]))
    big[:, 2:8] = np.max(all_terms + [transport, np.repeat((2.0 / 3.0) * eps[:, None], 6, axis=1)], axis=0)
    Gam = c.nu + co["sig"] * k * s**2
    Gf = np.empty(n + 1)
    Gf[1:-1] = (1 - t) * Gam[:-1] + t * Gam[1:]
    for i, end in ((0, "lo"), (-1, "hi")):
        w = ends[end]
        Gf[i] = c.nu + m.COEF["sig"][0] * 0.5 * (w[2] + w[3] + w[4]) * w[m.S]**2
    t2 = (yc - yf[:-1]) / dy
    g2 = (1 - t2) * gf[:-1, m.S]**2 + t2 * gf[1:, m.S]**2
    big[:, m.S] = np.max([np.abs(div(Gf * gf[:, m.S])), np.abs(3 * Gam * g2 / s),
                          np.abs(co["al"] * src["P"] * s / (2 * k)), np.abs(co["be"] / (2 * s)),
                          np.abs(co["sd"] * s**2 * np.maximum(-src["kdot"], 0.0))], axis=0)
    return res, big


def report(label, sol, q):
    res, big = terms(sol, q)
    used = big.max(axis=0) > 0
    with np.errstate(all="ignore"):
        rel = np.where(big > 1e-12 * big.max(axis=0), np.abs(res) / big, 0.0)
    rel[:, ~used] = 0.0
    i, j = np.unravel_index(int(np.argmax(rel)), rel.shape)
    print("%s largest scaled residual %.1e in %s at cell %d of %d from the lower wall" % (
        label, rel[i, j], NAMES[j], i, sol.n), flush=True)
    return rel[i, j]


if __name__ == "__main__":
    np.seterr(all="ignore")
    m.check_not_a_row("couette_poiseuille", Re_Uw_h_over_nu=4500, P=0.0041)
    m.check_not_a_row("rotating_channel", Re_b=20000, Ro=1.5)
    cases = [("cp_cpqs walls %g/%g" % w, dict(flow="cp_cpqs", Re=4500, P=0.0041, utau=0.09, utau_walls=list(w)))
             for w in ((0.09, 0.09), (0.09, 0.003))]
    cases.append(("rotating channel Ro 1.5", dict(flow="rotating_channel", Re_b=20000, Ro=1.5, utau=0.05,
                                                  utau_walls=[0.065, 0.03])))
    worst = 0.0
    with walls.installed() as base:
        for name, case in cases:
            for factor in (1, 10):
                q = n_from = None
                for n in (100, 200, 400, 800, 1600, 3200):
                    sol, out, ok = base.solve_on(base.build(case), n, factor, q, n_from)
                    label = "%s, start x%d, n %4d, %s:" % (name, factor, n, "converged" if ok else "FAILED")
                    if ok:
                        q, n_from = out, n
                        worst = max(worst, report(label, sol, out))
                    else:
                        print(label, "no solution", flush=True)
    print("largest over all converged solves %.1e" % worst)
