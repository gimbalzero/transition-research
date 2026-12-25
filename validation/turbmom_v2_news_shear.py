"""Exploration, screen-grade, paper only: small swirls in weak uniform shear with the trio time of "only news destroys memory", form 1a (turbmom_v2_news_box.py).
Page: reports/turbmom_ops/ideas/round_3/cosima/forms.md, P5.  REDUCED: the trio time is that of the round state; its first change by the shear
(exact linear motion inside the memory, lopsided memory) is left out, so this isn't the full form.  Endless range, steady, no unforced part, no viscosity.
   dR_ij = e^(1/3) k^(-13/3) [ A (P_im P_jn + P_in P_jm) + B P_ij k_m k_n / k^2 ] G_mn;  exact linear action on the round state + change of the exchange = 0"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_news_box import Climb  # noqa: E402
from turbmom_v2_weak_shear import State, exchange, grid, shear  # noqa: E402


class Flat(State):
    def h(self, k):
        return np.full(np.shape(k)[:-1], 1 / 3)                      # the trio time goes into the weights


def solve(a):
    c = Climb(a[0], 5, 8)
    Ko = c.solve(0.5, 1.0)[0]
    p, w = grid(a[1])
    size = np.linalg.norm(p, axis=1), np.linalg.norm(np.array([0, 0, 1.0]) - p, axis=1)
    c.p, c.q = size
    th = c.theta(*c.found, 0.5)
    w = w * th
    gain, loss = exchange(Flat(Ko, 1.0, np.zeros((3, 3))), p, w, True)
    Ga, Gb = np.diag([-0.5, -0.5, 1.0]), np.diag([1.0, -1.0, 0])

    def out(v, eps):
        Ta, Tb = (exchange(Flat(Ko, 1.0, G, *v, 0.0, eps), p, w) for G in (Ga, Gb))
        return np.array([Ta[0, 0] + Ta[1, 1], Tb[0, 0] - Tb[1, 1]])
    M = np.stack([(out(v, 1e-3) - out(v, -1e-3)) / 2e-3 for v in np.eye(2)], 1)
    Fa, Fb = shear(Ko, Ga), shear(Ko, Gb)
    A, B = np.linalg.solve(M, -np.array([Fa[0, 0] + Fa[1, 1], Fb[0, 0] - Fb[1, 1]]))
    return Ko, abs(np.trace(gain + loss) / np.trace(gain)), A, B, -4 * np.pi / 15 * (7 * A - B)


if __name__ == "__main__":
    cases = [(56, 24), (56, 32), (111, 32)]
    with ProcessPoolExecutor(3) as ex:
        for a, r in zip(cases, ex.map(solve, cases)):
            print("%3d sizes, grid %d: Ko %.3f  round state steady within %.0e   A %.3f  B %.3f   carried momentum -E12/(e^(1/3) S k^(-7/3)) %.3f" % (*a, *r))
    print("Kaneda's theory in the same endless range: A -0.120  B 0.009   carried momentum %.3f" % (-4 * np.pi / 15 * (7 * -0.120 - 0.009)))
