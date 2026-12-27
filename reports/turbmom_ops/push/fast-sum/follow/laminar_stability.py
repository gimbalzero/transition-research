"""Is laminar flow linearly stable on the nets of the way up? Largest growth rate of the exact linear operator on the laminar profile, by wave. Linear algebra only, no closure, no solve."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "2"
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "src"))
from turbmom import v2_bench as B, v2_bench_run as Go
def rate(net, Nv, Re):
    class C(B.Channel):
        def _pressure(self, Nv): pass
    ch = C(net, Nv, 1 / Re, threads=2); U = ch.push(np.zeros((2, ch.nw, ch.n, ch.n))) / (ch.nu * ch.mu); g = np.linalg.eigvals(ch.linear(U)[:, 1:]).real.max((0, 2)); i = int(np.argmax(g)); return g[i], ch.kx[i + 1], ch.kz[i + 1]
for Re in (150., 107., 108.):
    for name in ("A", "B1", "B2"):
        Kx, Kz, box, Nv = Go.SIZES[name]
        for n in (Nv, Nv + 12): g = rate(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), n, Re); print(f"Re_tau {Re:g} net {name}, {n} modes: largest growth rate {g[0]:+.4f} at (kx, kz) = ({g[1]:.2f}, {g[2]:.2f})")
    g = rate(B.Even(1, 1, 2 * np.pi / 1.02, 1.), 60, Re); print(f"Re_tau {Re:g}, the wave kx = 1.02, 60 modes (critical Re 5772 is Re_tau 107.4): largest {g[0]:+.4f} at ({g[1]:.2f}, {g[2]:.2f})", flush=True)
