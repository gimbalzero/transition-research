"""SSG/LRR-RSM-w2012 second code: supersonic channel and pipe off the rows (b1d/SPEC.md "Supersonic flows"; TMR's
compressible form, the energy equation carrying half the trace of D_ij).

No scored row is solved and nothing is compared with a target or data. Writes the .log beside this file.

    python validation/turbmom_b1d_ssglrr_tmr_supersonic.py
"""
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp
from scipy.sparse.linalg import splu

import turbmom_b1d_ssglrr_tmr as base
from turbmom.b1d_ssglrr_tmr_sim import Comp

say = base.say
CASES = [("channel", 2.0, 10000, 0.72), ("pipe", 2.2, 8000, 0.71)]
GRIDS = (200, 400, 800)


def laminar_reference(flow, M, Re_b, Pr):
    """C_f of the laminar flow from scipy's collocation solver: theta, heat flux, u, mass and momentum integrals."""
    pipe, mw = flow == "pipe", 2.0 / Re_b

    def mu(th):
        return mw * th ** 1.5 * 1.41 / (th + 0.41)

    def rhs(y, s, par):
        force, p = par
        th, h, u, i1, i2 = s
        r = y if pipe else np.ones_like(y)
        tau = -force * y / 2 if pipe else force * (1 - y)
        du = tau / mu(th)
        dth = h * Pr / (mu(th) * np.where(r > 0, r, 1.0)) * (r > 0)
        w = (2 * y if pipe else 1.0) * p / th
        return np.array([dth, -r * 0.4 * M ** 2 * tau * du, du, w, w * u])

    def bc(a, b, par):                         # pipe: axis at y = 0, wall at 1; channel: wall at 0
        wall, mid = (b, a) if pipe else (a, b)
        return np.array([wall[0] - 1, mid[1], wall[2], a[3], a[4], b[3] - 1, b[4] - 1])

    y = np.linspace(0, 1, 201)
    s = np.zeros((5, y.size))
    s[0], s[2], s[3], s[4] = 1.3, 1 - y ** 2 if pipe else y * (2 - y), y, y
    sol = solve_bvp(rhs, bc, y, s, p=[(8 if pipe else 3) * mw * 1.3, 1.2], tol=1e-9, max_nodes=100000)
    assert sol.success, sol.message
    return float(sol.p[0] * (1 if pipe else 2))


def main():
    say("SSG/LRR-RSM-w2012 second code, supersonic off-row cases. Cross-diffusion max(.,0), no floor on CD.")
    say("\nLaminar (stresses zero), C_f at n = 800 against scipy solve_bvp; limit 1e-4")
    for flow, M, Re_b, Pr in CASES:
        c = Comp(flow, 800, M, Re_b, Pr, turb=False)
        cf, ref = c.cf(c.solve_comp()), laminar_reference(flow, M, Re_b, Pr)
        say(f"  {flow:8s} {cf:.7g}  reference {ref:.7g}  error {abs(cf / ref - 1):.1e} "
            f"{'ok' if abs(cf / ref - 1) < 1e-4 else 'FAIL'}")
    for flow, M, Re_b, Pr in CASES:
        say(f"\n== compressible {flow}: M {M} Re_b {Re_b} Pr {Pr}")
        values = []
        for n in GRIDS:
            res = []
            for factor in (1.0, 10.0):
                c = Comp(flow, n, M, Re_b, Pr)
                q = c.solve_comp(factor)
                res.append((c.cf(q), c, q))
            cf, c, q = res[0]
            R, L, th, u, force, p = c.split(q)
            k = 0.5 * np.trace(R, axis1=1, axis2=2)
            nut = np.max(k * c.g ** 2 / np.exp(L) * p / th / c.mu_of(th))
            corr = np.abs(splu(c.jacobian(q).tocsc()).solve(c.residual(q))[:-2].reshape(c.m, c.nv))
            corr = max(corr[:, len(c.comps):].max(), corr[:, :len(c.comps)].max() / k.max())
            say(f"n {n:4d}  Cf {cf:.7g}  | two starts differ {abs(res[1][0] / cf - 1):.1e}  max mu_t/mu {nut:.1f}"
                f"  theta max {th.max():.5f}  Newton correction < 1e-6: {bool(corr < 1e-6)}")
            values.append(cf)
        a, b, d = values
        say(f"       400 -> 800 change {abs(d / b - 1):.1e} (limit 2e-4): {'ok' if abs(d / b - 1) < 2e-4 else 'NOT'};"
            f" order {np.log2(abs((b - a) / (d - b))):.2f}")
        say(f"  extrapolated  Cf {d + (d - b) / 3:.7g}")
    say("\nM = 0.001 against the incompressible code at the same Re_b (n = 400), C_f")
    for flow, _, Re_b, Pr in CASES:
        c = Comp(flow, 400, 0.001, Re_b, Pr)
        low = c.cf(c.solve_comp())
        if flow == "pipe":
            _, q = base.solve("pipe", 400, dict(Re_b=Re_b, utau=0.06))
            inc = base.Case("pipe", 400, Re_b=Re_b, utau=0.06).outputs(q)["lambda"] / 4
        else:
            ci, q = base.solve("rotating_channel", 800, dict(Re_b=Re_b / 2, Ro=0.0, utau=0.06))
            inc = 2 * (ci.outputs(q)["Retau_stable"] / (Re_b / 2)) ** 2
        say(f"  {flow:8s} {low:.7g}  {inc:.7g}  difference {abs(low / inc - 1):.1e}")
    Path(__file__).with_suffix(".log").write_text("\n".join(base.OUT) + "\n")


if __name__ == "__main__":
    main()
