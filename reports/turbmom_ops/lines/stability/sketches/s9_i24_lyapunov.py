"""Sketch S9 (screen-grade; frozen text in ../STATE.md, section S9): I24 kill test.

Reynolds stresses as the steady covariance of the linearised Navier-Stokes equations about the measured mean,
with the Cess eddy viscosity in the operator (published channel constants kappa = 0.426, A = 25.4; Couette: the same
form with its half-gap and Re_tau) and spatially white, white-in-time body forcing whose variance is proportional to
the DNS dissipation eps(y). One Lyapunov solve per (kx, kz):  A X + X A^H + B W B^H = 0.

Velocity-vorticity (v, eta) form with variable effective viscosity nu_e (del Alamo & Jimenez 2006, eq. 2.4):
  d/dt Lap v = [-i kx U Lap + i kx U'' + nu_e Lap^2 + 2 nu_e' D Lap + nu_e'' (D^2 + k^2)] v
               - i kx D fx - k^2 fy - i kz D fz
  d/dt eta   = -i kz U' v + [-i kx U + nu_e Lap + nu_e' D] eta + i kz fx - i kx fz
Clamped v via v = (1 - y^2) p (Weideman & Reddy 2000); Dirichlet eta. Units h, u_tau. y in [-1, 1].
Forcing covariance <f_i(y) f_j(y')> = eps(y) delta_ij delta(y - y'), discretised as eps_a / w_a (Clenshaw-Curtis).
The overall forcing amplitude cancels from every ratio reported, so no constant is fitted.

Usage: python3 s9_i24_lyapunov.py CASE VARIANT      (CASE: ch1000 ch5200 cou020 cou100; VARIANT: see VARIANTS)
       python3 s9_i24_lyapunov.py verdict           (reads the per-run .npz files and prints the frozen verdict)
       python3 s9_i24_lyapunov.py selfcheck         (solver checks only; prints no stress ratio)
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import scipy.linalg as sla
from scipy.interpolate import CubicSpline

HERE = Path(__file__).resolve().parent
OUT = Path(__import__("os").environ.get("S9_OUT", str(HERE)))
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_entry_exam_targets as EE  # noqa: E402  (read-only use of the committed E1/E2 loaders)

KAPPA, A_CESS = 0.426, 25.4
KMIN = 0.05                     # outer units (lambda = 125 h)

CASES = {
    "ch1000": dict(loader="channel", name="Lee-Moser channel 1000", flow="channel", Ny=96),
    "ch5200": dict(loader="channel", name="Lee-Moser channel 5200", flow="channel", Ny=160),
    "cou020": dict(loader="couette", name="Lee-Moser Couette 500 020pi", flow="Couette", Ny=96),
    "cou100": dict(loader="couette", name="Lee-Moser Couette 500 100pi", flow="Couette", Ny=96),
}
# Ny factor, points per decade in kx and kz, kmax in wall units (kmax h = kp * Re_tau)
VARIANTS = {
    "base": (1.0, 8, 0.10),
    "y_half": (0.5, 8, 0.10),
    "y_double": (2.0, 8, 0.10),
    "k_sparse": (1.0, 4, 0.10),
    "k_dense": (1.0, 16, 0.10),
    "kmax_half": (1.0, 8, 0.05),
    "kmax_double": (1.0, 8, 0.20),
}


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.hstack([2.0, np.ones(N - 1), 2.0]) * (-1.0) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T
    D = np.outer(c, 1.0 / c) / (X - X.T + np.eye(N + 1))
    D -= np.diag(D.sum(axis=1))
    return D, x


def ccw(N):
    th = np.pi * np.arange(N + 1) / N
    w = np.zeros(N + 1)
    v = np.ones(N - 1)
    w[0] = w[N] = 1.0 / (N**2 - 1)
    for k in range(1, N // 2):
        v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k * k - 1)
    v -= np.cos(N * th[1:-1]) / (N**2 - 1)
    w[1:-1] = 2 * v / N
    return w


def dns_case(key):
    c = CASES[key]
    pool = EE.lm_channel(1) if c["loader"] == "channel" else EE.lm_couette(1)
    return next(x for x in pool if x["name"] == c["name"])


def mean_fields(case, flow):
    """Mirror the half-domain DNS U(eta) and eps(eta) to y in [-1, 1]. Returns splines U(y), eps(y) and Re_tau."""
    eta, yp = case["eta"], case["yp"]
    m = eta <= 1.0 + 1e-12
    eta, yp = eta[m], yp[m]
    retau = case["retau"]
    pre = EE.D / ("wall_budget_dns/channel_lee_moser/LM_Channel_" if flow == "channel"
                  else "couette_dns_lee_moser2018/LM_Couette_R0500_")
    if flow == "channel":
        mf = EE.ld(str(pre) + case["name"].split()[-1] + "_mean_prof.dat")
    else:
        box = "020PI" if "020pi" in case["name"] else "100PI"
        mf = EE.ld(str(pre) + f"{box}_mean_prof.txt")
    U = mf[:, 2][m]
    eps = case["eps"][m] * retau            # eps+ -> outer units (h, u_tau)
    y_lo = eta - 1.0
    if flow == "channel":
        y_all = np.concatenate([y_lo, -y_lo[::-1]])
        U_all = np.concatenate([U, U[::-1]])
    else:
        Uc = np.interp(1.0, eta, U) if eta[-1] >= 1.0 else U[-1] + (U[-1] - U[-2]) / (eta[-1] - eta[-2]) * (1 - eta[-1])
        y_all = np.concatenate([y_lo, -y_lo[::-1]])
        U_all = np.concatenate([U - Uc, (Uc - U)[::-1]])
    e_all = np.concatenate([eps, eps[::-1]])
    y_all, idx = np.unique(y_all, return_index=True)
    return CubicSpline(y_all, U_all[idx]), CubicSpline(y_all, e_all[idx]), retau


def cess(y, retau):
    """Total effective viscosity nu_e (outer units), Reynolds & Tiederman (1967) form."""
    a = (KAPPA**2 * retau**2 / 9.0) * (1 - y**2) ** 2 * (1 + 2 * y**2) ** 2 * (1 - np.exp((np.abs(y) - 1) * retau / A_CESS)) ** 2
    return (0.5 * np.sqrt(1 + a) + 0.5) / retau


class Operator:
    def __init__(self, Ny, Usp, Esp, retau):
        D, y = cheb(Ny)
        self.y_full = y
        w = ccw(Ny)
        Dk = [np.linalg.matrix_power(D, k) for k in range(5)]
        ii = slice(1, Ny)
        yi = y[ii]
        self.y = yi
        self.w = w[ii]
        S = np.diag(1.0 / (1 - yi**2))
        g = np.diag(1 - yi**2)
        Y = np.diag(yi)
        P = [Dk[k][ii, ii] @ S for k in range(5)]
        self.V1 = -2 * Y @ P[0] + g @ P[1]
        self.V2 = -2 * P[0] - 4 * Y @ P[1] + g @ P[2]
        self.V3 = -6 * P[1] - 6 * Y @ P[2] + g @ P[3]
        self.V4 = -12 * P[2] - 8 * Y @ P[3] + g @ P[4]
        self.E1 = D[ii, ii]
        self.E2 = (D @ D)[ii, ii]
        nue_full = cess(y, retau)
        self.nu = nue_full[ii]
        self.nu1 = (D @ nue_full)[ii]
        self.nu2 = (D @ D @ nue_full)[ii]
        self.U = Usp(yi)
        self.U1 = Usp(yi, 1)
        self.U2 = Usp(yi, 2)
        self.eps = np.clip(Esp(yi), 0.0, None)
        self.M = Ny - 1

    def matrices(self, kx, kz):
        M = self.M
        I = np.eye(M)
        k2 = kx * kx + kz * kz
        Lap = self.V2 - k2 * I
        Lap2 = self.V4 - 2 * k2 * self.V2 + k2 * k2 * I
        DLap = self.V3 - k2 * self.V1
        nu, nu1, nu2 = (self.nu[:, None], self.nu1[:, None], self.nu2[:, None])
        Los = (-1j * kx * self.U[:, None] * Lap + 1j * kx * np.diag(self.U2) + nu * Lap2 + 2 * nu1 * DLap
               + nu2 * (self.V2 + k2 * I))
        Lsq = -1j * kx * np.diag(self.U) + nu * (self.E2 - k2 * I) + nu1 * self.E1
        Lapinv = np.linalg.inv(Lap)
        A = np.block([[Lapinv @ Los, np.zeros((M, M))], [-1j * kz * np.diag(self.U1), Lsq]])
        Fv = Lapinv @ np.hstack([-1j * kx * self.E1, -k2 * I, -1j * kz * self.E1])
        Fe = np.hstack([1j * kz * I, np.zeros((M, M)), -1j * kx * I])
        B = np.vstack([Fv, Fe])
        Cu = np.hstack([1j * kx * self.V1, -1j * kz * I]) / k2
        Cw = np.hstack([1j * kz * self.V1, 1j * kx * I]) / k2
        Cv = np.hstack([I, np.zeros((M, M))])
        return A, B, Cu, Cv, Cw

    def spectrum(self, kx, kz, check=False):
        A, B, Cu, Cv, Cw = self.matrices(kx, kz)
        Wd = np.tile(self.eps / self.w, 3)
        Q = (B * Wd[None, :]) @ B.conj().T
        X = sla.solve_continuous_lyapunov(A, -Q)
        X = 0.5 * (X + X.conj().T)

        def cov(C1, C2):
            return np.real(np.sum((C1 @ X) * C2.conj(), axis=1))

        out = np.array([cov(Cu, Cu), cov(Cv, Cv), cov(Cw, Cw), cov(Cu, Cv)])
        if not check:
            return out
        lam = np.linalg.eigvals(A)
        res = np.linalg.norm(A @ X + X @ A.conj().T + Q) / np.linalg.norm(Q)
        return out, lam.real.max(), res


def kgrid(retau, per_dec, kp):
    kmax = kp * retau
    n = int(round(per_dec * np.log10(kmax / KMIN))) + 1
    k = np.geomspace(KMIN, kmax, n)
    lk = np.log(k)
    wl = np.zeros(n)                        # trapezoid in ln k, Jacobian k
    wl[1:] += 0.5 * np.diff(lk)
    wl[:-1] += 0.5 * np.diff(lk)
    return k, wl * k


def run(key, variant):
    c = CASES[key]
    fy, per_dec, kp = VARIANTS[variant]
    case = dns_case(key)
    Usp, Esp, retau = mean_fields(case, c["flow"])
    Ny = int(round(c["Ny"] * fy / 2)) * 2
    op = Operator(Ny, Usp, Esp, retau)
    kx, wx = kgrid(retau, per_dec, kp)
    R = np.zeros((4, op.M))
    worst = -np.inf
    for i, a in enumerate(kx):
        for j, b in enumerate(kx):
            s, lmax, _ = op.spectrum(a, b, check=True)
            worst = max(worst, lmax)
            R += 4 * wx[i] * wx[j] * s
    out = OUT / f"s9_{key}_{variant}.npz"
    np.savez(out, y=op.y, R=R, retau=retau, Ny=Ny, nk=len(kx), kmax=kx[-1], worst=worst)
    print(f"{key} {variant}: Ny {Ny}, nk {len(kx)}x{len(kx)}, kmax h {kx[-1]:.1f}, max Re(lambda) over grid {worst:.3e}")


# ------------------------------------------------------------------ verdict (frozen; see STATE.md S9)
def model_on(npz, eta):
    d = np.load(npz)
    y, R = d["y"], d["R"]
    lo = y < 0
    e = 1 + y[lo]
    o = np.argsort(e)
    sp = [CubicSpline(e[o], R[q][lo][o]) for q in range(4)]
    uu, vv, ww, uv = (s(eta) for s in sp)
    k = 0.5 * (uu + vv + ww)
    return dict(k=k, N=uu - vv, vv=vv, tau=-uv)


def verdict():
    ch = {"ch1000": "Lee-Moser channel 1000", "ch5200": "Lee-Moser channel 5200"}
    co = {"cou020": "Lee-Moser Couette 500 020pi", "cou100": "Lee-Moser Couette 500 100pi"}
    flags = []
    for v in VARIANTS:
        bad = [k for k in list(ch) + list(co) if float(np.load(OUT / f"s9_{k}_{v}.npz")["worst"]) >= 0]
        if bad:
            print(f"{v:12s} INVALID: unstable operator in {bad}")
            flags.append("invalid")
            continue
        e1N, e1V = [], []
        for ka, na in ch.items():
            A = EE.point_state(dns_case(ka), *EE.BAND_E1)
            for kb, nb in co.items():
                B = EE.point_state(dns_case(kb), *EE.BAND_E1)
                ii, jj = np.nonzero((np.abs(A["sk"][:, None] / B["sk"][None, :] - 1) < EE.MATCH_SK)
                                    & (np.abs(A["pe"][:, None] - B["pe"][None, :]) < EE.MATCH_PE))
                ma = model_on(OUT / f"s9_{ka}_{v}.npz", A["eta"][ii])
                mb = model_on(OUT / f"s9_{kb}_{v}.npz", B["eta"][jj])
                e1N.append(np.median((mb["N"] / mb["k"]) / (ma["N"] / ma["k"])))
                e1V.append(np.median((mb["vv"] / mb["k"]) / (ma["vv"] / ma["k"])))
        rN, rV = float(np.median(e1N)), float(np.median(e1V))
        bN, bV, mono = [], [], []
        for ka in ch:
            s = EE.point_state(dns_case(ka), *EE.BAND_L)
            m = model_on(OUT / f"s9_{ka}_{v}.npz", s["eta"])
            bN.append(np.median(m["N"] / m["tau"]))
            bV.append(np.median(m["vv"] / m["tau"]))
            m2 = model_on(OUT / f"s9_{ka}_{v}.npz", np.array([0.2, 0.9]))
            nk = m2["N"] / m2["k"]
            mono.append(bool(nk[0] > nk[1]))
        bN, bV = float(np.median(bN)), float(np.median(bV))
        ok = dict(i=1.45 <= rN <= 2.02, ii=0.56 <= rV <= 0.77, blindN=2.56 <= bN <= 3.97,
                  blindV=1.29 <= bV <= 1.49, iii=all(mono))
        dead = (rN < 1.3) or (rV >= 0.8) or (bN > 1.5 * 3.29)
        state = "ALIVE" if all(ok.values()) else ("DEAD" if dead else "FAIL")
        flags.append(state)
        print(f"{v:12s} E1 N/k ratio {rN:6.3f} (combos {min(e1N):.3f}-{max(e1N):.3f})  vv/k ratio {rV:6.3f}  "
              f"| band L channel N/(-uv) {bN:7.3f}  vv/(-uv) {bV:7.3f}  | (iii) N/k falls 0.2->0.9: {mono}  "
              f"| pass {ok}  -> {state}")
    # paper prediction P1 (cutoff dependence), band L of each case: ratio of each quantity, kmax_double / base
    print("P1 cutoff dependence, band-L median of (kmax_double / base) and (kmax_half / base):")
    for ka in list(ch) + list(co):
        s = EE.point_state(dns_case(ka), *EE.BAND_L)
        m0, m2, mh = (model_on(OUT / f"s9_{ka}_{v}.npz", s["eta"]) for v in ("base", "kmax_double", "kmax_half"))
        print("  " + ka + "  " + "  ".join(f"{q} {np.median(m2[q] / m0[q]):.3f}/{np.median(mh[q] / m0[q]):.3f}"
                                           for q in ("k", "vv", "N", "tau")))
    base = flags[list(VARIANTS).index("base")]
    if any(f == "invalid" for f in flags):
        final = "INVALID (unstable operator)"
    elif len(set(flags)) > 1:
        final = "DEAD (resolution kill: verdict differs between grids: " + ", ".join(f"{v} {f}" for v, f in zip(VARIANTS, flags)) + ")"
    else:
        final = base + ("" if base != "FAIL" else " (outside tolerance, no kill fired)")
    print(f"VERDICT S9: {final}; screen-grade")


def selfcheck():
    """Solver checks only: stability and Lyapunov residual on a small grid; no stress ratio is printed."""
    for key in CASES:
        c = CASES[key]
        case = dns_case(key)
        Usp, Esp, retau = mean_fields(case, c["flow"])
        for Ny in (c["Ny"] // 2, c["Ny"]):
            op = Operator(Ny, Usp, Esp, retau)
            for kx, kz in ((0.05, 0.05), (1.0, 4.0), (0.3, 30.0), (0.05, 0.1 * retau), (0.1 * retau, 0.1 * retau)):
                _, lmax, res = op.spectrum(kx, kz, check=True)
                print(f"{key} Ny {Ny} kx {kx:.2f} kz {kz:.2f}: max Re(lambda) {lmax:.3e}, Lyapunov residual {res:.1e}")
        # laminar sanity: uniform nu, U = 0 -> least-damped eta mode decays at nu (k^2 + (pi/2)^2)
        op.U[:] = 0; op.U1[:] = 0; op.U2[:] = 0
        op.nu[:] = 1.0; op.nu1[:] = 0; op.nu2[:] = 0
        A = op.matrices(1.0, 1.0)[0]
        lam = np.sort(np.linalg.eigvals(A).real)[::-1]
        print(f"  uniform-nu check: least-damped {lam[0]:.6f}, expected {-(2 + np.pi**2 / 4):.6f}")
        # decoupled components (U = 0, uniform nu): kx -> 0 gives u_t = nu Lap u + fx; kz -> 0 gives w_t = nu Lap w + fz
        I = np.eye(op.M)
        Wd = op.eps / op.w
        for (kx, kz, q) in ((1e-7, 2.0, 0), (2.0, 1e-7, 2)):
            L = op.E2 - (kx * kx + kz * kz) * I
            Xd = sla.solve_continuous_lyapunov(L, -np.diag(Wd))
            ref = np.real(np.diag(Xd))
            got = op.spectrum(kx, kz)[q]
            print(f"  decoupled {'uu' if q == 0 else 'ww'} check: max rel diff {np.max(np.abs(got - ref)) / ref.max():.1e}")
        # sign of the shear stress in the lower half on the real profile (production must be positive)
        op2 = Operator(c["Ny"], Usp, Esp, retau)
        s = op2.spectrum(1.0, 4.0)
        lo = op2.y < -0.2
        print(f"  production sign check: min of -uv*U' on y<-0.2 positive: {bool(np.all(-s[3][lo] * op2.U1[lo] > 0))}")


if __name__ == "__main__":
    if sys.argv[1] == "verdict":
        verdict()
    elif sys.argv[1] == "selfcheck":
        selfcheck()
    else:
        run(sys.argv[1], sys.argv[2])
