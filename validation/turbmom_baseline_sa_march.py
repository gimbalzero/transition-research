"""Diagnostic for baseline verification items V2/V3 (reports/turbmom_ops/baseline_verification.md): the S-A free-shear
equation of sigma.py (sa_step, the same routine the scorecard's similarity and march paths call) marched in physical
coordinates with sigma.march(closure="sa") for the plane jet, round jet and small-deficit plane wake, to separate the
S-A implementation from the similarity solver's outer iteration (which hits its cap on the round jet and the wake).
Not a frozen item: an assumption test (ledger assumption: "the similarity iteration converges to the self-similar
state of the marched equations").  Spreading rates fitted over doublings of y_1/2; two step sizes.

    python validation/turbmom_baseline_sa_march.py > validation/turbmom_baseline_sa_march.log
"""
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG  # noqa: E402

WINDOWS = ((40, 80), (80, 160), (160, 320), (320, 640))


def run(args):
    case, dx = args
    n = 800
    y = np.concatenate([np.linspace(0, 3, n // 2), 3 * np.geomspace(1, 20000, n // 2)[1:]])
    f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
    u0, Uhi = ((1 - 0.1 * f0), 1.0) if case == "plane_wake" else (f0, 0.0)
    h, fin = SG.march(y, u0, 1e12, "symmetry", Uhi, nu=1e-7, closure="sa", axisym=(case == "round_jet"),
                      dx_frac=dx, umin_rel=1e-2, stop=lambda r: r is not None and r["yh"] > 640)
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); Us = np.abs([r["Us"] for r in h])
    out = [float(np.polyfit(x[(yh >= lo) & (yh <= hi)], yh[(yh >= lo) & (yh <= hi)], 1)[0]) for lo, hi in WINDOWS]
    I = None
    if case == "plane_wake":
        yy, uu = np.asarray(fin["y"]), np.asarray(fin["u"])
        f = (1 - uu) / max(float(np.max(1 - uu)), 1e-300)
        I = 2.0 * float(np.trapezoid(f, yy / h[-1]["yh"]))
        # local S_sc = (U_inf/U_0) dy_1/2/dx averaged over each window (the scorecard's wake definition)
        Sl = np.gradient(yh, x) / Us
        out = [float(np.mean(Sl[(yh >= lo) & (yh <= hi)])) for lo, hi in WINDOWS]
    return case, dx, out, I, len(h)


def main():
    J = [(c, dx) for c in ("plane_jet", "round_jet", "plane_wake") for dx in (0.005, 0.0025)]
    with Pool(4) as P:
        R = P.map(run, J, chunksize=1)
    print("S-A free shear marched in physical coordinates (sigma.march closure 'sa', nu~_inf = 3 nu, nu = 1e-7)")
    print("jets: S = dy_1/2/dx fitted per window; wake: S_sc = (U_inf/U_0) dy_1/2/dx averaged per window and")
    print("eta_1/2 = sqrt(2 S_sc / I), I = integral of the normalised deficit over the full width (final profile)")
    print("published (Bardina et al. 1997, self-similar): plane jet 0.143, round jet 0.253, far wake eta_1/2 0.339")
    print()
    print("| flow | dx_frac | steps | " + " | ".join(f"y_1/2 {a}-{b}" for a, b in WINDOWS) + " | I | eta_1/2 (last window) |")
    print("|---|---|---|" + "---|" * (len(WINDOWS) + 2))
    for case, dx, out, I, ns in R:
        eta = "-" if I is None else f"{np.sqrt(2 * out[-1] / I):.4f}"
        print(f"| {case} | {dx} | {ns} | " + " | ".join(f"{v:.4f}" for v in out) + f" | {'-' if I is None else f'{I:.4f}'} | {eta} |")


if __name__ == "__main__":
    main()
