"""Exploration, screen-grade: two questions after the result of turbmom_v2_heat_memory.py (written after its numbers were seen; no form is chosen from it).
(a) Temperature forgotten at any single rate r k^(2/3): which K_theta and C_F can be reached at all, velocity memory as in the 7th form?
(b) Is the k^(-7/3) range reached quickly?  A(n): exchange acting on f = k^(-n) at k = 1, in units of the supply.  Where A(n) = 0 a flux spectrum k^(-n) lives without supply; if that n is just below 13/3,
    what the largest swirls carry fades slowly, as k^-(difference)... and a finite range of sizes differs from the similar one."""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_heat_memory as m  # noqa: E402

t = m.Triads(10, 12, 300)
ok, C = m.curves(801)
g, _, Ko, x = C["H0"]
print("(a) rate r of forgetting temperature: K_theta, C_F")
for r in (0, 0.1, 0.3, 0.6, 1, 2, 5):
    gt = (lambda s: np.ones_like(np.asarray(s, float))) if r == 0 else (lambda s, r=r: np.exp(-r * s))
    print("    r %.1f   K_theta %.3f   C_F %.3f" % (r, 1 / m.variance(t, g, gt, Ko)[0], m.flux(t, g, gt, Ko, x)[0]))


def A(n, g, gt, Ko):
    U, f = (lambda k: Ko / (4 * np.pi) * k ** (-11 / 3)), (lambda k: k ** -n)
    k, p, q, one = t.K, t.P, t.Q, np.ones(len(t.p))
    a = np.einsum("tm,tgn,tmng->t", -1j * k, m.proj(k), m.source_uut(p, q, -k, U, f), optimize=True)
    b = np.einsum("tj,tgjg->t", 1j * k, m.source_uut(k, -p, -q, U, f))
    th = t.time((g, t.p), (g, t.q), (gt, one)), t.time((g, one), (g, t.p), (gt, t.q))
    return (t.W * (th[0] * a + th[1] * b)).sum().real / (2 * U(1.0))


print("(b) exchange on f = k^(-n), supply = 1")
for h in C:
    ns = np.arange(3.2, 5.01, 0.2)
    v = [A(n, *C[h][:3]) for n in ns]
    print("    %s " % h + " ".join("%.1f:%+.2f" % z for z in zip(ns, v)) + "   at 13/3 %+.3f" % A(13 / 3, *C[h][:3]), end="")
    s = [i for i in range(len(v) - 1) if v[i] * v[i + 1] < 0]
    print("   vanishes at n =", " ".join("%.3f" % brentq(lambda n: A(n, *C[h][:3]), ns[i], ns[i + 1]) for i in s) or "none")
