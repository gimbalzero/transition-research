"""Screen S-RENEW (../v2_rival.md, section 4). NOT RUN: it needs the coordinator's go and a line in the register.
The lines are in the page. Only this file reads flow data; checks.py and ceiling.py do not.
Usage: python screen_renewal.py --run"""
import sys
from pathlib import Path
import numpy as np
from renewal import grid, life, life_along, mean_flow

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CONTROL = 0.38                                     # equal lives, T / (k/eps) as in the earlier linear screen


def model(St, T, law, res=(24, 32)):
    """St = (U', s, Omega) times k/eps, T in units of k/eps. Returns the stress."""
    f = life_along if law == "along" else life
    R = f(T, *mean_flow(*St), *grid([0, St[1], St[0]], *res))
    return R if law == "along" else R[0]


def calibrate(S):
    """The one number of the along-k law, on the flow without rotation: the shortest life with P = eps."""
    miss = lambda T: abs(model((S, 0.0, 0.0), T, "along")[0, 2]) * S - 1
    lo, hi = 0.3 / S, 1.3 / S
    if not miss(lo) < 0 < miss(hi):
        return None
    for _ in range(12):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if miss(mid) < 0 else (lo, mid)
    return hi


def efficiency(R, i, S):
    return abs(R[0, i]) / (R[0, 0] * abs(S))


def pipe(Re, N):
    sys.path.insert(0, str(HERE.parent / "inventor/2026-12-22_stabilised_scripts"))
    import dpipe
    q = dpipe.case(Re, N)
    m = (q["y"] > 0.3) & (q["y"] < 0.7)            # the same as r/R 0.3 to 0.7
    med = lambda f: float(np.median(f[m]))
    tau = q["k"] / q["eps"]
    St = med(q["dU"] * tau), med((q["dV"] - q["Vr"]) * tau), med(q["Vr"] * tau)
    return St, med(np.abs(q["rz"]) / (q["rr"] * np.abs(q["dU"]) * tau))


def convex(name, Rc):
    a = np.loadtxt(ROOT / f"data/curved_channel_dns/{name}_Re40000_stats_out.dat", comments="#")
    y, U, uu, vv, ww, uv, S = a[:, 1], a[:, 2], a[:, 5]**2, a[:, 6]**2, a[:, 7]**2, a[:, 8], a[:, 9]
    tot = S / 40000 + uv
    j = np.where((tot[:-1] > 0) & (tot[1:] <= 0) & (y[:-1] > .1) & (y[:-1] < .9))[0][0]
    m = (y >= .2 * y[j]) & (y <= .6 * y[j])
    tau = (uu + vv + ww) / 2 / (uv * S)
    return (0.0, float(np.median((S * tau)[m])), float(np.median((U / (Rc - .5 + y) * tau)[m]))), float(np.median((uv / (vv * S * tau))[m]))


def plane():
    h = np.loadtxt(ROOT / "data/channel_dns/hoyas_jimenez_Re950.prof", comments="%")
    y, yp, U, u, v, w, uv = [h[:, i] for i in (0, 1, 2, 3, 4, 5, 10)]
    S, m, uv = np.gradient(U, yp), (y >= .2) & (y <= .6), np.abs(uv)
    Stau = (u*u + v*v + w*w) / 2 / uv
    return (0.0, float(np.median(Stau[m])), 0.0), float(np.median((uv / (v * v * Stau))[m]))


def main():
    for law in ("along", "equal"):
        print(f"== lives: {law}")
        for Re in (500, 1140, 2000):
            S0, d0 = pipe(Re, "0")
            T = calibrate(abs(S0[0])) if law == "along" else CONTROL
            print(f"pipe {Re}: S k/eps at N 0 {abs(S0[0]):.3f}, T/(k/eps) {T}")
            if T is None:
                continue
            for N in ("0.25", "0.5", "1", "2", "4"):
                St, d = pipe(Re, N)
                f = []
                for res in ((24, 32), (40, 48)):
                    R = model(St, T, law, res)
                    f.append(efficiency(R, 2, St[0]) / efficiency(model(S0, T, law, res), 2, S0[0]))
                print(f"   N {N}: L1 model {f[0]:.3f} {f[1]:.3f} data {d/d0:.3f} ratio {f[1]*d0/d:.2f} | "
                      f"L2 |tz/rz| {abs(R[1,2]/R[0,2]):.3f} | L3 |rt/rz| {abs(R[0,1]/R[0,2]):.3f}", flush=True)
        S0, d0 = plane()
        T = calibrate(S0[1]) if law == "along" else CONTROL
        print(f"plane: S k/eps {S0[1]:.3f}, T/(k/eps) {T}")
        for name, Rc in (("R40", 40.5), ("R20", 20.0)) if T else ():
            St, d = convex(name, Rc)
            f = [efficiency(model(St, T, law, r), 1, St[1]) / efficiency(model(S0, T, law, r), 1, S0[1])
                 for r in ((24, 32), (40, 48))]
            print(f"   convex {Rc}: L4 model {f[0]:.3f} {f[1]:.3f} data {d/d0:.3f} ratio {f[1]*d0/d:.2f}", flush=True)


if __name__ == "__main__":
    if "--run" not in sys.argv:
        sys.exit(__doc__)
    main()
