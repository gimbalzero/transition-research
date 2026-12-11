"""Sealed held-out vault (tools/vault.py): seal -> reveal round trip, tamper detection, freeze gating, scoring.

All data here are dummies in a throwaway git repository; no real target is sealed.
"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import vault  # noqa: E402

DUMMY = {"targets": [
    {"row": "dummy step", "quantity": "x_r/H", "units": "-", "value_band": [6.0, 6.6], "source": "dummy source A"},
    {"row": "dummy hill", "quantity": "x_reat/H", "units": "-", "value_band": [4.4, 4.8], "source": "dummy source B"},
]}


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True,
                   env={"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "t",
                        "GIT_COMMITTER_EMAIL": "t@example.invalid", "HOME": str(repo), "PATH": "/usr/bin:/bin"})


@pytest.fixture
def repo(tmp_path):
    r = tmp_path / "repo"
    r.mkdir()
    git(r, "init", "-q")
    (r / "README").write_text("x\n")
    git(r, "add", "README")
    git(r, "commit", "-qm", "init")
    return r


@pytest.fixture
def sealed(repo, tmp_path):
    tj = tmp_path / "targets.json"
    tj.write_text(json.dumps(DUMMY))
    pt = vault.seal(repo, "dummy", tj, today="2026-12-11")
    ptp = tmp_path / "plain.json"  # outside the repository, as the parent keeps it in Drive
    ptp.write_text(json.dumps(pt))
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "seal dummy vault")
    return repo, ptp


def reserve(repo, text="# Result 999: dummy rule frozen\n"):
    p = repo / "reports/turbmom_results/R999.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


def test_seal_writes_hashes_not_plaintext(sealed):
    repo, ptp = sealed
    commit_p, revealed_p = vault.paths(repo, "dummy")
    text = commit_p.read_text()
    c = json.loads(text)
    assert [t["row"] for t in c["targets"]] == ["dummy step", "dummy hill"]
    assert all(len(t["sha256"]) == 64 for t in c["targets"])
    assert "6.6" not in text and "dummy source" not in text and '"salt"' not in text
    assert all(set(t) == {"row", "quantity", "units", "sha256"} for t in c["targets"])
    assert not revealed_p.exists()
    salts = [t["salt"] for t in json.loads(ptp.read_text())["targets"]]
    assert len(set(salts)) == 2 and all(len(s) == 32 for s in salts)


def test_seal_refuses_reuse(sealed, tmp_path):
    repo, _ = sealed
    tj = tmp_path / "t2.json"
    tj.write_text(json.dumps(DUMMY))
    with pytest.raises(vault.VaultError, match="already exists"):
        vault.seal(repo, "dummy", tj)


def test_seal_rejects_bad_band(repo, tmp_path):
    tj = tmp_path / "bad.json"
    tj.write_text(json.dumps([dict(DUMMY["targets"][0], value_band=[2.0, 1.0])]))
    with pytest.raises(vault.VaultError, match="low <= high"):
        vault.seal(repo, "bad", tj)


def test_round_trip_reveal_records_reservation_commit(sealed):
    repo, ptp = sealed
    res = reserve(repo)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "R999 reservation")
    head = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    r = vault.reveal(repo, "dummy", ptp, res, today="2026-12-12")
    assert r["reservation_commit"] == head
    assert r["reservation"] == "reports/turbmom_results/R999.md"
    assert r["first_reveal"] == "2026-12-12" and r["blind"] is False
    assert r["targets"][1]["value_band"] == [4.4, 4.8]
    assert vault.verify(repo, "dummy")
    # the first reveal date is permanent
    with pytest.raises(vault.VaultError, match="already revealed on 2026-12-12"):
        vault.reveal(repo, "dummy", ptp, res)


def test_reveal_before_freeze_refused(sealed):
    repo, ptp = sealed
    res = reserve(repo)  # written but NOT committed
    with pytest.raises(vault.VaultError, match="not in git history"):
        vault.reveal(repo, "dummy", ptp, res)
    assert not vault.paths(repo, "dummy")[1].exists()


def test_reveal_refuses_uncommitted_reservation_edit(sealed):
    repo, ptp = sealed
    res = reserve(repo)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "R999 reservation")
    res.write_text(res.read_text() + "changed after freeze\n")
    with pytest.raises(vault.VaultError, match="uncommitted changes"):
        vault.reveal(repo, "dummy", ptp, res)


def test_reveal_refuses_unsealed_commit_file(repo, tmp_path):
    tj = tmp_path / "t.json"
    tj.write_text(json.dumps(DUMMY))
    ptp = tmp_path / "p.json"
    ptp.write_text(json.dumps(vault.seal(repo, "dummy", tj)))
    res = reserve(repo)
    git(repo, "add", str(res))
    git(repo, "commit", "-qm", "reservation only")
    with pytest.raises(vault.VaultError, match="commit file .* not in git history"):
        vault.reveal(repo, "dummy", ptp, res)


@pytest.mark.parametrize("field,value", [("value_band", [6.0, 6.7]), ("source", "another source"),
                                         ("salt", "0" * 32), ("row", "renamed step")])
def test_tamper_detection_plaintext(sealed, field, value):
    repo, ptp = sealed
    res = reserve(repo)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "R999 reservation")
    pt = json.loads(ptp.read_text())
    pt["targets"][0][field] = value
    ptp.write_text(json.dumps(pt))
    with pytest.raises(vault.VaultError, match="TAMPER CHECK FAILED"):
        vault.reveal(repo, "dummy", ptp, res)
    assert not vault.paths(repo, "dummy")[1].exists()


def test_tamper_detection_dropped_target(sealed):
    repo, ptp = sealed
    res = reserve(repo)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "R999 reservation")
    pt = json.loads(ptp.read_text())
    pt["targets"] = pt["targets"][:1]
    ptp.write_text(json.dumps(pt))
    with pytest.raises(vault.VaultError, match="2 targets, plaintext has 1"):
        vault.reveal(repo, "dummy", ptp, res)


def test_tamper_detection_commit_file_rewritten(sealed, tmp_path):
    """Re-sealing in place (new hashes committed over the old ones) is caught by the single-commit rule."""
    repo, ptp = sealed
    commit_p = vault.paths(repo, "dummy")[0]
    c = json.loads(commit_p.read_text())
    c["targets"][0]["sha256"] = "f" * 64
    commit_p.write_text(json.dumps(c))
    git(repo, "commit", "-qam", "edit hashes")
    res = reserve(repo)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "R999 reservation")
    with pytest.raises(vault.VaultError, match="changed after sealing"):
        vault.reveal(repo, "dummy", ptp, res)


def test_score(sealed, tmp_path):
    repo, ptp = sealed
    with pytest.raises(vault.VaultError, match="not revealed"):
        vault.score(repo, "dummy", ptp)
    res = reserve(repo)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "R999 reservation")
    vault.reveal(repo, "dummy", ptp, res)
    rj = tmp_path / "results.json"
    rj.write_text(json.dumps({"rule": "dummy rule", "commit": "abc123",
                              "predictions": [{"row": "dummy step", "quantity": "x_r/H", "value": 6.3},
                                              {"row": "dummy hill", "quantity": "x_reat/H", "value": 5.2}]}))
    s = vault.score(repo, "dummy", rj)
    assert (s["passed"], s["total"]) == (1, 2)
    assert [r["passed"] for r in s["rows"]] == [True, False]
    assert "1/2 pass" in vault.format_score(s)
    # a row the rule cannot run (missing or null) counts as failed; the band edges count as inside
    rj.write_text(json.dumps({"predictions": {"dummy step | x_r/H": 6.0, "dummy hill": None}}))
    s = vault.score(repo, "dummy", rj)
    assert [r["passed"] for r in s["rows"]] == [True, False]
    assert "cannot run" in vault.format_score(s)


def test_cli_status_and_plaintext_guard(sealed, tmp_path):
    repo, _ = sealed
    r = subprocess.run([sys.executable, str(ROOT / "tools/vault.py"), "--root", str(repo), "status"],
                       capture_output=True, text=True)
    assert r.returncode == 0 and "dummy: sealed 2026-12-11, 2 targets, SEALED (blind)" in r.stdout
    tj = tmp_path / "t.json"
    tj.write_text(json.dumps(DUMMY))
    r = subprocess.run([sys.executable, str(ROOT / "tools/vault.py"), "--root", str(repo), "seal", "x", str(tj),
                        "--plaintext-out", str(repo / "leak.json")], capture_output=True, text=True)
    assert r.returncode == 2 and "outside the repository" in r.stderr
    assert not (repo / "leak.json").exists()


def test_repository_vault_has_no_plaintext():
    """Nothing in the committed vault directory may carry a salt unless it is a revealed file."""
    d = ROOT / vault.VAULT_REL
    for p in d.glob("*.json"):
        if p.name.endswith(".revealed.json"):
            continue
        assert '"salt"' not in p.read_text(), f"{p} looks like plaintext"
