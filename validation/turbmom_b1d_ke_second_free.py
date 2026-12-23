#!/usr/bin/env python3
"""The free mixing layer r = 0.3 (no scored row) with the second k-epsilon code. No target is compared."""
import os
import sys
import warnings

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from turbmom import b1d_ke_second as ke  # noqa: E402


def main():
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    print("# Launder-Sharma k-epsilon, second code; mixing layer r = 0.3, off-row, no target", flush=True)
    r = ke.solve_free()
    print(f"mixing_r03: S={r['S']:.7g} settled={r['settled']}", flush=True)
    for mult, (good, s) in r["starts"].items():
        print(f"  start x{mult:g}: S={s:.7g} settled={good}", flush=True)
    print(f"  level={r['level']} nu_t_e={r['nte']:.3g} level_change={r['level_change']:.1e} "
          f"half_width={r['half']:.4g} domain_change={r['domain_change']:.1e}", flush=True)
    print(f"  elements={r['elements']} degree={r['degree']} half_mesh_S={r['coarse_S']} "
          f"at nu_t_e={r['coarse_nte']} refine_change={r['change']:.1e}", flush=True)
    print(f"  quadrature points on the free-stream floors: {r['guard_points']}", flush=True)


if __name__ == "__main__":
    main()
