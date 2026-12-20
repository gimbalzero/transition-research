"""turbmom.pt2 reproduces the committed log of the D87 check script (validation/turbmom_d87_field_operator.log) on the
prescribed fields: W1 (extruded channel and KKH), W2 (three thin layers at three eps), R2f (march identity with the
physical forcing), W4/W4b (tie rule), and W3 (synthetic step with a sharp lip). Every number is formatted as the
script formats it and compared with the log line as text."""
import re
from pathlib import Path

import numpy as np
import pytest
from scipy.spatial import cKDTree

from turbmom import pt2
from turbmom import pt2_fields as PF
from turbmom import sigma as SG

LOG = (Path(__file__).resolve().parents[1] / "validation" / "turbmom_d87_field_operator.log").read_text().split("\n")


def logline(prefix):
    hits = [ln for ln in LOG if ln.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]


def test_w1_extruded_rows_reproduce_the_driver():
    rows = (("channel Re_tau 550 (two walls)", np.linspace(0, 2, 401), None, 1 / 550.0),
            ("KKH CP1", 1 - np.cos(np.pi * np.linspace(0, 1, 301)), None, 1 / 1800.0))
    for label, y, _, nu in rows:
        tau = (1 - np.linspace(0, 2, 401)) if label.startswith("channel") else 4.34e-3 * (1.556 - y)
        F = PF.extruded(y, tau / nu, tau, nu)
        nodes = [(2, j) for j in range(1, len(y) - 1)]
        l2, diag = pt2.evaluate(F, nodes)
        lc, _ = PF.code_parallel(y, tau, nu, "wall", None)
        rel = float(np.max(np.abs(l2 - lc[1:-1])) / np.max(lc))
        nb = int(sum(1 for q in diag if q["borrowed"]))
        want = logline(f"W1  {label}")
        assert f"max |dl|/max l = {rel:.2e}" in want
        assert f"borrowed directions {nb}" in want


@pytest.mark.parametrize("label,maker", [("plane wake, co-flow", PF.wake_field), ("flat-plate layer", PF.bl_field),
                                         ("mixing layer r 0.6", PF.mix_field)])
def test_w2_thin_layers_trend_matches_log(label, maker):
    for eps in (0.08, 0.04, 0.02):
        F, i0 = maker(eps)
        if maker is PF.wake_field:
            F.U[i0, 0] = 1.0; F.U[i0, -1] = 1.0
        nodes = [(i0, j) for j in range(len(F.ys)) if not (F.sides["bottom"] == "wall" and j == 0)]
        l2, diag = pt2.evaluate(F, nodes)
        l1 = pt2.column_1d(F, i0)
        if F.sides["bottom"] == "wall":
            l1 = l1[1:]
        dlv = np.abs(l2 - l1); lm = float(np.max(l1)); dyv = np.diff(F.ys)[0]
        L1 = float(np.sum(dlv) * dyv / (np.sum(np.abs(l1)) * dyv))
        nb = sum(1 for q in diag if q["borrowed"] and l1[diag.index(q)] > 0)
        frac = float(np.mean(dlv > 0.01 * lm))
        want = logline(f"W2  {label:20s} eps {eps:.2f}")
        assert (f"max |dl|/max l = {float(np.max(dlv)) / lm:.4f}; L1 |dl|/L1 l = {L1:.5f}; share of nodes off by > 1% "
                f"of max l = {frac:.4f}; borrowed directions inside the layer = {nb}") in want


def test_w4_tie_rule_and_lattice():
    Fw, iw = PF.wake_field(0.04); Fw.U[iw, 0] = 1.0; Fw.U[iw, -1] = 1.0
    nodes_w = [(iw, j) for j in range(len(Fw.ys))]
    lw0, _ = pt2.evaluate(Fw, nodes_w); nt0 = pt2.evaluate.ties
    lw1, _ = pt2.evaluate(Fw, nodes_w, tree_perm=11)
    lw2, _ = pt2.evaluate(Fw, nodes_w, tree_perm=12, order=list(np.random.default_rng(5).permutation(len(nodes_w))))
    assert f"different (n, t): {nt0}" in logline("W4  wake eps 0.04: borrowed")
    assert (f"bit-identical {bool(np.array_equal(lw0, lw1))}, {bool(np.array_equal(lw0, lw2))}") in logline(
        "W4  tie rule on")
    for gs in (0.5, 0.8):
        lg, _ = pt2.evaluate(Fw, nodes_w, gstar=gs)
        assert (f"nodes whose l changes {int(np.sum(lg != lw0))} of {len(nodes_w)}; "
                f"max |dl|/max l {float(np.max(np.abs(lg - lw0)) / np.max(lw0)):.4f}") in logline(f"W4  wake eps 0.04, g* = {gs}")
    lat = np.array([(0.1 * i, 0.1 * j) for i in range(-10, 11) for j in range(-10, 11)])
    qpts = np.array([(0.1 * i + 0.05, 0.1 * j + 0.05) for i in range(-5, 5) for j in range(-5, 5)])
    on = []; off = []
    for sd in range(8):
        L_ = lat[np.random.default_rng(100 + sd).permutation(len(lat))]; tr = cKDTree(L_)
        on.append([tuple(L_[pt2.pick_root(tr, L_, None, q)]) for q in qpts])
        off.append([tuple(L_[pt2.pick_root(tr, L_, None, q, tie_rule=False)]) for q in qpts])
    nd_on = sum(len({s_[k] for s_ in on}) > 1 for k in range(len(qpts)))
    nd_off = sum(len({s_[k] for s_ in off}) > 1 for k in range(len(qpts)))
    assert f"tie rule on {nd_on}, tie rule off (control) {nd_off}" in logline("W4b")


