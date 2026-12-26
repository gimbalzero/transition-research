"""How much one renewal shrinks a small error, at the converged state of rounds.py: largest eigenvalues of its derivative, by differences."""
from count_rounds import *
if __name__ == "__main__":
    for nu in NUS:
        m = Round(nu, 10); lr, _, _ = converged(m); n = m.n; g, b = m.parts(lr); out = []
        for f in (m.repeat, lambda l: m.together(l, inner=8)):
            A = np.array([(f(lr + d)[0] - f(lr - d)[0]) / 2e-3 for d in 1e-3 * np.eye(n)]).T; w, V = np.linalg.eig(A); i = np.argmax(abs(w)); out.append((np.sort(abs(w))[::-1][:3], m.k[np.argmax(abs(V[:, i]))]))
        q = b / (2 * nu * m.k**2); print(f"nu {nu}: loss over what viscosity takes, from the largest to the smallest waves {q[0]:.0f} .. {q[n // 2]:.0f} .. {q[-1]:.1f} | gain held: factors {np.round(out[0][0], 3)}, slowest at k = {out[0][1]:.0f} | only memory held: {np.round(out[1][0], 3)}, slowest at k = {out[1][1]:.1f} (waves {m.k[0]:.1f} to {m.k[-1]:.0f})", flush=True)
