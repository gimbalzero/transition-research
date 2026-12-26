"""tools/exact_check.py from snapshots to words on made-up random fields (no flow), and the words on numbers with a known answer"""
import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("exact_check_tool", ROOT / "tools/exact_check.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


@pytest.mark.parametrize("r, dr, d, dd, want", [
    (1.0, 0.05, 0.1, 0.05, "not shown wrong here"),
    (1.4, 0.1, 0.2, 0.05, "misses here (line crossed: r)"),
    (1.4, 0.2, 0.2, 0.05, "not shown wrong here"),
    (1.0, 0.1, 0.5, 0.1, "misses here (line crossed: d)"),
    (2.5, 0.3, 1.5, 0.3, "misses here by more than twice (line crossed: r and d)"),
    (1.0, 0.3, 0.1, 0.05, "no answer (too noisy)"),
    (1.0, 0.1, 0.3, 0.26, "no answer (too noisy)"),
])
def test_words(r, dr, d, dd, want):
    assert tool.word_for(r, dr, d, dd) == want


def test_noise():
    x = np.random.default_rng(1).standard_normal((4000, 5))
    left = (x.sum(1, keepdims=True) - x) / 4
    half = np.array([tool.interval(a) for a in left])
    assert 0.93 < (np.abs(x.mean(1)) < half).mean() < 0.97               # 95% as said
    sq = left ** 2                                                       # a value that noise pushes up: mean of x squared, true value 0
    assert np.mean([4 * (a.mean() - f) for a, f in zip(sq, x.mean(1) ** 2)]) == pytest.approx(0.2, abs=0.05)


def snapshots(where, n):
    from turbmom.chdns import Channel
    where.mkdir()
    s = Channel(60.0, np.pi, np.pi / 2, 3, 3, 16, frame=9.0)
    s.set_mean(lambda y: 5 * (1 - y**4))
    for i in range(n):
        r = np.random.default_rng(i)
        for c in (s.a, s.b):
            c[:] = 5 * (r.standard_normal((*c.shape, 2)) @ np.array([1, 1j])) / (1 + np.arange(len(c)))[:, None, None] ** 2 / (1 + s.k2)
            c[:, 0, 0] = 0
            c[:, -3:, 0] = np.conj(c[:, 1:4, 0][:, ::-1])
        s.t = 10.001 + 0.25 * i
        s.save(where / f"snap_{i:05d}.npz", single=True)


def call(*a, ok=True):
    r = subprocess.run([sys.executable, str(ROOT / "tools/exact_check.py"), *map(str, a)], capture_output=True, text=True)
    assert (r.returncode == 0) == ok, r.stderr[-2000:]
    return r.stdout + r.stderr


def test_end_to_end(tmp_path):
    run, out = tmp_path / "run", tmp_path / "out"
    snapshots(run, 200)
    for Nv in (14, 18):
        call("sample", run, out, "--Nv", Nv, "--t0", 10, "--t1", 60)
    assert "stopped (C2)" in call("sample", run, tmp_path / "short", "--Nv", 14, "--t0", 10, "--t1", 70, ok=False)
    side = ("--first", 0.05, "--ratio", 1.8)
    call("form", out, "--name", "main", "--Nv", 14, "--first", 0.03, "--ratio", 1.4)
    for name, more in dict(ages=(), border5=("--border", 1e-5), border7=("--border", 1e-7), **{f"left{g}": ("--leave", g) for g in range(5)}).items():
        call("form", out, "--name", name, "--Nv", 14, *side, *more)
    call("form", out, "--name", "modes", "--Nv", 18, *side)
    text = call("word", out, "--Nv", 14)
    assert text.count("no answer (a check failed)") == 3                 # random fields obey no equation: E1 has to refuse them

    # known answers: the measured triples themselves in the form's place, whole and 1.6 times too large
    full = tool.mean_of(*tool.blocks(out, 14), set(range(20)), ["N"])["N"]
    ch = tool.setup(run, 14)[1]
    for c, want in ((1.0, "not shown wrong here"), (1.6, "misses here (line crossed: r and d)")):
        r = tool.ec.compare(ch, c * full, full)
        for q in tool.QS:
            assert r[q] == pytest.approx((c, c - 1), abs=1e-6)
            assert tool.word_for(r[q][0], 0.05, r[q][1], 0.05) == want

    # amendment F: from y+ 30 up only.  The form with its near-wall part spoilt must read the same there, and the open numbers get no word
    text = call("word", out, "--Nv", 14, "--low", 30)
    assert text.count("  ->  ") == 3 and "whole gap, open near the wall, no word" in text and "not converged, not settled" in text
    e, uv = tool.ec.tables(ch, full)
    on = (1 + ch.y[:ch.nh]) / ch.nu >= 30
    assert 0 < on.sum() < ch.nh

    def spoilt(_, N):
        a, b = e.copy(), uv.copy()
        if N is not full:
            a[:, ~on], b[:, ~on] = 7 * a[:, ~on] + 1, -3 * b[:, ~on]
        return a, b
    real, tool.ec.tables = tool.ec.tables, spoilt
    try:
        low, whole = tool.ec.compare(ch, 1.0 * full, full, low=30), tool.ec.compare(ch, 1.0 * full, full)
    finally:
        tool.ec.tables = real
    for q in tool.QS:
        assert low[q] == pytest.approx((1, 0), abs=1e-9) and whole[q][1] > 0.1


def test_pressure_table_on_disk(tmp_path):
    snapshots(tmp_path / "run", 1)
    J = None
    for where in (None, tmp_path):
        ch = tool.setup(tmp_path / "run", 14, scratch=where)[1]
        if J is None:
            a = np.random.default_rng(0).standard_normal((2, ch.nw, ch.n, ch.n))
            J, first = a @ a.transpose(0, 1, 3, 2) + 0j, None
        h = ch.fade(J)
        assert first is None or np.array_equal(h, first)
        first = h
    assert len(list(tmp_path.glob("kern_*/*.npy"))) == 36
