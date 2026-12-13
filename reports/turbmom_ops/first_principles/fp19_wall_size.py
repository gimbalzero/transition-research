"""fp19: the size-carrying model at a wall, as frozen in LOOP14_FREEZE.md (0deedb4). The Karman constant is 1/Y at
the Y where the model is exactly steady. No fitted number. Owner sandbox, screen-grade, not blind.
Exits non-zero on FAIL."""
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import brentq
from fp9_curved_predict import operator

KO, I, TMAX, KMIN, KMAX = 1.72, 1.187, 200.0, 1e-3, 1e3


def evaluate(args):
    """Renewal matrix and per-cohort observed stresses at wall distance Y (scaled) and growth rate lam."""
    Y, lam, m, ntheta, nphi, dt = args
    lnr = I / KO
    delta = lnr / m
    nb = int(np.ceil(np.log(KMAX / KMIN) / delta))
    kap = KMIN * np.exp((np.arange(nb) + 0.5) * delta)
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    MU, PH = np.meshgrid(mu, phi, indexing="ij")
    w = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
    st = np.sqrt(1 - MU**2)
    n0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
    N = len(w)
    k0 = np.tile(n0, (nb, 1))
    coh = np.repeat(np.arange(nb), N)
    kp = kap[coh]
    C = np.tile(w[:, None, None] * 0.5 * (np.eye(3)[None] - n0[:, :, None] * n0[:, None, :]), (nb, 1, 1))
    wref = np.tile(w, nb)
    W = np.ones(nb * N)
    M = np.zeros((nb, nb)); out = np.zeros(nb); low = np.zeros(nb)
    R = np.zeros((nb, 6))            # observed uu, vv, ww, -uv, dropped term, unblocked trace
    Eb = np.zeros((nb, nb))
    l0 = np.log(KMIN)
    kpar0 = np.sqrt(k0[:, 0]**2 + k0[:, 2]**2)

    def geom(t):
        ky = k0[:, 1] - t * k0[:, 0]
        g = np.exp(0.5 * lam * t)
        e1 = np.exp(-np.minimum(kp * kpar0 * g * Y, 700.0))
        th = kp * ky * g * Y
        return ky, e1, th

    def rhs(t, C):
        ky, e1, th = geom(t)
        k = k0.copy(); k[:, 1] = ky
        BC = operator(k, k0[:, 0], 0.0) @ C
        return (1 - e1 * np.cos(th))[:, None, None] * (BC + BC.transpose(0, 2, 1))

    nt = int(round(TMAX / dt))
    for i in range(nt):
        t = i * dt
        tm = t + dt / 2
        a = rhs(t, C); b = rhs(tm, C + dt / 2 * a); c = rhs(tm, C + dt / 2 * b); d = rhs(t + dt, C + dt * c)
        Cn = C + dt / 6 * (a + 2 * b + 2 * c + d)
        Cm = 0.5 * (C + Cn)
        ky, e1, th = geom(tm)
        mag = np.sqrt(k0[:, 0]**2 + ky**2 + k0[:, 2]**2)
        lk = np.log(kp * mag) + 0.5 * lam * tm
        h = np.exp(lk * (2.0 / 3.0)) / I
        frac = -np.expm1(-h * dt)
        base = W * np.exp(-lam * tm)
        dwell = base * frac / h
        e = Cm[:, 0, 0] + Cm[:, 1, 1] + Cm[:, 2, 2]
        cs, sn = np.cos(th), np.sin(th)
        cx = np.divide(k0[:, 0], kpar0, out=np.zeros_like(kpar0), where=kpar0 > 1e-14)
        cz = np.divide(k0[:, 2], kpar0, out=np.zeros_like(kpar0), where=kpar0 > 1e-14)
        vv = Cm[:, 1, 1]
        obs = np.stack([Cm[:, 0, 0] + cx**2 * vv * e1**2 + 2 * cx * e1 * sn * Cm[:, 0, 1],
                        vv * (1 - 2 * cs * e1 + e1**2),
                        Cm[:, 2, 2] + cz**2 * vv * e1**2 + 2 * cz * e1 * sn * Cm[:, 2, 1],
                        -Cm[:, 0, 1] * (1 - e1 * cs),
                        np.abs(cx * vv * e1 * sn),
                        e], -1)
        for cidx in range(6):
            R[:, cidx] += np.bincount(coh, dwell * obs[:, cidx], nb)
        dead = e * base * frac
        x = (lk - l0) / delta - 0.5
        xe = np.clip(x, 0, nb - 1 - 1e-9)
        i0 = np.floor(xe).astype(int); f = xe - i0
        Eb += np.bincount(i0 * nb + coh, e * dwell * (1 - f), nb * nb).reshape(nb, nb)
        Eb += np.bincount(np.minimum(i0 + 1, nb - 1) * nb + coh, e * dwell * f, nb * nb).reshape(nb, nb)
        y = x + lnr / delta
        top = y >= nb - 0.5
        out += np.bincount(coh[top], dead[top], nb)
        low += np.bincount(coh[y < 0], dead[y < 0], nb)
        ok = ~top
        yy = np.clip(y[ok], 0, nb - 1 - 1e-9); v = dead[ok]; cj = coh[ok]
        i0 = np.floor(yy).astype(int); f = yy - i0
        M += np.bincount(i0 * nb + cj, v * (1 - f), nb * nb).reshape(nb, nb)
        M += np.bincount(np.minimum(i0 + 1, nb - 1) * nb + cj, v * f, nb * nb).reshape(nb, nb)
        W = W * np.exp(-h * dt)
        C = Cn
        if i % 100 == 99:
            en = C[:, 0, 0] + C[:, 1, 1] + C[:, 2, 2]
            keep = W * np.exp(-lam * (t + dt)) * en > 1e-13 * wref
            if not keep.any():
                break
            C, W, k0, coh, kp, wref, kpar0 = C[keep], W[keep], k0[keep], coh[keep], kp[keep], wref[keep], kpar0[keep]
    return dict(M=M, out=out, low=low, R=R, Eb=Eb, kap=kap, delta=delta)


