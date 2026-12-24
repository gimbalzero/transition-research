"""Screen S-RENEW (../v2_rival.md, section 4). NOT RUN: it needs the coordinator's go and a line in the register.
The lines are in the page. Only this file reads flow data; checks.py and ceiling.py do not.
Averages over age run until converged and are then doubled; anything else is "no verdict".
Usage: python screen_renewal.py --run"""
import sys
from pathlib import Path
import numpy as np
from renewal import grid, life, life_along, mean_flow

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CONTROL = 0.38                                     # equal lives, T / (k/eps) as in the earlier linear screen


GRIDS = ((24, 32), (40, 48))
FIRST, STEPS, TOL = {"along": 40.0, "equal": 14.0}, {"along": 4, "equal": 9}, 1e-3
MEMORY = 6e9                                       # bytes; a longer history than this counts as not converged


class NoVerdict(Exception):
    """A non-finite or unconverged average. Never a pass and never a fail."""


def at_age(St, T, law, res, age):
    """Stress with ages up to `age` (shear times for along, lives for equal)."""
    G, Om = mean_flow(*St)
    K, W = grid([0, St[1], St[0]], *res)
    try:
        with np.errstate(all="ignore"):
            if law == "along":
                S = np.sqrt((G**2).sum())
                if age / S * max(S, 2 * abs(St[2])) / 0.04 * len(W) * 96 > MEMORY:
                    raise NoVerdict("history too long")
                R = life_along(T, G, Om, K, W, span=age)
            else:
                R = life(T, G, Om, K, W, lives=age)[0]
    except RuntimeError as e:
        raise NoVerdict(str(e))
    if not np.isfinite(R).all():
        raise NoVerdict("non-finite")
    return R


def model(St, T, law, res=GRIDS[0]):
    """St = (U', s, Omega) times k/eps, T in units of k/eps. The oldest age grows by 1.5 until every stress changes by
    less than TOL of its normal stresses. Returns the stress there, the stress at twice that age, and the age."""
    age, old = FIRST[law], None
    for _ in range(STEPS[law]):
        R = at_age(St, T, law, res, age)
        d = np.sqrt(np.diag(R))
        if old is not None and (np.abs(R - old) < TOL * np.outer(d, d)).all():
            return R, at_age(St, T, law, res, 2 * age), age
        age, old = 1.5 * age, R
    raise NoVerdict("average not converged with age")


def same(v, line=0.0):
    """Agreement within 2% of the larger of the value and its line, over grids and ages."""
    return max(v) - min(v) <= 0.02 * max(max(v), line)


def calibrate(S):
    """The one number of the along-k law, on the flow without rotation: the shortest life with P = eps."""
    miss = lambda T: abs(model((S, 0.0, 0.0), T, "along")[0][0, 2]) * S - 1
    lo, hi = 0.3 / S, 1.3 / S
    if not miss(lo) < 0 < miss(hi):
        return None
    for _ in range(12):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if miss(mid) < 0 else (lo, mid)
    return hi


def efficiency(R, i, S):
    return -R[0, i] / (R[0, 0] * S)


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


def ratios(St, S0, T, law, i):
    """Efficiency over its value without rotation, |tz/rz| and |rt/rz|, for both grids at the converged and doubled age."""
    out, ages = [], []
    for res in GRIDS:
        a, b = model(St, T, law, res), model(S0, T, law, res)
        ages += [a[2], b[2]]
        for R, R0 in zip(a[:2], b[:2]):
            out.append((efficiency(R, i, St[2 - i]) / efficiency(R0, i, S0[2 - i]), abs(R[1, 2] / R[0, 2]) if i == 2 else 0,
                        abs(R[0, 1] / R[0, 2]) if i == 2 else 0))
    return list(zip(*out)), max(ages)


def at_rest(S0, T, law, i):
    try:
        return f"{efficiency(model(S0, T, law, GRIDS[1])[1], i, S0[2 - i]):.3f}"
    except NoVerdict as e:
        return f"no verdict ({e})"


def show(name, v, line, good):
    """Verdict at one point. Values in the order: coarse, coarse doubled age, fine, fine doubled age."""
    word = "NO VERDICT (grids or ages differ)" if not same(v, line) else "holds" if good(v[-1]) else "fails"
    return f"{name} " + " ".join(f"{x:.3f}" for x in v) + f" {word}"


def main():
    for law in ("along", "equal"):
        print(f"== lives: {law}")
        for Re in (500, 1140, 2000):
            S0, d0 = pipe(Re, 0)
            try:
                T = calibrate(abs(S0[0])) if law == "along" else CONTROL
            except NoVerdict as e:
                print(f"pipe {Re}: NO VERDICT ({e}) at N 0")
                continue
            print(f"pipe {Re}: S k/eps at N 0 {abs(S0[0]):.3f}, T/(k/eps) {T}")
            if T is None:
                continue
            print(f"   efficiency at N 0: model {at_rest(S0, T, law, 2)} data {d0:.3f}")
            for N in (0.25, 0.5, 1, 2, 4):
                St, d = pipe(Re, N)
                try:
                    (F, tz, rt), age = ratios(St, S0, T, law, 2)
                except NoVerdict as e:
                    print(f"   N {N}: NO VERDICT ({e})", flush=True)
                    continue
                q = [f * d0 / d for f in F]
                print(f"   N {N}: data {d/d0:.3f}, age {age:.0f} | " + show("L1 model/data", q, 0, lambda x: 0.74 <= x <= 1.35) + " | "
                      + show("L2", tz, 0.5, lambda x: x <= 0.5) + " | " + show("L3", rt, 0.15, lambda x: x <= 0.15), flush=True)
        S0, d0 = plane()
        try:
            T = calibrate(S0[1]) if law == "along" else CONTROL
        except NoVerdict as e:
            print(f"plane: NO VERDICT ({e})")
            continue
        print(f"plane: S k/eps {S0[1]:.3f}, T/(k/eps) {T}")
        if T is not None:
            print(f"   efficiency: model {at_rest(S0, T, law, 1)} data {d0:.3f}")
        for name, Rc in (("R40", 40.5), ("R20", 20.0)) if T else ():
            St, d = convex(name, Rc)
            try:
                (F, _, _), age = ratios(St, S0, T, law, 1)
            except NoVerdict as e:
                print(f"   convex {Rc}: NO VERDICT ({e})", flush=True)
                continue
            print(f"   convex {Rc}: data {d/d0:.3f}, age {age:.0f} | "
                  + show("L4 model/data", [f * d0 / d for f in F], 0, lambda x: 0.8 <= x <= 1.25), flush=True)


if __name__ == "__main__":
    if "--run" not in sys.argv:
        sys.exit(__doc__)
    main()
