"""Result 115, F8 (scorecard option apg_clip, off unless named): option off is bit-identical to the default path.

The default path is main a14199e (before the option existed). The option-off results (a sha256 of the APG inflow
arrays ya, ua, sa, la, nut0 for b1n and m18n, and one APG job: k-omega, b1n, apg_dx 0.04, x 600 and 1500) are compared,
bit for bit, with the same quantities from a14199e's src run fresh on the same machine (a subprocess on a git archive
of src and data/apg_bl_dns). A stored hash is machine-specific: GitHub's AVX2 runners give other last bits than an
AVX-512 host on both paths alike (reports/turbmom_ops/nightly_drift.md). Without a14199e in the history (a shallow
clone), the comparison falls back to per-machine-class references, and an unknown class fails.
"""
import functools
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
from turbmom import scorecard as SC  # noqa: E402
import verify_logs  # noqa: E402

BASE = "a14199e"
CASES = ("b1n", "m18n")
JOB_CFG = dict(apg_x=(600, 1500), apg_dx=0.04)
# a14199e's default path on each machine class (the fallback; both computed 2026-12-19, the second with the AVX2
# emulation of nightly_drift.md, which reproduces the runner's hash 5336287a...)
CLASS_REF = {
    "x86v4-skylakex": {"inflow": {"b1n": "4ec8d7b5effd24af", "m18n": "54459e796b957441"},
                       "job": [-0.08055419194902236, 0.040095678230998466]},
    "x86v3-haswell": {"inflow": {"b1n": "5336287a24d29da9", "m18n": "ea9b5abe87839ed0"},
                      "job": [-0.08055419195496594, 0.04009567823414506]},
}
PROBE = """
import hashlib, json, sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/src")
from turbmom import scorecard as SC
def _h(out):
    h = hashlib.sha256()
    for a in out[5:]:
        h.update(np.ascontiguousarray(a, dtype=float).tobytes())
    return h.hexdigest()[:16]
cfg = dict(SC.FULL, apg_x=(600, 1500), apg_dx=0.04)
assert SC.__file__.startswith(sys.argv[1])
print(json.dumps({"inflow": {c: _h(SC._apg_inflow(c)) for c in ("b1n", "m18n")},
                  "job": SC._job(SC.resolve("komega"), "apg", "b1n", cfg)["err"]}))
"""


def _h(out):
    h = hashlib.sha256()
    for a in out[5:]:
        h.update(np.ascontiguousarray(a, dtype=float).tobytes())
    return h.hexdigest()[:16]


@functools.lru_cache(maxsize=1)
def default_path():
    """a14199e's results on this machine, or the class reference when a14199e is not in the history."""
    have = subprocess.run(["git", "cat-file", "-e", BASE + "^{commit}"], cwd=ROOT, capture_output=True).returncode == 0
    if not have:
        cls = verify_logs.machine_class()
        assert cls in CLASS_REF, f"{BASE} not in the history and no class reference for machine class {cls}"
        return CLASS_REF[cls]
    tmp = tempfile.mkdtemp(prefix="r115_base_")
    try:
        tar = subprocess.run(["git", "archive", BASE, "src", "data/apg_bl_dns"], cwd=ROOT, capture_output=True,
                             check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(tar)) as t:
            t.extractall(tmp, filter="data")
        r = subprocess.run([sys.executable, "-I", "-c", PROBE, tmp], capture_output=True, text=True,
                           env=dict(os.environ), check=True)
        return json.loads(r.stdout.strip().splitlines()[-1])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_inflow_option_off_bit_identical():
    ref = default_path()["inflow"]
    for case in CASES:
        assert _h(SC._apg_inflow(case)) == ref[case]
        assert _h(SC._apg_inflow(case, None, False)) == ref[case]


def test_apg_job_option_off_bit_identical():
    ref = default_path()["job"]
    cfg = dict(SC.FULL, **JOB_CFG)
    assert SC._job(SC.resolve("komega"), "apg", "b1n", cfg)["err"] == ref
    assert SC._job(SC.resolve("komega"), "apg", "b1n", dict(cfg, apg_clip=False))["err"] == ref


def test_class_references_are_a14199e_here():
    """The fallback table holds a14199e's values: on a class it lists, the fresh run must agree with it."""
    cls = verify_logs.machine_class()
    if cls in CLASS_REF and subprocess.run(["git", "cat-file", "-e", BASE + "^{commit}"], cwd=ROOT,
                                           capture_output=True).returncode == 0:
        assert default_path() == CLASS_REF[cls]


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