def rho(res):
    return float(np.max(np.abs(np.linalg.eigvals(res["M"]))))


def state(res):
    ev, V = np.linalg.eig(res["M"])
    b = np.real(V[:, np.argmax(np.abs(ev))]); b = b / b.sum()
    b = b * 2.0 / (b @ res["out"])
    R = b @ res["R"]
    tail = 3 * KO * KMAX**(-2.0 / 3.0)
    q2 = R[:3].sum() + tail
    Eb = res["Eb"] @ b
    return dict(P=R[3], uu=(R[0] + tail / 3) / q2, vv=(R[1] + tail / 3) / q2, ww=(R[2] + tail / 3) / q2, uv=R[3] / q2,
                q2=q2, drop=R[4] / R[3], uvvv=R[3] / (R[1] + tail / 3), peak=res["kap"][np.argmax(Eb)],
                low=float(b @ res["low"]) / float(b @ (res["out"] + res["M"].sum(0) + res["low"])))


def root(cfg):
    m, nth, nph, dt = cfg
    f = lambda lnY: rho(evaluate((np.exp(lnY), 0.0, m, nth, nph, dt))) - 1.0
    grid = np.log([0.5, 1, 2, 4, 8, 16])
    vals = [f(g) for g in grid]
    line = " ".join(f"{np.exp(g):g}:{v:+.3f}" for g, v in zip(grid, vals))
    br = [(a, b) for a, b, fa, fb in zip(grid, grid[1:], vals, vals[1:]) if fa * fb < 0]
    if not br:
        return line, None, None
    lnY = brentq(f, *br[0], xtol=2e-3)
    return line, float(np.exp(lnY)), state(evaluate((np.exp(lnY), 0.0, m, nth, nph, dt)))


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        ffree = ex.submit(evaluate, (1e6, 0.0384, 4, 16, 32, 0.02))
        runs = {k: ex.submit(root, c) for k, c in (("scored", (4, 16, 32, 0.02)), ("half bin width", (8, 16, 32, 0.02)),
                                                    ("23 x 45 directions, half step", (4, 23, 45, 0.01)))}
        rfree = rho(ffree.result())
        res = {k: v.result() for k, v in runs.items()}
    ok = True
    good = abs(rfree - 1) < 0.02; ok &= good
    print(f"self-check, wall removed and lam = 0.0384: largest eigenvalue {rfree:.4f}: {'PASS' if good else 'FAIL'}")
    for k, (line, Yr, s) in res.items():
        print(f"{k}: largest eigenvalue minus one against Y: {line}")
        if Yr is None:
            print("   no root"); ok = False
            continue
        print(f"   Y = {Yr:.4f}, kappa = {1 / Yr:.4f}, P/eps {s['P']:.4f}, -uv/vv {s['uvvv']:.3f}, uu vv ww -uv over q2 = "
              f"{s['uu']:.3f} {s['vv']:.3f} {s['ww']:.3f} {s['uv']:.3f}, q2/u_tau^2 {s['q2']:.2f}, dropped term over -uv "
              f"{s['drop']:.3f}, sigma/S at the energy peak {s['peak']**(2 / 3) / I:.2f}, lost below the bottom bin {s['low']:.1e}")
    if ok:
        Yb, sb = res["scored"][1], res["scored"][2]
        kap = 1 / Yb
        for k in ("half bin width", "23 x 45 directions, half step"):
            v = abs(res[k][1] / Yb - 1); good = v < 0.02; ok &= good
            print(f"self-check, kappa under '{k}' changes by {v:.2%}: {'PASS' if good else 'FAIL'}")
        good = abs(sb["P"] - 1) < 0.02; ok &= good
        print(f"self-check, production over dissipation at the root {sb['P']:.4f}: {'PASS' if good else 'FAIL'}")
        good = 0.35 <= kap <= 0.45; ok &= good
        print(f"kappa {kap:.3f} in [0.35, 0.45]: {'PASS' if good else 'FAIL'}")
        good = abs(sb["uvvv"] / 0.735 - 1) <= 0.15; ok &= good
        print(f"-uv/vv {sb['uvvv']:.3f} against 0.735 ({sb['uvvv'] / 0.735 - 1:+.0%}): {'PASS' if good else 'FAIL'}")
    print("VERDICT: " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
