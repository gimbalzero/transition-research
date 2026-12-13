"""fpB4: foot of a height-localised eddy in the measured mean shear of the channel at Re_tau = 5200 (Orr-Sommerfeld
and Squire operator with the hand-over as damping), as frozen in LOOPB4_FREEZE.md (98d5768).

Owner sandbox, line B, 2026-12-13. Screen-grade, NOT blind. Exits non-zero unless both scored parts pass.
The collocation scheme follows fp2_linear_operator.py (Trefethen's programs); it is re-coded because fp2 runs on import.
"""
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_continuous_lyapunov, eig

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "..", "data")
S_UNIF, LAM = 0.32, 0.228
DAMP = (S_UNIF + LAM) / 2
MEAS_SU, MEAS_SW = -0.907, -0.422


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.r_[2.0, np.ones(N - 1), 2.0] * (-1.0) ** np.arange(N + 1)
    dX = x[:, None] - x[None, :]
    D = np.outer(c, 1.0 / c) / (dX + np.eye(N + 1))
    return D - np.diag(D.sum(axis=1)), x


class Grid:
    def __init__(self, N):
        self.N = N
        self.D, self.x = cheb(N)
        D, x = self.D, self.x
        self.yi = x[1:N]
        self.D1 = D[1:N, 1:N]
        self.D2 = (D @ D)[1:N, 1:N]
        S = np.diag(np.r_[0.0, 1.0 / (1 - self.yi**2), 0.0])
        self.D4 = ((np.diag(1 - x**2) @ np.linalg.matrix_power(D, 4) - 8 * np.diag(x) @ np.linalg.matrix_power(D, 3)
                    - 12 * D @ D) @ S)[1:N, 1:N]


def operator(g, Re, kx, kz, U, Up, Upp, d, dp):
    n = g.N - 1
    I = np.eye(n)
    k2 = kx**2 + kz**2
    M = g.D2 - k2 * I
    Minv = np.linalg.inv(M)
    damp_v = np.diag(d) @ g.D2 + np.diag(dp) @ g.D1 - k2 * np.diag(d)
    Los = Minv @ ((g.D4 - 2 * k2 * g.D2 + k2**2 * I) / Re - 1j * kx * np.diag(U) @ M + 1j * kx * np.diag(Upp) - damp_v)
    Lsq = -1j * kx * np.diag(U) + M / Re - np.diag(d)
    L = np.block([[Los, np.zeros((n, n))], [-1j * kz * np.diag(Up), Lsq]])
    Cu = np.hstack([1j * kx * g.D1, -1j * kz * I]) / k2
    Cv = np.hstack([I, np.zeros((n, n))])
    Cw = np.hstack([1j * kz * g.D1, 1j * kx * I]) / k2
    return L, Minv, (Cu, Cv, Cw), Los


def response(args):
    """Steady one-point stresses (uu, vv, ww, -uv) at the interior points for one birth direction, both polarisations."""
    N, Re, k, yh, w, prof = args
    g = Grid(N)
    U, Up, Upp, d, dp = prof(g.yi)
    kx, ky, kz = k
    k2 = kx**2 + kz**2
    L, Minv, (Cu, Cv, Cw), _ = operator(g, Re, kx, kz, U, Up, Upp, d, dp)
    env = np.exp(-(g.x - yh) ** 2 / (2 * w**2)) * np.exp(1j * ky * (g.x - yh))        # on the full grid, walls included
    e1 = np.cross(k, [0.0, 1.0, 0.0]); e1 /= np.linalg.norm(e1)
    e2 = np.cross(k, e1); e2 /= np.linalg.norm(e2)
    cols = []
    for a in (e1, e2):
        fu, fv, fw = a[0] * env, a[1] * env, a[2] * env
        dv = (g.D @ (1j * kx * fu + 1j * kz * fw))[1:N]
        cols.append(np.r_[Minv @ (-k2 * fv[1:N] - dv), 1j * kz * fu[1:N] - 1j * kx * fw[1:N]])
    B = np.stack(cols, 1) / np.sqrt(2)
    X = solve_continuous_lyapunov(L, -B @ B.conj().T)
    XU, XV, XW = Cu @ X, Cv @ X, Cw @ X
    uu = np.real(np.einsum("ij,ij->i", XU, Cu.conj()))
    vv = np.real(np.einsum("ij,ij->i", XV, Cv.conj()))
    ww = np.real(np.einsum("ij,ij->i", XW, Cw.conj()))
    uv = -np.real(np.einsum("ij,ij->i", XU, Cv.conj()))
    return np.stack([uu, vv, ww, uv], 1)


