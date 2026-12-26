"""Run the plane-channel simulation (src/turbmom/chdns.py) with saved progress.  How to: reports/turbmom_ops/push/truth-library/howto.md.

    python tools/chdns_run.py OUT --T 10 [--Re 150 --Lx 4 --Lz 2 --Kx 63 --Kz 63 --N 96] [--start STATE.npz | --seed 1]

Lengths in half gaps (--Lx, --Lz in units of pi), time in h/u_tau.  Call it again with the same words to go on from OUT/ckpt.npz: the
resumed run gives the same bits.  Written into OUT:
    ckpt.npz          the state in double precision, every --save minutes
    snap_NNNNN.npz    states in single precision, every --snap time units
    series_NNN.npz    every --every steps: volume averages, the mean U, and the waves kx <= 4, |kz| <= 8 at nine heights
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.chdns import Channel  # noqa: E402

Y_PLUS = (5.0, 15.0, 30.0, 60.0)                                                 # and the same from the other wall, and the middle


def heights(Re):
    lo = [-1 + p / Re for p in Y_PLUS]
    return np.array(lo + [0.0] + [-y for y in lo[::-1]])


class Waves:
    """u, v, w of a few waves at a few heights, in the frame of the run (times exp(-i kx offset): in the wall frame)"""

    def __init__(self, sim, mx=4, mz=8):
        self.s, self.m, self.l = sim, np.arange(min(mx, sim.Kx) + 1), np.arange(-min(mz, sim.Kz), min(mz, sim.Kz) + 1)
        self.y = heights(1 / sim.nu)
        self.t = sim.basis.at(self.y)
        self.kx, self.kz = sim.kx[self.m][None, None], sim.kz[self.l][None, :, None]
        self.k2 = np.where(self.kx**2 + self.kz**2 == 0, 1, self.kx**2 + self.kz**2)

    def read(self):
        pick = np.ix_(self.l, self.m)
        a, b = self.s.a[:, pick[0], pick[1]], self.s.b[:, pick[0], pick[1]]
        v, dv, eta = (np.tensordot(f, c, (1, 0)) for f, c in ((self.t[0], a), (self.t[1], a), (self.t[3], b)))
        return np.stack([1j * (self.kx * dv - self.kz * eta) / self.k2, v, 1j * (self.kz * dv + self.kx * eta) / self.k2]).astype(np.complex64)


def start(p):
    """a new run: a flat-topped mean with large random waves.  It forgets this start; nothing of it is a result."""
    s = Channel(p.Re, p.Lx * np.pi, p.Lz * np.pi, p.Kx, p.Kz, p.N, frame=p.frame, flux=p.flux)
    if p.start:
        s.load(p.start)
        s.t = s.offset = 0.0
        s.steps = 0
    else:
        s.set_mean(lambda y: 15 * (1 - y**8))
        s.add_noise(3.0, p.seed)
    return s


def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    q.add_argument("out", type=Path)
    for name, kind, d in (("Re", float, 150.0), ("Lx", float, 4.0), ("Lz", float, 2.0), ("Kx", int, 63), ("Kz", int, 63), ("N", int, 96),
                          ("T", float, 10.0), ("cfl", float, 0.7), ("frame", float, 9.0), ("flux", float, None), ("snap", float, 0.25),
                          ("every", int, 10), ("save", float, 10.0), ("seed", int, 1), ("start", str, None)):
        q.add_argument("--" + name, type=kind, default=d)
    p = q.parse_args()
    p.out.mkdir(parents=True, exist_ok=True)
    words = {k: v for k, v in vars(p).items() if k not in ("out", "T", "save")}
    note, ck = p.out / "run.json", p.out / "ckpt.npz"
    if ck.exists():
        if json.loads(note.read_text()) != words:
            sys.exit(f"{p.out} holds a run with other settings: {note.read_text()}")
        s = Channel(p.Re, p.Lx * np.pi, p.Lz * np.pi, p.Kx, p.Kz, p.N, frame=p.frame, flux=p.flux).load(ck)
        print(f"resumed at t = {s.t:.4f}, step {s.steps}", flush=True)
    else:
        note.write_text(json.dumps(words))
        s = start(p)
    waves, rows, clock, t0, n0 = Waves(s), [], time.time(), time.time(), s.steps
    part = len([f for f in p.out.glob("series_*.npz") if np.load(f)["step"][-1] <= s.steps])

    def keep():
        nonlocal rows, part
        if rows:
            np.savez(p.out / f"series_{part:03d}.npz", y=waves.y, m=waves.m, l=waves.l, **{k: np.array([r[k] for r in rows]) for k in rows[0]})
            part += 1
            rows = []
        s.save(ck)
    while s.t < p.T:
        before = s.t
        s.step(cfl=p.cfl)
        if s.steps % p.every == 0:
            rows.append(dict(step=s.steps, offset=s.offset, U=s.U.copy(), waves=waves.read(), **s.summary()))
        if int(s.t / p.snap) > int(before / p.snap):
            s.save(p.out / f"snap_{int(s.t / p.snap):05d}.npz", single=True)
            r = s.summary()
            print(f"t {s.t:8.3f} step {s.steps:7d} Ub {r['Ub']:7.3f} k {r['k']:6.3f} eps {r['eps']:6.3f} walls {r['wall_low']:.3f} {r['wall_up']:.3f}"
                  f" s/step {(time.time() - t0) / (s.steps - n0):.3f}", flush=True)
        if time.time() - clock > 60 * p.save:
            keep()
            clock = time.time()
    keep()
    print(f"end at t = {s.t:.4f}, step {s.steps}", flush=True)


if __name__ == "__main__":
    main()
