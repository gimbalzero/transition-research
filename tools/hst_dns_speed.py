"""Time per step of hst_dns on 4 cores, and the shear times per day that follow, on the published box A_xz 3, A_yz 2.

    python tools/hst_dns_speed.py SPINUP.ckpt.npz      (a developed state from hst_dns_run.py on 120x96x48)

Timings are measured, not replayable: this is a tool, not a validation script."""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import hst_dns  # noqa: E402

BOX, RE_Z = (6.0, 4.0, 2.0), 2000.0


def regrid(src, grid, box=None, workers=4):
    """the developed field of `src` on another grid (modes copied; those not kept are dropped).  Another box only for
    timing: the mode indices are kept, so the field is stretched with the box."""
    out = hst_dns.HST(grid, box or src.L, S=src.S, Omega=src.Omega, nu=src.nu, workers=workers)
    pick = lambda a, b: np.array([(i, int(np.nonzero(b == v)[0][0])) for i, v in enumerate(a) if v in b]).T  # noqa: E731
    (n0, n1), (l0, l1), (m0, m1) = pick(src.n, out.n), pick(src.l, out.l), pick(src.m, out.m)
    out.u[np.ix_(range(3), n1, l1, m1)] = src.u[np.ix_(range(3), n0, l0, m0)]
    out.tau, out.t = src.tau, src.t
    return out


def main(ckpt, spin_grid, grids):
    base = hst_dns.HST(spin_grid, BOX, S=1.0, nu=BOX[2] ** 2 / RE_Z, workers=4)
    base, series = hst_dns.load_checkpoint(ckpt, base)
    # k_max eta below needs the dissipation; it and k are not printed as such (together they would give b12)
    eps = np.mean([r["eps"] for r in series[len(series) // 2:]])
    print(f"state: S t {base.t:.1f}")
    for name, grid, *box in grids:
        sim = regrid(base, grid, *box)
        sim.step(cfl=0.8, dt_max=0.05)
        dts, t0 = [], time.time()
        for _ in range(6):
            dts.append(sim.step(cfl=0.8, dt_max=0.05))
        per = (time.time() - t0) / 6
        t0 = time.time()
        sim.sample()
        sample = time.time() - t0
        dt = float(np.mean(dts))
        print(f"{name:10s} grid {grid[0]}x{grid[1]}x{grid[2]} ({np.prod(grid) / 1e6:.2f} M points): {per:.2f} s per step, "
              f"dt S {dt:.4f}, {86400 / per * dt:.0f} shear times per day, sample {sample:.2f} s, "
              f"k_max eta {sim.kmax_eta(eps):.2f}")


if __name__ == "__main__":
    wide = (9.0, 6.0, 2.0)                               # 1.5 times longer and higher over the span
    main(sys.argv[1], (120, 96, 48), [("small", (160, 112, 56)), ("small 2/3", (108, 72, 36)),
                                      ("wide", (240, 160, 56), wide), ("wide 2/3", (160, 108, 36), wide),
                                      ("108x76x38", (108, 76, 38)), ("96x96x48", (96, 96, 48)), ("144x96x48", (144, 96, 48))])