def test_r2f_march_identity_with_physical_forcing():
    for label, maker, kind in (("plane wake, co-flow", PF.wake_field, "stream"), ("flat-plate layer", PF.bl_field, "wall"),
                               ("mixing layer r 0.6", PF.mix_field, "stream")):
        F, i0 = maker(0.04)
        yc = F.ys.copy(); uc = F.U[i0, :].copy()
        if kind == "stream":
            uc[0] = uc[0] if label.startswith("mix") else 1.0; uc[-1] = 1.0
        th = np.clip(1.0 - yc / yc.max(), 0.0, None) if kind == "wall" else np.ones(len(yc))
        Ylo, Yhi = SG.edges(yc, uc, kind, uc[0], uc[-1], SG.CONST["c"], anchor="lobe")
        n = len(yc)
        if kind == "wall":
            dw = yc - yc[0]; bmc = dw; bpc = np.where(yc < Yhi, Yhi - yc, 0.0); dwp = dw * 30.0
        else:
            dw = np.full(n, np.inf); dwp = dw; bmc = np.where(yc > Ylo, yc - Ylo, 0.0); bpc = np.where(yc < Yhi, Yhi - yc, 0.0)
        lc = SG.length(dw, th, dwp, bmc, bpc, 1.0, 1.0)
        uyc = np.gradient(uc, yc); gc = pt2.g_1d(uyc)
        lp = np.empty(n)
        for j in range(n):
            bm, bp, _ = pt2.chord_bounds(yc, uc, gc, "wall" if kind == "wall" else "stream", "stream", j,
                                         sig=np.abs(uyc), fc=F.fx[i0, :])
            d_o = yc[j] - yc[0] if kind == "wall" else np.inf
            lp[j] = pt2.pt2_length(d_o, th[j], d_o * 30.0 if kind == "wall" else np.inf, 1.0, bm, bp, 1.0)
        assert np.array_equal(lc, lp)
        assert "bit for bit: True" in logline(f"R2f {label:20s}")


def test_w3_synthetic_step():
    F = PF.step_field(97, 49)
    nodes = [(i, j) for i in range(len(F.xs)) for j in range(len(F.ys))
             if not F.solid(F.xs[i], F.ys[j]) and 0 < j < len(F.ys) - 1 and not (F.xs[i] < 0 and F.ys[j] <= 1.0)
             and not (F.xs[i] == 0.0 and F.ys[j] <= 1.0)]
    lA, dA = pt2.evaluate(F, nodes)
    perm = list(np.random.default_rng(3).permutation(len(nodes)))
    lA2, _ = pt2.evaluate(F, nodes, order=perm)
    lB, dB = pt2.evaluate(F, nodes, kinematic=False)
    lA3, _ = pt2.evaluate(F, nodes, tree_perm=7)
    assert np.all(np.isfinite(lA)) and np.all(lA >= 0)
    assert (f"{len(nodes)} fluid nodes: l finite and >= 0 everywhere: True; max l = {float(np.max(lA)):.4f}; "
            f"evaluation order permuted: bit-identical {bool(np.array_equal(lA, lA2))}; root tree built in another "
            f"order: bit-identical {bool(np.array_equal(lA, lA3))}") in logline("W3  4287 fluid nodes")
    cnt = lambda pred: int(sum(1 for q in dA if pred(q)))  # noqa: E731
    assert f"own {cnt(lambda q: not q['borrowed'])}, borrowed {cnt(lambda q: q['borrowed'])}" in logline("W3  directions")
    assert (f"valid {cnt(lambda q: q['owner'].startswith('valid'))}, fallback "
            f"{cnt(lambda q: q['owner'].startswith('fallback'))}, corner (fillet rule) {cnt(lambda q: 'corner' in q['owner'])}"
            ) in logline("W3  owner")
    for key in sorted(set(q["info"] for q in dA)):
        assert logline(f"W3  chord reading '{key}'").endswith(f": {cnt(lambda q: q['info'] == key)} nodes")
    assert (f"{int(np.sum(lA == 0))} nodes; reading B: {int(np.sum(lB == 0))}") in logline("W3  l = 0")
    both = [m for m, q in enumerate(dB) if q["ends"] == ("wall", "wall")]
    viol = [m for m in both if lA[m] > lB[m]]
    assert f"({len(both)} nodes): violations {len(viol)}" in logline("W3  ordering")
    assert f": {int(np.sum(lA != lB))}" in logline("W3  nodes where the kinematic")


