"""Profile diagnostics of the Principle on the cheap 1-D wall flows: mean velocity and shear stress against DNS.

DIAGNOSTIC ONLY. These numbers are not part of the pass/fail bar or the error-size score; they show how well the
profiles behind the bar's drag rows agree with DNS. They test no new rule (Principle defaults, unchanged).

Cases: 17, the channel (5) and pipe (6) rows at the benchmark Re_tau and the plane Couette rows (6); the 23 parallel
rows of the wall family minus the 6 open-channel rows. Each case is solved with the scorecard harness's own call (src/turbmom/scorecard.py, kind
'parallel', path 'sigma', closure 'principle': sigma.parallel on rans1d.grid, symmetry at the centre / axis / Couette
mid-plane, total stress 1 - y/h, or 1 for Couette) and compared on the DNS points (y+ > 0) of the same data files
the benchmark reads (data/channel_dns, data/pipe_dns, data/couette_dns):

  rms U+     RMS of U+_model - U+_DNS              (rans1d.compare; wall units)
  rms -uv+   RMS of (tau - dU+/dy+)_model - (-uv+)_DNS (the model's Reynolds shear stress from the momentum balance)
  C_f err    the drag error the bar scores (cross-check against validation/turbmom_scorecard_k.log, Principle column)

Two resolutions: rans1d.grid n = 600 with first point y+ 0.05 (the scorecard's grid) and n = 1200 with first point
y+ 0.025 (every spacing refined, the first point included). A case is converged when rms U+, rms -uv+ and C_f itself
each agree within 2% (relative) between the two; C_f err is a difference of C_f, so its own change in points is
printed but not tested. The reported values are the fine-grid ones.

Recorded in reports/turbmom_ops/verification.md (row 'Profile diagnostics', PASS, log replay only, 2026-12-16).

    python validation/turbmom_profile_diag.py   -> stdout = .log
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import rans1d, sigma as SG  # noqa: E402
from turbmom import scorecard as SC  # noqa: E402
from turbmom.data import bulk_velocity  # noqa: E402

GRIDS = ((600, 0.05), (1200, 0.025))   # (n, first point y+)
TOL = 0.02
CASES = [n for n in SC.PAR if not n.startswith("open_channel")]


def solve(p, grid):
    n, yp1 = grid
    g = "channel" if p.geometry == "open_channel" else p.geometry
    yp = rans1d.grid(p.Re_tau, n=n, yp_first=yp1)
    eta = yp / p.Re_tau
    tau = np.ones_like(eta) if g == "couette" else 1 - eta
    r = (p.Re_tau - yp) if g == "pipe" else None
    s = SG.parallel(yp, tau, 1.0, "symmetry", r, closure="principle")
    sol = dict(yp=yp, U=s["U"], Ub=bulk_velocity(g, yp, s["U"], p.Re_tau), Uc=s["U"][-1])
    c = rans1d.compare(p, sol)
    m = p.yp > 0
    uv_model = np.interp(p.yp[m], yp, tau - s["S"])
    rms_uv = float(np.sqrt(np.mean((uv_model - (-p.uv[m])) ** 2)))
    return dict(rms_U=c["U_rms"], rms_uv=rms_uv, cf=100 * c["Cf_err"], Cf_rel=1.0 + c["Cf_err"], iters=int(s["iters"]))


def rel(a, b):
    return abs(a - b) / max(abs(b), 1e-300)


def main():
    print(__doc__.strip().splitlines()[0])
    print("DIAGNOSTIC: not part of the bar or of the error-size score. Principle defaults; grids (n, first y+) = "
          + " and ".join(f"({n}, {y})" for n, y in GRIDS)
          + f"; converged = rms U+, rms -uv+ and C_f agree within {100 * TOL:.0f}% between the grids.")
    print()
    print("| Case | Re_tau | DNS points | rms U+ (n 600) | rms U+ (n 1200) | rms U+ / U+_c | rms -uv+ (n 600) | "
          "rms -uv+ (n 1200) | C_f err % (n 600) | C_f err % (n 1200) | C_f change % | converged |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    rows = []
    for case in CASES:
        p = SC._parallel_profile(case)
        a, b = (solve(p, n) for n in GRIDS)
        ok_U, ok_uv = rel(a["rms_U"], b["rms_U"]) <= TOL, rel(a["rms_uv"], b["rms_uv"]) <= TOL
        dcf = 100 * (a["Cf_rel"] / b["Cf_rel"] - 1.0)                  # change of C_f itself between the grids, %
        ok_cf = abs(dcf) <= 100 * TOL
        conv = "yes" if ok_U and ok_uv and ok_cf else ("no: " + ", ".join(
            x for x, ok in (("U", ok_U), ("uv", ok_uv), ("C_f", ok_cf)) if not ok))
        rows.append((p.geometry, b, conv == "yes"))
        print(f"| {case} | {p.Re_tau:.1f} | {int((p.yp > 0).sum())} | {a['rms_U']:.4f} | {b['rms_U']:.4f} | "
              f"{b['rms_U'] / p.U[-1]:.4f} | {a['rms_uv']:.4f} | {b['rms_uv']:.4f} | {a['cf']:+.2f} | {b['cf']:+.2f} | "
              f"{dcf:+.3f} | {conv} |")
    print()
    print("Summary by geometry (fine grid; median over the cases; diagnostics only)")
    for g in ("channel", "pipe", "couette"):
        sel = [b for gg, b, _ in rows if gg == g]
        print(f"  {g:<8} cases {len(sel)}: median rms U+ {np.median([b['rms_U'] for b in sel]):.4f}, "
              f"median rms -uv+ {np.median([b['rms_uv'] for b in sel]):.4f}, "
              f"converged {sum(c for gg, _, c in rows if gg == g)}/{len(sel)}")
    print()
    print("Cross-check: C_f err at n 600 is the Principle cell of validation/turbmom_scorecard_k.log (same harness call).")


if __name__ == "__main__":
    main()
