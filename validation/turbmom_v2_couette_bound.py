"""Estimate behind reports/turbmom_ops/ideas/v2_couette_bound.md. Streamwise-constant rolls, the same in channel and Couette flow; how much stress can they lift?
Units: half gap h, friction velocity. Exact for k_x = 0: v and w don't contain the mean flow; (d_t - div nu grad) u = -v U'. The measured gradient U' of each flow is used; no friction is computed or printed."""
import os

import numpy as np

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


def read(p):
    R = []
    for ln in open(os.path.join(DATA, p), errors="replace"):
        try:
            R.append([float(x) for x in ln.split()])
        except ValueError:
            pass
    n = max({len(r) for r in R}, key=[len(r) for r in R].count)
    return np.array([r for r in R if len(r) == n and n])


def rms(p, uv):
    a = read(p)
    return dict(y=a[:, 0], U=a[:, 2], uu=a[:, 3]**2, vv=a[:, 4]**2, ww=a[:, 5]**2, uv=abs(a[:, uv]))


def lm():
    d = "couette_dns_lee_moser2018/LM_Couette_R0500_100PI_"
    a, m = read(d + "vel_fluc_prof.txt"), read(d + "mean_prof.txt")
    return dict(y=a[:, 0], U=np.interp(a[:, 0], m[:, 0], m[:, 2]), uu=a[:, 2], vv=a[:, 3], ww=a[:, 4], uv=abs(a[:, 5]))


PAIRS = [("Couette 501, channel 550", lm(), rms("channel_dns/hoyas_jimenez_Re550.prof", 10)),
         ("Couette 986, channel 950", rms("couette_dns/coue986.dat", 6), rms("channel_dns/hoyas_jimenez_Re950.prof", 10)),
         ("Couette 1976, channel 2000", rms("couette_dns/Cou2000.16pi.avg.txt", 6), rms("channel_dns/hoyas_jimenez_Re2000.prof", 10))]
at = lambda d, q, y: float(np.interp(y, d["y"], d[q]))
print("1. Couette minus channel at equal y/h, and the ww that equal local shear stress can't explain: ww_C - ww_P (uv_C/uv_P)")
for name, c, p in PAIRS:
    print("   " + name)
    for y in (0.1, 0.2, 0.3, 0.5, 0.95):
        d = {q: at(c, q, y) - at(p, q, y) for q in ("uu", "vv", "ww")}
        r = at(c, "uv", y) / at(p, "uv", y)
        ex = f"; left over ww {at(c, 'ww', y) - r * at(p, 'ww', y):+.2f}, vv {at(c, 'vv', y) - r * at(p, 'vv', y):+.2f}" if y <= 0.3 else ""
        print(f"      y/h {y:.2f}: uu {d['uu']:+.2f} vv {d['vv']:+.2f} ww {d['ww']:+.2f}; uu's share of the extra energy {d['uu'] / sum(d.values()):.0%}{ex}")


def lift(kz, nu, S, v, n):
    """Steady streak of the roll v(y) cos(kz z): (nu u')' - nu kz^2 u = v S, u = 0 on both walls. Finite volumes on 0..2, points clustered at the walls."""
    y = 1 - np.cos(np.pi * np.arange(n + 1) / n)
    f = nu((y[1:] + y[:-1]) / 2) / np.diff(y)
    w = (y[2:] - y[:-2]) / 2
    A = np.zeros((n + 1, n + 1))
    i = np.arange(1, n)
    A[i, i - 1], A[i, i + 1] = f[:-1] / w, f[1:] / w
    A[i, i] = -(f[:-1] + f[1:]) / w - nu(y[1:-1]) * kz**2
    A[0, 0] = A[n, n] = 1
    b = v(y) * S(y)
    b[0] = b[n] = 0
    return y, np.linalg.solve(A, b)


name, c, p = PAIRS[2]
fold = lambda y: np.minimum(y, 2 - y)
grid = np.linspace(0.01, 0.97, 200)


def smooth_gradient(d):
    """dU/dy from a fit of U against ln y (order 6) for y/h above 0.02."""
    m = (d["y"] > 0.02) & (d["y"] < 0.985)
    q = np.polyfit(np.log(d["y"][m]), d["U"][m], 6)
    return lambda y: np.polyval(np.polyder(q), np.log(np.maximum(y, 0.02))) / np.maximum(y, 0.02)


