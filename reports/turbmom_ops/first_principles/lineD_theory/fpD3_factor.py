"""fpD3: the direction factor that follows from the LRA response equation, on straight shear and the S-bend, as frozen
in LOOPD3_FREEZE.md (c764efd). Line D, owner sandbox, 2026-12-13. Screen-grade, NOT blind.
Exits non-zero if the frozen criterion FAILS. Writes fpD3_table.json.

fp15_curved_transient.Population is imported and subclassed; only the hazard differs. Its step() computes the hazard
inline, so the step is repeated here line for line with the hazard replaced. The scoring lines repeat fp17 (which
runs at import and cannot be imported).
"""
import json
import os
import re
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from fp15_curved_transient import Population          # noqa: E402
from fp9_curved_predict import operator               # noqa: E402

SEGMENTS = [(0.85, 5.07, -0.05), (5.07, 9.30, 0.06), (9.30, 12.32, 0.0)]   # HOM28A.DAT, negative entrance (as fp16)
names = ["uu/q2", "vv/q2", "ww/q2", "-uv/q2"]


def J_closed(mu):
    phi = np.arccos(np.clip(mu, -1, 1))
    return 2 * np.pi / np.sqrt(3) * np.sin((np.pi - phi) / 3) / np.sin(phi)


def weight(kind, mu):
    mu = np.clip(mu, -1.0, 1.0)
    if kind == "const":
        return np.ones_like(mu)
    if kind == "sin2":
        return 1 - mu**2
    phi = np.arccos(mu)                                   # "lra": (1 - mu^2) [J(mu) + J(-mu)]/2
    return np.pi / np.sqrt(3) * np.sin(phi) * np.cos((np.pi - 2 * phi) / 6)


class Derived(Population):
    def __init__(self, kind, s, ntheta, nphi, dt, nb):
        super().__init__("coupling", s, ntheta, nphi, dt)
        self.kind, self.nb = kind, nb
        mu_c = -1 + (np.arange(nb) + 0.5) * 2 / nb
        ph_c = (np.arange(2 * nb) + 0.5) * np.pi / nb
        MU, PH = np.meshgrid(mu_c, ph_c, indexing="ij")
        st = np.sqrt(1 - MU**2)
        self.cen = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)   # polar axis y, as the mode grid
        self.W = weight(kind, self.cen @ self.cen.T)
        self.A = (self.cen[:, :, None] * self.cen[:, None, :]).reshape(-1, 9)
        ia, ib = np.meshgrid(np.arange(nb), np.arange(2 * nb), indexing="ij")
        self.anti = ((nb - 1 - ia) * 2 * nb + (ib + nb) % (2 * nb)).ravel()
        x, w = np.polynomial.legendre.leggauss(400)
        self.eta_iso = 0.25 * np.sum(w * (1 - x**2) * weight(kind, x))

    def factor(self):
        n = self.k / np.linalg.norm(self.k, axis=1)[:, None]
        ia = np.clip(((n[:, 1] + 1) * 0.5 * self.nb).astype(int), 0, self.nb - 1)
        ib = np.clip((np.mod(np.arctan2(n[:, 2], n[:, 0]), 2 * np.pi) / np.pi * self.nb).astype(int), 0, 2 * self.nb - 1)
        cell = ia * 2 * self.nb + ib
        ncell = 2 * self.nb * self.nb
        Cf = self.C.reshape(-1, 9)
        Phi = np.stack([np.bincount(cell, Cf[:, j], ncell) for j in range(9)], 1)
        Phi = 0.5 * (Phi + Phi[self.anti]) / Phi[:, [0, 4, 8]].sum()
        eta = np.sum((self.W @ Phi) * self.A, 1)
        return eta / self.eta_iso, cell

    def step(self, omega):
        dt = self.dt
        f, cell = self.factor()
        h = self.s * f[cell]
        kx = self.k[:, 0]

        def rhs(frac, C):
            k = self.k.copy()
            k[:, 1] -= frac * dt * kx
            B = operator(k, kx, omega)
            BC = B @ C
            return BC + BC.transpose(0, 2, 1)

        C = self.C
        k1 = rhs(0.0, C); k2 = rhs(0.5, C + dt / 2 * k1); k3 = rhs(0.5, C + dt / 2 * k2); k4 = rhs(1.0, C + dt * k3)
        C = C + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        self.k[:, 1] -= dt * kx
        e = np.trace(C, axis1=1, axis2=2)
        keep = np.exp(-h * dt)
        removed = np.sum(e * (1 - keep))
        C = C * keep[:, None, None]
        born = removed * self.wt[:, None, None] * self.P0
        alive = e * keep > 1e-6 * removed * self.wt.mean()
        self.C = np.concatenate([C[alive], born])
        self.k = np.concatenate([self.k[alive], self.k0])
        self.C /= np.trace(self.C.sum(0))