def test_mesh_sampler_reduces_to_the_uniform_one_on_a_parallel_row():
    """On a z-extruded channel column the mesh sampler (grid-line crossings) gives the same l as the script's fixed
    step to the quadrature of the traction (the chord is the node column in both)."""
    y = np.linspace(0, 2, 401); nu = 1 / 550.0; tau = 1 - y
    Fu = PF.extruded(y, tau / nu, tau, nu)
    Fm = PF.extruded(y, tau / nu, tau, nu); Fm.sampler = "mesh"
    nodes = [(2, j) for j in range(1, len(y) - 1)]
    lu, _ = pt2.evaluate(Fu, nodes); lm, _ = pt2.evaluate(Fm, nodes)
    assert np.max(np.abs(lu - lm)) / np.max(lu) < 1e-9


def test_wls_gradient_is_exact_for_linear_data_and_one_sided_at_walls():
    xs = np.array([0.0, 0.1, 0.25, 0.45, 0.7]); ys = np.array([0.0, 0.01, 0.03, 0.07, 0.15, 0.31])
    Q = 3.0 * xs[:, None] - 2.0 * ys[None, :]
    gx, gy = pt2.wls_gradient(xs, ys, Q)
    assert np.allclose(gx, 3.0) and np.allclose(gy, -2.0)
    Q2 = ys[None, :] ** 2 + 0 * xs[:, None]
    _, gy2 = pt2.wls_gradient(xs, ys, Q2)
    assert abs(gy2[0, 0] - ys[1]) < 1e-15                      # wall node: forward difference of y^2 = y1
    assert abs(gy2[0, 1] - 0.5 * ((ys[1] - ys[0]) + (ys[2] + ys[1]))) < 1e-15   # mean of the two one-sided quotients


def test_g_bound_3d_irrotational():
    rng = np.random.default_rng(5)
    gm = 0.0
    for _ in range(2000):
        M = rng.normal(size=(3, 3)); M = 0.5 * (M + M.T); M -= np.trace(M) / 3 * np.eye(3)
        gm = max(gm, pt2.g_sv(M))
    assert gm <= 1 / 3 + 1e-12
    shear = np.zeros((3, 3)); shear[0, 1] = 1.0
    assert pt2.g_sv(shear) == 1.0


def test_gg_gradient_central_inside_one_sided_at_boundaries_and_across_the_period():
    xs = np.array([0.0, 0.1, 0.25, 0.45, 0.7]); ys = np.array([0.0, 0.01, 0.03, 0.07, 0.15, 0.31])
    Q = 3.0 * xs[:, None] - 2.0 * ys[None, :]
    gx, gy = pt2.gg_gradient(xs, ys, Q)
    assert np.allclose(gx, 3.0) and np.allclose(gy, -2.0)
    Q2 = ys[None, :] ** 2 + 0 * xs[:, None]
    _, gy2 = pt2.gg_gradient(xs, ys, Q2)
    assert abs(gy2[0, 0] - ys[1]) < 1e-15                                    # wall node: one-sided
    assert abs(gy2[0, 2] - (ys[3] ** 2 - ys[1] ** 2) / (ys[3] - ys[1])) < 1e-15   # interior: central on any spacing
    xp = np.array([0.0, 0.25, 0.5, 0.75, 1.0]); Qp = np.sin(2 * np.pi * xp)[:, None] * np.ones((1, 3))
    gxp, _ = pt2.gg_gradient(xp, np.array([0.0, 1.0, 2.0]), Qp, periodic_x=True)
    assert abs(gxp[0, 0] - gxp[-1, 0]) == 0.0 and abs(gxp[0, 0] - (Qp[1, 0] - Qp[-2, 0]) / 0.5) < 1e-15
