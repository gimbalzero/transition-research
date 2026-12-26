"""Do a saved state's coefficients belong to the basis this machine makes?  The basis functions come from an eigenvalue solver, and their signs differ between processor classes (OPENBLAS_CORETYPE shows it).
    python tools/v2_bench_basis.py STATE [restart=4.60]
For a real-time state: largest <uv> of every R it still holds, worked out in today's basis, against what the run wrote down at that time; and bulk velocity and energy of its last moment.  With restart=t the births
before and after t are read apart.  Prints relative differences only, no value of the flow.  Reads the file, changes nothing."""
import os
import pickle
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src")]
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402


def fingerprint(ch):
    """the basis at three heights, signs included; and the largest entry of every flow field of one wave"""
    return np.r_[ch.phi[[0, len(ch.y) // 3, ch.nh - 1]].ravel(), ch.f[:, 1].reshape(2, -1, ch.n)[:, ::7].real.ravel(), ch.f[:, 1].reshape(2, -1, ch.n)[:, ::7].imag.ravel()]


def same(ch, mark):
    now = fingerprint(ch)
    return now.shape == np.shape(mark) and np.abs(now - mark).max() < 1e-8 * np.abs(now).max()


def mismatch(ch, st):
    """time, relative miss of largest <uv> for every birth kept; the last moment's bulk velocity and energy"""
    track = np.array(st["track"], float)
    n = len(track) - 1
    miss = []
    for j, R in enumerate(st["old"], 1):                                 # born j steps ago
        if j <= n:
            uv = track[n - j, 3]
            miss.append((track[n - j, 0], abs(np.abs(ch.stress(R)).max() / uv - 1)))
    end = [abs((ch.phi.T @ ch.w) @ st["U"] / 2 / track[-1, 1] - 1), abs(ch.total(st["R"]) / track[-1, 2] - 1), abs(np.abs(ch.stress(st["R"])).max() / track[-1, 3] - 1)]
    return np.array(miss).reshape(-1, 2), end


if __name__ == "__main__":
    with open(sys.argv[1], "rb") as f:
        st = pickle.load(f)
    n = st["R"].shape[-1]
    size = {29: ("A", 150.0), 13: ("test", 20.0)}[n]
    Kx, Kz, box, Nv = Go.SIZES[size[0]]
    ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / size[1])
    miss, end = mismatch(ch, st)
    print("last moment, today's basis against the run's own record: bulk velocity %.0e, energy %.0e, largest <uv> %.0e" % tuple(end))
    t = [float(x.split("=")[1]) for x in sys.argv[2:] if x.startswith("restart=")]
    for name, pick in (("births before the restart", miss[:, 0] < t[0] - 1e-6), ("births from the restart on", miss[:, 0] >= t[0] - 1e-6)) if t else (("all births kept", miss[:, 0] >= 0),):
        print("%s: %d, largest <uv> off by at most %s" % (name, pick.sum(), "%.0e" % miss[pick, 1].max() if pick.any() else "-"))
    bad = max(end + list(miss[:, 1])) > 1e-9
    print("BASIS DIFFERS: this state isn't used" if bad else "same basis throughout")
