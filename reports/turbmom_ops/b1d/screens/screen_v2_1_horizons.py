"""Diagnostic asked for by the judge (limit 1), written after the frozen run of screen_v2_1.py. It changes no line and no verdict.
For every scan point: the sign of <u_r u_theta> where the horizon is finite, "inf" where the lifetime average has no limit,
"nan" where it overflowed. A stress above 1e50 is marked "inf" too: there the square in the frozen script's horizon test overflows and
the test passes falsely (seen at N = 2, A/Omega = -0.25). No accepted root is near such a point. Points beyond the frozen range (A/Omega 3.25 to 6) are post hoc. No F is computed."""
import warnings
from multiprocessing import Pool

import numpy as np

from screen_v2_1 import C, N, OMTAU, STAU, XS, stress

XALL = np.concatenate([XS, np.arange(3.25, 6.01, 0.25)])


def point(a):
    warnings.simplefilter("ignore")
    n, x = a
    R, t = stress(C * STAU[n], C * OMTAU[n], x * C * OMTAU[n], "base")
    v = R[5]
    return "nan" if not np.isfinite(v) else "inf" if not np.isfinite(t) or abs(R).max() > 1e50 else "+" if v > 0 else "-"


def never_turning(n, x):
    """Growth rate, per lifetime, of the energy of the never-turning mode: it has no average if this exceeds 1."""
    S, Om = C * STAU[n], C * OMTAU[n]
    A = x * Om
    q = -2 * Om * A * (1 + 2 * Om * A / (S**2 + A**2))
    return 2 * np.sqrt(q) if q > 0 else 0.0


if __name__ == "__main__":
    keys = [(n, x) for n in range(4, -1, -1) for x in XALL]
    with Pool(4) as pool:
        r = dict(zip(keys, pool.map(point, keys, 1)))
    for n in range(5):
        print(f"N {N[n]}")
        print("   A/Omega  " + " ".join(f"{x:5.2f}" for x in XALL))
        print("   sign     " + " ".join(f"{r[n, x]:>5}" for x in XALL))
        print("   growth   " + " ".join(f"{never_turning(n, x):5.2f}" for x in XALL))
