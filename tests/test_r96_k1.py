"""Result 96: the const option (candidate K1) in klwidth and cpflow; defaults unchanged (reports/turbmom_results/R96.md)."""
import numpy as np
from turbmom import klwidth as K, cpflow as CP

DEF = dict(C=0.1374, CD=0.8371)


def test_klwidth_const_defaults_bit_identical():
    a = K.solve("channel", 550, "tau", n=300, form="d7", nexp=2.0, eps_cap=1.0)
    b = K.solve("channel", 550, "tau", n=300, form="d7", nexp=2.0, eps_cap=1.0, const=DEF)
    assert np.array_equal(a["U"], b["U"]) and np.array_equal(a["k"], b["k"])
    c = K.solve("annulus", 3000, "bulk", n=300, nexp=2.0, ri=0.2, form="d7")
    d = K.solve("annulus", 3000, "bulk", n=300, nexp=2.0, ri=0.2, form="d7", const=dict(DEF, kappa=0.401, A=25.2))
    assert np.array_equal(c["U"], d["U"])


def test_klwidth_default_matches_committed_d7_table():
    # validation/turbmom_r87_width.log PART 1 (D7, to wall y*): channel 2000 error -0.23% (grid 1600; 400 within 0.05)
    from turbmom import data as DT
    p = DT.by_name(DT.load_all())["channel2000"]
    e = 100 * (K.solve("channel", p.Re_tau, "tau", n=800, form="d7", nexp=2.0)["Ub_plus"] / float(p.bulk()) - 1)
    assert abs(e - (-0.23)) < 0.05


def test_cpflow_const_and_wfac_defaults_bit_identical():
    a = CP.solve(2640, mode="G", U0=0.0, U2=1.0, G=1.86e-3, cap="W", n=300, ret=152, eps_cap=1.0)
    b = CP.solve(2640, mode="G", U0=0.0, U2=1.0, G=1.86e-3, cap="W", n=300, ret=152, eps_cap=1.0, const=DEF, wfac=1.0)
    assert np.array_equal(a["U"], b["U"]) and np.array_equal(a["k"], b["k"])


def test_k1_constants_change_wall_branch():
    # K1: C 0.12366 -> k+ = sqrt(2/(C C_D)), log-layer coefficient kappa/(C sqrt k+) = 1.547 (1.429 at C x 1)
    C = 0.9 * 0.1374
    a = 0.401 / (C * np.sqrt(np.sqrt(2 / (C * 0.8371))))
    assert abs(a - 1.5467) < 1e-3 and abs(K.LW7 - 1.4290) < 1e-3
    o1 = K.solve("channel", 550, "tau", n=300, form="d7", nexp=2.0, eps_cap=1.0, const=dict(C=C))
    o2 = CP.solve(550, mode="G", U0=0.0, U2=0.0, G=1.0, cap="W", n=300, ret=550, eps_cap=1.0, const=dict(C=C))
    assert abs(o1["Ub_plus"] / o2["Ub"][0] - 1) < 2e-3          # the two solvers agree on a channel with K1
