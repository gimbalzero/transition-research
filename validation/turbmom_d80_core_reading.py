"""D80 reading (diagnostic, SCREEN-GRADE; never evidence): where in the core does the pi-only closure's eddy viscosity
depart from the DNS eddy viscosity, in channel-type rows and in plane Couette?

    python validation/turbmom_d80_core_reading.py     # -> turbmom_d80_core_reading.log

Ledger assumption examined: A1 of reports/turbmom_ops/sketches/baumert_inner_oracle.md (broken there by fact 62).
nu_t+ (DNS) = -uv+ / (dU+/dy+) on the DNS points; nu_t+ (closure) = k/omega of the pi-only closure (constants as in
validation/turbmom_sketch_baumert.py), interpolated.  Also printed, from the closure: P/eps and the share of the k
budget carried by turbulent transport, to show which term of the closure sets nu_t in each core.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import komega, rans1d  # noqa: E402
from turbmom.data import load_all  # noqa: E402

PI = np.pi
ROWS = ("channel2000", "pipe3027", "open_channel1996", "couette989", "couette1975")
ETA = (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95)


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    komega.W06.clear()
    komega.W06.update(a=0.5, b=1.0 / PI**2, bs=1.0 / PI**2, s=1.0, ss=1.0, sd=0.0)
    q = {p.name: p for p in load_all()}
    P("D80 reading, DIAGNOSTIC, SCREEN-GRADE: never evidence.")
    P("eta = y/h (h = half-height for channel and Couette, radius for pipe, depth for open channel); for Couette the "
      "core is eta near 1 (the centreplane), with total stress constant across the gap.")
    P("")
    for name in ROWS:
        p = q[name]
        s = komega.solve(p.geometry, p.Re_tau, model="2006", yp=rans1d.grid(p.Re_tau, n=1200, yp_first=0.025))
        y, k, w, U = s["yp"], s["k"], s["w"], s["U"]
        nut_c = k / np.maximum(w, 1e-300)
        S = s["S"]
        b = 1.0 / PI**2
        eps = b * k * w
        Pk = nut_c * S**2
        yd, Ud, uvd = p.yp, p.U, p.uv
        dU = np.gradient(Ud, yd)
        nut_d = np.where(np.abs(dU) > 1e-12, -uvd / np.where(np.abs(dU) > 1e-12, dU, 1.0), np.nan)
        P(f"## {name} (Re_tau {p.Re_tau:.0f})")
        P("| eta | nu_t+ DNS | nu_t+ closure | closure / DNS | closure P/eps | closure U+ - DNS U+ |")
        P("|---|---|---|---|---|---|")
        for e in ETA:
            yy = e * p.Re_tau
            nd = float(np.interp(yy, yd, nut_d))
            nc = float(np.interp(yy, y, nut_c))
            pe = float(np.interp(yy, y, Pk / np.maximum(eps, 1e-300)))
            du = float(np.interp(yy, y, U) - np.interp(yy, yd, Ud))
            P(f"| {e:.2f} | {nd:.1f} | {nc:.1f} | {nc / nd:.2f} | {pe:.2f} | {du:+.2f} |")
        P("")
    P("DIAGNOSTIC, SCREEN-GRADE: none of these numbers is evidence.")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
