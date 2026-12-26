"""tools/exact_check_uncut.py on made-up random fields and numbers with a known answer (no flow)"""
import hashlib
import subprocess
import sys

import numpy as np
import pytest
from test_exact_check import ROOT, call, snapshots

sys.path.insert(0, str(ROOT / "tools"))
import exact_check_uncut as u  # noqa: E402

NAMES = ("main", "ages", "border5", "border7", "modes", *(f"left{g}" for g in range(5)))
LOG = "E1  x | hold\nE2  x | hold\nE3  x: {'a': 'misses', 'b': 'misses', 'c': 'misses'}\nE6  energy falls\nthe wobble of x\n"


def run(*a, ok=True):
    r = subprocess.run([sys.executable, str(ROOT / "tools/exact_check_uncut.py"), *map(str, a)], capture_output=True, text=True)
    assert (r.returncode == 0) == ok, r.stderr[-2000:]
    return r.stdout + r.stderr


def test_end_to_end(tmp_path):
    sums, out, listed, log = (tmp_path / x for x in ("sums", "out", "list", "log"))
    snapshots(tmp_path / "run", 200)
    for Nv in (14, 18):
        call("sample", tmp_path / "run", sums, "--Nv", Nv, "--t0", 10, "--t1", 60)
    side = ("--Nv", 14, "--first", 0.05, "--ratio", 1.8)
    call("form", sums, "--name", "ages", *side)

    def exact(name):
        files, n = u.t.blocks(sums, 18 if name == "modes" else 14)
        pick = set(range(20)) - (u.t.groups(20)[int(name[4:])] if name.startswith("left") else set())
        return u.t.mean_of(files, n, pick, ["N"])["N"].astype(np.complex64)

    def write(where, name, c, last=1.0, made=0.0):
        x = exact(name)
        u.t.put(where / f"form_{name}.npz", N=c * x, short=last * c * x, made=made, Nv=18 if name == "modes" else 14, maps=0, uncertified=0, leave=int(name[4:]) if name.startswith("left") else -1)
    real = np.load(sums / "form_ages.npz")["N"]
    for name in NAMES:
        write(sums, name, 1.3)
    listed.write_text("".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}\n" for f in sorted(sums.glob("*.npz"))))
    log.write_text(LOG)
    assert "equal the committed" in run("prepare", sums, out, listed)
    text = run("form", out, "--name", "ages", *side)                     # the real run: another answer than with the cut, all blocks in breach at first
    a, b = np.load(out / "form_ages.npz"), np.load(out / "breach_ages.npz")["breach"]
    assert "by age" in text and np.abs(a["N"] - real).max() > 1e-3 * np.abs(real).max() and b[0, 0] > 0 and abs(a["made"]) < 1e-4
    u.t.put(out / "breach_main.npz", breach=b)

    # known answers: 1.1 and 1.3 times the exact side: r and d change by -0.2; then a small move, noise in the fifths, and each reason for no answer
    def answer(**odd):
        for name in NAMES:
            write(out, name, **{"c": 1.1, **odd.get(name, {})})
        return run("change", sums, out, listed, log, "--Nv", 14)
    text = answer()
    assert text.count("changes r on") == 3 and text.count("by -0.200 +- 0.000. This doesn't choose") == 6 and "->" not in text and "misses here" not in text
    text = answer(**{n: dict(c=1.301 + (0.01 * (-1) ** int(n[4:]) if n.startswith("left") else 0)) for n in NAMES})
    assert text.count("by less than 0.0") == 6 and "doesn't choose" not in text
    for odd, why in ((dict(main=dict(last=1.05)), "the last three ages"), (dict(modes=dict(c=1.15)), "the numerics move it"), (dict(left3=dict(made=2e-4)), "the energy made"), (dict(left2=dict(c=np.nan)), "isn't finite")):
        assert answer(**odd).count(why) >= 3, why
    log.write_text(LOG.replace("E2  x | hold", "E2  x | no"))
    assert "don't all hold" in run("change", sums, out, listed, log, "--Nv", 14, ok=False)
    write(sums, "main", 1.2)
    assert "isn't the file of the log" in run("prepare", sums, tmp_path / "again", listed, ok=False)


def test_stop_and_resume(tmp_path):
    snapshots(tmp_path / "run", 1)
    ch = u.t.setup(tmp_path / "run", 14)[1]
    a = np.random.default_rng(0).standard_normal((2, ch.nw, ch.n, ch.n))
    R, um = a @ a.transpose(0, 1, 3, 2) + 0j, np.zeros(ch.phi.shape[1])
    s = u.t.ages_of(0.03, 1.3)
    whole = u.Uncut()
    N, = u.ec.form(ch, whole, um, R, (s, [np.arange(len(s))]))

    class Stops(u.Uncut):
        def step(self, d):
            if len(self.breach) == 12:
                raise KeyboardInterrupt
            return super().step(d)
    with pytest.raises(KeyboardInterrupt):
        u.ec.form(ch, Stops(), um, R, (s, [np.arange(len(s))]), tmp_path / "part.npz")
    again = u.Uncut()
    M, = u.ec.form(ch, again, um, R, (s, [np.arange(len(s))]), tmp_path / "part.npz")
    assert np.array_equal(N, M) and whole.breach == again.breach and len(again.breach) == len(s) - 1
