"""The sign-only replay's counter sees a made-up bad state (and nothing in a good one)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_signs import count_nodes  # noqa: E402

from turbmom import b1d_free as free  # noqa: E402


def state(model):
    layer = free.Layer("mixing_r03", model, 0.6, 40)
    U, _, _ = layer.start(1.0)
    return layer, U


def test_good_states_count_nothing():
    for model in ("sa", "kw", "sst"):
        layer, U = state(model)
        assert count_nodes(layer, U, model) == (0, 0)


def test_bad_nodes_are_counted():
    layer, U = state("sa")
    U["nt"][5], U["nt"][6], U["nt"][7] = 0.0, -1.0, float("nan")
    assert count_nodes(layer, U, "sa") == (3, 0)
    for model in ("kw", "sst"):
        layer, U = state(model)
        U["k"][5] = -1.0                    # k and the eddy viscosity
        U["w"][9] = 1e-40                   # positive, but under the floor of the residual
        assert count_nodes(layer, U, model) == (2, 1)
    layer, U = state("sa")
    U["nt"][0] = U["nt"][-1] = -1.0         # the Dirichlet ambient nodes are not solved
    assert count_nodes(layer, U, "sa") == (0, 0)
