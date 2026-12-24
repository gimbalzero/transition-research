"""How much would b differ between two random starts of the same fast shear run? Linear theory with viscosity on the box's own wave vectors, no simulation, no flow data
(reports/turbmom_ops/b1d/v2_fast_shear_plan.md). Box, grid and start (Re_lambda 32, S k/eps 18, length L) from table 1 of Brethouwer (2005), R = 0.
Start spectrum k^4 exp(-2 (k/kp)^2) with kp from the printed length L = (3 pi/4) <1/k>. Each wave has an independent complex Gaussian amplitude, so the spread of
b_ij is a sum over waves: var = sum tr((Q A A^T)^2) E^2 / (sum)^2, Q the quadratic form of the linearised ratio."""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

I = np.eye(3)
CASES = {"series A": ((4 * np.pi, 2 * np.pi, 3.11 * np.pi), 51.8, .288), "series B": ((4 * np.pi, 2 * np.pi, 3 * np.pi), 75.5, .194)}   # stream, gradient, span


def spread(box, S, L, times, shrink=1.):
    kp = 3 * np.pi / 4 * (np.sqrt(2) * 4 / (3 * np.sqrt(np.pi))) / L * shrink
    nu = S / (18 * 2.5 * kp**2)                           # eps = 2 nu k <k^2>, <k^2> = 5/4 kp^2
    n = [int(2.4 * kp * b / (2 * np.pi)) for b in box]
    m = np.meshgrid(np.arange(0, n[0] + 1), np.arange(-n[1], n[1] + 1), np.arange(-n[2], n[2] + 1), indexing="ij")
    k = np.stack([a.ravel() * 2 * np.pi / b for a, b in zip(m, box)], 1)
    half = (k[:, 0] > 0) | ((k[:, 0] == 0) & ((k[:, 1] > 0) | ((k[:, 1] == 0) & (k[:, 2] > 0))))
    k = k[half]
    k2 = (k * k).sum(1)
    e = k2 * np.exp(-2 * k2 / kp**2)                      # E(k)/k^2: energy of one wave
    keep = e > 1e-6 * e.max()
    k, k2, e = k[keep], k2[keep], e[keep]
    A, q, out, t, dt = I - np.einsum("ni,nj->nij", k, k) / k2[:, None, None], k.copy(), [], 0., .02

    def f(t, A):
        q = k.copy()
        q[:, 1] -= t * k[:, 0]
        qq = (q * q).sum(1)
        F = -(nu / S) * qq[:, None, None] * A
        F[:, 0] -= A[:, 1]
        return F + 2 * q[:, :, None] * (q[:, 0, None] * A[:, 1] / qq[:, None])[:, None, :]
    for i in range(int(round(max(times) / dt))):
        a = f(t, A)
        b = f(t + dt / 2, A + dt / 2 * a)
        c = f(t + dt / 2, A + dt / 2 * b)
        A = A + dt / 6 * (a + 2 * b + 2 * c + f(t + dt, A + dt * c))
        t += dt
        if any(abs(t - z) < 1e-9 for z in times):
            C = np.einsum("nia,nja->nij", A, A) * e[:, None, None]
            R = C.sum(0)
            q2 = np.trace(R)
            sd = []
            for i_, j in ((0, 0), (1, 1), (0, 1)):
                Q = np.zeros((3, 3))
                Q[i_, j] += .5
                Q[j, i_] += .5
                Q -= R[i_, j] / q2 * I
                QC = np.einsum("ij,njk->nik", Q, C)
                sd.append(np.sqrt(np.einsum("nij,nji->", QC, QC)) / q2)
            out.append((t, R / q2 - I / 3, sd))
    return kp, len(k), out


if __name__ == "__main__":
    for name, (box, S, L) in CASES.items():
        for shrink, what in ((1., "start as printed"), (.5, "eddies twice as large (a stand-in for their growth, or half the box)")):
            kp, n, out = spread(box, S, L, (2., 4., 8., 12.), shrink)
            print(f"{name}, {what}: spectrum peak at k {kp:.1f}, {n} waves")
            for t, b, sd in out:
                print(f"   S t {t:4.0f}: b11 b22 b12 " + " ".join("%+.3f" % x for x in (b[0, 0], b[1, 1], b[0, 1])) + ";  standard deviation between random starts x 1000: " + " ".join("%.1f" % (1000 * x) for x in sd))
