"""NASA TMR 2-D wall-mounted hump, SA-noft2, curvilinear 2-D RANS (rans2d_curv.py) vs CFL3D: grids 205x55 and
409x109 (TMR levels; the 409x109 run starts from the 205x55 solution).

Reference: CFL3D SA results on the 817x217 grid (TMR files in data/tmr_hump/): separation and reattachment x/c
from the zero crossings of the bottom-wall C_f in 0.3 < x/c < 1.6, and C_f, C_p at stations. Set-up and the
incompressible equivalent of CFL3D's boundary conditions: validation/turbmom_rans2d_curv_hump_common.py.
Pass standard (task): separation and reattachment within 2% of CFL3D, and the change between the two grids
within 2%.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turbmom_rans2d_curv_hump_common as H  # noqa: E402


def main():
    ref = H.cfl3d()
    print("NASA hump (TMR 2DWMH, no plenum), SA-noft2, rans2d_curv.py vs CFL3D (817x217)")
    print(f"  CFL3D: separation x/c {ref['sep']:.4f}, reattachment x/c {ref['reat']:.4f}")
    res = {}
    prev = None
    for name in ("205x55", "409x109"):
        s, it, dt = H.run(name, start=prev)
        res[name] = H.results(s)
        H.report(name, res[name], ref)
        prev = s
    a, b = res["205x55"], res["409x109"]
    print("\n  grid change 205x55 -> 409x109:"
          f" separation {b['sep'] / a['sep'] - 1:+.2%}, reattachment {b['reat'] / a['reat'] - 1:+.2%}")
    ok = all(abs(r[k] / ref[k] - 1) < 0.02 for r in (a, b) for k in ("sep", "reat")) and \
        all(abs(b[k] / a[k] - 1) < 0.02 for k in ("sep", "reat"))
    print(f"  verdict (within 2% of CFL3D on both grids and grid change within 2%): {'PASS' if ok else 'FAIL'}")


if __name__ == "__main__":
    main()