def make(kind, s, ntheta, nphi, dt, nb):
    if kind == "uniform":
        return Population("uniform", s, ntheta, nphi, dt)
    return Derived(kind, s, ntheta, nphi, dt, nb)


def spin(kind, s, ntheta, nphi, dt, nb):
    pop = make(kind, s, ntheta, nphi, dt, nb)
    iso = pop.factor()[0] if kind != "uniform" else np.ones(1)
    for _ in range(int(round(40.0 / dt))):
        pop.step(0.0)
    return [float(v) for v in pop.ratios()[0]], float(np.max(np.abs(iso - 1)))


def sbend(kind, s, dt, nb, G=1.6):
    pop = make(kind, s, 17, 34, dt, nb)
    for _ in range(int(round(40.0 / dt))):
        pop.step(0.0)
    rows = [[0.85] + [float(v) for v in pop.ratios()[0]]]
    for x0, x1, sc in SEGMENTS:
        n = int(np.ceil((x1 - x0) * G * (1 - sc) / dt))
        saved = pop.dt
        pop.dt = (x1 - x0) * G * (1 - sc) / n
        for i in range(n):
            pop.step(-sc / (1 - sc))
            rows.append([x0 + (i + 1) * (x1 - x0) / n] + [float(v) for v in pop.ratios()[0]])
        pop.dt = saved
    return rows


def select(ex, kind):
    grid = [round(0.2 + 0.1 * i, 2) for i in range(11)]
    res = dict(zip(grid, ex.map(spin, [kind] * 11, grid, [12] * 11, [24] * 11, [0.05] * 11, [12] * 11)))
    best = max(res, key=lambda s: res[s][0][3])
    if best == grid[-1]:
        more = [round(grid[-1] + 0.1 * i, 2) for i in range(1, 6)]
        res.update(zip(more, ex.map(spin, [kind] * 5, more, [12] * 5, [24] * 5, [0.05] * 5, [12] * 5)))
    elif best == grid[0]:
        more = [0.05, 0.1, 0.15]
        res.update(zip(more, ex.map(spin, [kind] * 3, more, [12] * 3, [24] * 3, [0.05] * 3, [12] * 3)))
    ss = sorted(res)
    best = max(res, key=lambda s: res[s][0][3])
    j = ss.index(best)
    if j in (0, len(ss) - 1):
        return res, None
    p = np.polyfit(ss[j - 1:j + 2], [res[s][0][3] for s in ss[j - 1:j + 2]], 2)
    return res, round(float(-p[1] / (2 * p[0])), 2)


def score(tab, x, meas):
    a = np.array(tab)
    mod = np.array([[np.interp(xi, a[:, 0], a[:, j]) for j in range(1, 5)] for xi in x])
    err = np.mean(np.abs(mod / meas - 1), 0)
    i0, i1, i2 = (int(np.argmin(np.abs(x - v))) for v in (0.85, 5.07, 9.30))
    dyn = []
    for a_, b_ in ((i0, i1), (i1, i2)):
        dm, dp = meas[b_, 3] - meas[a_, 3], mod[b_, 3] - mod[a_, 3]
        dyn.append((dm, dp, abs(dp) < 0.02 if abs(dm) < 0.01 else bool(dm * dp > 0 and 0.5 <= dp / dm <= 2.0)))
    return mod, err, dyn