gc, gp = smooth_gradient(c), smooth_gradient(p)
nu0 = lambda y, f=1.0: f * np.interp(fold(y), np.append(0, grid[grid <= 0.7]), np.append(1e-3, np.interp(grid[grid <= 0.7], p["y"], p["uv"]) / gp(grid[grid <= 0.7])))
Sc = lambda y: gc(np.minimum(fold(y), 0.95))
Sp = lambda y: np.where(y < 1, 1, -1) * gp(np.minimum(fold(y), 0.95)) * np.clip((1 - fold(y)) / 0.05, 0, 1)
print(f"\n2. Lift-up by prescribed, everlasting rolls (the longest-lived give the most stress per v^2). Channel's eddy viscosity in both flows: {nu0(np.array([0.5]))[0]:.3f} at y/h 0.5, {nu0(np.array([1.0]))[0]:.3f} in the core")
print(f"   Couette's measured gradient in the core {Sc(np.array([1.0]))[0]:.2f}: that viscosity carries {nu0(np.array([1.0]))[0] * Sc(np.array([1.0]))[0]:.2f} of the stress, so rolls must carry the rest if it is the same in both flows")
SHAPES = {"one roll over the full gap": lambda y: np.sin(np.pi * y / 2)}
DER = {"one roll over the full gap": lambda y: np.pi / 2 * np.cos(np.pi * y / 2)}
H = {"one roll over the full gap": 1.0}
vc, wx = {y: at(p, "vv", y) for y in (0.5, 0.95)}, at(c, "ww", 0.1) - at(c, "uv", 0.1) / at(p, "uv", 0.1) * at(p, "ww", 0.1)
print("   v2: roll v^2 (mean over z) at its own middle height that lifts the missing stress there; as a share of the channel's vv; streak uu that comes with it; stress the same rolls lift in the channel at y/h 0.5 (total 0.5); their ww at y/h 0.1")
worst = 0
for shape, v in SHAPES.items():
    ym = H[shape]
    for f in (1.0, 2.0):
        for lam in (2.0, 3.0, 4.5, 6.0):
            kz, nu = 2 * np.pi / lam, (lambda y, f=f: nu0(y, f))
            r = {}
            for n in (400, 800):
                y, uc = lift(kz, nu, Sc, v, n)
                _, up = lift(kz, nu, Sp, v, n)
                r[n] = np.array([-np.interp(ym, y, uc), np.interp(ym, y, uc)**2, -np.interp(0.5, y, up) * v(0.5)])       # per v amplitude 1 at ym
            tau, uu, tp = r[800] / 2                                                                    # z mean of cos^2
            worst = max(worst, abs(r[800] / r[400] - 1).max())
            miss = 1 - f * nu0(np.array([ym]))[0] * Sc(np.array([ym]))[0]
            a2 = miss / tau
            v2 = a2 / 2
            print(f"   {shape}, spacing {lam:.1f} h, viscosity x{f:.0f}: missing {miss:.2f}; v2 {v2:.3f} = {v2 / vc[0.5 if ym < 1 else 0.95]:.0%} of vv; uu {a2 * uu:.1f}; channel stress {a2 * tp:+.2f}; ww {a2 * (DER[shape](0.1) / kz)**2 / 2:.2f} (left over: {wx:.2f})")
print(f"   largest change between 400 and 800 points {worst:.1e}")
print("   Without any lift-up model (Cauchy-Schwarz): v^2 of the rolls >= stress^2 / uu, with all of Couette's uu given to them: " + "; ".join(
    f"viscosity x{f:.0f}: {(1 - f * nu0(np.array([1.0]))[0] * Sc(np.array([1.0]))[0])**2 / at(c, 'uu', 0.95):.3f} = {(1 - f * nu0(np.array([1.0]))[0] * Sc(np.array([1.0]))[0])**2 / at(c, 'uu', 0.95) / vc[0.95]:.0%} of the channel's vv in the core" for f in (1.0, 2.0)))
print("\n3. The published elliptic model misses 5.1% of the friction coefficient at Re_tau 700: 2.6% of the centre velocity, about 0.5 u_tau.")
print("   Extra stress over y/h from y1 to 1, gradient 1/(0.4 y): " + ", ".join(f"y1 {a}: {0.53 * 0.4 / np.log(1 / a):.2f}" for a in (0.05, 0.1, 0.2, 0.3)) + " of the wall stress")
