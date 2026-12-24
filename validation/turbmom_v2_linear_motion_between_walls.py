"""Exploration, screen-grade, paper only: exact linear motion inside the exchange of three swirls, X = M^-1 (2H)^(1/2).  Page with the checks, pushed before the results:
reports/turbmom_ops/ideas/v2_linear_motion_between_walls.md"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import sqrtm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_lra_box import Lagrangian  # noqa: E402

I3 = np.eye(3)


def places(ops):
    a, b, c = ops
    return np.kron(np.kron(a, I3), I3) + np.kron(np.kron(I3, b), I3) + np.kron(np.kron(I3, I3), c)


def loss(rng, scalar=False):
    if scalar:
        return [I3 * x for x in (0.3, 0.5, 0.2)]
    out = []
    for _ in range(3):
        a = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        out.append(a @ a.conj().T / 6 + 0.1 * I3)
    return out


SHEAR = np.array([[0, -1.0, 0], [0, 0, 0], [0, 0, 0]])
SPIN = np.array([[0, 1.0, 0], [-1.0, 0, 0], [0, 0, 0]])


def exchange(M, H):
    Mi = np.linalg.inv(M)
    return Mi @ H @ Mi.conj().T


def triads():
    rng = np.random.default_rng(3)
    worst, least, new = 0, 0, 0
    for n in range(200):
        H = places(loss(rng))
        L = places([rng.uniform(0, 3) * SHEAR + rng.normal() * SPIN for _ in range(3)])
        M = H - L
        if np.linalg.eigvals(M).real.min() < 0.02:
            continue
        X = np.linalg.solve(M, sqrtm(2 * H))
        b = rng.normal(size=(3, 27)); b[2] = -b[0] - b[1]
        a = [rng.normal(size=3) + 1j * rng.normal(size=3) for _ in range(3)]
        psi = np.kron(np.kron(a[0], a[1]), a[2])
        parts = [(psi.conj() @ X @ (X.conj().T @ v)) for v in b]
        worst = max(worst, abs(sum(parts)) / max(map(abs, parts)))
        real = np.linalg.inv(M); real = (real + real.conj().T) / 2
        w = np.linalg.eigvalsh(real); least = min(least, w[0] / w[-1])
        w = np.linalg.eigvalsh(exchange(M, H)); new = min(new, w[0] / w[-1])
    H = places(loss(rng, True))
    M = H - places([x * SPIN for x in (1.0, -0.4, 2.3)])
    re = np.linalg.inv(M); re = (re + re.conj().T) / 2
    same = np.abs(exchange(M, H) - re).max() / np.abs(re).max()
    # spin: a triad whose three frequencies add up
    e = np.array([1, 1j, 0]) / np.sqrt(2)
    psi = np.kron(np.kron(e, e), e)
    ratio = [(psi.conj() @ exchange(H - places([o / 3 * SPIN] * 3), H) @ psi).real for o in (0, 1, 3, 10)]
    return worst, same, least, new, np.array(ratio) / ratio[0]


class LifeTime(Lagrangian):
    def theta(self, Phi):
        r = 1 / self.piece(Phi, np.diff(self.t)).sum(1)
        f = CubicSpline(np.log(self.k), np.log(r))
        return 1 / (r[self.i] + np.exp(f(np.log(self.s))) + np.exp(f(np.log(self.g))))


def constant(cls):
    b = cls(0.005, 60, 12, 10, 160)
    b.visc = 0.0
    E = 1.72 * b.k ** (-5 / 3)
    b.balance(np.log(E), b.theta(b.memory(E)))
    i = len(b.k) // 2
    return 1.72 * (-np.trapezoid((b.T * b.k)[:i], np.log(b.k[:i]))) ** (-2 / 3)      # flux goes as Ko^(3/2)


CASES = {"coarse": (0.009, 48, 8, 8, 100), "fine": (0.009, 64, 12, 10, 140)}


def run(name):
    return LifeTime(*CASES[name]).solve().numbers()


if __name__ == "__main__":
    worst, same, least, new, ratio = triads()
    print("(1) energy change over the largest part %.0e:" % worst, "holds" if worst < 1e-12 else "FAILS")
    print("(2) against the real part of 1/M without shear: %.0e:" % same, "holds" if same < 1e-10 else "FAILS")
    print("(3) lowest over highest eigenvalue with shear: real part of 1/M %.2f, new rule %.0e" % (least, new))
    print("(4) exchange at triad frequency 0, 1, 3, 10 times the loss rate: %s:" % " ".join("%.3f" % x for x in ratio), "holds" if (np.diff(ratio) < 0).all() and ratio[-1] < 0.1 else "FAILS")
    full, Ko = constant(Lagrangian), constant(LifeTime)
    print("(5) Ko = %.3f (whole memory curve, same program: %.3f), asked 1.5 to 1.7:" % (Ko, full), "holds" if 1.5 <= Ko <= 1.7 else "FAILS")
    with ProcessPoolExecutor(2) as ex:
        c, f = ex.map(run, CASES)
    for n, r in zip(CASES, (c, f)):
        print("    %-7s steady %s  R_lambda %.0f  -S %.3f  dissipation/stirring %.4f  sum of transfer %.4f" % (n, r["steady"], r["R"], r["S"], r["eps"], r["T"]))
    good = all(r["steady"] and abs(r["T"]) < 0.01 and abs(r["eps"] - 1) < 0.01 for r in (c, f)) and abs(c["S"] / f["S"] - 1) < 0.02
    print("(6) balance and grids:", "holds" if good else "FAILS", "  -S = %.3f at R_lambda %.0f:" % (f["S"], f["R"]), "holds" if 0.48 <= f["S"] <= 0.63 and 240 <= f["R"] <= 300 else "FAILS")