def directions(ntheta, nphi, k0):
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    out = []
    for m, wm in zip(mu, wmu):
        st = np.sqrt(1 - m * m)
        for p in phi:
            out.append((k0 * np.array([st * np.cos(p), m, st * np.sin(p)]), wm / (2 * nphi)))
    return out


class ChannelProfile:
    """Measured mean of the Lee-Moser channel at Re_tau = 5200, in units of u_tau and delta, symmetric."""

    def __init__(self):
        m = np.array([[float(t) for t in ln.split()] for ln in open(os.path.join(
            DATA, "wall_budget_dns", "channel_lee_moser", "LM_Channel_5200_mean_prof.dat")) if ln.strip() and not ln.lstrip().startswith("%")])
        self.ret = m[-1, 1] / m[-1, 0]
        self.sU = CubicSpline(m[:, 0], m[:, 2])
        self.sUp = CubicSpline(m[:, 0], m[:, 3] * self.ret)

    def __call__(self, y):
        xi = 1 - np.abs(y)
        sg = -np.sign(y) + (y == 0)
        Up = self.sUp(xi)
        Upp = self.sUp(xi, 1)
        return self.sU(xi), sg * Up, Upp, DAMP * np.abs(Up), DAMP * sg * Upp * np.sign(Up)


class CouetteProfile:
    def __call__(self, y):
        return y.copy(), np.ones_like(y), np.zeros_like(y), np.full_like(y, DAMP), np.zeros_like(y)


def summed(ex, N, Re, k0, yh, w, prof, nt, nph):
    dirs = directions(nt, nph, k0)
    res = list(ex.map(response, [(N, Re, k, yh, w, prof) for k, _ in dirs], chunksize=4))
    return sum(wt * r for (_, wt), r in zip(dirs, res))


def foot(ex, prof, N, nt, nph, cstar, yh_d, w_frac):
    """rho(y) for an eddy with home yh_d (in delta, from the lower wall); window means and Z."""
    g = Grid(N)
    rho = summed(ex, N, prof.ret, cstar / yh_d, -1 + yh_d, w_frac * yh_d, prof, nt, nph)
    xi = 1 + g.yi                                         # distance from the lower wall
    o = np.argsort(xi)
    xi, rho = xi[o], rho[o]
    lw = np.linspace(np.log(0.042), np.log(0.15), 200)
    win = np.array([np.interp(lw, np.log(xi), rho[:, j]) for j in range(4)]).mean(1)
    low = xi <= 1.0
    Z = float(np.sum(0.5 * (rho[low, 3][1:] + rho[low, 3][:-1]) * np.diff(np.log(xi[low]))))
    return win, Z, xi, rho


