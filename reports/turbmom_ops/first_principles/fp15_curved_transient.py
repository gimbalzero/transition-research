"""fp15: curved shear flow as an initial-value problem with the scrambling rate kept at its straight-shear value,
as frozen in LOOP11_FREEZE.md (488dc13). Owner sandbox, 2026-12-13. Screen-grade, NOT blind.
Exits non-zero if the frozen criterion FAILS.
"""
import os
import re
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from fp9_curved_predict import operator

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "data", "curved_shear_holloway_tavoularis1992")
names = ["uu/q2", "vv/q2", "ww/q2", "|uv|/q2"]


class Population:
    def __init__(self, form, s, ntheta, nphi, dt):
        mu, wmu = np.polynomial.legendre.leggauss(ntheta)
        phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
        MU, PH = np.meshgrid(mu, phi, indexing="ij")
        self.wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
        st = np.sqrt(1 - MU**2)
        self.k0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
        self.P0 = 0.5 * (np.eye(3)[None] - self.k0[:, :, None] * self.k0[:, None, :])
        self.form, self.s, self.dt = form, s, dt
        self.k = self.k0.copy()
        self.C = self.wt[:, None, None] * self.P0

    def ratios(self):
        R = self.C.sum(0)
        q2 = np.trace(R)
        return np.array([R[0, 0], R[1, 1], R[2, 2], abs(R[0, 1])]) / q2, R / q2

    def step(self, omega):
        dt = self.dt
        _, Rhat = self.ratios()
        if self.form == "uniform":
            h = np.full(len(self.k), self.s)
        else:
            n = self.k / np.linalg.norm(self.k, axis=1)[:, None]
            h = 3 * self.s * np.einsum("ni,ij,nj->n", n, Rhat, n)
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


def cases():
    out = []
    for c in "ABCDEF":
        lines = open(os.path.join(DATA, f"HOM27{c}.DAT")).read().splitlines()
        A = float(re.search(r"A\s*=\s*(-?\d+)", lines[1]).group(1))
        rows = [ln.split() for ln in lines[3:] if ln.strip() and re.match(r"\s*-?\d", ln)]
        sc = float(rows[-1][0])
        st = [(abs(float(r[2])) * (1 - sc), np.array([float(r[4]), float(r[5]), float(r[6]), abs(float(r[7]))])) for r in rows if float(r[2]) > 0]
        out.append((c, A, sc, st))
    return out


def run(form, s, ntheta, nphi, dt, which):
    pop = Population(form, s, ntheta, nphi, dt)
    for _ in range(int(round(40.0 / dt))):
        pop.step(0.0)
    straight, _ = pop.ratios()
    k_save, C_save = pop.k.copy(), pop.C.copy()
    res = {}
    for c, A, sc, st in cases():
        if c not in which:
            continue
        pop.k, pop.C = k_save.copy(), C_save.copy()
        omega, t, traj = -sc / (1 - sc), 0.0, []
        for beta, _ in st:
            while t < beta - 1e-9:
                pop.step(omega)
                t += dt
            traj.append(pop.ratios()[0])
        res[c] = np.array(traj)
    return straight, res, len(k_save)


if __name__ == "__main__":
    with ProcessPoolExecutor(3) as ex:
        fu = ex.submit(run, "uniform", 0.32, 12, 24, 0.05, "ABCDEF")
        fc = ex.submit(run, "coupling", 0.45, 12, 24, 0.05, "ABCDEF")
        fr = ex.submit(run, "coupling", 0.45, 17, 34, 0.025, "D")
        (su, ru, nu), (sc_, rc, nc), (sr, rr, nr) = fu.result(), fc.result(), fr.result()
    ok = True
    for tag, got, ref in (("uniform", su, [0.520, 0.156, 0.324, 0.114]), ("coupling", sc_, [0.511, 0.182, 0.306, 0.127]),
                          ("coupling, refined", sr, [0.511, 0.182, 0.306, 0.127])):
        good = bool(np.max(np.abs(got / np.array(ref) - 1)) < 0.02)
        ok &= good if tag != "uniform" else True
        print(f"spin-up, {tag}: " + ", ".join(f"{v:.3f}" for v in got) + f" (renewal solution {ref}): {'PASS' if good else 'FAIL'}")
    dconv = float(np.max(np.abs(rr["D"][-1] / rc["D"][-1] - 1)))
    ok &= dconv < 0.02
    print(f"refinement, case D, final ratios change by {dconv:.1e}: {'PASS' if dconv < 0.02 else 'FAIL'}  (modes carried: {nc} base, {nr} refined)")
    npass = 0
    for c, A, sc, st in cases():
        meas = np.mean([m for _, m in st[-2:]], 0)
        label = f"{c} ({'stabilised' if A > 0 else 'destabilised'}, Sc {sc:+.3f}, shear time {st[-1][0]:.1f})"
        pred = rc[c][-2:].mean(0)
        err = pred / meas - 1
        okr = [abs(err[0]) <= 0.25, abs(err[1]) <= 0.25, abs(err[2]) <= 0.25,
               abs(err[3]) <= 0.25 or (meas[3] < 0.05 and abs(pred[3] - meas[3]) <= 0.02)]
        npass += all(okr)
        pu = ru[c][-2:].mean(0)
        print(f"{label}: {'PASS' if all(okr) else 'FAIL'}")
        print("     measured           " + ", ".join(f"{n} {v:.3f}" for n, v in zip(names, meas)))
        print("     coupling (scored)  " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(names, pred, err)))
        print("     uniform (reported) " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(names, pu, pu / meas - 1)))
        print("     |uv|/q2 along the section, measured : " + " ".join(f"{m[3]:.3f}" for _, m in st))
        print("     |uv|/q2 along the section, coupling : " + " ".join(f"{v[3]:.3f}" for v in rc[c]))
    print(f"cases passed: {npass} of 6 (criterion: at least 5)")
    ok = ok and npass >= 5
    print("VERDICT: " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
