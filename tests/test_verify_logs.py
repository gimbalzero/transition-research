"""verify_logs compares results, not solver-path numbers (iteration counts, stop-test residuals)."""
import os
import sys
from importlib.metadata import version
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import pytest  # noqa: E402
import verify_logs as V  # noqa: E402

HEAD = "  grid (cells)  iters  C_f(0.97) err vs inc       C_D err vs CFL3D nut/nu max final dvel final dturb"
A = "        136x96    444   0.002719    -0.0037  0.002835      -0.0088      382.0    7.4e-12     9.6e-10"
B = "        136x96    391   0.002719    -0.0037  0.002835      -0.0088      382.0    5.0e-12     9.2e-10"


def test_iteration_count_under_header_is_not_compared():
    assert not V.same_line(A, B)                       # without the header the count is an ordinary number
    assert V.differing([HEAD, A], [HEAD, B]) == []


def test_results_on_the_same_line_are_still_compared():
    C = B.replace("382.0", "482.0")
    assert V.differing([HEAD, A], [HEAD, C]) == [(A, C)]


def test_labelled_inline_numbers():
    a = "cells 212x112  iters 1199  x_r/H 6.19290  final dvel 9.3e-09  dturb 8.8e-09"
    b = "cells 212x112  iters 1081  x_r/H 6.19290  final dvel 1.0e-08  dturb 8.8e-09"
    assert V.same_line(a, b)
    assert not V.same_line(a, b.replace("6.19290", "6.89290"))


def test_iteration_count_of_another_width_from_nightly():
    """Nightly 52732491771: 787 iterations against 1034, every result the same. A wider count takes one blank less."""
    a = "       272x192    787   0.002723    -0.0021  0.002855      -0.0018      381.1    8.3e-12     7.6e-10"
    b = "       272x192   1034   0.002723    -0.0021  0.002855      -0.0018      381.1    4.8e-12     8.4e-10"
    assert V.differing([HEAD, a], [HEAD, b]) == []
    assert not V.same_line(a, b)                                                    # only under its header
    for wrong in (b.replace("381.1", "481.1"), b.replace("272x192", "272y192"), b + " 1", b.replace("  381.1", "    nan")):
        assert V.differing([HEAD, a], [HEAD, wrong]) != []
    assert V.differing([HEAD, a], [HEAD, b.replace("      381.1", "     381.1")]) != []   # blanks before a result still count


def test_header_must_match_too():
    assert V.differing([HEAD, A], [HEAD.replace("iters", "steps"), B]) != []


def test_backstep_table_from_ci():
    head = "TMR level    cells iters   x_r/H vs CFL3D   C_f(-4) vs CFL3D U_c(-4) C_f/U_c^2 vs CFL3D   min C_f final dvel    dturb"
    a = "        3  212x112  1199   6.193  +0.0209  0.003336  +0.1201  1.0561  0.002991  +0.0043 -0.001834    9.3e-09  8.8e-09"
    b = "        3  212x112  1081   6.193  +0.0209  0.003336  +0.1201  1.0561  0.002991  +0.0043 -0.001834    1.0e-08  8.8e-09"
    assert V.differing([head, a], [head, b]) == []
    assert V.differing([head, a], [head, b.replace("6.193", "6.393")]) != []


def test_pinned_environment_is_installed():
    """The container that verifies logs must hold the pinned packages (a drift went unnoticed on 2026-12-11)."""
    expected = []
    if os.getenv("GITHUB_WORKFLOW") == "nightly" and os.getenv("GITHUB_JOB") == "canary":
        # The floating job must detect every drift, including a new pytest.
        # Missing packages still fail via version(). All other jobs require exact pins.
        for line in (V.ROOT / "requirements-turbmom.txt").read_text().splitlines():
            spec = line.partition("#")[0].strip()
            if spec:
                name, pin = spec.split("==")
                have = version(name)
                if have != pin:
                    expected.append(f"{name} {have} installed, {pin} pinned (requirements-turbmom.txt)")
    assert V.pin_mismatches() == expected


def test_floating_canary_reports_drift(monkeypatch):
    import importlib.metadata as metadata
    original = metadata.version
    monkeypatch.setenv("GITHUB_WORKFLOW", "nightly")
    monkeypatch.setenv("GITHUB_JOB", "canary")
    fake = lambda name: "99.0" if name == "numpy" else original(name)
    monkeypatch.setattr(metadata, "version", fake)
    monkeypatch.setattr(sys.modules[__name__], "version", fake)
    assert any(item.startswith("numpy 99.0 installed") for item in V.pin_mismatches())
    test_pinned_environment_is_installed()


def test_ci_lanes_cover_selected_logs_once():
    scripts = V.all_scripts()
    for selected in [scripts, [], scripts[:5]] + [V.shard(scripts, f"{i}/7") for i in range(7)]:
        lanes = V.replay_lanes(selected)
        assert sorted(s for group in lanes.values() for s in group) == sorted(selected)
        for name in V.AUDITS:
            script = f"validation/turbmom_r106_{name}.py"
            assert lanes[name] == ([script] if script in selected else [])
    for workflow in ("ci", "nightly"):
        source = (V.ROOT / ".github/workflows" / f"{workflow}.yml").read_text()
        assert "lane: [" + ", ".join(V.LANES) + "]" in source
        assert '--lane "${{ matrix.lane }}"' in source


def test_env_line_names_the_rounding_path():
    """The replay record names the CPU, numpy's SIMD dispatch and the OpenBLAS kernel: logs of ill-conditioned or
    cap-limited solves depend on them (reports/turbmom_ops/nightly_drift.md)."""
    line = V.env_line()
    assert line.startswith("python ") and ", commit " in line
    m = V.machine()
    assert any(x.startswith("numpy simd ") for x in m)
    if Path("/proc/cpuinfo").exists():
        assert any(x.startswith("cpu ") for x in m)


