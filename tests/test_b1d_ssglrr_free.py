import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_ssglrr_free as F  # noqa: E402
from turbmom import b1d_ssglrr_layers as L  # noqa: E402


def test_frozen_free_shear_cases_are_refused():
    for flow in ("plane_jet", "round_jet", "plane_wake", "round_wake", "mixing_r0", "mixing_r06", "mixing_r09"):
        with pytest.raises(ValueError):
            F.run(flow, 1)


def test_mass_pairs_each_transport_equation_once():
    for flow in ("plane_wake", "mixing_r03"):
        prob = L.FreeShear(flow, 10, 1.0, (1.0, 0.05))
        M = F.mass(prob).toarray()
        assert M.sum(axis=0).max() == 1 and M.sum(axis=1).max() == 1
        assert np.array_equal(np.nonzero(M.sum(axis=0))[0] % 7 < 2, np.zeros(int(M.sum()), bool))


def test_the_march_leaves_the_layers_module_as_it_was():
    before = L.FreeShear
    with F.marched():
        assert L.FreeShear is F.Marched
    assert L.FreeShear is before


def test_the_altered_model_changes_two_constants_and_is_kept_from_the_off_row_case():
    with pytest.raises(ValueError):
        F.run("mixing_r03", 1, altered=True)
    plain = L.FreeShear("round_wake", 10, 1.0, (1.0, 0.05)).co
    with F.marched(altered=True):
        changed = L.FreeShear("round_wake", 10, 1.0, (1.0, 0.05)).co
    differ = {k for k in plain if not np.all(np.asarray(plain[k]) == np.asarray(changed[k]))}
    assert differ == {"d", "be"}
    assert changed["d"] == pytest.approx(1.2 * plain["d"]) and changed["be"] == pytest.approx(1.2 * plain["be"])
