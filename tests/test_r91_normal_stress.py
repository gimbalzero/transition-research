"""Result 91: the normal-stress option (kl key 'cn') is off by default; with it off the k-width solves are
bit-identical to the pre-R91 code (reference values computed with sigma.py at commit ce38388); wakes ignore it."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG  # noqa: E402

KL = dict(C=0.1374, CD=0.8371, sk=1.0)
REF = {"plane_jet": (8.0, 0.17541828064673878, 0.1215160935070861),
       "round_jet": (20.0, 0.23464557360649638, 0.25045905251235456),
       "plane_wake": (8.0, 0.0854270292544181, 0.14527939789576466)}


def _run(kind, kl):
    return SG.similarity(kind, closure="kl", kl=kl, L=REF[kind][0], n=401, iters=150, inner=50, tol=1e-10)


# The frozen references were computed on one CPU; another CPU's vector code can change the last bit (CI saw
# 1e-15 relative on K.max). Exactness is therefore asserted within one machine (option off vs option absent), and
# the cross-machine regression guard is relative 1e-12, far below any change a code edit would make.
RTOL = 1e-12


def _close(a, b):
    return abs(float(a) - b) <= RTOL * abs(b)


def test_option_off_bit_identical():
    for kind, (_, S, Kmax) in REF.items():
        r = _run(kind, KL)
        assert _close(r["S"], S) and _close(r["K"].max(), Kmax)
        r0 = _run(kind, {**KL, "cn": 0.0})
        assert float(r0["S"]) == float(r["S"]) and float(r0["K"].max()) == float(r["K"].max())


def test_wake_ignores_term():
    r = _run("plane_wake", {**KL, "cn": 0.37})
    assert float(r["S"]) == float(_run("plane_wake", KL)["S"])
    assert _close(r["S"], REF["plane_wake"][1])


def test_term_lowers_jets():
    for kind in ("plane_jet", "round_jet"):
        assert _run(kind, {**KL, "cn": 0.37})["S"] < 0.95 * REF[kind][1]


def test_shoot_closed_form_uniform_nu():
    # uniform N, prescribed khat: S = nu/(F_inf^2/4 + c_n int xi khat)
    xi = np.linspace(0, 8, 2001); N = np.full_like(xi, 0.03); kh = 0.095 * np.exp(-(xi / 1.3) ** 2)
    ns = 0.37 * xi * kh; i1 = 250
    lo, hi = 1e-4, 10.0
    for _ in range(200):
        mid = np.sqrt(lo * hi)
        fm, _ = SG._shoot_f("plane_jet", mid, xi[: i1 + 1], N[: i1 + 1], ns[: i1 + 1])
        lo, hi = (mid, hi) if fm[-1] > 0.5 else (lo, mid)
    S = np.sqrt(lo * hi)
    _, F = SG._shoot_f("plane_jet", S, xi, N, ns)
    assert abs(S / (0.03 / (F[-1] ** 2 / 4 + 0.37 * np.trapezoid(xi * kh, xi))) - 1) < 1e-4
