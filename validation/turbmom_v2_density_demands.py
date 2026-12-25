"""Exploration, screen-grade, paper only, no supersonic data: energy against blindness to uniform motion when density varies.
Page with argument and marks, pushed before this file: reports/turbmom_ops/pieces/heat/both_demands.md.
(1) identities of carrying in a periodic field;  (2, 3) size of the energy that the plain-velocity form makes, from low-speed channel budgets (Hoyas & Jimenez) and an estimated mean density."""
import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402

DATA = Path(__file__).resolve().parent.parent / "data" / "channel_dns"


def identities(n=48):
    """2-D slice with three velocity components, spectral, products kept free of folding by few modes"""
    rng = np.random.default_rng(3)
    x = 2 * np.pi * np.arange(n) / n
    X, Y = np.meshgrid(x, x, indexing="ij")
    k = np.fft.fftfreq(n, 1 / n)
    d = lambda f, ax: np.fft.ifft2(np.fft.fft2(f) * 1j * (k[:, None] if ax == 0 else k[None, :])).real
    wave = lambda m: sum(rng.normal() * np.cos(a * X + b * Y + rng.uniform(0, 6)) for a in range(-m, m + 1) for b in range(0, m + 1) if a or b)
    psi, w = wave(3), wave(3)
    u = np.array([d(psi, 1), -d(psi, 0), w])
    rm = 1 + 0.4 * np.cos(Y) + 0.1 * np.sin(2 * Y)
    r = rm + 0.02 * wave(2)                                                                # mean + fluctuation, any size
    adv = lambda a, f: a[0] * d(f, 0) + a[1] * d(f, 1)
    I = lambda f: f.mean()
    e = (u ** 2).sum(0) / 2
    du = np.array([-adv(u, c) for c in u]); dr = -adv(u, r)
    made = I(rm * (u * du).sum(0))
    D = I(d(rm, 1) * u[1] * e)
    S3 = I(dr * e + (r - rm) * (u * du).sum(0))
    a0 = np.array([0.7, 0, -1.3])[:, None, None] * np.ones_like(u)
    shift = np.array([-adv(u, c) for c in u + a0]) - du                                    # swirls acting on a uniform motion, plain velocity
    s = np.sqrt(rm)
    half = np.array([-adv(u, s * c) for c in a0])                                          # the same with rho_mean^(1/2) times velocity
    push = np.array([-s * u[1] * d(np.log(rm), 1) / 2 * c for c in a0])
    return abs(made / D - 1), abs((made + S3) / D), np.abs(shift).max(), np.abs(half - push).max(), np.sqrt((half ** 2).mean() / np.mean(np.array([s * d(c, 0) for c in u]) ** 2) / (a0[:, 0, 0] ** 2).sum())


def size(Re, Mb):
    b = np.loadtxt(DATA / ("hoyas_jimenez_Re%s.bal.kbal" % Re), comments="%")
    p = np.loadtxt(DATA / ("hoyas_jimenez_Re%s.prof" % Re), comments="%")
    y, yp, P, T = b[:, 0], b[:, 1], b[:, 3], b[:, 9]
    U = np.interp(y, p[:, 0], p[:, 2])
    seg = lambda f, x: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))])
    F = seg(U, y); Ub = F[-1] / y[-1]
    Um = np.where(y < y[-1] * (1 - 1e-9), (F[-1] - F) / np.maximum(y[-1] - y, 1e-30), U[-1])
    h = 1 + 0.4 * Mb ** 2 * seg(Um - U, U) / Ub ** 2                                       # enthalpy over its wall value; rho = 1/h
    lr = -np.log(h)
    g = np.gradient(lr, yp)
    v = np.sqrt(h)                                                                         # local velocity scale over its wall value
    prod = np.trapezoid(v * P, yp)
    dens = v * T * g
    far = yp > 5
    return h[-1], np.trapezoid(dens, yp) / prod, np.trapezoid(np.abs(dens), yp) / prod, np.abs(dens / np.maximum(v * P, 1e-12))[far & (P > 1e-4)].max(), \
        yp[far][np.argmax(np.abs(yp * g / 2)[far])], np.abs(yp * g / 2)[far].max()


if __name__ == "__main__":
    a, b, c, e, f = identities()
    print("(1) energy made by carrying = D: %.0e; gas's third-order part loses it: %.0e; uniform motion, plain velocity: %.0e; push in the other form as stated: %.0e:" % (a, b, c, e), "holds" if max(a, b, c, e) < 1e-10 else "FAILS")
    print("    that push over the true carrying, this field: %.2f" % f)
    worst = {1.5: 0, 3.0: 0}
    for Mb in (1.5, 3.0):
        for Re in sorted((q.name.split("Re")[1].split(".")[0] for q in DATA.glob("*.kbal")), key=int):
            hc, net, tot, loc, yy, psh = size(Re, Mb)
            worst[Mb] = max(worst[Mb], abs(net))
            print("Mach %.1f Re_tau %4s: centre enthalpy / wall %.2f   D / production %+.2f%%, without cancelling %.2f%%, largest local ratio %.0f%%   push of uniform motion, largest %.3f at y+ %.0f" % (Mb, Re, hc, 100 * net, 100 * tot, 100 * loc, psh, yy))
    for Mb, lim in ((1.5, 1.0), (3.0, 2.3)):
        print("(2) Mach %.1f: |D| / production up to %.2f%%, limit %.1f%%:" % (Mb, 100 * worst[Mb], lim), "holds" if 100 * worst[Mb] < lim else "FAILS")
