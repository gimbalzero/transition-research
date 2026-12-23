"""Card 'the deductible', second round.  Screen grade.  Run from the repository root.

    S+ = tau R(Theta);  R = retained share of Pareto lot sizes (index 5/2);  Theta = 0.41 y (1 - exp(-y/A)) v
    v^2 = (stress delivered by the lots born above M) / (number of those lots),  birth density 2 M^2 / h^3,  M = max(y, h0)
F3e: h0 = lowest h with h sqrt(tau(h)) = A  (a lot whose own lot Reynolds number at birth is below A doesn't count).  No new number.
Channel and pipe are solved only through ../starter.py.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import starter  # noqa: E402

KAPPA, TAIL = 0.41, 2.5
AT = starter.AT
BAND = np.arange(10.0, 41.0, 2.0)
DATA = starter.ROOT / "data"
EVAL = dict(comparisons=0)


def keep(theta):
    return 1.0 - (1.0 + 1.0 / ((TAIL - 1) * np.maximum(theta, 1e-12))) ** (1 - TAIL)


def floor_of(tau, top, law, A):
    """lowest birth height that counts, or None if no lot ever counts"""
    h = np.linspace(0.0, top, 40001)[1:]
    if law == "F3e":                                       # h sqrt(tau(h)) = A
        ok = h * np.sqrt(np.maximum(tau(h), 0)) >= A
    elif law == "deductible":                              # the lot number of the lot itself is one deductible
        ok = KAPPA * h * -np.expm1(-h / A) * np.sqrt(np.maximum(tau(h), 0)) >= 1
    elif law == "fixed40":
        ok = h >= 40
    elif law == "F3e-edge":                                # the earlier law's edge stress, for comparison
        ok = h * np.sqrt(np.maximum(tau(h), 0)) >= A
    else:                                                  # no floor
        return 1e-3
    return float(h[ok.argmax()]) if ok.any() else None


def lot_speed(y, tau, top, law, A, spread=None, chi=0.5, gamma=None):
    """v(y).  spread(h, y): area ratio (birth/arrival) in a pipe, applied to each lot's size to the power chi"""
    h0 = floor_of(tau, top, law, A)
    if h0 is None:
        return np.zeros_like(y)
    M = np.minimum(np.maximum(y, h0), top * (1 - 1e-6))
    u = (np.arange(600) + 0.5) / 600
    if law == "F3e-edge":                                  # not an average: the stress at the floor itself
        return np.sqrt(np.maximum(tau(M), 0))
    h = M[:, None] / np.sqrt(u)[None, :]                   # u = (M/h)^2 is uniform for this birth density
    born = h <= (top if gamma is None else 2.0 * top)
    w = np.where(born, np.maximum(tau(h), 0), 0.0)
    if spread is not None:
        w = w * np.clip(spread(h, y[:, None]), 0, None) ** (2 * chi)
    n = born * 1.0 if gamma is None else born * gamma(h)
    return np.sqrt(w.sum(1) / np.maximum(n.sum(1), 1e-300))


def split(tau_y, theta, balance):
    """S+ from the lot number.  Share form: S = tau R.  F3g: the curve R(Theta) is read as the length it gives at constant stress, l = sqrt(1-R)/R"""
    R = keep(theta)
    if not balance:
        return tau_y * R
    l2 = (1 - R) / R**2
    return 2 * tau_y / (1 + np.sqrt(1 + 4 * l2 * np.maximum(tau_y, 0)))


def channel_like(law, A, flow="channel", chi=0.5, idea=True, build="wall", balance=False):
    def shear(y, tau_y, H):
        tau = lambda h: 1 - h / H
        spread = (lambda h, yy: (H - h) / np.maximum(H - yy, 1e-9)) if flow == "pipe" else None
        v = lot_speed(y, tau, H, law, A, spread, chi) if idea else np.ones_like(y)
        ys = y * v if build == "lot" else y
        return split(tau_y, KAPPA * y * v * -np.expm1(-ys / A), balance)
    return shear


def forced_shear(law, A, balance=False):
    def shear(y, tau_y, H):
        tau = lambda h: np.interp(h, y, tau_y, right=0.0)
        return split(tau_y, KAPPA * y * -np.expm1(-y / A) * lot_speed(y, tau, H, law, A), balance)
    return shear


def plate(law, A, Re, intermittent=True, n=1500, balance=False):
    a = np.loadtxt(DATA / f"bl_dns/vel_{ {252: '0670', 359: '1000'}[Re]}_dns.prof", comments="%")
    tau = lambda h: np.interp(h, a[:, 1], a[:, 12] - a[:, 6], right=0.0)
    gam = (lambda h: 1 / (1 + 5.5 * (h / Re) ** 6)) if intermittent else None          # Klebanoff's curve, from memory
    y = np.concatenate([[1e-6], np.geomspace(0.05, Re * (1 - 1e-6), n)])
    S = split(np.maximum(tau(y), 0), KAPPA * y * -np.expm1(-y / A) * lot_speed(y, tau, Re, law, A, gamma=gam), balance)
    U = np.concatenate([[0], np.cumsum(np.diff(y) * (S[1:] + S[:-1]) / 2)])
    return y, S, U, a


