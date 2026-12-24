"""Screen S-ROT: the constant swaps act only inside `variant`; the published path is bit-identical (both codes)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validation"))
import turbmom_screen_rot as s  # noqa: E402


def residuals():
    case = s.m.rotating_channel(20000, 0.9, 0.028)
    sol = s.m.Solver(case, 40)
    q = sol.start()
    second = s.tmr.Case("rotating_channel", 40, beta=3.8, Re_b=20000, Ro=0.9, utau=0.028)
    return sol.residual(q), second


def test_variant_is_an_option():
    before = dict(s.m.COEF), dict(s.tmr.IN), dict(s.tmr.OUT)
    r0, _ = residuals()
    with s.variant("published"):
        r1, _ = residuals()
    with s.variant("P-SSG"):
        assert all(s.m.COEF[k][0] == s.m.COEF[k][1] == before[0][k][1] for k in s.SLOW + s.RAPID)
        assert s.tmr.IN["C5"] == s.tmr.OUT["C5"] == before[2]["C5"]
        assert s.m.COEF["al"] == before[0]["al"]
        r2, _ = residuals()
    r3, _ = residuals()
    assert (s.m.COEF, s.tmr.IN, s.tmr.OUT) == before
    assert np.array_equal(r0, r1) and np.array_equal(r0, r3)
    assert not np.array_equal(r0, r2)


def test_no_case_is_a_benchmark_row():
    for job in s.jobs():
        if job["kind"] in ("ladder", "second"):
            s.guard(job["flow"], **job["p"])
    for bad in (("rotating_channel", dict(Re_b=10000, Ro=0.0)), ("rotating_pipe", dict(Re_b=44001, N=0.0))):
        try:
            s.guard(bad[0], **bad[1])
        except RuntimeError:
            continue
        raise AssertionError("%s %s was not refused" % bad)