if __name__ == "__main__":
    ok = True
    # K1
    x, w = np.polynomial.legendre.leggauss(4000)
    worst = 0.0
    for mu in (-0.9, -0.3, 0.2, 0.6, 0.95):
        u = np.linspace(-40, 40, 400001)                              # x = e^u
        f = np.exp(u * (2 / 3)) / (1 + np.exp(2 * u) - 2 * np.exp(u) * mu)
        num = np.sum(0.5 * (f[1:] + f[:-1])) * (u[1] - u[0])
        worst = max(worst, abs(num / J_closed(mu) - 1))
    k1 = worst < 1e-6
    ok &= k1
    print(f"K1 closed form of J(mu) against quadrature, largest relative difference {worst:.1e}: {'PASS' if k1 else 'FAIL'}")

    with ProcessPoolExecutor(4) as ex:
        scan, sD = select(ex, "lra")
        scan2, sD2 = select(ex, "sin2")
        fk3 = ex.submit(spin, "const", 0.45, 12, 24, 0.05, 12)
        k3state, _ = fk3.result()
        for tag, sc_, sv in (("LRA weight (scored)", scan, sD), ("1 - mu^2 weight (reported)", scan2, sD2)):
            print(f"straight shear, {tag}: s, uu vv ww -uv, lambda = 2(-uv/q2)")
            for s in sorted(sc_):
                print(f"   {s:5.2f}  " + " ".join(f"{v:.3f}" for v in sc_[s][0]) + f"   {2*sc_[s][0][3]:.4f}")
            print(f"   maximum-growth rate (parabola through the best three points): {sv}")
        iso_dev = max(max(v[1] for v in scan.values()), max(v[1] for v in scan2.values()))
        k2 = iso_dev < 0.02
        ok &= k2
        print(f"K2 isotropic population, largest |f - 1| over cells {iso_dev:.1e}: {'PASS' if k2 else 'FAIL'}")
        d3 = float(np.max(np.abs(np.array(k3state) / np.array([0.511, 0.182, 0.306, 0.127]) - 1)))
        k3 = d3 < 0.02
        ok &= k3
        print(f"K3 with w = const the subclass gives " + " ".join(f"{v:.3f}" for v in k3state) + f" (LOOP4: 0.511 0.182 0.306 0.127), largest difference {d3:.1%}: {'PASS' if k3 else 'FAIL'}")
        if sD is None:
            print("no interior maximum of the growth rate for the LRA weight")
            print("VERDICT: FAIL")
            sys.exit(1)
        jobs = {"scored": ex.submit(sbend, "lra", sD, 0.05, 16), "half_step": ex.submit(sbend, "lra", sD, 0.025, 16),
                "nb24": ex.submit(sbend, "lra", sD, 0.05, 24), "const_0.45": ex.submit(sbend, "const", 0.45, 0.05, 16),
                "uniform_0.32": ex.submit(sbend, "uniform", 0.32, 0.05, 16), "straight_12x24": ex.submit(spin, "lra", sD, 12, 24, 0.05, 12)}
        if sD2 is not None:
            jobs["sin2"] = ex.submit(sbend, "sin2", sD2, 0.05, 16)
        out = {k: f.result() for k, f in jobs.items()}
    straight12 = np.array(out.pop("straight_12x24")[0])
    json.dump({"s_D": sD, "s_sin2": sD2, **out}, open(os.path.join(HERE, "fpD3_table.json"), "w"))

    # measured S-bend rows, as fp17
    rows = []
    for ln in open(os.path.join(HERE, "..", "..", "..", "..", "data", "curved_shear_sbend_chebbi1998", "HOM28B.DAT")):
        p = ln.split()
        if len(p) == 5 and all(re.fullmatch(r"-?\d*\.?\d+", t) for t in p):
            rows.append([float(t) for t in p])
    d = np.array(rows)
    d = d[(d[:, 0] >= 0.85) & (d[:, 0] <= 12.32)]
    x = d[:, 0]
    meas = d[:, 1:] / d[:, 1:4].sum(1)[:, None]

    st = np.array(out["scored"][0][1:])
    print(f"straight shear at s_D = {sD}: " + ", ".join(f"{n} {v:.3f}" for n, v in zip(names, st)) + f" (17 x 34); 12 x 24: " + " ".join(f"{v:.3f}" for v in straight12))
    rm = np.array([0.552, 0.160, 0.280, 0.156])
    e1 = st / rm - 1
    p1 = bool(np.all(np.abs(e1) <= 0.25))
    tc = np.array([0.526, 0.188, 0.287, 0.444])
    e2 = np.array([st[0], st[1], st[2], st[3] / np.sqrt(st[0] * st[1])]) / tc - 1
    p2 = bool(np.all(np.abs(e2) <= 0.15))
    ok &= p1 and p2
    print("   against Rogers-Moin medians (25%): " + ", ".join(f"{e:+.0%}" for e in e1) + f": {'PASS' if p1 else 'FAIL'}")
    print("   against Tavoularis-Corrsin (15%; last is the correlation coefficient): " + ", ".join(f"{e:+.0%}" for e in e2) + f": {'PASS' if p2 else 'FAIL'}")
    mod, err, dyn = score(out["scored"], x, meas)
    half, _, _ = score(out["half_step"], x, meas)
    fine, _, _ = score(out["nb24"], x, meas)
    c_half, c_nb = float(np.max(np.abs(half / mod - 1))), float(np.max(np.abs(fine / mod - 1)))
    c_dir = float(np.max(np.abs(straight12 / st - 1)))
    k4 = c_half < 0.02 and c_nb < 0.02 and c_dir < 0.02
    ok &= k4
    print(f"K4 half step changes scored values by at most {c_half:.1%}; 24 against 16 bins {c_nb:.1%}; straight state 12 x 24 against 17 x 34 {c_dir:.1%}: {'PASS' if k4 else 'FAIL'}")
    print("  s/h   | measured uu vv ww -uv      | model (LRA weight) uu vv ww -uv")
    for xi, m, p in zip(x, meas, mod):
        print(f"  {xi:5.2f} | " + " ".join(f"{v:.3f}" for v in m) + "  | " + " ".join(f"{v:.3f}" for v in p))
    for j, n in enumerate(names):
        good = err[j] <= 0.15
        ok &= bool(good)
        print(f"{n}: mean absolute error {err[j]:.1%} (limit 15%): {'PASS' if good else 'FAIL'}")
    for label, (dm, dp, good) in zip(("destabilising bend", "stabilising bend"), dyn):
        ok &= good
        print(f"change in -uv/q2 over the {label}: measured {dm:+.3f}, model {dp:+.3f}: {'PASS' if good else 'FAIL'}")
    print("not scored, mean absolute errors uu vv ww -uv:")
    print("   LOOP12 as committed (fp17 log):             3.0% 10.1% 3.0% 13.7%")
    for key, tag in (("const_0.45", "w = const, s = 0.45, binned (LOOP4 factor)"), ("sin2", f"1 - mu^2 weight, s = {sD2}"), ("uniform_0.32", "uniform rate, s = 0.32")):
        if key in out:
            _, e, dy = score(out[key], x, meas)
            print(f"   {tag}: " + " ".join(f"{v:.1%}" for v in e) + f"; bend changes {dy[0][1]:+.3f}, {dy[1][1]:+.3f}")
    better = bool(np.all(err < np.array([0.030, 0.101, 0.030, 0.137])))
    print(f"every S-bend error lower than LOOP12's: {'YES' if better else 'NO (not separated, or worse)'}")
    print("VERDICT: " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
