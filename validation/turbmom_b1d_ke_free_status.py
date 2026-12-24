"""Launder-Sharma free shear on the one off-row flow, the mixing layer r = 0.3: the frozen procedure (SPEC section 4:
ambient sequence, domain, two starts, grid doubling, tighter tolerance, finer grids)."""
import numpy as np

from turbmom_b1d_ke_free_common import free, ke, tag


def main():
    np.seterr(all="ignore")
    print("Launder-Sharma free shear, mixing layer r = 0.3" + tag())
    got = free.two_starts("mixing_r03", "ke", lambda s: 1e-3 * abs(s))
    print(f"status {got['status']}  S {got['value']:.7g}")
    passed = [v for _, v, bad in ke.RESIDUALS if v <= ke.RES_LIMIT and not bad]
    print(f"residual condition (limit {ke.RES_LIMIT:g}, no Jacobian): {len(ke.RESIDUALS)} solves passed the frozen "
          f"tests, {len(ke.RESIDUALS) - len(passed)} refused, largest accepted {max(passed):.1e}; "
          f"solves with a non-positive interior node {sum(bad > 0 for _, _, bad in ke.RESIDUALS)}")
    for start, finer in zip(got["raw"], got["finer_grids"]):
        print(f"start {start['start']:g}: status {start['status']}  S {start['value']:.7g}")
        print("  ambient levels j, S: " + "  ".join(f"{j} {s:.7g}" for j, s in start["ambient_sequence"]))
        print("  domain factor, S: " + "  ".join(f"{d} {s:.7g}" for d, s in start["domain_sequence"]))
        print(f"  pair {start['pair']['grids']} {[round(v, 7) for v in start['pair']['values']]}  "
              f"tighter {start['value_tight']:.7g}")
        print(f"  finer {finer['grids']} {[round(v, 7) for v in finer['values']]}  labels {finer['labels']}")


if __name__ == "__main__":
    main()
