"""Checks of the plane-channel simulation (src/turbmom/chdns.py) before any production run: laminar flow, two known linear answers, energy
exchange, order in time, energy balance in time, the same start on two grids, and every stress budget at one instant.
Page: reports/turbmom_ops/push/truth-library/plan.md.  About a minute."""
import sys
from pathlib import Path

import numpy as np
import scipy.linalg as sl

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from chdns_stats import IJ, Reader  # noqa: E402
from turbmom.chdns import Channel  # noqa: E402


def say(name, text, ok):
    print(f"{name:2s} {text}  {'PASS' if ok else 'FAIL'}", flush=True)


def below(x, lim):
    return f"below {lim:.0e}" if x < lim else f"{x:.1e} (limit {lim:.0e})"


def laminar():
    Re, T = 10.0, 5.0
    s = Channel(Re, 4, 2, 2, 2, 32)
    for _ in range(500):
        s.step(dt=T / 500)
    k = (np.arange(60) + 0.5) * np.pi
    exact = 0.5 * Re * (1 - s.y**2) - sum(2 * Re * (-1) ** n / q**3 * np.cos(q * s.y) * np.exp(-q * q * T / Re) for n, q in enumerate(k))
    e1 = np.abs(s.mean()[1] - exact).max() / (0.5 * Re)
    for _ in range(500):
        s.step(dt=1.0)
    e2 = np.abs(s.mean()[1] - 0.5 * Re * (1 - s.y**2)).max() / (0.5 * Re)
    say("1", f"laminar: start from rest against the series {below(e1, 1e-5)}; final parabola {below(e2, 1e-10)}", e1 < 1e-5 and e2 < 1e-10)


def linear_operator(s, kx, kz, Re):
    """d/dt (a, b) on U = 1 - y^2, assembled from the textbook equations for v and eta"""
    B, k2 = s.basis, kx**2 + kz**2
    y = s.y[:, None]
    M = lambda f, g: (f * s.w[:, None]).T @ g  # noqa: E731
    U, dU = 1 - y**2, -2 * y
    Lv, Le = k2 * M(B.psi, B.psi) + M(B.dpsi, B.dpsi), M(B.chi, B.chi)
    Av = (-(np.eye(s.nv) + 2 * k2 * M(B.dpsi, B.dpsi) + k2**2 * M(B.psi, B.psi)) / Re
          - 1j * kx * (k2 * M(B.psi, U * B.psi) + M(B.dpsi, U * B.dpsi) - M(B.dpsi, dU * B.psi)))
    Ae = -(np.eye(s.ne) + k2 * Le) / Re - 1j * kx * M(B.chi, U * B.chi)
    C = -1j * kz * M(B.chi, dU * B.psi)                                          # eta = du/dz - dw/dx is fed by -i kz U' v
    return np.block([[np.linalg.solve(Lv, Av), np.zeros((s.nv, s.ne))], [np.linalg.solve(Le, C), np.linalg.solve(Le, Ae)]])


def linear():
    for N, dt in ((48, 0.05), (64, 0.025)):
        Re = 10000.0
        s = Channel(Re, 2 * np.pi, np.pi, 2, 1, N, push=2 / Re, frame=0.3)
        s.set_mean(lambda y: 1 - y**2)
        lam, vec = sl.eig(linear_operator(s, 1.0, 0.0, Re)[: s.nv, : s.nv])
        i = np.argmax(lam.real)
        c = 1j * lam[i]
        s.a[:, 0, 1] = 1e-6 * vec[:, i] / np.abs(vec[:, i]).max()
        a0 = s.a[:, 0, 1].copy()
        for _ in range(round(10 / dt)):
            s.step(dt=dt)
        r = np.vdot(a0, s.a[:, 0, 1]) / np.vdot(a0, a0) * np.exp(-1j * s.offset)
        g = np.log(r) / s.t
        ok = abs(c - (0.23752649 + 0.00373967j)) < 1e-6 * (10 if N == 48 else 1) and abs(g.real / lam[i].real - 1) < 1e-4
        say("2", f"unstable wave, Re 10000, N {N}: growth 1e3 x {1e3 * g.real:.4f} (Orszag 1971: 3.7397), relative error {below(abs(g.real / 0.00373967 - 1), 1e-4)}", ok)
    Re = 1000.0
    s = Channel(Re, 2 * np.pi, np.pi, 1, 1, 48, push=2 / Re, frame=0.3)          # kx = 1, kz = 2: lift-up feeds eta
    s.set_mean(lambda y: 1 - y**2)
    r = np.random.default_rng(3)
    x = np.zeros(s.nv + s.ne, complex)
    x[:6] = 1e-6 * (r.standard_normal(6) + 1j * r.standard_normal(6))
    s.a[:, 1, 1] = x[: s.nv]
    for _ in range(400):
        s.step(dt=0.025)
    z = sl.expm(10 * linear_operator(s, 1.0, 2.0, Re)) @ x * np.exp(1j * s.offset)
    e = np.abs(np.r_[s.a[:, 1, 1], s.b[:, 1, 1]] - z).max() / np.abs(z).max()
    say("3", f"oblique disturbance with lift-up, against the matrix exponential {below(e, 1e-4)}; eta / v coefficients {np.abs(z[s.nv:]).max() / np.abs(z[:s.nv]).max():.1f}", e < 1e-4)


