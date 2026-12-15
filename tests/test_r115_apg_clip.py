"""Result 115, F8 (scorecard option apg_clip, off unless named): option off is bit-identical to main a14199e.

Reference values were computed at main a14199e (before the option existed): a sha256 of the APG inflow arrays
(ya, ua, sa, la, nut0) for b1n and m18n, and one option-off APG job (k-omega, b1n, apg_dx 0.04, x 600 and 1500).
"""
import hashlib
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import scorecard as SC  # noqa: E402

REF_INFLOW = {"b1n": "4ec8d7b5effd24af", "m18n": "54459e796b957441"}
REF_JOB = [-0.08055419194902236, 0.040095678230998466]


def _h(out):
    h = hashlib.sha256()
    for a in out[5:]:
        h.update(np.ascontiguousarray(a, dtype=float).tobytes())
    return h.hexdigest()[:16]


def test_inflow_option_off_bit_identical():
    for case, ref in REF_INFLOW.items():
        assert _h(SC._apg_inflow(case)) == ref
        assert _h(SC._apg_inflow(case, None, False)) == ref


def test_apg_job_option_off_bit_identical():
    cfg = dict(SC.FULL, apg_x=(600, 1500), apg_dx=0.04)
    assert SC._job(SC.resolve("komega"), "apg", "b1n", cfg)["err"] == REF_JOB
    assert SC._job(SC.resolve("komega"), "apg", "b1n", dict(cfg, apg_clip=False))["err"] == REF_JOB


def test_clip_is_the_d68_operation():
    out0 = SC._apg_inflow("m18n")
    out1 = SC._apg_inflow("m18n", None, True)
    ue0 = out0[4](0.0)
    assert np.array_equal(out1[6], np.minimum(out0[6], ue0))
    for i in (5, 7, 8, 9):                                       # y, sigma, l, nu_t unchanged
        assert np.array_equal(out1[i], out0[i])
    assert out1[6].max() == ue0 and out0[6].max() > 1.08 * ue0


def test_option_enters_the_row_key():
    m = SC.resolve("principle")
    assert SC.row_key(m, "apg", "b1n", SC.FULL) != SC.row_key(m, "apg", "b1n", dict(SC.FULL, apg_clip=True))
