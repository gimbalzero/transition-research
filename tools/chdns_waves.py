"""A small file with the histories of a few waves, from the series files of a channel run (tools/chdns_run.py).

    python tools/chdns_waves.py RUN_DIR OUT [--waves 0,8 1,4 2,4 4,8] [--every 2]

Written: OUT_waves.npz with t, y+ (from the lower wall, both halves), index [wave, (kx, kz)], kx and kz in 1/h, waves [time, (u v w), height, wave]
as seen in the WALL frame, and Ub(t) and the wall stresses.  Indices count waves in the box: the same index is another length in another box."""
import argparse
import json
from pathlib import Path

import numpy as np

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("run", type=Path)
p.add_argument("out")
p.add_argument("--waves", nargs="+", default=["0,8", "1,4", "2,4", "4,8"])
p.add_argument("--every", type=int, default=2)
q = p.parse_args()

parts = [np.load(f) for f in sorted(q.run.glob("series_*.npz"))]
step = np.concatenate([d["step"] for d in parts])
_, keep = np.unique(step, return_index=True)                                 # a resumed run may have written a step twice
keep = keep[:: q.every]
get = lambda k: np.concatenate([d[k] for d in parts])[keep]                  # noqa: E731
snap = np.load(sorted(q.run.glob("snap_*.npz"))[-1])
nu, Lx, Lz = 1 / float(snap["Re_tau"]), float(snap["Lx"]), float(snap["Lz"])
m, l = parts[0]["m"], parts[0]["l"]
index = np.array([[int(x) for x in w.split(",")] for w in q.waves])
im, il = [int(np.flatnonzero(m == a)[0]) for a, _ in index], [int(np.flatnonzero(l == b)[0]) for _, b in index]
waves = np.concatenate([d["waves"][:, :, :, il, im] for d in parts])[keep]   # [time, comp, height, wave]
kx = 2 * np.pi * index[:, 0] / Lx
waves = waves * np.exp(-1j * kx * get("offset")[:, None, None, None])
np.savez_compressed(q.out + "_waves.npz", t=get("t"), yplus=(1 + parts[0]["y"]) / nu, index=index, kx=kx, kz=2 * np.pi * index[:, 1] / Lz,
                    waves=waves.astype(np.complex64), Ub=get("Ub").astype(np.float32), wall_low=get("wall_low").astype(np.float32),
                    wall_up=get("wall_up").astype(np.float32))
print(f"{len(keep)} times, t {get('t')[0]:.2f} to {get('t')[-1]:.2f}, waves {' '.join(q.waves)}: {q.out}_waves.npz")
