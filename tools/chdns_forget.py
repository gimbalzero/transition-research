"""Has box E forgotten that it began as box A four times over?  (amendment_E.md)

    python tools/chdns_forget.py RUN_DIR --t0 10

Waves with an odd number along x or z don't exist in the small box: they begin at zero plus the noise.  For their share of the energy of the
swirls, and for the bulk speed, the first half of the averaging time is compared with the second (intervals: C1, as in chdns_marks.py).
Only the share and per cent differences are printed, never the bulk speed."""
import argparse
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from chdns_marks import Run  # noqa: E402

from turbmom.chdns import from_file  # noqa: E402


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("run", type=Path)
    p.add_argument("--t0", type=float, default=10.0)
    q = p.parse_args()
    files, s, rows = sorted(q.run.glob("snap_*.npz")), None, []
    for f in files:
        s = from_file(f) if s is None else s.load(f)
        e = s.weight * s.energy_by_wave()[0]
        e[0, 0] = 0
        odd = (np.arange(s.nx) % 2 == 1)[None, :] | (np.abs(s.l) % 2 == 1)[:, None]
        rows.append((s.t, e[odd].sum() / e.sum(), s.summary()["Ub"]))
    t, share, bulk = np.array(rows).T
    print("share of the odd waves at t = " + ", ".join(f"{t[i]:.1f}: {share[i]:.4f}" for i in sorted({int(np.argmin(np.abs(t - x))) for x in (0, 1, 2, 3, 5, 10)})))
    keep = t >= q.t0
    t, share, bulk = t[keep], share[keep], bulk[keep]
    span = t[-1] - t[0] + float(np.median(np.diff(t)))
    cut, half = t < t[0] + span / 2, lambda x, c: Run.half_width(SimpleNamespace(t=t, span=span), x[c], t[c], span / 2)
    for name, x in (("share of the odd waves", share), ("bulk speed", bulk)):
        d, h = 100 * (x[cut].mean() - x[~cut].mean()) / x.mean(), 100 * np.hypot(half(x, cut), half(x, ~cut)) / x.mean()
        print(f"{name}: first half minus second {d:+.2f}% +- {h:.2f}%: {'too short to tell' if not np.isfinite(h) else 'none seen' if abs(d) <= h else 'DRIFTS'}")


if __name__ == "__main__":
    main()
