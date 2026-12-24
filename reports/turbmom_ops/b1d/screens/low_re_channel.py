"""Screen-grade diagnosis: version 1 on the plane channel below its fitted range (Re_tau 109 and 150; not rows).
Line, written before the solve: the friction at equal bulk Reynolds number is more than 2% high at 150, and higher still at 109.
Reads CH12__PG.WL6 and .WL7 (Iwamoto, Suzuki & Kasagi 2002, Int. J. Heat Fluid Flow 23, 678; database terms: no number of it is
printed or committed) from data/sources/kasagi/ or the directory given.  Download: https://thtlab.jp/DNS/<file>"""
import re
import sys
from pathlib import Path

from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_v1 as V  # noqa: E402

where = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "sources" / "kasagi"


def bulk(Re_tau, n):
    return V._channel(dict(Re_tau=Re_tau), n, 1, 1e-9, None)[0]["Ub_plus"]


for name in ("CH12__PG.WL6", "CH12__PG.WL7"):
    text = (where / name).read_text(errors="replace")
    Rt, Rm = (float(re.search(rf"{k} = 2?\*?delta\*\w+/nu = ([\d.]+)", text).group(1)) for k in ("Re_tau", "Re_m"))
    out = []
    for n in (800, 1600):
        r = brentq(lambda x: x * bulk(x, n) - Rm / 2, 0.8 * Rt, 1.2 * Rt)
        out.append(100 * ((r / Rt) ** 2 - 1))
    print(f"Re_tau about {Rt:.0f}: friction at equal Re_b {out[0]:+.2f}% (800 intervals), {out[1]:+.2f}% (1600)")
