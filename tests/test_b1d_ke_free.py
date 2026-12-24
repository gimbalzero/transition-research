"""Launder-Sharma free shear: the residual condition's term sizes are complete on every flow (no flow is solved), and
it rejects a state that does not satisfy the equations."""
import numpy as np
import pytest

from turbmom import b1d_free, b1d_ke_free as ke


@pytest.mark.parametrize("flow", sorted(b1d_free.FLOWS))
def test_no_term_is_missing_from_the_sizes(flow):
    rng = np.random.default_rng(1)
    layer = b1d_free.Layer(flow, "ke", 2.0, 80)
    for _ in range(20):
        U = {v: rng.uniform(0.01, 1.0, layer.n) for v in layer.names}
        g = {name: float(rng.uniform(0.01, 0.2)) for name in layer.gnames}
        edge = b1d_free.Edge(omega=1e-3, k=1e-4, nt=0.0)
        R = layer.residual(U, g, edge)
        sizes = layer.term_sizes(U, g)
        for i, name in enumerate(layer.names):
            inner = np.ones(layer.n, bool)
            inner[layer.boundary_rows(name)] = False
            if name == "f" and layer.kind != "mixing":
                inner[0] = False
            assert np.all(np.abs(R[inner, i]) <= sizes[name][inner] * (1 + 1e-9) + 1e-12), name
        assert layer.term_residual(U, g, edge) > ke.RES_LIMIT


def test_a_solve_with_a_non_positive_node_is_counted():
    layer = b1d_free.Layer("mixing_r03", "ke", 2.0, 80)
    U, g, edge = layer.start(1.0)
    assert layer.non_positive(U) == 0
    U["k"][10], U["w"][20] = 0.0, -1.0
    U["k"][0] = 0.0                                                      # a boundary node is prescribed, not counted
    assert layer.non_positive(U) == 2
