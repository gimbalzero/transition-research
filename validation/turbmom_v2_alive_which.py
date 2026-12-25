"""Can a test with given steady stirrers tell memories apart?  Step one: the forms alone, their fading times 0, 1/2, 1, 2, 10; no exact number is computed.
Mark Q1 and predictions pushed first: reports/turbmom_ops/pieces/wall/which_memory.md.  Screen-grade; no flow solved, no factor is chosen by any answer."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from scipy.linalg import expm
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.v2_alive import Box, Kept, Noise, across, chain, net, proj, step
PAIR = [np.array([[1, 0], [0, 0]]), np.array([[0, 0], [0, 1]]), np.array([[0, 1], [1, 0]]) / 2**.5, np.array([[0, 1j], [-1j, 0]]) / 2**.5]
FACTORS, NU = (0, .5, 1, 2, 10), .02

def setting(case):
    """box and stirrers' averages; the weak waves are all others"""
    if case == "many":
        k, tri, _ = net(5**.5, (1., 1., 1.)); still = np.isclose((k * k).sum(1), 1)
        tri = tri[still[tri].sum(1) == 1]                                    # one stirrer and two weak waves
        R = .25 * proj(k) * still[:, None, None] + 0j                        # six waves, rms velocity 1 per component
    else:
        k, tri, _ = chain(.6, 0, 0); still = np.arange(len(k)) < 2; R = np.zeros((len(k), 3, 3), complex); R[:2, 0, 0] = .25
    b = Box(k, tri, NU); b.still = np.where(still)[0]; b.every = True
    return b, k, R, ~still

def gain(job):
    """ln(mean energy of the weak waves over its start) at a t = 3 and 6"""
    case, name, c, h = job
    b, k, Rs, weak = setting(case); b.fade = c
    R0 = proj(k) * weak[:, None, None] + 0j; e0 = np.trace(R0, axis1=1, axis2=2).real.sum()
    if name == "eighth":
        f = Kept(int(round(6 / h)), hold=True); f.begin(b, h); R, out = Rs + 1e-12 * R0, []
        f.advance(Rs, k, k, 0 * h + h); f.T[:] = 0; f.first = True           # memory from the bare stirrers
        for i in range(int(round(6 / h))):
            R, _ = step(b, f, R, 0., h); R[b.still] = Rs[b.still]
            if i + 1 in (round(3 / h), round(6 / h)): out.append(np.log(np.trace(R[weak], axis1=1, axis2=2).real.sum() / 1e-12 / e0))
        return out
    one = [i for i in np.where(weak)[0] if i < b.mirror[i]]; base = []
    for i in one:
        E = across(k[i])
        for q in PAIR:
            X = np.zeros_like(R0); X[i] = E @ q @ E.T; X[b.mirror[i]] = X[i].conj(); base.append(X)
    s = np.r_[0, np.geomspace(.02, 20 / NU, int(4 / h))]; w = np.r_[np.diff(s) / 2, 0] + np.r_[0, np.diff(s) / 2]
    f = Noise(s, hold=True); f.begin(b, 0); f.A = b.curve(Rs, k, s)[0]
    B = np.array(base)[:, one]; num = lambda N: np.einsum("wab,iwab->i", N[one], B.conj()).real
    M = np.array([num(np.einsum("j,j...->...", w, f.density(Rs + X, k))) for X in base]).T
    M -= np.diag([2 * NU * k[i] @ k[i] for i in one for _ in PAIR])
    x = num(R0); en = np.array([1., 1, 0, 0] * len(one))
    return [np.log(en @ expm(M * t) @ x / (en @ x)) for t in (3, 6)]

if __name__ == "__main__":
    J = [(c, n, q, h) for c in ("many", "lone") for n in ("seventh", "eighth") for q, h in [(f, .1) for f in FACTORS] + [(1, .05)]]
    with ProcessPoolExecutor(4) as pool: r = dict(zip(J, pool.map(gain, J)))
    for c in ("many", "lone"):
        b = setting(c)[0]; print(f"\n{'six stirrers' if c == 'many' else 'lone streak, k_x = 0.6'}: {b.W} waves, {len(b.tri)} triads;  g at a t = 3 / 6 for fading times " + ", ".join(map(str, FACTORS)))
        ok = []
        for n in ("seventh", "eighth"):
            v = [r[(c, n, q, .1)] for q in FACTORS]; spread = [abs(v[1][i] - v[3][i]) / abs(v[2][i]) for i in (0, 1)]; ok.append(spread[1] >= .25)
            print(f"  {n}: " + "  ".join(f"{x[0]:.3f}/{x[1]:.3f}" for x in v) + f"   |  1/2 against 2: {spread[0]:.1%} / {spread[1]:.1%};  finer step or lags at 1: {r[(c, n, 1, .05)][0]:.3f}/{r[(c, n, 1, .05)][1]:.3f}")
        print(f"  {'Q1' if c == 'many' else 'same line, reported'}: at least 25% at a t = 6 for both forms: {'holds' if all(ok) else 'FAILS'}")
