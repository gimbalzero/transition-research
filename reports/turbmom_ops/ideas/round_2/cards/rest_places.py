"""Idea round 2, card "rest_places": the complete law and every check quoted on the card.  Screen grade.
Run from the repository root:  python reports/turbmom_ops/ideas/round_2/cards/rest_places.py
Free data only: channel 5186, pipes 181/361/550/1000, flat plates 252/359; channel 109/150 by the packet's published ratios.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, least_squares

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import RowGuard  # noqa: E402

DNS = ROOT / "data/wall_budget_dns"
KAPPA, T_REST = 0.4, 100.0          # kappa: chosen (published); T_REST: assumed round number, wall units (see the card)
Y = np.array([5, 7, 10, 15, 20, 30, 40, 60, 80], float)
MID = (Y >= 10) & (Y <= 40)
LOW = Y <= 40


def table(path):
    return np.array([[float(v) for v in l.split()] for l in open(path) if l.strip() and l.lstrip()[0] not in "#%"])


def load(name):
    """y+, dU+/dy+, -uv+, U+, Re_tau of one free simulation"""
    if name == "c5186":
        m = table(DNS / "channel_lee_moser/LM_Channel_5200_mean_prof.dat")
        v = table(DNS / "channel_lee_moser/LM_Channel_5200_vel_fluc_prof.dat")
        return m[:, 1], m[:, 3], -v[:, 5], m[:, 2], 5185.897
    if name.startswith("p"):
        a = table(DNS / f"pipe_el_khoury/pipe_{name[1:]}.dat")
        a = a[np.argsort(a[:, 1])]
        y, S, T = a[:, 1], -a[:, 6], a[:, 5]
        U = np.concatenate([[0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
        return y, S, T, U, y[-1] / a[:, 0].max()
    a = table(ROOT / f"data/bl_dns/vel_{name[1:]}_dns.prof")
    return a[:, 1], a[:, 12], -a[:, 6], a[:, 2], None


def at(y, f):
    return np.interp(np.log(Y), np.log(y[1:]), f[1:])


# ---------------------------------------------------------------- the law (form F1s; F5 is its carried version)
def share(y, g, t=T_REST):
    """resting share at y+ for stress slope g = -d tau+/dy+ (no rests are added when the stress rises)"""
    if t == 0:
        return 0.0 * y
    return -np.expm1(-np.maximum(g, 0.0) * t * np.exp(-y / np.sqrt(t)))


CAP = 0.14                          # outer length / half height: chosen (Nikuradse's centre value)


def mixlen(y, R, Ap, outer="cap"):
    """busy-place mixing length: kappa y capped at CAP R, with van Driest damping (busy places don't know R near the wall)"""
    if outer == "nikuradse":
        eta = np.minimum(y / R, 1.0)
        l = R * (0.14 - 0.08 * (1 - eta) ** 2 - 0.06 * (1 - eta) ** 4)
    else:
        l = np.minimum(KAPPA * y, CAP * R)
    return l * -np.expm1(-y / Ap)


def shear(y, tau, l, phi):
    Sb = 2 * tau / (1 + np.sqrt(1 + 4 * l * l * tau))       # busy places:  Sb + (l Sb)^2 = tau
    return Sb + phi * (tau - Sb)                            # resting places:  S = tau


def duct(R, Ap, t=T_REST, n=4000, outer="cap"):
    """channel or pipe at Re_tau = R: y+, U+, S+ (same stress, 1 - y/R)"""
    y = R * np.expm1(np.linspace(0, 7, n)) / np.expm1(7)
    tau = 1 - y / R
    S = shear(y, tau, mixlen(y, R, Ap, outer), share(y, 1 / R, t))
    U = np.concatenate([[0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
    return y, U, S


def bulk(y, U, R, pipe):
    w = 2 * (1 - y / R) if pipe else np.ones_like(y)
    return np.trapezoid(U * w, y) / R


GUARD_LOG = []
guard = RowGuard("rest_places", log=GUARD_LOG.append)


def solve(kind, R, Ap, t=T_REST, n=4000, outer="cap"):
    pipe = kind == "pipe"
    args = dict(Re_b=2 * R * 15.0) if pipe else dict(Re_tau=R)       # first guess for the pipe; compared again after
    with guard.solve("pipe" if pipe else "plane", **args) as s:
        y, U, S = duct(R, Ap, t, n, outer)
        ub = bulk(y, U, R, pipe)
        s.result(**(dict(Re_b=2 * R * ub) if pipe else dict(Re_tau=R, Re_b=R * ub)))
    return y, U, S, ub


# ---------------------------------------------------------------- 1. the one constant: damping length on channel 5186 friction
y5, S5, T5, U5, R5 = load("c5186")
target = np.trapezoid(U5, y5) / y5[-1]
Ap = brentq(lambda a: solve("plane", R5, a)[3] - target, 20, 35, xtol=1e-4)
print(f"A+ set on channel 5186 friction: {Ap:.3f}  (U_b+ {target:.3f});  at rest time 0: ", end="")
Ap0 = brentq(lambda a: solve("plane", R5, a, 0.0)[3] - target, 20, 35, xtol=1e-4)
print(f"{Ap0:.3f}")

# ---------------------------------------------------------------- 2. friction and the fall of the stress (B), complete law
ref_y, _, ref_S, _ = solve("plane", R5, Ap)
ref = at(ref_y, ref_S)
S0 = at(y5, S5)
print("\ncomplete law: ln(S+/S+ at 5186), mean over y+ 10..40  (law | simulation);  U_b+ (law, simulation, % error)")
for name, kind, R in [("channel 109", "plane", 109), ("channel 150", "plane", 150), ("pipe 181", "pipe", None),
                      ("pipe 361", "pipe", None), ("pipe 550", "pipe", None), ("pipe 1000", "pipe", None)]:
    obs = {"channel 109": 0.140, "channel 150": 0.073}.get(name)
    ub_obs = None
    if kind == "pipe":
        y, S, T, U, R = load({"181": "p180", "361": "p360"}.get(name.split()[1], "p" + name.split()[1]))
        obs = np.log(at(y, S) / S0)[MID].mean()
        ub_obs = bulk(y, U, R, True)
    ym, Um, Sm, ub = solve(kind, R, Ap)
    lr = np.log(at(ym, Sm) / ref)
    out = f"  {name:12s} Re_tau {R:6.1f}: {lr[MID].mean():+.3f} | {obs:+.3f}"
    if ub_obs:
        out += f"   U_b+ {ub:.2f} {ub_obs:.2f} {100 * (ub / ub_obs - 1):+.1f}%"
    print(out, "  by height 5..40:", " ".join(f"{v:+.3f}" for v in lr[LOW]))
print("  without rest places (t = 0):")
for R in (109, 150, 361):
    ym, Um, Sm, ub = solve("plane", R, Ap0, 0.0)
    y0, _, s0_, _ = solve("plane", R5, Ap0, 0.0)
    print(f"    Re_tau {R}: {np.log(at(ym, Sm) / at(y0, s0_))[MID].mean():+.3f}")

print("\nF1s-N (dropped): the same with Nikuradse's outer shape in the busy places; rise 10..40 at channel 109, 150, pipe 181:")
ApN = brentq(lambda a: solve("plane", R5, a, outer="nikuradse")[3] - target, 18, 35, xtol=1e-4)
yn, _, sn, _ = solve("plane", R5, ApN, outer="nikuradse")
for t in (T_REST, 0.0):
    yn0, _, sn0, _ = solve("plane", R5, ApN, t, outer="nikuradse")
    print(f"  t={t:.0f} A+={ApN:.2f}:", " ".join(f"{np.log(at(*[(o := solve('plane' if R < 170 else 'pipe', R, ApN, t, outer='nikuradse'))[0], o[2]]) / at(yn0, sn0))[MID].mean():+.3f}" for R in (109, 150, 181.1)))

print("\nmixing length, -ln(l/l at 5186), mean over y+ 5..40  (law | simulation)")
T0 = at(y5, T5)
for name, R, obs in [("channel 109", 109, 0.34), ("channel 150", 150, 0.20), ("pipe 181", 181.1, 0.24)]:
    ym, _, Sm, _ = solve("pipe" if "pipe" in name else "plane", R, Ap)
    S = at(ym, Sm)
    l = np.sqrt(1 - Y / R - S) / S
    lref = np.sqrt(1 - Y / R5 - ref) / ref
    print(f"  {name}: {-np.log(l / lref)[LOW].mean():.3f} | {obs}")

print("\nflat plate (stress and slope from the file): U+ at y+ 100 and ln(S+/S+ at 5186) mean 10..40, law | simulation")
for name, Rt in (("b0670", 252.3), ("b1000", 359.4)):
    y, S, T, U, _ = load(name)
    keep = y <= Rt
    yg = y[keep]
    tau = np.maximum((S + T)[keep], 0)
    Sm = shear(yg, tau, mixlen(yg, Rt, Ap), share(yg, 0.0))         # g is the slope AT THE WALL: 0 without pressure gradient
    g = -np.gradient(tau, yg)                                       # the dropped form F1s-L read it at the height
    Sl = shear(yg, tau, mixlen(yg, Rt, Ap), share(yg, g))
    Um = np.concatenate([[0], np.cumsum(0.5 * (Sm[1:] + Sm[:-1]) * np.diff(yg))])
    print(f"  {name}: U+(100) {np.interp(100, yg, Um):.2f} | {np.interp(100, yg, U[keep]):.2f};  "
          f"{np.log(at(yg, Sm) / ref)[MID].mean():+.3f} | {np.log(at(yg, S[keep]) / S0)[MID].mean():+.3f};  "
          f"F1s-L (local slope): {np.log(at(yg, Sl) / ref)[MID].mean():+.3f}")

# ---------------------------------------------------------------- 3. the height check: share each height needs
print("\nshare needed at each height if busy shear = tau x (shear at 5186) and resting shear = tau;  law's share; y+ =", Y.astype(int))
t0 = S0 + at(y5, T5)
for n in ("p181", "p360", "p550", "p1000", "b0670", "b1000"):
    name = {"p181": "p180"}.get(n, n)
    y, S, T, U, R = load(name)
    s, tt = at(y, S), at(y, T)
    need = 1 - (tt / (s + tt)) / (at(y5, T5) / t0)
    g = 0 if R is None else 1 / R
    print(f"  {name:6s} need", " ".join(f"{v:+.3f}" for v in need))
    print(f"         law ", " ".join(f"{v:+.3f}" for v in share(Y, g)))

# ---------------------------------------------------------------- 4. the forms on equal terms (busy shear from the 5186 table)
s0 = S0 / t0
lstar = np.sqrt(1 - s0) / s0
PIPES = {n: load(n) for n in ("p180", "p360", "p550", "p1000")}


def busy_table(tau):
    return (np.sqrt(1 + 4 * lstar ** 2 * tau) - 1) / (2 * lstar ** 2)


def form_shear(f, p, tau, g):
    Sb = busy_table(tau)
    if f == "F0":        # the seed word for word: one share for all heights, busy places unchanged
        return (1 - p[0] * g) * s0 + p[0] * g * tau
    if f == "F1":        # share A g exp(-y/lam)
        phi = np.clip(p[0] * g * np.exp(-Y / p[1]), 0, 1)
    elif f == "F1f":     # with a floor
        phi = np.clip(g * (p[0] * np.exp(-Y / p[1]) + p[2]), 0, 1)
    elif f == "F1s":     # one constant: A = lam^2 = t
        phi = share(Y, g, p[0])
    elif f == "F2":      # birth-death, lifetime t0/(1 - H g)
        def ph(G):
            tl = p[1] / max(1 - p[2] * G, 1e-3)
            return p[0] * tl / (1 + p[0] * tl) * np.exp(-Y / np.sqrt(tl))
        phi = 1 - (1 - ph(g)) / (1 - ph(0))
    elif f == "F2b":     # birth-death, lifetime t0 + c g
        def ph(G):
            tl = p[1] + p[2] * G
            return p[0] * tl / (1 + p[0] * tl) * np.exp(-Y / np.sqrt(tl))
        phi = 1 - (1 - ph(g)) / (1 - ph(0))
    elif f == "F3":      # two kinds of place, each with its own friction: rest wall stress beta x local
        phi = np.clip(p[0] * g * np.exp(-Y / p[1]), 0, 0.95)
        tb = tau * (1 - phi * p[2]) / (1 - phi)
        sb = np.interp(np.log(Y * np.sqrt(np.clip(tb, 0.05, None))), np.log(Y), s0)
        return (1 - phi) * tb * sb + phi * p[2] * tau
    elif f == "F4":      # slabs of heights exp(-h/lam), each surviving in the fed share g h
        phi = np.clip(g * (Y + p[0]) * np.exp(-Y / p[0]), 0, 1)
    return Sb + phi * (tau - Sb)


def residual(p, f, k):
    base = form_shear(f, p, 1 - Y / R5, k / R5)
    out = []
    for y, S, T, U, R in PIPES.values():
        s, tt = at(y, S), at(y, T)
        out += list((np.log(form_shear(f, p, s + tt, k / R) / base) - np.log(s / S0))[LOW])
    return np.array(out)


print("\nforms fitted on the four pipes only; then channel 109, 150 predicted (rise | -ln l).  g = stress slope unless said")
for label, f, p0, lo, hi, k in [("F0", "F0", [30], [0], [300], 1), ("F1", "F1", [60, 12], [1, 1], [2000, 60], 1),
                                ("F1f", "F1f", [120, 7, 3], [1, 1, 0], [2000, 60, 50], 1), ("F1s", "F1s", [100], [1], [2000], 1),
                                ("F1p (g = push)", "F1", [30, 12], [1, 1], [2000, 60], 2),
                                ("F2", "F2", [0.01, 60, 90], [1e-4, 1, 0], [10, 2000, 100], 1),
                                ("F2b", "F2b", [0.003, 12, 3e4], [1e-4, 1, 0], [10, 2000, 1e6], 1),
                                ("F3", "F3", [100, 8, 0.9], [1, 1, 0], [2000, 60, 1], 1), ("F4", "F4", [10], [1], [200], 1)]:
    sol = least_squares(residual, p0, args=(f, k), bounds=(lo, hi))
    rms = np.sqrt(np.mean(residual(sol.x, f, k) ** 2))
    line = f"  {label:15s} p = {np.round(sol.x, 4)}  rms ln S {rms:.4f}  evals {sol.nfev}"
    for R in (109, 150):
        tau = 1 - Y / R
        gc = 1 / R                   # in a channel push and slope are the same
        S = form_shear(f, sol.x, tau, gc)
        base = form_shear(f, sol.x, 1 - Y / R5, 1 / R5)
        l = np.sqrt(np.maximum(tau - S, 1e-6)) / S
        lb = np.sqrt(1 - Y / R5 - base) / base
        line += f"  ch{R} {np.log(S / base)[MID].mean():+.3f}|{-np.log(l / lb)[LOW].mean():+.3f}"
    print(line)

# ---------------------------------------------------------------- 5. exact limits, sensitivity, prediction
print("\nlimits:")
ym, _, Sm, _ = solve("plane", 5.0, Ap)
print(f"  channel Re_tau 5: largest |-uv+| {np.max(1 - ym / 5 - Sm):.2e}; share at centre {share(5.0, 0.2):.3f}")
for yy in (0.1, 0.2):
    l = mixlen(yy, R5, Ap)
    Sb = 2 / (1 + np.sqrt(1 + 4 * l * l))
    print(f"  wall: -uv+/y+^4 at {yy}: {(1 - share(yy, 1 / 200)) * (l * Sb) ** 2 / yy ** 4:.3e}")
print("  rest time 70 / 150 (A+ kept): rise at channel 109, 150:", end="")
for t in (70.0, 150.0):
    y0, _, s0_, _ = solve("plane", R5, Ap, t)
    for R in (109, 150):
        ym, _, Sm, _ = solve("plane", R, Ap, t)
        print(f"  t{t:.0f} Re{R} {np.log(at(ym, Sm) / at(y0, s0_))[MID].mean():+.3f}", end="")
print("\n  grid: U_b+ of channel 150 with 2000 / 4000 / 8000 points:",
      " ".join(f"{solve('plane', 150, Ap, n=n)[3]:.5f}" for n in (2000, 4000, 8000)))
# the prediction: channel at Re_tau 150, body force only above y+ 60 (same friction): stress 1 below 60, so wall slope 0
yy = 150 * np.expm1(np.linspace(0, 7, 4000)) / np.expm1(7)
tau = np.where(yy < 60, 1.0, (150 - yy) / 90)
with guard.solve("plane", Re_tau=150) as s:
    Sp = shear(yy, tau, mixlen(yy, 150, Ap), share(yy, 0.0))
    ub = np.trapezoid(np.concatenate([[0], np.cumsum(0.5 * (Sp[1:] + Sp[:-1]) * np.diff(yy))]), yy) / 150
    s.result(Re_tau=150, Re_b=150 * ub)
print(f"\nprediction, channel 150 forced only above y+ 60: rise over y+ 10..40 {np.log(at(yy, Sp) / ref)[MID].mean():+.3f}")
guard.close()
print(f"row guard: {guard.count} solves compared, {len(GUARD_LOG)} lines; last: {GUARD_LOG[-1]}")