if __name__ == "__main__":
    ok = True
    g = Grid(128)
    y = g.yi
    lam = eig(operator(g, 1.0e4, 1.0, 0.0, 1 - y**2, -2 * y, -2 * np.ones_like(y), 0 * y, 0 * y)[3], right=False)
    c = 1j * lam[np.argmax(lam.real)]
    s1 = abs(c - (0.23752649 + 0.00373967j)) < 1e-6
    ok &= bool(s1)
    print(f"S1 Orszag eigenvalue: c = {c.real:.8f} + {c.imag:.8f}i (0.23752649 + 0.00373967i): {'PASS' if s1 else 'FAIL'}")
    with ProcessPoolExecutor(4) as ex:
        gc = Grid(200)
        R = summed(ex, 200, 2.0e5, 12.0, 0.0, 3.0 / 12.0, CouetteProfile(), 10, 12)
        wq = np.abs(np.gradient(gc.yi))
        tot = (R * wq[:, None]).sum(0)
        rat = tot / tot[:3].sum()
        ref = np.array([0.520, 0.156, 0.324, 0.114])
        s2 = bool(np.all(np.isfinite(rat)) and np.max(np.abs(rat / ref - 1)) < 0.08)
        ok &= s2
        print("S2 wall-free limit (Couette, packet far from the walls): " + ", ".join(f"{v:.3f}" for v in rat)
              + f" (LOOP2: 0.520, 0.156, 0.324, 0.114; worst {np.max(np.abs(rat/ref-1)):.1%}, limit 8%): {'PASS' if s2 else 'FAIL'}")
        prof = ChannelProfile()
        print(f"mean profile: Re_tau = {prof.ret:.0f}; damping d = {DAMP} |dU/dy|")
        win, Z, xi, rho = foot(ex, prof, 200, 10, 12, 1.648, 0.5, 0.5)
        winf, Zf, _, _ = foot(ex, prof, 300, 14, 16, 1.648, 0.5, 0.5)
        ratio, ratiof = win[2] / win[0], winf[2] / winf[0]
        s3 = abs(ratiof / ratio - 1) < 0.02
        ok &= bool(s3)
        print(f"S3 refinement: ratio {ratio:.4f} (refined {ratiof:.4f}), change {abs(ratiof/ratio-1):.1e}: {'PASS' if s3 else 'FAIL'}; "
              f"slopes uu {-win[0]/Z:.3f} (refined {-winf[0]/Zf:.3f}), ww {-win[2]/Z:.3f} (refined {-winf[2]/Zf:.3f})")
        print("rho(y) of the scored eddy, normalised by Z (diagnostic):  y/delta    uu      vv      ww     -uv")
        for t in (0.002, 0.005, 0.01, 0.02, 0.042, 0.07, 0.1, 0.15, 0.25, 0.4, 0.5, 0.7, 1.0):
            print(f"   {t:8.3f}  " + "  ".join(f"{np.interp(t, xi, rho[:, j])/Z:7.3f}" for j in range(4)))
        meas_ratio = MEAS_SW / MEAS_SU
        ea = ratio / meas_ratio - 1
        su, sw = -win[0] / Z, -win[2] / Z
        pa = bool(ok and abs(ea) <= 0.30)
        pb = bool(ok and Z > 0 and abs(su / MEAS_SU - 1) <= 0.40 and abs(sw / MEAS_SW - 1) <= 0.40)
        print(f"B4-a slope ratio ww/uu: model {ratio:.3f}, measured {meas_ratio:.3f}, error {ea:+.0%} (limit 30%)")
        print(f"B4-b slopes: uu {su:.3f} against {MEAS_SU} ({su/MEAS_SU-1:+.0%}), ww {sw:.3f} against {MEAS_SW} ({sw/MEAS_SW-1:+.0%}) (limit 40%); Z = {Z:.3e}")
        print("reported, not scored:")
        for tag, cs, yh, wf in (("y_h = 0.3 delta", 1.648, 0.3, 0.5), ("w = y_h/4", 1.648, 0.5, 0.25), ("c* = 3", 3.0, 0.5, 0.5)):
            v, z, _, _ = foot(ex, prof, 200, 10, 12, cs, yh, wf)
            print(f"   {tag}: ratio {v[2]/v[0]:.3f}, slopes uu {-v[0]/z:.3f}, ww {-v[2]/z:.3f}")
    print("VERDICT B4-a (slope ratio): " + ("PASS" if pa else "FAIL"))
    print("VERDICT B4-b (slopes): " + ("PASS" if pb else "FAIL"))
    sys.exit(0 if (pa and pb) else 1)
