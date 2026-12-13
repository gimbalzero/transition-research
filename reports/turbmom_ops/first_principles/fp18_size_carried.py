"""fp18: homogeneous shear with eddy size carried and the LRA replacement rate, as frozen in LOOP13_FREEZE.md
(f36ecbf). No fitted number. Owner sandbox, screen-grade, not blind. Exits non-zero on FAIL."""
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import brentq
from fp9_curved_predict import operator

KO, TMAX, KMIN, KMAX = 1.72, 200.0, 1e-3, 1e3
G = {}


def precompute(ntheta, nphi, dt):
    """Rapid-distortion covariance of every direction on a uniform time grid (independent of size)."""
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    MU, PH = np.meshgrid(mu, phi, indexing="ij")
    w = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
    st = np.sqrt(1 - MU**2)
    k0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
    C = w[:, None, None] * 0.5 * (np.eye(3)[None] - k0[:, :, None] * k0[:, None, :])
    nt = int(round(TMAX / dt))
    comp = np.empty((nt + 1, len(w), 4), np.float32)
    kx = k0[:, 0]

    def rhs(t, C):
        k = k0.copy(); k[:, 1] -= t * kx
        BC = operator(k, kx, 0.0) @ C
        return BC + BC.transpose(0, 2, 1)

    for i in range(nt + 1):
        comp[i] = np.stack([C[:, 0, 0], C[:, 1, 1], C[:, 2, 2], -C[:, 0, 1]], -1)
        t = i * dt
        a = rhs(t, C); b = rhs(t + dt / 2, C + dt / 2 * a); c = rhs(t + dt / 2, C + dt / 2 * b); d = rhs(t + dt, C + dt * c)
        C = C + dt / 6 * (a + 2 * b + 2 * c + d)
    G.update(comp=comp, k0=k0, dt=dt, nt=nt)


def cohort(args):
    """One cohort born isotropic at scaled wavenumber kap0: where its energy dies, where it sits, its stresses."""
    kap0, lam, I, lnr, delta, nb, Rhat = args
    comp, k0, dt, nt = G["comp"], G["k0"], G["dt"], G["nt"]
    N = k0.shape[0]
    W = np.ones(N)
    M = np.zeros(nb); Eb = np.zeros(nb); R = np.zeros(4); out = 0.0; low = 0.0
    l0 = np.log(KMIN)
    CH = 500
    for s in range(0, nt, CH):
        idx = np.arange(s, min(s + CH, nt))
        tm = (idx + 0.5) * dt
        ky = k0[None, :, 1] - tm[:, None] * k0[None, :, 0]
        mag = np.sqrt(k0[None, :, 0]**2 + ky**2 + k0[None, :, 2]**2)
        lk = np.log(kap0 * mag) + 0.5 * lam * tm[:, None]
        h = np.exp(lk * (2.0 / 3.0)) / I
        if Rhat is not None:
            n = np.stack([np.broadcast_to(k0[None, :, 0], ky.shape), ky, np.broadcast_to(k0[None, :, 2], ky.shape)], -1) / mag[..., None]
            h = h * 3 * np.einsum("tni,ij,tnj->tn", n, Rhat, n)
        cum = np.cumsum(h * dt, 0)
        Wstart = W[None] * np.exp(-(cum - h * dt))
        frac = -np.expm1(-h * dt)
        cm = 0.5 * (comp[idx] + comp[idx + 1]).astype(float)
        base = Wstart * np.exp(-lam * tm)[:, None]
        dwell = base * frac / h
        R += np.einsum("tn,tnc->c", dwell, cm)
        e = (cm[..., 0] + cm[..., 1] + cm[..., 2])
        ed = (e * dwell).ravel()
        dead = (e * base * frac).ravel()
        x = ((lk - l0) / delta - 0.5).ravel()
        for arr, val, shift in ((Eb, ed, 0.0), (M, dead, lnr / delta)):
            y = x + shift
            if shift:
                out += val[y >= nb - 0.5].sum(); low += val[y < 0].sum()
            y = np.clip(y, 0, nb - 1 - 1e-9) if not shift else y
            ok = (y < nb - 0.5) if shift else np.ones(y.shape, bool)
            yy = np.clip(y[ok], 0, nb - 1 - 1e-9); v = val[ok]
            i0 = np.floor(yy).astype(int); f = yy - i0
            arr += np.bincount(i0, v * (1 - f), nb) + np.bincount(np.minimum(i0 + 1, nb - 1), v * f, nb)
        W = W * np.exp(-cum[-1])
        if (base[-1] * frac[-1] * 0 + Wstart[-1] * np.exp(-lam * tm[-1]) * np.abs(cm[-1]).sum(-1)).sum() < 1e-12:
            break
    return M, Eb, R, out, low


def assemble(lam, I, m, ex, Rhat=None):
    lnr = I / KO
    delta = lnr / m
    nb = int(np.ceil(np.log(KMAX / KMIN) / delta))
    kap = KMIN * np.exp((np.arange(nb) + 0.5) * delta)
    res = list(ex.map(cohort, [(k, lam, I, lnr, delta, nb, Rhat) for k in kap]))
    M = np.array([r[0] for r in res]).T
    return M, res, kap, delta