def _toy(tmp_path, monkeypatch, cls):
    """A one-line script printing 'value 1.00' whose committed .log says 'value 2.00'."""
    (tmp_path / "validation").mkdir()
    py = tmp_path / "validation" / "turbmom_toy.py"
    py.write_text("print('value 1.00')\n")
    py.with_suffix(".log").write_text("value 2.00\n")
    monkeypatch.setattr(V, "ROOT", tmp_path)
    monkeypatch.setattr(V, "machine_class", lambda: cls)
    return py


def test_class_reference_used_only_for_its_own_machine_class(tmp_path, monkeypatch, capsys):
    py = _toy(tmp_path, monkeypatch, "x86v3-haswell")
    assert not V.verify("validation/turbmom_toy.py", 60)                  # no class reference: the .log decides
    py.with_name("turbmom_toy.x86v3-haswell.log").write_text("value 1.00\n")
    assert V.verify("validation/turbmom_toy.py", 60)
    assert "[reference turbmom_toy.x86v3-haswell.log]" in capsys.readouterr().out
    monkeypatch.setattr(V, "machine_class", lambda: "x86v4-skylakex")     # another class still uses the .log
    assert not V.verify("validation/turbmom_toy.py", 60)
    monkeypatch.setattr(V, "machine_class", lambda: None)                 # unknown class: the .log
    assert not V.verify("validation/turbmom_toy.py", 60)


def test_class_reference_keeps_the_tolerance(tmp_path, monkeypatch):
    py = _toy(tmp_path, monkeypatch, "x86v3-haswell")
    py.with_name("turbmom_toy.x86v3-haswell.log").write_text("value 1.20\n")   # 20% off: still a DIFF
    assert not V.verify("validation/turbmom_toy.py", 60)


def test_save_diffs_keeps_the_fresh_output_and_changes_no_verdict(tmp_path, monkeypatch):
    py = _toy(tmp_path, monkeypatch, "x86v3-haswell")
    saved = tmp_path / "diffs"
    assert not V.verify("validation/turbmom_toy.py", 60) and not saved.exists()        # off by default
    monkeypatch.setattr(V, "SAVE_DIFFS", str(saved))
    assert not V.verify("validation/turbmom_toy.py", 60)                               # the same verdict
    assert (saved / "turbmom_toy.x86v3-haswell.log").read_text() == "value 1.00\n"
    assert py.with_suffix(".log").read_text() == "value 2.00\n"                       # the reference is untouched
    py.with_suffix(".log").write_text("value 1.00\n")
    (saved / "turbmom_toy.x86v3-haswell.log").unlink()
    assert V.verify("validation/turbmom_toy.py", 60) and not list(saved.iterdir())    # nothing saved when it agrees


def test_class_logs_are_not_scripts_of_their_own():
    names = V.all_scripts()
    assert all(Path(n).name.count(".") == 1 for n in names)


def test_machine_class_format():
    c = V.machine_class()
    assert c is None or (c.count("-") == 1 and c.split("-")[0] in ("x86v2", "x86v3", "x86v4"))


def test_records_are_listed_and_never_run(capsys, monkeypatch):
    """validation/records.txt (P1): append-only records print RECORD and are not run, even when named."""
    rec = V.records()
    assert "validation/turbmom_r113_f3_dev.py" in rec
    ran = []
    monkeypatch.setattr(V, "verify", lambda s, t: ran.append(s) or True)
    monkeypatch.setattr(sys, "argv", ["verify_logs.py", "validation/turbmom_r113_f3_dev.py"])
    assert V.main() == 0
    out = capsys.readouterr().out
    assert "RECORD validation/turbmom_r113_f3_dev.py" in out and ran == []
    assert (V.ROOT / "validation/turbmom_r113_f3_dev.log").exists()     # the record itself stays committed


def test_source_hash_is_provenance_and_the_rest_of_its_line_is_compared():
    ref = ["title", "source hash c7dcb07c60988bb7; levels B = FULL (mix_n 801)", "value 1.00"]
    new = ["title", "source hash 4f57153339bb0129; levels B = FULL (mix_n 801)", "value 1.00"]
    a, b, note = V.source_hash_note(ref, new)
    assert V.differing(a, b) == [] and "4f57153339bb0129" in note
    assert V.source_hash_note(ref, ref)[2] is None
    other = [new[0], new[1].replace("801", "1601"), new[2]]          # the settings after the hash still count
    assert len(V.differing(*V.source_hash_note(ref, other)[:2])) == 1
    wrong = new[:2] + ["value 2.00"]                                  # and so does every result
    assert len(V.differing(*V.source_hash_note(ref, wrong)[:2])) == 1
    # other hash lines (one solver file's hash, for example) stay strict
    a, b, note = V.source_hash_note(["solver sha256 c7dcb07c60988bb7"], ["solver sha256 4f57153339bb0129"])
    assert note is None and V.differing(a, b)


def test_a_timed_out_script_takes_its_workers_with_it(tmp_path):
    import os
    import subprocess
    import time
    script = tmp_path / "s.py"
    script.write_text("import subprocess, sys, time\np = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
                      f"open({str(tmp_path / 'pid')!r}, 'w').write(str(p.pid))\ntime.sleep(60)\n")
    with pytest.raises(subprocess.TimeoutExpired):
        V._run([sys.executable, str(script)], 5, dict(os.environ))
    pid = int((tmp_path / "pid").read_text())
    for _ in range(50):
        state = Path(f"/proc/{pid}/stat")
        if not state.exists() or state.read_text().rsplit(")", 1)[1].split()[0] == "Z":
            return
        time.sleep(0.1)
    raise AssertionError("the worker is still running")
