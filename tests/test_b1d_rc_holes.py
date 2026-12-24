"""The check for false coarse-grid states of the side columns, on invented records."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_rc_holes as H  # noqa: E402

ROW = dict(w=0.05, value_unit="fraction of the value", value_centre=1.0)


def start(k, a=1.0, b=1.0, grids=(200, 400), tight=True):
    out = dict(start=k, grids=list(grids), values=[a, b])
    return dict(out, value_tight=b) if tight else out


def row(one, two, labels=()):
    return dict(solves=dict(main=dict(starts=[one, two])), finer_grids=dict(main=[dict(start=1, labels=list(labels))]))


def test_stands_and_the_two_ways_out():
    good = H.check_row(ROW, row(start(1), start(2)))
    assert (good["a"], good["b"], good["pair_to_3200"]) == (True, True, False)
    assert H.category(good, True) == H.STANDS and H.category(good, False) == H.JUDGE
    apart = H.check_row(ROW, row(start(1), start(2, 1.5, 1.5)))
    assert not apart["a"] and H.category(apart, True) == H.SPEC
    moved = H.check_row(ROW, row(start(1), start(2), ["finer grid failed"]))
    assert moved["a"] and not moved["b"] and H.category(moved, True) == H.JUDGE


def test_no_pair_and_a_fine_pair():
    assert not H.check_row(ROW, row(start(1), start(2, tight=False)))["a"]
    assert not H.check_row(ROW, row(start(1), dict(start=2, iteration_converged=False)))["a"]
    assert not H.check_row(ROW, row(start(1), start(2, 1.0, 1.5)))["a"]          # a pair that did not agree
    assert H.check_row(ROW, row(start(1, grids=(1600, 3200)), start(2)))["pair_to_3200"]


def test_sign_lines(tmp_path):
    got = H.signs("sa_rc_000: identical yes  solves looked at 6 of 6  bad nodes 0\n"
                  "sa_rc_001: identical yes  solves looked at 6 of 6  bad nodes 2\n"
                  "sa_rc_002: identical NO  solves looked at 6 of 6  bad nodes 0\n"
                  "sst_vrc_000: no accepted or check solve: none to check\n")
    assert [v[0] for v in got.values()] == [True, False, False, True]
    (tmp_path / "s").write_text("")
    with pytest.raises(SystemExit, match="refused"):
        H.main(tmp_path, tmp_path / "s")