def measured():
    t = starter.table(show=False)
    ch = {"channel 109": ([0.71, 0.72, 0.72, 0.71, 0.71, 0.72, 0.70], [1.01, 1.06, 1.12, 1.18, 1.19, 1.15, 1.12]),
          "channel 150": ([0.80, 0.81, 0.82, 0.82, 0.82, 0.83, 0.80], [1.01, 1.03, 1.07, 1.10, 1.09, 1.07, 1.06])}
    for k, (l, S) in ch.items():                            # the packet's table by height
        t[k] = (-np.log(l), np.log(S))
    return t


def at(y, q, pts):
    return np.interp(np.log(pts), np.log(y[1:]), q[1:])


np.seterr(divide="ignore", invalid="ignore")


def profile(law, A, flow, Re, **kw):
    if flow == "plate":
        y, S, U, _ = plate(law, A, Re, balance=kw.get("balance", False))
        a = np.loadtxt(DATA / f"bl_dns/vel_{ {252: '0670', 359: '1000'}[Re]}_dns.prof", comments="%")
        tau = np.interp(y, a[:, 1], a[:, 12] - a[:, 6])
        return y, S, U, tau
    y, S, U, Ub = starter.solve(flow, Re, channel_like(law, A, flow, **kw))
    return y, S, Ub, 1 - y / Re


def measures(law, A, flow, Re, ref, **kw):
    y, S, _, tau = profile(law, A, flow, Re, **kw)
    lg = np.sqrt(np.maximum(tau - S, 1e-300)) / S
    yr, Sr, lr = ref
    short = -np.log(at(y, lg, AT) / at(yr, lr, AT))
    rise = float(np.mean(np.log(at(y, S, BAND) / at(yr, Sr, BAND))))
    return short, rise


def reference(law, A, **kw):
    y, S, _, _ = starter.solve("channel", 5186, channel_like(law, A, **kw))
    tau = 1 - y / 5186
    return y, S, np.sqrt(np.maximum(tau - S, 1e-300)) / S


