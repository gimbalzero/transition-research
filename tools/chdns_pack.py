"""A saved state small enough for git, to carry a start to another machine: every wave rounded, then packed.

    python tools/chdns_pack.py pack STATE.npz OUT.xz [--bits 9]
    python tools/chdns_pack.py unpack IN.xz STATE.npz

Rounding step: 2^-bits of the rms, over all waves, of each basis function's coefficients; U and W are kept exactly.  v and eta are the unknowns, so
the rounded field has zero divergence and no slip as before.  'pack' prints how far the stresses move, as ratios only, and the hash of both files."""
import argparse
import hashlib
import io
import lzma
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pack(src, out, bits):
    d = {}
    with np.load(src) as f:
        for k in f.files:
            if k not in "ab":
                d[k] = f[k]
                continue
            x = f[k].astype(complex)
            step = np.sqrt((np.abs(x) ** 2).mean((1, 2))) * 2.0**-bits
            q = np.rint(np.stack([x.real, x.imag]) / np.where(step > 0, step, 1)[None, :, None, None])
            if np.abs(q).max() > 2**31 - 1:
                sys.exit("a coefficient doesn't fit: fewer bits")
            d[k + "_step"], d[k + "_int"] = step, q.astype(np.int32)
    b = io.BytesIO()
    np.savez(b, **d)
    Path(out).write_bytes(lzma.compress(b.getvalue(), preset=6))


def unpack(src, out):
    d = {}
    with np.load(io.BytesIO(lzma.decompress(Path(src).read_bytes()))) as f:
        for k in f.files:
            if k.endswith("_int"):
                q = f[k]
                d[k[0]] = (q[0] + 1j * q[1]) * f[k[0] + "_step"][:, None, None]
            elif not k.endswith("_step"):
                d[k] = f[k]
    with open(out, "wb") as g:
        np.savez(g, **d)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=("pack", "unpack"))
    p.add_argument("src")
    p.add_argument("out")
    p.add_argument("--bits", type=int, default=9)
    q = p.parse_args()
    if q.what == "unpack":
        unpack(q.src, q.out)
        return print(f"written {q.out}")
    from chdns_tile import profiles
    from turbmom.chdns import from_file

    pack(q.src, q.out, q.bits)
    back = str(q.out) + ".back.npz"
    unpack(q.out, back)
    a, b = profiles(from_file(q.src)), profiles(from_file(back))
    Path(back).unlink()
    for name, i in (("uu", 2), ("vv", 3), ("ww", 4), ("uv", 5)):
        print(f"{name}: moved by at most {np.abs(a[i] - b[i]).max() / np.abs(a[i]).max():.1e} of its largest value")
    print(f"U: moved by {np.abs(a[0] - b[0]).max() / np.abs(a[0]).max():.1e}\n{q.src}  sha256 {sha(q.src)}\n{q.out}  {Path(q.out).stat().st_size} bytes  sha256 {sha(q.out)}")


if __name__ == "__main__":
    main()