def rough_state():
    """a small box shortly after a violent start: no turbulence statistics, only a full nonlinear field"""
    s = Channel(150, np.pi, np.pi / 2, 15, 15, 64, frame=9.0)
    s.set_mean(lambda y: 15 * (1 - y**8))
    s.add_noise(1.0, 5, kmax=4)
    for _ in range(300):
        s.step(dt=5e-4)
    return s


def copy(s, **kw):
    z = Channel(**{**s.par, **kw}, frame=s.frame)
    for name in ("a", "b"):
        src, dst = getattr(s, name), getattr(z, name)
        l = np.arange(-s.Kz, s.Kz + 1)  # noqa: E741
        dst[np.ix_(range(len(src)), l, range(s.nx))] = src[np.ix_(range(len(src)), l, range(s.nx))]
    z.U[: s.ne], z.W[: s.ne] = s.U, s.W
    return z


def distance(x, y):
    """rms velocity difference over rms velocity, on the waves and polynomials of x"""
    l = np.arange(-x.Kz, x.Kz + 1)  # noqa: E741
    a, b = (c[np.ix_(range(n), l, range(x.nx))] for c, n in ((y.a, x.nv), (y.b, x.ne)))
    d, e = np.zeros_like(x.a), np.zeros_like(x.b)
    ix = np.ix_(range(x.nv), l, range(x.nx)), np.ix_(range(x.ne), l, range(x.nx))
    d[ix[0]], e[ix[1]] = x.a[ix[0]] - a, x.b[ix[1]] - b
    return np.sqrt((x.weight * x.energy_by_wave(d, e)[0]).sum() / (x.weight * x.energy_by_wave()[0]).sum())


def nonlinear():
    s = rough_state()
    s.synth()
    s.cross(s.uh, s.oh, s.H)
    N = [np.zeros_like(s.a), np.zeros_like(s.b)]
    f = s.project(s.H, N)
    w = s.weight / np.where(s.k2 == 0, 1, s.k2)
    parts = [w * (c.conj() * n).real for c, n in zip((s.a, s.b), N)]
    e = abs(sum(p.sum() for p in parts) + s.U @ f[0] + s.W @ f[1]) / sum(np.abs(p).sum() for p in parts)
    say("4", f"swirls on swirls and mean, total work over the size of its parts {below(e, 1e-12)}", e < 1e-12)

    out = []
    for n in (32, 64, 128):
        z = copy(s)
        for _ in range(n):
            z.step(dt=0.064 / n)
        out.append(z)
    d = [distance(out[0], out[1]), distance(out[1], out[2])]
    p = np.log2(d[0] / d[1])
    say("5", f"order in time from steps 0.002, 0.001, 0.0005 over 0.064: {p:.1f} (at least 2)", p > 1.9)

    err = []
    for n in (100, 200, 400):
        z, dt = copy(s), 0.2 / n
        rows = [s.summary()]
        for _ in range(n):
            z.step(dt=dt)
            rows.append(z.summary())
        rate = np.array([r["work"] - r["eps"] - r["eps_mean"] for r in rows])
        loss = np.array([r["eps"] + r["eps_mean"] for r in rows])
        simpson = lambda f: dt / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum())  # noqa: E731
        err.append(abs(rows[-1]["k"] + rows[-1]["Em"] - rows[0]["k"] - rows[0]["Em"] - simpson(rate)) / simpson(loss))
    fall = err[0] / err[1], err[1] / err[2]
    say("6", "energy gained against work minus loss over 0.2, relative to the loss, steps 0.002, 0.001, 0.0005: " + ", ".join(f"{x:.1e}" for x in err)
        + f"; order {np.log2(fall[0]):.1f}, {np.log2(fall[1]):.1f} (at least 2; last error below 1e-4)", min(fall) > 4 and err[2] < 1e-4)

    a, b = copy(s, Kx=23, Kz=23, N=80), copy(s, Kx=31, Kz=31, N=96)
    for z in (a, b):
        for _ in range(40):
            z.step(dt=5e-4)
    e = distance(a, b)
    say("7", f"the same start on 47 x 47 x 80 and 63 x 63 x 96 waves after 0.02: fields differ by {below(e, 1e-2)}", e < 1e-2)
    rd = Reader(b)
    bud = rd.budgets(*rd.fields())
    worst = []
    for k in IJ:
        T = [bud[f"{k}_{x}"] for x in ("prod", "turb", "pdiff", "pstrain", "visc")] + [-bud[f"{k}_loss"]]
        res = sum(T) - bud[f"{k}_rate"]
        worst.append(np.sqrt(b.w @ res**2 / 2) / max(np.sqrt(b.w @ t**2 / 2) for t in T))
    say("8", "budgets of uu, vv, ww, uv at one instant, rms residual over the largest term: " + ", ".join(below(x, 1e-2) for x in worst), max(worst) < 1e-2)


if __name__ == "__main__":
    print("plane-channel simulation, checks before production")
    laminar()
    linear()
    nonlinear()
