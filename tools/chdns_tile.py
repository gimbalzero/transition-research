"""Start state of a box twice as long and wide: a saved state repeated twice each way, then random waves of 1% that break the repetition.

    python tools/chdns_tile.py STATE.npz OUT.npz --seed 13

Wave (l, m) of the small box is wave (2l, 2m) of the large one; all others start at zero.  Before the noise goes in, the mean and the
stresses at every height must equal those of the small box to round-off, and the field must repeat; otherwise nothing is written."""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.chdns import Channel, from_file  # noqa: E402


def tile(s):
    z = Channel(1 / s.nu, 2 * s.Lx, 2 * s.Lz, 2 * s.Kx + 1, 2 * s.Kz + 1, s.basis.N, frame=s.frame)
    l = np.arange(-s.Kz, s.Kz + 1)  # noqa: E741
    for src, dst in ((s.a, z.a), (s.b, z.b)):
        dst[np.ix_(range(len(src)), 2 * l, 2 * np.arange(s.nx))] = src[np.ix_(range(len(src)), l, range(s.nx))]
    z.U[:], z.W[:] = s.U, s.W
    return z


def profiles(s):
    u = s.synth(frame=0.0)[0]
    pair = lambda i, j: np.einsum("lm,qlm,qlm->q", np.broadcast_to(s.weight, s.k2.shape), u[i], u[j].conj()).real - (u[i][:, 0, 0] * u[j][:, 0, 0].conj()).real  # noqa: E731
    return np.stack([u[0, :, 0, 0].real, u[2, :, 0, 0].real, pair(0, 0), pair(1, 1), pair(2, 2), pair(0, 1)])


def check(s, z):
    """largest difference of the profiles over their largest value; the same for the repetition of v across half the box, one plane"""
    p, q = profiles(s), profiles(z)
    e = (np.abs(p - q).max(1) / np.maximum(np.abs(p).max(1), 1e-300))[[0, 2, 3, 4, 5]].max()
    v = z.synth(frame=0.0)[0][1, z.nq // 3]
    odd = (np.arange(z.nx) % 2 == 1)[None, :] | (z.l % 2 != 0)[:, None]
    return float(e), float(np.abs(v[odd]).max() / np.abs(v).max())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("state")
    p.add_argument("out")
    p.add_argument("--seed", type=int, default=13)
    p.add_argument("--noise", type=float, default=0.01, help="rms of the added waves over the rms velocity of the state")
    q = p.parse_args()
    s = from_file(q.state)
    z = tile(s)
    e, r = check(s, z)
    print(f"before the noise: profiles differ by {'less than 1e-12' if e < 1e-12 else f'{e:.1e}'}, waves that break the repetition {r:.1e}")
    if e >= 1e-12 or r != 0:
        sys.exit("NOT WRITTEN: the repeated state isn't the state")
    k = (s.weight * s.energy_by_wave()[0]).sum()
    z.add_noise(q.noise * np.sqrt(k / 1.5), q.seed)
    kz = (z.weight * z.energy_by_wave()[0]).sum()
    z.save(q.out)
    print(f"written: {2 * z.Kx + 1} x {z.nz} waves, degree {z.basis.N}; energy of the swirls changed by {100 * (kz / k - 1):+.3f}% by the noise")


if __name__ == "__main__":
    main()
