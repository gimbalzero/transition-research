"""Exploration, screen-grade, paper only: the map of form 1c on made-up states.  Marks: reports/turbmom_ops/pieces/exact_motion/page.md (test 4a)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.v2_alive import dag  # noqa: E402
from turbmom.v2_capped import least_map  # noqa: E402
from turbmom.v2_joint import joint_any, joint_map  # noqa: E402

g = np.random.default_rng(2)
good = []


def say(text, ok):
    good.append(bool(ok)); print("%-108s %s" % (text, "holds" if ok else "FAILS"))


def state(n, ratio, m):
    """m states of size n, energies spread over the given ratio"""
    q = np.linalg.qr(g.normal(size=(m, n, n)) + 1j * g.normal(size=(m, n, n)))[0]
    return (q * np.exp(np.log(ratio) * g.uniform(size=(m, n)))[:, None]) @ dag(q)


moved = lambda M, S: np.einsum("...ab,...bc,...ca->...", np.eye(S.shape[-1]) - M, S, np.eye(S.shape[-1]) - M).real
for ratio in (1e-1, 1e-6):
    R, S = state(2, ratio, 4000), state(2, ratio, 4000)
    M = joint_map(R, S[None], 1e-300)[0][0]
    left = np.linalg.eigvalsh(R - M @ S @ M)[:, 0].min()
    w = np.linalg.eigvalsh(M)
    Li = np.linalg.inv(M) - np.eye(2)                                     # the price of the demand: >= 0 and zero where there is room
    slack = abs(np.einsum("nab,nba->n", Li @ M, (R - M @ S @ M))).max()
    old = least_map(R, S[None], 1e-300)[0][0]
    a, b = moved(M, S), moved(old, S)
    cut = (w < 1 - 1e-9).sum(1)
    print("energies over %.0e: nothing, one, two directions cut in %d, %d, %d of 4000; energy moved against form 1b's: median %.3f, largest %.6f"
          % (ratio, *(int((cut == i).sum()) for i in range(3)), np.median(a[cut > 0] / b[cut > 0]), (a[cut > 0] / b[cut > 0]).max()))
    print("   lowest M %.1e, largest M - 1 %.0e, lowest R - M S M %.0e, price times room %.0e" % (w[:, 0].min(), w[:, 1].max() - 1, left, slack))
    say("a1. 0 < M <= 1, M S M <= R, and the conditions of the least value met, 1e-8", w[:, 0].min() > 0 and w[:, 1].max() < 1 + 1e-9 and left > -1e-8 and slack < 1e-8)
    say("a2. never moves more energy than form 1b", (a <= b * (1 + 1e-9) + 1e-12).all())

worst = 0.0
for n in (2, 3, 6):
    for R, S in zip(state(n, 0.1, 5), state(n, 0.1, 5)):
        M, it = joint_any(R, S)
        w, v = np.linalg.eigh(M)
        F = v[:, w < 1 - 1e-6]
        T = dag(F) @ M @ F
        worst = max(worst, abs(T @ (dag(F) @ S @ F) @ T - dag(F) @ R @ F).max())
        if n == 2:
            worst = max(worst, abs(M - joint_map(R[None], S[None, None], 1e-300)[0][0, 0]).max())
print("sizes 2, 3, 6: T S_F T = R_F on the cut directions, and the 2 x 2 map against the general one: largest miss %.0e" % worst)
say("a3. the formula for any size, 1e-5", worst < 1e-5)

S = state(2, 0.5, 1)[0]
q = np.linalg.qr(g.normal(size=(2, 2)) + 1j * g.normal(size=(2, 2)))[0]
f, out = q[:, 0], []
for small in (1e-4, 1e-8, 1e-12):
    M = joint_map((q @ np.diag([small, 5.0]) @ dag(q))[None], S[None, None], 1e-300)[0][0, 0]
    out.append(np.linalg.norm(M @ f) / np.sqrt(small))
    print("   energy left along f %.0e: |M f| = %.1e" % (small, np.linalg.norm(M @ f)))
say("a4. a direction that runs empty: M f falls as the root of what is left", max(out) / min(out) < 1.1)

ok = []
L = 0.7 * (g.normal(size=(2, 2)) + 1j * g.normal(size=(2, 2)))
R = np.diag([1.0, 0.3]) + 0j
S = R - 0.2 * np.outer([0.6, 0.8j], np.conj([0.6, 0.8j]))                # in contact along the direction across (0.6, 0.8i)
f = np.array([0.8, -0.6j]); f = f / np.linalg.norm(f)
y = (f.conj() @ (L @ S + S @ dag(L)) @ f).real / (f.conj() @ R @ f).real
if y < 0:
    L, y = -L, -y
for dt in (1e-3, 5e-4):
    A = np.eye(2) + dt * L
    M = joint_map(R[None], (A @ S @ dag(A))[None, None], 1e-300)[0][0, 0]
    ok.append(abs((np.eye(2) - M) / dt - y / 2 * np.outer(f, f.conj())).max() / (y / 2))
print("   short step at one contact: miss against m = (y/2) f f^H %.1e, %.1e at half the step" % tuple(ok))
say("a5. the equation without a step: dG/dt = (L - h - m) G, m = (y/2) f f^H, miss halves", 1.7 < ok[0] / ok[1] < 2.3)
worst, cuts = 0.0, []
for n in (3, 6, 8):                                                       # added for the page on walls: the cut directions are made of what S and R contain
    for R, S in zip(state(n, 0.1, 4), state(n, 0.1, 4)):
        M, it = joint_any(R, S)
        w, v = np.linalg.eigh(M)
        F, T = v[:, w < 1 - 1e-5], np.diag(w[w < 1 - 1e-5])
        SF, one = dag(F) @ S @ F, np.eye(len(T))
        cuts.append(len(T))
        if not len(T):
            continue
        worst = max(worst, abs((S @ F @ T - R @ F) @ np.linalg.inv((one - T) @ SF @ T) - F).max())
print("cut directions in 12 states of size 3, 6, 8:", *cuts)
say("a6. F = (S F T - R F) [(1 - T) S_F T]^-1, 1e-4", worst < 1e-4)
worst = [0.0, 0.0, 0.0]
for n in (2, 3, 6, 8):                                                    # the published map (Alfonsi & Jourdain 2025, arXiv 2506.23981, proposition 4.7), here for complex Hermitian matrices
    for R, S in zip(state(n, 0.1, 4), state(n, 0.1, 4)):
        M, it = joint_any(R, S)
        O = np.linalg.eigh(M)[1]
        r, q = (np.diag(dag(O) @ x @ O).real for x in (R, S))
        Mp = (O * np.minimum(1, np.sqrt(r / q))) @ dag(O)
        cost = (np.maximum(np.sqrt(q) - np.sqrt(r), 0) ** 2).sum()
        worst = [max(a, b) for a, b in zip(worst, (abs(Mp - M).max(), -np.linalg.eigvalsh(R - Mp @ S @ Mp)[0], abs(cost - moved(M, S))))]
print("published formula in the eigenvectors of M, 16 Hermitian pairs: map %.0e, room missed %.0e, energy moved %.0e" % tuple(worst))
say("a7. form 1c's map is the published one, Hermitian case included, 1e-4", max(worst) < 1e-4)
print("all hold" if all(good) else "NOT all hold")
