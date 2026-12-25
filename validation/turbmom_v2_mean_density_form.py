"""Exploration, screen-grade, paper only, no supersonic data: velocity with the mean density as weight and div(rho_mean u) = 0.
Page with derivation and marks, pushed before this file: reports/turbmom_ops/pieces/heat/mean_density_form.md."""
import os
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_density_demands import DATA  # noqa: E402
from turbmom_v2_sound_error import directions  # noqa: E402


def identities(n=96):
    """2-D slice, three velocity components, spectral"""
    rng = np.random.default_rng(5)
    x = 2 * np.pi * np.arange(n) / n
    X, Y = np.meshgrid(x, x, indexing="ij")
    k = np.fft.fftfreq(n, 1 / n)
    d = lambda f, ax: np.fft.ifft2(np.fft.fft2(f) * 1j * (k[:, None] if ax == 0 else k[None, :])).real
    wave = lambda m: sum(rng.normal() * np.cos(a * X + b * Y + rng.uniform(0, 6)) for a in range(-m, m + 1) for b in range(0, m + 1) if a or b)
    r = np.exp(0.5 * np.cos(Y) + 0.15 * np.sin(2 * Y))
    psi, th, phi = wave(3), wave(3), wave(3)
    u = np.array([d(psi, 1), -d(psi, 0), wave(3)]) / r
    adv = lambda a, f: a[0] * d(f, 0) + a[1] * d(f, 1)
    rel = lambda f: abs(f.mean()) / np.abs(f).mean()
    one = np.ones_like(X)
    a0 = [0.7 * one, 0 * one, -1.3 * one]
    acc = [adv(u, c) for c in u]
    drift = np.abs([adv(u, c + a) - b for c, a, b in zip(u, a0, acc)]).max() / np.abs(acc).max()      # swirls acting on a uniform motion
    f = [r * adv(a0, c) for c in u]
    C = d(f[0], 0) + d(f[1], 1)                                                            # source of C[a0] u
    return dict(energy=rel(r * sum(c * b for c, b in zip(u, acc))), heat=rel(r * th * adv(u, th)), momentum=max(rel(r * b) for b in acc),
                pressure=rel(r * (u[0] * d(phi, 0) + u[1] * d(phi, 1))), uniform=drift, fading=np.abs(C).max() / np.abs(d(f[0], 0)).max())


def linear(s, form, times=(1, 2, 3, 4), n=24, na=48, N=200):
    """w = rho^(1/2) u, |k0| = 1, shear 1, rho = exp(-s y); round start in w.  Returns sums and wave-by-wave (-uv, energy)"""
    k0, wt = directions(n, na)
    e = np.array([0, 1.0, 0])

    def K(t):
        k = k0.copy(); k[:, 1] -= k[:, 0] * t
        gas = 1j * k + s / 2 * e, 1j * k - s / 2 * e                                       # condition, pressure force
        return gas[::-1] if form else gas
    c, _ = K(0)
    X = np.eye(3) - c.conj()[:, :, None] * c[:, None, :] / (np.abs(c) ** 2).sum(1)[:, None, None]
    X = X.astype(complex)

    def f(t, X):
        c, g = K(t)
        D = 2j * (k0[:, 0] / (c * g).sum(1))[:, None, None] * g[:, :, None] * X[:, 1:2]
        D[:, 0] -= X[:, 1]
        return D
    out, t, dt = [], 0.0, 1 / N
    for T in times:
        while t < T - dt / 2:
            a = f(t, X); b = f(t + dt / 2, X + dt / 2 * a); q = f(t + dt / 2, X + dt / 2 * b); z = f(t + dt, X + dt * q)
            X = X + dt / 6 * (a + 2 * b + 2 * q + z); t += dt
        one = np.stack([-(X[:, 0] * X[:, 1].conj()).sum(1).real, (np.abs(X) ** 2).sum((1, 2)) / 2])
        off = np.abs(np.einsum("ni,nij->nj", K(t)[0], X)).max()
        out.append((one @ wt, one, off))
    return out, wt


def profile(Re, Mb):
    """mean density as in turbmom_v2_density_demands (heat and momentum carried alike, estimate only)"""
    p = np.loadtxt(DATA / ("hoyas_jimenez_Re%s.prof" % Re), comments="%")
    y, yp, U, uu = p[:, 0], p[:, 1], p[:, 2], p[:, 3] ** 2
    seg = lambda f, x: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))])
    F = seg(U, y); Ub = F[-1] / y[-1]
    Um = np.where(y < y[-1] * (1 - 1e-9), (F[-1] - F) / np.maximum(y[-1] - y, 1e-30), U[-1])
    h = 1 + 0.4 * Mb ** 2 * seg(Um - U, U) / Ub ** 2
    lnh = np.log(h)
    swell = np.abs(y * np.gradient(lnh, y))
    slope = 0.4 * Mb ** 2 * (Um - U) / Ub ** 2 / h                                         # d ln H / d U
    drift = slope * uu * h                                                                # <u h>/H with h = (dH/dU) u; <u u> = tau_w/rho x its low-speed value
    return swell[1:].max(), yp[1:][np.argmax(swell[1:])], np.trapezoid(drift, y) / y[-1] / Ub


if __name__ == "__main__":
    I = identities()
    print("(1) relative size of what should vanish: " + ", ".join("%s %.0e" % z for z in I.items()) + ":", "holds" if max(I.values()) < 1e-10 else "FAILS")
    worst = 0
    for s in (0.1, 0.3, 0.6):
        g, wt = linear(s, 0); f, _ = linear(s, 1); o, _ = linear(0, 0)
        for (a, wa, ca), (b, wb, cb), (c, _, _), T in zip(g, f, o, (1, 2, 3, 4)):
            d = np.abs(b / a - 1).max(); worst = max(worst, d, ca, cb)
            if T in (2, 4):
                print("    s/k %.1f St %d: stress gas %.6f form %.6f (constant density %.6f), energy gas %.6f form %.6f   single waves: mean |difference| of stress over mean stress %.0e" % (s, T, a[0], b[0], c[0], a[1], b[1], (np.abs(wa[0] - wb[0]) @ wt) / a[0]))
    print("(2) stress and energy of form and gas equal for a round start, condition kept, worst %.0e:" % worst, "holds" if worst < 1e-8 else "FAILS")
    for Mb in (1.5, 3.0):
        for Re in ("180", "550", "950", "2000"):
            print("(3) Mach %.1f Re_tau %4s: largest swelling y |(ln rho)'| %.2f at y+ %.0f;   <u h>/H averaged over the gap / bulk velocity %.2f%%" % ((Mb, Re) + profile(Re, Mb)[:2] + (100 * profile(Re, Mb)[2],)))
