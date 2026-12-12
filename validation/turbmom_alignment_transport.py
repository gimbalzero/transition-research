"""Screen only. Lee & Moser (2018), doi:10.1017/jfm.2018.131. See 4fc57bb."""
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1] / "data/couette_dns_lee_moser2018"


def algebra():
    x, y, t, s, k, e, a, b = sp.symbols("X Y tau S k eps a b", positive=True)
    rho = t / sp.sqrt(x*y)
    source = sp.diff(rho, t)*s*y + sp.diff(rho, x)*2*s*t
    assert sp.simplify(source - s*sp.sqrt(y/x)*(1-rho**2)) == 0
    assert sp.simplify(source*k/(e*rho) - s*t*k/e*(y/t**2-1/x)) == 0
    assert sp.simplify(sp.diff(rho, x)*(-2*a*x) + sp.diff(rho, y)*(-2*b*y)
                       - sp.diff(rho, t)*(a+b)*t) == 0


def screen(box):
    def table(name):
        return np.loadtxt(ROOT / f"LM_Couette_R0500_{box}_{name}.txt", comments="%")
    v, dv, budget, db = [table(name) for name in
                         ("vel_fluc_prof", "vel_fluc_stdev", "RSTE_k_prof", "RSTE_k_stdev")]
    for data in (dv, budget, db):
        np.testing.assert_allclose(v[:, :2], data[:, :2], rtol=1e-12)
    z = v[:, 0]
    values = np.array([v[:, 2], v[:, 3], -v[:, 5], v[:, 8], budget[:, 2], budget[:, 7]])
    dev = np.array([dv[:, 2], dv[:, 3], dv[:, 5], dv[:, 8], db[:, 2], db[:, 7]])
    cuts = (0.5, 0.95)
    def rate(q):
        x, y, t, k, p, e = q
        assert np.all(q > 0) and x*y > t*t
        return p*k/e*(y/t**2-1/x)

    gaps = []
    print(box, "sampling, y/h, inferred C [lo, hi], interpolated C, relative gap")
    for stride, offset in ((1, 0), (2, 0), (2, 1)):
        idx = np.arange(offset, len(z), stride)
        intervals, interp = [], []
        for target in cuts:
            i = idx[np.argmin(abs(z[idx]-target))]
            v0 = values[:, i]
            delta = 3*dev[:, i]*[1, 1, -1, 1, 1, -1]
            assert np.all(dev[:, i] >= 0)
            lo, hi = rate(v0-delta), rate(v0+delta)
            intervals.append((lo, hi))
            interp.append(rate(np.array([np.interp(target, z[idx], row[idx]) for row in values])))
            print(f"{stride}/{offset} {z[i]:.6f} {rate(v0):.5f} [{lo:.5f}, {hi:.5f}] {interp[-1]:.5f}")
        if stride == 1:
            ref = np.array(interp)
        drift = max(abs(interp/ref-1))
        gap = max(lo for lo, hi in intervals)/min(hi for lo, hi in intervals)-1
        print(f"relative gap {gap:+.5f}, interpolation drift {drift:.6f}")
        gaps.append(gap)
        assert drift < .02
    return min(gaps)


if __name__ == "__main__":
    algebra()
    margins = [screen(box) for box in ("020PI", "100PI")]
    print("screen only: reject A1" if min(margins)>0 else "screen only: inconclusive")