def fit(law, **kw):
    c = np.loadtxt(DATA / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
    ub = np.trapezoid(np.append(c[:, 2], c[-1, 2]), np.append(c[:, 1], 5186)) / 5186
    return brentq(lambda A: starter.solve("channel", 5186, channel_like(law, A, **kw))[3] - ub, 24, 46, xtol=1e-4), ub          # bounded: at A = 60 the outcome lands near a scored row


CASES = [("channel 109", "channel", 109), ("channel 150", "channel", 150), ("pipe 181", "pipe", 181), ("pipe 361", "pipe", 361),
         ("pipe 550", "pipe", 550), ("pipe 1000", "pipe", 1000), ("plate Re_theta 670", "plate", 252), ("plate Re_theta 1000", "plate", 359)]


def main():
    data = measured()
    names = {"plate Re_theta 670": "plate Re_theta 0670"}
    for k in list(data):                                    # the pipe files' own Re_tau is not quite the round number
        if k.startswith("pipe"):
            names[min(("pipe 181", "pipe 361", "pipe 550", "pipe 1000"), key=lambda r: abs(int(r[5:]) - int(k[5:])))] = k
    laws = {}
    for name, law, kw in (("F3e", "F3e", {}), ("F3e chi=1/4", "F3e", dict(chi=0.25)), ("F3e chi=1", "F3e", dict(chi=1.0)),
                          ("floor=1 deductible", "deductible", {}), ("fixed 40 (F3d')", "fixed40", {}), ("no floor", "none", {}),
                          ("edge stress", "F3e-edge", {}), ("F3f build-up in lot units", "F3e", dict(build="lot")), ("minus the idea, v=1", "F3e", dict(idea=False)),
                          ("F3g balance", "F3e", dict(balance=True)), ("F3g balance, fixed 40", "fixed40", dict(balance=True)),
                          ("F3g chi=1/4", "F3e", dict(balance=True, chi=0.25)), ("F3g minus the idea", "F3e", dict(balance=True, idea=False))):
        A, ub = fit(law, **kw)
        ref = reference(law, A, **kw)
        laws[name] = (law, A, ref, kw)
        print(f"\n== {name}: A {A:.3f}")
        print("   flow                  -ln(l/l5186) at y+ 5 7 10 15 20 30 40           | rise  data  | largest miss of -ln l")
        for label, flow, Re in CASES:
            if flow == "plate" and name not in ("F3e", "fixed 40 (F3d')", "edge stress", "F3g balance", "F3g balance, fixed 40"):
                continue
            # with no spreading of lots (chi = 0) or no idea (v = 1) a pipe IS the channel law at its Re_tau: not evaluated at 181, 550, 1000
            if (kw.get("chi") == 0.0 or kw.get("idea") is False) and label in ("pipe 181", "pipe 550", "pipe 1000"):
                continue
            if name.startswith("F3f") and label == "channel 150":
                print("   channel 150          not solved: in the first run the row guard stopped this solve's outcome (1.27% from a scored row)")
                continue
            short, rise = measures(law, A, flow, Re, ref, **({"balance": kw.get("balance", False)} if flow == "plate" else kw))
            d = data.get(names.get(label, label))
            EVAL["comparisons"] += 1
            print(f"   {label:20s} " + " ".join(f"{x:+.3f}" for x in short) + f" | {rise:+.3f} {np.mean(np.interp(BAND, AT, d[1])) if d is not None else 0:+.3f} | {np.max(np.abs(short - d[0])):.3f}")
    print("\nstarter's control (no idea), rise and -ln l at y+ 5..40")
    def cont(flow, Re):
        y, S, _, _ = starter.solve(flow, Re, starter.control())
        return y, S, np.sqrt(np.maximum(1 - y / Re - S, 1e-300)) / S
    yr, Sr, lr = cont("channel", 5186)
    for label, flow, Re in CASES[:6]:
        y, S, lg = cont(flow, Re)
        print(f"   {label:12s} rise {np.mean(np.log(at(y, S, BAND) / at(yr, Sr, BAND))):+.3f}  " + " ".join(f"{x:+.3f}" for x in -np.log(at(y, lg, AT) / at(yr, lr, AT))))

    law, A, ref, _ = laws["F3e"]
    print(f"\nF3e friction (bulk U+; plate U+ at d99), A {A:.3f}; data")
    for label, flow, Re in CASES:
        if flow == "plate":
            y, S, U, a = plate(law, A, Re)
            y2, S2, U2, _ = plate(law, A, Re, n=4000)
            print(f"   {label:20s} {np.interp(Re, y, U):.3f} {np.interp(Re, y2, U2):.3f}  data {np.interp(1.0, a[:, 0], a[:, 2]):.3f}")
        else:
            one = starter.solve(flow, Re, channel_like(law, A, flow))[3]
            two = starter.solve(flow, Re, channel_like(law, A, flow), n=8000)[3]
            extra = ""
            if flow == "pipe":
                n = {181: 180, 361: 360, 550: 550, 1000: 1000}[Re]
                p = np.loadtxt(DATA / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
                yy, sh = p[:, 1], -p[:, 6]
                uu = np.concatenate([[0], np.cumsum(np.diff(yy) * (sh[1:] + sh[:-1]) / 2)])
                w = np.clip(1 - yy / yy[-1], 0, None)
                extra = f"  data {np.trapezoid(uu * w, yy) / np.trapezoid(w, yy):.3f}"
            print(f"   {label:20s} {one:.3f} {two:.3f}{extra}")
    y, S, _, _ = starter.solve("channel", 5186, channel_like(law, A))
    g_law, g_A, g_ref, g_kw = laws["F3g balance"]
    print(f"\nF3g friction, A {g_A:.3f}")
    for label, flow, Re in CASES:
        if flow == "plate":
            yy, SS, U, a = plate(g_law, g_A, Re, balance=True)
            U2 = plate(g_law, g_A, Re, intermittent=False, balance=True)[2]
            print(f"   {label:20s} {np.interp(Re, yy, U):.3f}  without intermittency {np.interp(Re, yy, U2):.3f}  data {np.interp(1.0, a[:, 0], a[:, 2]):.3f}")
        else:
            print(f"   {label:20s} {starter.solve(flow, Re, channel_like(g_law, g_A, flow, **g_kw))[3]:.3f} {starter.solve(flow, Re, channel_like(g_law, g_A, flow, **g_kw), n=8000)[3]:.3f}")
    gy, gS, _, _ = starter.solve("channel", 5186, channel_like(g_law, g_A, **g_kw))
    print("   F3g S+ 5186 at y+ 5 10 15 20 30 40 60 80 100 150 200: " + " ".join(f"{x:.3f}" for x in at(gy, gS, np.array([5, 10, 15, 20, 30, 40, 60, 80, 100, 150, 200.0]))))
    print("   S+ 5186 at y+ 5 10 15 20 30 40 60 80 100 150 200: " + " ".join(f"{x:.3f}" for x in at(y, S, np.array([5, 10, 15, 20, 30, 40, 60, 80, 100, 150, 200.0]))))
    print("   floors h0:", " ".join(f"{k}{r}:{floor_of(lambda h: 1 - h / r, r, law, A)}" for k, r in (("ch", 109), ("ch", 150), ("pipe", 181), ("pipe", 361), ("ch", 5186))))
    print("   plate without intermittency, rise:", " ".join(f"{np.mean(np.log(at(*(lambda o: (o[0], o[1]))(plate(law, A, r, False)[:2]), BAND) / at(ref[0], ref[1], BAND))):+.3f}" for r in (252, 359)))

    print("\npipe against channel at equal Re_tau (free conditions), -ln(l_pipe/l_channel) at y+ 5..40")
    for Re in (165, 200):
        for chi in (0.25, 0.5, 1.0):
            out = []
            for flow in ("channel", "pipe"):
                y, S, _, _ = starter.solve(flow, Re, channel_like(law, A, flow, chi=chi))
                out.append(at(y, np.sqrt(np.maximum(1 - y / Re - S, 1e-300)) / S, AT))
            print(f"   Re {Re} chi {chi}: " + " ".join(f"{x:+.3f}" for x in -np.log(out[1] / out[0])))
    print("\napparent power of the pipes' mean shortening in 1/Re_tau (data about 1.45)")
    means = {r: np.mean(measures(law, A, "pipe", r, ref)[0]) for r in (181, 361, 550, 1000)}
    print("  ", {r: round(float(m), 4) for r, m in means.items()},
          [round(float(np.log(means[a] / means[b]) / np.log(b / a)), 2) for a, b in ((181, 361), (361, 550), (550, 1000))])

    print("\nthought experiments: mean ln(S/S own 5186) y+ 10..40 for E1, E2; for E3 ln(S/S same law channel 1400) at y+ 15, 25")
    for name in ("F3e", "edge stress", "fixed 40 (F3d')", "F3g balance", "F3g balance, fixed 40"):
        law, A, ref, kw = laws[name]
        bal = kw.get("balance", False)
        line = []
        for which in ("E1", "E2"):
            y, tau, S = starter.forced(which, forced_shear(law, A, bal))
            line.append(f"{which} {np.mean(np.log(at(y, S, BAND) / at(ref[0], ref[1], BAND))):+.3f}")
        y, tau, S = starter.forced("E3", forced_shear(law, A, bal))
        y0, S0, _, _ = starter.solve("channel", 1400, channel_like(law, A, **kw))
        line += [f"E3 y+{q}: {np.log(at(y, S, q) / at(y0, S0, q)):+.3f}" for q in (15, 25)]
        print(f"   {name:18s} " + "  ".join(line))

    law, A, ref, kw = laws["F3g chi=1/4"]
    print("\nF3g chi=1/4 pipe friction (4000 and 8000 points):", " ".join(
        f"{r}: {starter.solve('pipe', r, channel_like(law, A, 'pipe', **kw))[3]:.3f} {starter.solve('pipe', r, channel_like(law, A, 'pipe', **kw), n=8000)[3]:.3f}" for r in (181, 361, 550, 1000)))
    print("second code for the lot speed and the floor (closed form, root finder, adaptive quadrature):")
    from scipy.integrate import quad
    for flow, r, yy in (("channel", 109, 10.0), ("channel", 150, 30.0), ("pipe", 181, 25.0), ("pipe", 361, 25.0)):
        h0 = brentq(lambda h: h * np.sqrt(1 - h / r) - A, A, 2 * r / 3)
        M = max(yy, h0)
        chi = 0.25
        f = lambda q: (lambda h: 0.0 if h > r else (1 - h / r) * (((r - h) / (r - yy)) ** (2 * chi) if flow == "pipe" else 1.0))(M / np.sqrt(q))
        a, b = quad(f, (M / r) ** 2, 1, limit=400)[0], 1 - (M / r) ** 2
        two = np.sqrt(a / b)
        if flow == "channel":
            two_closed = np.sqrt((1 - M / r) / (1 + M / r))
        spread = (lambda h, q: (r - h) / (r - q)) if flow == "pipe" else None
        one = lot_speed(np.array([yy]), lambda h: 1 - h / r, r, law, A, spread, chi)[0]
        print(f"   {flow} {r} y+{yy:.0f}: h0 {h0:.3f}; v {one:.5f} {two:.5f}" + (f" closed {two_closed:.5f}" if flow == "channel" else ""))

    law, A, ref, _ = laws["F3e"]
    print("\nzero wall stress, tau = P y: c in U = c sqrt(P y) against birth index alpha: " +
          " ".join(f"{a}:{2 / KAPPA * np.sqrt((a - 1) / a):.2f}" for a in (1.5, 2, 2.5, 3)))
    print(f"   floor there: h0 u0 = A nu with u0^2 = 2 P h0, so u0 = (2 A P nu)^(1/3), h0 = A nu / u0")
    print("\nformula x condition comparisons with data in this script:", EVAL["comparisons"])


main()
