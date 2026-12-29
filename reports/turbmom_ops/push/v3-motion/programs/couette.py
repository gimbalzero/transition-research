"""Couette flow in a small box: the channel program with walls moving at -1 and +1 (velocity in wall speeds, length in half gaps, nu = 1/Re).
    python couette.py NAME Lx/pi Lz/pi Kx Kz N seed T      goes on from the last save; lines and rules: ../page.md section 3
Kept per half time unit: t, stress of each wall, swirl energy, total loss, input.  Saved every 250 units."""
import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom.chdns import Channel  # noqa: E402

RE = 400.0


class Couette(Channel):
    """total mean = y + sum U_j chi_j(y); y needs no viscous term and no force"""
    def synth(self, *a, **k):
        uh, oh = super().synth(*a, **k)
        uh[0, :, 0, 0] += self.y
        oh[2, :, 0, 0] -= 1.0
        return uh, oh

    def reading(self):
        s = self.summary()
        low, up = s["wall_low"] + self.nu, -s["wall_up"] + self.nu            # nu dU/dy on each wall
        # loss of the mean: nu/2 int (1 + U')^2 = nu/2 (2 + int U'^2), since U vanishes on both walls
        return [self.t, low, up, s["k"], s["eps"] + s["eps_mean"] + self.nu, 0.5 * (low + up)]


def main():
    name, lx, lz, Kx, Kz, N, seed, T = sys.argv[1], *map(float, sys.argv[2:4]), *map(int, sys.argv[4:8]), float(sys.argv[8])
    out = Path(os.environ.get("V3_OUT", ROOT / "runs" / "v3"))
    out.mkdir(parents=True, exist_ok=True)
    state, series = out / f"{name}.state.npz", out / f"{name}.series.npy"
    guard = RowGuard("v3 " + name)
    with guard.solve("couette", Re_c=RE) as g:
        s = Couette(RE, lx * np.pi, lz * np.pi, Kx, Kz, N, push=0.0)
        if state.exists():
            s.load(state)
            rows = np.load(series).tolist()
        else:
            s.add_noise(0.2, seed)
            rows = [s.reading()]
        dead = False
        while s.t < T - 1e-9 and not dead:
            end = 250.0 * np.floor(s.t / 250 + 1 + 1e-9)
            while s.t < end - 1e-9 and not dead:
                half = 0.5 * np.floor(s.t / 0.5 + 1 + 1e-9)
                s.step(cfl=0.8, dt_max=min(0.05, max(half - s.t, 1e-6)))
                if half - s.t < 1e-7:
                    s.t = half
                    rows.append(s.reading())
                    dead = rows[-1][3] < 1e-4
            s.save(state)
            np.save(series, np.array(rows))
        g.result(Re_c=RE)
    guard.close()
    print(json.dumps(dict(name=name, box=[lx, lz], net=[Kx, Kz, N], seed=seed, t=s.t, died=dead)), flush=True)


if __name__ == "__main__":
    main()
