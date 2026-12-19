"""D86 item 9' (option edge_anchor='lobe' of sigma.edges, sigma.march, sigma.similarity; Result 117 reservation).
Option off: today's code path. Option on: bit-identical where D86 says the anchor is today's (monotone wall layers,
wakes, jets), and the exact shifts of D86 E86.3 where it moves (mixing layer, wall jet)."""
import numpy as np

from turbmom import sigma as SG

C = SG.CONST["c"]
LEA = {"edge_anchor": "lobe"}


def _profiles():
    yb = np.linspace(0, 3, 601); ys = np.linspace(0, 6, 601)
    return [("wall", yb, np.tanh(3 * yb), 0.0, 1.0),
            ("wall", yb, np.minimum(yb, 1) ** (1 / 7), 0.0, 1.0),
            ("symmetry", ys, 1 - 0.1 * np.clip(1 - (ys / 2.27) ** 1.5, 0, None) ** 2, 0.0, 1.0),
            ("symmetry", ys, 0.2 + np.exp(-np.log(2) * ys**2), 0.0, 0.2),
            ("symmetry", ys, np.exp(-np.log(2) * ys**2), 0.0, 0.0)]


def test_edges_option_bit_identical_on_monotone_profiles():
    for lower, y, u, ulo, uhi in _profiles():
        assert SG.edges(y, u, lower, ulo, uhi, C) == SG.edges(y, u, lower, ulo, uhi, C, anchor="lobe")


def test_edges_mixing_layer_shift_is_e86_3():
    y = np.linspace(-1, 1, 801) * 0.6
    for r in (0.6, 0.9):
        u = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.05))
        lo0, hi0 = SG.edges(y, u, "stream", r, 1.0, C)
        lo1, hi1 = SG.edges(y, u, "stream", r, 1.0, C, anchor="lobe")
        yc = (lo0 + hi0) / 2                                   # symmetric start profile
        y1h = yc + (hi0 - yc) / C; y1l = yc + (lo0 - yc) / C
        assert abs((hi1 - hi0) - (C - 1) * (yc - y1l)) < 1e-12
        assert abs((lo1 - lo0) + (C - 1) * (y1h - yc)) < 1e-12


def test_edges_wall_jet_shift_is_minus_c_minus_one_y_m():
    y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    xi = (y - 800.0) / (5e3 - 800.0)
    u = np.where(y < 800.0, (y / 800.0) ** (1 / 7), np.clip(1 - (np.maximum(xi, 0) / 2.27) ** 1.5, 0, None) ** 2)
    _, h0 = SG.edges(y, u, "wall", 0.0, 0.0, C)
    _, h1 = SG.edges(y, u, "wall", 0.0, 0.0, C, anchor="lobe")
    ym = SG._vertex_y(y, u, int(np.argmax(u)))
    assert abs((h1 - h0) + (C - 1) * ym) < 1e-9 * h0
    assert h1 < h0


def test_anchor_origin_independent():
    y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    xi = (y - 800.0) / (5e3 - 800.0)
    u = np.where(y < 800.0, (y / 800.0) ** (1 / 7), np.clip(1 - (np.maximum(xi, 0) / 2.27) ** 1.5, 0, None) ** 2)
    _, h0 = SG.edges(y, u, "wall", 0.0, 0.0, C, anchor="lobe")
    _, h1 = SG.edges(y + 7.3, u, "wall", 0.0, 0.0, C, anchor="lobe")
    assert abs(h1 - h0 - 7.3) < 1e-9 * h0


def test_march_option_bit_identical_on_boundary_layer():
    y = np.linspace(0, 3, 201); u0 = np.tanh(4 * y)
    a, fa = SG.march(y, u0, 3.0, "wall", 1.0, nu=1e-4, closure="principle", dx_frac=0.05)
    b, fb = SG.march(y, u0, 3.0, "wall", 1.0, nu=1e-4, closure="principle", dx_frac=0.05, const=LEA)
    assert np.array_equal(fa["u"], fb["u"]) and len(a) == len(b)


def test_march_option_bit_identical_on_symmetric_wake():
    y = np.linspace(0, 6, 241); f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
    a, fa = SG.march(y, 1 - 0.1 * f0, 20.0, "symmetry", 1.0, nu=1e-7, closure="principle", dx_frac=0.05)
    b, fb = SG.march(y, 1 - 0.1 * f0, 20.0, "symmetry", 1.0, nu=1e-7, closure="principle", dx_frac=0.05, const=LEA)
    assert np.array_equal(fa["u"], fb["u"]) and len(a) == len(b)


def test_similarity_option_bit_identical():
    a = SG.similarity("plane_jet", closure="principle", n=401, iters=40)
    b = SG.similarity("plane_jet", closure="principle", n=401, iters=40, const=LEA)
    assert a["S"] == b["S"]


def test_scorecard_model_registered():
    from turbmom import scorecard as SC
    assert SC.MODELS["principle_lea"]["const"] == LEA
    assert SC.MODELS["principle"] == dict(path="sigma", closure="principle")


def test_march_option_is_wired_on_mixing_layer():
    y = np.linspace(-1, 1, 201) * 0.6; u0 = 0.6 + 0.4 * 0.5 * (1 + np.tanh(y / 0.05))
    _, fa = SG.march(y, u0, 2.0, "stream", 1.0, U_lo=0.6, nu=1e-7, closure="principle", dx_frac=0.05)
    _, fb = SG.march(y, u0, 2.0, "stream", 1.0, U_lo=0.6, nu=1e-7, closure="principle", dx_frac=0.05, const=LEA)
    assert not np.array_equal(fa["u"], fb["u"])
