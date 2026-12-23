"""Screen-grade numbers of the card passengers_and_residents.md.  Wall units; h is the channel half height or pipe radius.

Run from anywhere:  OMP_NUM_THREADS=1 python3 passengers_and_residents.py
Every solve goes through tools/b1d_row_guard.py.  Only free conditions of the grower packet are solved or compared.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import RowGuard  # noqa: E402

KAPPA, LAM, CHI, T = 0.40, 0.12, 2 / 3, 52.0
H0, UB0 = 5185.897, 24.077                    # channel used to set A: Re_tau and U_b of the simulation
YS = np.arange(10.0, 40.1, 1.0)
PIPE_RB = {181: 5300, 361: 11700, 550: 19000, 1000: 37700}
GUARD = RowGuard("passengers", log=lambda *a, **k: None)


def tau_of(kind, h):
    """Total stress and wall emission of vorticity."""
    if kind == "channel":
        return (lambda y: 1 - y / h), 1 / h, []
    if kind == "pipe":
        return (lambda y: 1 - y / h), 2 / h, []
    if kind == "core_driven":                 # no force within h/2 of the wall
        return (lambda y: min(1.0, 2 * (1 - y / h))), 0.0, [h / 2]
    if kind == "wall_driven":                 # all force within h/2 of the wall
        return (lambda y: max(0.0, 1 - 2 * y / h)), 2 / h, [h / 2]
    raise ValueError(kind)


def shear(y, form, a, t, h, load, tau):
    if form == "F3":
        a = a * np.exp(1.5 * load**1.5)
    w = KAPPA * y * -np.expm1(-y / a)
    length = w * (1 + (w / (LAM * h)) ** 4) ** -0.25
    if form == "F1":
        length *= np.exp(-load**1.5)
    if form == "F4":
        length *= np.exp(-load**2 / (1 - load))
    if form == "F5":
        length *= max(1 - load, 1e-6)
    if form == "F6":                          # load from the local stress
        length *= np.exp(-min(load / max(tau(y), 1e-9) ** 1.5, 50.0) ** 1.5)
    if form == "F7":
        a7 = a * np.exp(1.5 * 0.2 * load / 0.35)
        w = KAPPA * y * -np.expm1(-y / a7)
        length = w * (1 + (w / (LAM * h)) ** 4) ** -0.25
    if form == "F8":                          # load is here chi * emission, no T
        length *= np.exp(-(11.25 * load + 2756 * load**2))
    s = max(tau(y), 0.0)
    return s if length < 1e-12 else 2 * s / (1 + np.sqrt(1 + 4 * length**2 * s))


def solve(form, a, h, kind, t=T):
    """(U_b, S at YS).  F0 is the law with the load switched off."""
    tau, emission, breaks = tau_of(kind, h)
    ring = CHI if kind == "pipe" else 1.0
    load = 0.0 if form == "F0" else ring * emission * (1.0 if form == "F8" else t)
    pipe = kind == "pipe"
    cm = GUARD.solve("pipe", Re_b=PIPE_RB[round(h)]) if pipe else GUARD.solve("plane", Re_tau=h)
    with cm as g:
        if form == "F2b":                     # passengers stand as extra shear
            y = np.concatenate([[0], np.geomspace(0.02, h, 8000)])
            w = KAPPA * y * -np.expm1(-y / a)
            length = w * (1 + (w / (LAM * h)) ** 4) ** -0.25
            f = emission / (1 + length)
            seg = 0.5 * (f[1:] + f[:-1]) * np.diff(y)
            stock = np.concatenate([np.cumsum(seg[::-1])[::-1], [0]])
            s = np.maximum(1 - y / h - stock, 0)
            sh = 2 * s / (1 + np.sqrt(1 + 4 * length**2 * s)) + np.minimum(stock, 1 - y / h)
            ub = np.trapezoid(sh * (((h - y) / h) ** 2 if pipe else (h - y) / h), y)
            at = np.interp(YS, y, sh)
        else:
            weight = (lambda y: ((h - y) / h) ** 2) if pipe else (lambda y: (h - y) / h)
            points = sorted({p for p in [0, 5, 30, 100, *breaks, h] if p <= h})
            ub = sum(quad(lambda y: shear(y, form, a, t, h, load, tau) * weight(y), lo, hi, limit=400)[0]
                     for lo, hi in zip(points, points[1:]))
            at = np.array([shear(y, form, a, t, h, load, tau) for y in YS])
        g.result(**({"Re_b": 2 * ub * h} if pipe else {"Re_tau": h, "Re_b": ub * h}))
    return ub, at


def table(path):
    return np.loadtxt([ln for ln in open(path) if ln.strip() and ln[0] not in "#%"])


def data():
    base = ROOT / "data"
    c = table(base / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat")
    ref = np.interp(YS, c[:, 1], c[:, 3])
    obs = {("channel", 109): (0.140, None), ("channel", 150): (0.073, None)}    # the packet's numbers
    for n, re in [(180, 181), (360, 361), (550, 550), (1000, 1000)]:
        p = table(base / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
        p = p[np.argsort(p[:, 1])]
        y, s = p[:, 1], -p[:, 6]
        u = np.concatenate([[0], np.cumsum(0.5 * (s[1:] + s[:-1]) * np.diff(y))])
        ub = 2 * np.trapezoid(u * (y[-1] - y), y) / y[-1] ** 2
        obs[("pipe", re)] = (float(np.mean(np.log(np.interp(YS, y, s) / ref))), float(ub))
    return ref, obs


def main():
    ref_dns, obs = data()
    print("observed rise, U_b:", {f"{k}{h}": (round(r, 4), u and round(u, 2)) for (k, h), (r, u) in obs.items()})
    for form, t in [("F0", T), ("F1", T), ("F1", 46), ("F1", 58), ("F3", T), ("F3", 46), ("F3", 58),
                    ("F4", T), ("F5", T), ("F6", T), ("F7", T), ("F8", T), ("F2b", T)]:
        try:
            a = 26.2 if form == "F2b" else brentq(lambda a: solve(form, a, H0, "channel", t)[0] - UB0, 15, 45, xtol=1e-5)
            _, ref = solve(form, a, H0, "channel", t)
        except ValueError as e:
            print(form, t, "cannot be set:", e)
            continue
        cases = list(obs) + [("channel", 140), ("core_driven", 140), ("wall_driven", 140)]
        out = [f"A={a:.3f} 5186 S against DNS {np.mean(np.log(ref / ref_dns)):+.3f}"]
        for kind, h in cases:
            try:
                ub, s = solve(form, a, h, kind, t)
            except Exception as e:           # the guard's stop: that point is not solved
                out.append(f"{kind}{h} {type(e).__name__}")
                continue
            line = f"{kind}{h} rise {np.mean(np.log(s / ref)):+.4f}"
            if (kind, h) in obs and obs[(kind, h)][1]:
                line += f" U_b {ub:.2f} ({100 * (ub / obs[(kind, h)][1] - 1):+.1f}%)"
            out.append(line)
        print(form, f"T={t}", *out, sep="\n   ")
    GUARD.close()
    print("solves", GUARD.count)
    # shortening of the length at single heights, pipes (formula only)
    for re in (181, 550):
        load = T * CHI * 2 / re
        a = 26.241
        grown = a * np.exp(1.5 * load**1.5)
        print("F3 pipe", re, [round(float(-np.log(np.expm1(-y / grown) / np.expm1(-y / a))), 3) for y in (5, 10, 20, 30, 40)])


if __name__ == "__main__":
    main()
