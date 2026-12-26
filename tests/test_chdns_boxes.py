"""tools/chdns_boxes.py on made-up channels: every word it can say, each from data built to deserve it."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import chdns_boxes as cb  # noqa: E402

GOOD = "In one line: M1 PASS, M2 PASS, M3 PASS, M6 A PASS, M6 B PASS, M4 PASS, M5 production PASS"
NU = 1 / 150


def flow(stem, t1, seed, noise=0.002, faster=1.0, swing=0.0, bend=0.0, leak=0.0, ramp=0.0):
    """a channel that obeys its stress line and budgets exactly, with noise in time that averages out"""
    x, w = np.polynomial.legendre.leggauss(40)
    y, w = (x + 1) / 2, w / 2
    t = np.arange(10.0, t1 + 1e-9, 0.25)
    n = np.random.default_rng(seed).standard_normal((12, len(t), 1)) * noise
    share = 1 / (1 + (y / 0.08) ** 2)                           # viscous part of the stress
    dU, uv = (1 - y) * share / NU, -(1 - y) * (1 - share)
    fine = np.linspace(0, 1, 4001)
    f = (1 - fine) / (1 + (fine / 0.08) ** 2) / NU
    U = np.interp(y, fine, np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(fine))])
    k = 4 * y * (1.2 - y) + 0.3
    one = np.ones_like(t)[:, None]
    up = 1 + ramp * (t[:, None] - 30)
    U_t = U * faster * (up + n[0])
    Um = swing * np.sin(2 * np.pi * t / 2.5)[:, None] * np.ones_like(y)       # slow swing of the plane average
    prof = dict(t=t, y=y, weight=w, Re_tau=150.0, U=U_t + Um, UU=(U_t + Um) ** 2, W=0 * U_t, WW=0 * U_t, dU=dU * (1 + n[1]),
                uv=uv * (1 + n[2]) - bend * np.sin(np.pi * y), uu=3 * k * (1 + n[3]), vv=0.6 * k * (1 + n[4]), ww=k * (1 + n[5]), Ub=(w @ U) * (up + n[0])[:, 0])
    np.savez(f"{stem}_profiles.npz", **prof)
    for c in ("uu", "vv", "ww", "uv"):
        p = one * (2 * -uv * dU if c == "uu" else 0 * y if c == "uv" else 1e-9 * k)
        p = p + (one * k if c == "uv" else 0)
        np.savez(f"{stem}_budget_{c}.npz", **{f"{c}_prod": p, f"{c}_loss": p * (1 - leak), **{f"{c}_{z}": 0 * p for z in ("turb", "pdiff", "pstrain", "visc")}})
    return cb.Run(str(stem))


def odd(kind="good", seed=5):
    t = np.arange(0, 50.01, 0.25)
    e = 0.01 * np.random.default_rng(seed).standard_normal(len(t))
    return t, {"good": 0.75 * (1 - np.exp(-t / 1.5)) + e, "stuck": 1e-4 + 0 * t, "slow": 0.75 * (1 - np.exp(-t / 20)) + e, "ramp": 0.66 + 0.003 * t + e}[kind]


@pytest.fixture(scope="module")
def A(tmp_path_factory):
    return flow(tmp_path_factory.mktemp("a") / "A", 110, 1)


def ask(A, tmp_path, marks=GOOD, kind="good", **kw):
    return cb.report(A, flow(tmp_path / "E", 50, 2, **kw), *odd(kind), marks)


def test_words(A, tmp_path):
    text, w = ask(A, tmp_path)
    assert w == cb.IN, text
    text, w = ask(A, tmp_path, faster=1.05)
    assert w == cb.OUT and "U@15" in text.split("every use:")[1] and "rms v" not in text.split("every use:")[1]
    assert ask(A, tmp_path, faster=1.02)[1] == cb.OPEN


@pytest.mark.parametrize("kind", ["stuck", "slow", "ramp"])
def test_a_copy_or_a_steady_drift_is_never_passed(A, tmp_path, kind):
    text, w = ask(A, tmp_path, kind=kind)
    assert w == cb.OPEN and "forgotten" in text
    assert ("BELOW" in text) == (kind != "ramp") and ("DRIFTS" in text or kind == "stuck")
    assert ask(A, tmp_path, kind=kind, faster=1.05)[1] == cb.OPEN


def test_drift_of_the_bulk_speed(A, tmp_path):
    text, w = ask(A, tmp_path, ramp=0.0005)
    assert w == cb.OPEN and "bulk speed: first half" in text and "DRIFTS" in text


def test_two_kinds_of_rms(A, tmp_path):
    """a swing of the plane average that only one kind counts: that quantity is undecided"""
    text, w = ask(A, tmp_path, swing=0.6)
    row = next(x for x in text.split("\n") if x.startswith("rms u@5 "))
    assert "undecided  (it matters | not seen to matter)" in row and w == cb.OPEN


def test_open_cases(A, tmp_path):
    text, w = ask(A, tmp_path, bend=0.02)
    assert w == cb.OPEN and "E fails M1" in text and "M2 of E" in text
    assert ask(A, tmp_path, leak=0.05)[1] == "not used"                    # M2 of E
    for k in ("M1", "M2", "M4"):
        assert ask(A, tmp_path, marks=GOOD.replace(f"{k} PASS", f"{k} FAIL"))[1] == "not read"
    assert ask(A, tmp_path, marks=GOOD.replace(", M4 PASS", ""))[1] == "not read"
    assert ask(A, tmp_path, marks=GOOD.replace("M6 B PASS", "M6 B not settled"))[1] == "not read"      # A must be extended first
    text, w = ask(A, tmp_path, marks=GOOD.replace("M4 PASS", "M4 undecided").replace("M3 PASS", "M3 undecided"))
    assert w == cb.IN and "M4 undecided" in text and "A not converged" in text
    short = flow(tmp_path / "S", 45, 3)
    assert cb.report(A, short, *odd(), GOOD)[1] == "not read"
