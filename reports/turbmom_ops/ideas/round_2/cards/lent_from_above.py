"""Screen-grade script of the card lent_from_above.md (form F9), free cases only.

Usage, from the repository root: python reports/turbmom_ops/ideas/round_2/cards/lent_from_above.py
Prints the fit of the one constant and, per case, predicted and simulated mean ln rise of S+ over y+ 10 to 40.
The channel 109 and 150 files (data/sources/kasagi/, ignored by git) are skipped if absent; only ratios are printed for them.
Phi is computed twice: from its integral (matrix) and from its differential equation (tridiagonal), by different code.
"""
import re
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import RowGuard  # noqa: E402

KAPPA = 0.40                      # assumed
STEP = 0.01
Z = np.arange(np.log(0.02), np.log(4e6), STEP)
Y = np.exp(Z)
YB = np.geomspace(10, 40, 30)


def cumint(y, s):
    return y[0] * s[0] + np.concatenate([[0], np.cumsum((s[1:] + s[:-1]) / 2 * np.diff(y))])


def cases():
    d = ROOT / "data"
    a = np.loadtxt(d / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
    out = {"c5186": ("plane", 5185.897, a[:, 1], np.gradient(a[:, 2], a[:, 1]), None)}
    for name, num in (("c109", 6), ("c150", 7)):
        f = d / f"sources/kasagi/CH12__PG.WL{num}"
        if not f.exists():
            print(f"{name}: {f.name} not present, skipped")
            continue
        lines = f.read_text().split("\n")
        start = next(i for i, x in enumerate(lines) if re.match(r"# j +y/delta +y\+ +u_mean", x))
        rows = []
        for x in lines[start + 1:]:
            t = x.split()
            if len(t) > 3 and t[0].isdigit():
                rows.append([float(v) for v in t])
            elif rows:
                break
        m = np.array(rows)
        out[name] = ("plane", m[-1, 2], m[:, 2], np.gradient(m[:, 3], m[:, 2]), None)
    for name, num in (("p181", 180), ("p361", 360), ("p550", 550), ("p1000", 1000)):
        a = np.loadtxt(d / f"wall_budget_dns/pipe_el_khoury/pipe_{num}.dat")
        out[name] = ("pipe", a[-1, 1], a[:, 1], -a[:, 6], None)
    for name, num in (("pl252", "0670"), ("pl359", "1000")):
        f = d / f"bl_dns/vel_{num}_dns.prof"
        a = np.loadtxt(f, comments="%")
        re_tau = float(re.search(r"Re_\{\\tau\}\s*=\s*([\d.]+)", f.read_text()).group(1))
        s = np.gradient(a[:, 2], a[:, 1])
        out[name] = ("plate", re_tau, a[:, 1], s, s + np.abs(a[:, 6]))
    return out


def stress_split(length, tau):
    """S + l^2 S^2 = tau."""
    return 2 * tau / (1 + np.sqrt(1 + 4 * length**2 * tau))


class Ode:
    """(y d/dy)^2 Phi - 16 Phi = -16 Q on a long grid in ln y, decaying at both ends."""

    def __init__(self):
        n, h = len(Z), STEP
        m = sp.diags([np.full(n - 1, 1 / h**2), np.full(n, -2 / h**2 - 16), np.full(n - 1, 1 / h**2)], [-1, 0, 1]).tolil()
        m[0, 0] = m[-1, -1] = -2 / h**2 - 16 + np.exp(-4 * h) / h**2
        self.lu = sl.splu(m.tocsc())

    def __call__(self, q):
        return self.lu.solve(-16 * q)


def phi_integral(y_at, q):
    """the same Phi from the integral: 2 int Q min(r, 1/r)^4 dln y', r = y/y'."""
    r = y_at[:, None] / Y[None, :]
    return 2 * STEP * (np.minimum(r, 1 / r) ** 4) @ q


def solve(geom, edge, tau, const_a, weight):
    u_s = np.sqrt(tau.max())
    l0 = KAPPA * Y * (1 - np.exp(-Y * u_s / const_a))
    phi = Ode()
    s0 = stress_split(l0, 1.0)
    f0 = phi(KAPPA * Y * (1 - s0) * s0)
    s = stress_split(l0, tau) * (tau > 0)
    mirror = (Y > edge) & (Y < 2 * edge)
    for _ in range(20000):
        load = KAPPA * Y * (tau - s) * s / u_s
        if geom == "plane":
            load = np.where(mirror, np.interp(2 * edge - Y, Y, load, left=0), np.where(Y <= edge, load, 0))
        elif geom == "pipe":
            load = np.where(Y <= edge, load * (1 - weight * Y / edge), 0)
        else:
            load = np.where(Y <= edge, load, 0)
        ratio = phi(load) / (u_s**2 * f0)
        new = stress_split(l0 * np.maximum(ratio, 0), tau) * (tau > 0)
        err = np.max(np.abs(new - s))
        s = 0.5 * (s + new)
        if err < 1e-7:
            break
    return s, load, err


def run(guard, case, const_a, weight=1.0):
    geom, re_tau, y_d, s_d, tau_d = case
    if geom == "plate":
        edge = 1.6 * re_tau
        tau = np.where(Y <= edge, np.clip(np.interp(Y, y_d, tau_d, right=0), 0, None), 0)
    else:
        edge = re_tau
        tau = np.where(Y <= edge, 1 - Y / edge, 0)
    u_dns = cumint(y_d, s_d)
    if geom == "pipe":
        given = {"Re_b": float(2 * re_tau * np.trapezoid(u_dns * (re_tau - y_d), y_d) * 2 / re_tau**2)}
        problem = "pipe"
    else:
        given, problem = {"Re_tau": float(re_tau)}, "plane"
    with guard.solve(problem, **given) as g:
        s, load, err = solve(geom, edge, tau, const_a, weight)
        m = Y <= edge
        u = cumint(Y[m], s[m])
        if geom == "pipe":
            ub = np.trapezoid(u * (edge - Y[m]), Y[m]) * 2 / edge**2
            g.result(Re_b=float(2 * ub * re_tau), Re_tau=float(re_tau))
        else:
            ub = np.trapezoid(u, Y[m]) / edge if geom == "plane" else np.interp(re_tau, Y[m], u)
            g.result(Re_tau=float(re_tau), Re_b=float(ub * re_tau))
    if geom == "pipe":
        ub_dns = np.trapezoid(u_dns * (re_tau - y_d), y_d) * 2 / re_tau**2
    elif geom == "plane":
        ub_dns = np.trapezoid(u_dns, y_d) / y_d[-1]
    else:
        ub_dns = np.interp(re_tau, y_d, u_dns)
    return {"s": s, "load": load, "err": err, "ub": ub, "ub_dns": ub_dns}


def main():
    data = cases()
    guard = RowGuard("lent_from_above card script")
    # secant for A on the friction of the channel at 5186, started close so that no search point strays near a row
    a0, a1 = 23.5, 24.2
    f0, f1 = (run(guard, data["c5186"], a)["ub"] - run(guard, data["c5186"], a)["ub_dns"] for a in (a0, a1))
    while abs(f1) > 1e-3:
        a0, a1, f0 = a1, a1 - f1 * (a1 - a0) / (f1 - f0), f1
        r = run(guard, data["c5186"], a1)
        f1 = r["ub"] - r["ub_dns"]
    print(f"A = {a1:.2f}")
    ref = run(guard, data["c5186"], a1)
    rc = data["c5186"]
    check = phi_integral(YB, ref["load"])
    print(f"Phi by integral against Phi by differential equation, largest relative difference: "
          f"{np.max(np.abs(check / np.interp(YB, Y, Ode()(ref['load'])) - 1)):.1e}")
    for name, case in data.items():
        for weight in ([1.0, 0.0] if case[0] == "pipe" else [1.0]):
            o = run(guard, case, a1, weight)
            got = np.mean(np.log(np.interp(YB, Y, o["s"]) / np.interp(YB, Y, ref["s"])))
            sim = np.mean(np.log(np.interp(YB, case[2], case[3]) / np.interp(YB, rc[2], rc[3])))
            tag = "" if weight else " (no area weight)"
            print(f"{name}{tag}: rise of S+ {got:+.3f}, simulation {sim:+.3f}; bulk or edge speed {100 * (o['ub'] / o['ub_dns'] - 1):+.1f}%; residual {o['err']:.0e}")
    guard.close()


if __name__ == "__main__":
    main()