def solve(I, m, ex, Rhat=None):
    def f(lam):
        return np.max(np.abs(np.linalg.eigvals(assemble(lam, I, m, ex, Rhat)[0]))) - 1.0
    grid = [0.02, 0.06, 0.10, 0.14, 0.18, 0.22, 0.26, 0.30]
    vals = [f(l) for l in grid]
    print("   largest eigenvalue minus one on the growth-rate grid: " + " ".join(f"{l:.2f}:{v:+.3f}" for l, v in zip(grid, vals)), flush=True)
    br = [(a, b) for a, b, fa, fb in zip(grid, grid[1:], vals, vals[1:]) if fa * fb < 0]
    if not br:
        return None
    lam = brentq(f, *br[0], xtol=1e-5)
    M, res, kap, delta = assemble(lam, I, m, ex, Rhat)
    ev, V = np.linalg.eig(M)
    b = np.real(V[:, np.argmax(np.abs(ev))]); b = b / b.sum()
    flux = sum(bj * r[3] for bj, r in zip(b, res))
    b = b * 2.0 / flux                                   # trace flux 2 eps with eps = 1
    R = sum(bj * r[2] for bj, r in zip(b, res))
    Eb = sum(bj * r[1] for bj, r in zip(b, res))
    low = sum(bj * r[4] for bj, r in zip(b, res)) / sum(bj * (r[3] + r[0].sum() + r[4]) for bj, r in zip(b, res))
    tail = 3 * KO * KMAX**(-2.0 / 3.0)
    q2r = R[:3].sum()
    q2 = q2r + tail
    Rf = np.array([R[0] + tail / 3, R[1] + tail / 3, R[2] + tail / 3, R[3]]) / q2
    sel = (kap > 50) & (kap < 300)
    comp = float(np.mean(0.5 * Eb[sel] / delta * kap[sel]**(2.0 / 3.0)))
    ident = 2 * R[3] / q2r - 2.0 / q2r
    peak = kap[np.argmax(Eb)]
    return dict(lam=lam, Rf=Rf, PE=R[3], eps=1 / q2, comp=comp, ident=ident, low=low, peak=peak, I=I, Rfull=R, q2=q2)


def show(tag, r):
    if r is None:
        print(f"{tag}: no growth rate satisfies the stationarity condition")
        return
    print(f"{tag}: growth rate {r['lam']:.4f}, P/eps {r['PE']:.3f}, eps/(S q2) {r['eps']:.4f}, uu vv ww -uv = "
          + " ".join(f"{v:.3f}" for v in r["Rf"]) + f", rate at the energy peak sigma/S {r['peak']**(2/3)/r['I']:.2f}", flush=True)


if __name__ == "__main__":
    ref = np.array([0.552, 0.160, 0.280, 0.156])
    precompute(16, 32, 0.02)
    with ProcessPoolExecutor(4) as ex:
        base = solve(1.187, 4, ex); show("scored (I = 1.187)", base)
        fineb = solve(1.187, 8, ex) if base else None; show("half bin width", fineb)
        alt = solve(1.679, 4, ex); show("not scored, I = 1.679", alt)
        cpl = None
        if base:
            Rhat = np.eye(3) / 3
            for it in range(8):
                cpl = solve(1.187, 4, ex, Rhat)
                if cpl is None:
                    break
                f = cpl["Rf"]; new = np.array([[f[0], -f[3], 0], [-f[3], f[1], 0], [0, 0, f[2]]])
                done = np.max(np.abs(new - Rhat)) < 2e-4
                Rhat = 0.5 * (Rhat + new)
                if done:
                    break
            show("not scored, coupling form", cpl)
    fined = None
    if base:
        precompute(23, 45, 0.01)
        with ProcessPoolExecutor(4) as ex:
            fined = solve(1.187, 4, ex)
        show("double directions, half step", fined)
    ok = base is not None and fineb is not None and fined is not None
    if ok:
        checks = [("identity lam = 2(-uv/q2) - 2 eps/(S q2)", abs(base["ident"] / base["lam"] - 1), 0.02),
                  ("compensated spectrum against K_o", abs(base["comp"] / KO - 1), 0.05),
                  ("P/eps, half bin width", abs(fineb["PE"] / base["PE"] - 1), 0.02),
                  ("P/eps, double directions and half step", abs(fined["PE"] / base["PE"] - 1), 0.02),
                  ("energy arriving below the bottom bin", base["low"], 0.001)]
        for n, v, lim in checks:
            good = bool(v < lim); ok &= good
            print(f"self-check, {n}: {v:.2e} (limit {lim}): {'PASS' if good else 'FAIL'}")
        good = 1.3 <= base["PE"] <= 1.9; ok &= good
        print(f"P/eps {base['PE']:.3f} in [1.3, 1.9]: {'PASS' if good else 'FAIL'}")
        for n, v, r in zip(["uu/q2", "vv/q2", "ww/q2", "-uv/q2"], base["Rf"], ref):
            good = bool(abs(v / r - 1) <= 0.20); ok &= good
            print(f"{n}: {v:.3f} against {r:.3f} ({v / r - 1:+.0%}): {'PASS' if good else 'FAIL'}")
    print("VERDICT: " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
