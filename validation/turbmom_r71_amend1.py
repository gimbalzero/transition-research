"""Result 71, Amendment 1 (post hoc, declared in R71.md 476a248 after the fail; verdict stays FAIL).

Is the cross-class difference in L_nu/width a width-definition artefact? L_nu = core median of nu_t/sqrt(k) (R64's M
convention) divided by: half-width of the mean profile (as in R71), k half-width, -uv half-width, stress-weighted
width int|uv|/max|uv| (R60), k-weighted width int k/k_max. Wakes/jets one-sided from the axis; mixing layer halved.
Profiles from R64/R65/R66 loaders, two resolutions.

    python3 validation/turbmom_r71_amend1.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r65_cmu_state as R65  # noqa: E402
import turbmom_r66_vprime as R66  # noqa: E402
import turbmom_round_wake_budget as R64  # noqa: E402

LOG, OUT = [], {}
trap = R66.trap
WIDTHS = ("mean", "k_half", "uv_half", "uv_int", "k_int")


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def outer_half(y, f):
    """Outermost y (from the peak outward) where f falls to max/2."""
    i = int(np.argmax(f))
    h = 0.5 * f[i]
    j = i + int(np.argmax(f[i:] < h))
    return float(np.interp(h, [f[j], f[j - 1]], [y[j], y[j - 1]]))


def metrics(y, dmean, uv, k, two_sided=False, mean_width=1.0):
    uv, k = np.abs(uv), np.maximum(k, 1e-12)
    nut = uv / np.maximum(np.abs(dmean), 1e-12)
    m = uv >= R64.MASK * uv.max()
    Lnu = float(np.median((nut / np.sqrt(k))[m]))
    if two_sided:   # half of the distance between the two half points (mirror for the lower side)
        kh = 0.5 * (outer_half(y, k) - (-outer_half(-y[::-1], k[::-1])))
        uh = 0.5 * (outer_half(y, uv) - (-outer_half(-y[::-1], uv[::-1])))
        fac = 0.5
    else:
        kh, uh, fac = outer_half(y, k), outer_half(y, uv), 1.0
    W = dict(mean=mean_width, k_half=kh, uv_half=uh, uv_int=fac * trap(uv, y) / uv.max(), k_int=fac * trap(k, y) / k.max())
    return dict(Lnu=Lnu, W=W, ratio={w: Lnu / W[w] for w in WIDTHS})


def profiles(nw, nj, ck=1.25):
    out = {}
    eta = np.linspace(0, 4.0, nw)
    kpk = float(np.mean([0.5 * (r[1] + r[2] + r[3]) for r in
                         np.loadtxt(R64.D / "plane_wake_weygandt_mehta1989" / "stations_turb.dat") if r[0] > 400]))
    f, df, uv, k = R64.plane_wake(0.085, eta, kpk, "A")
    out["plane wake"] = metrics(eta, df, uv, k)
    e, U, dU, uv, k = R65.plane_jet(nj)
    out["plane jet"] = metrics(e, dU, uv, k)
    e, U, dU, uv, k = R65.round_jet(nj)
    out["round jet"] = metrics(e, dU, uv, k)
    z, U, dU, uv, k, v2 = R66.mixing_layer(nj)
    out["mixing layer"] = metrics(z, dU, uv, k, two_sided=True, mean_width=0.5 / np.abs(dU).max())
    S_disk = R64.R12 * R64.A_DISK / (3 * R64.B_DISK)
    S_dns = R64.R12 * R64.A_DNS / (3 * R64.B_DNS)
    umx = np.array([float(r[2]) for r in R64.umax if r[0] == "dns" and float(r[1]) >= 1000])
    sc_dns = umx.mean() / R64.prof_u[:, 3].max()
    for name, S, sc in (("round wake disk", S_disk, 1.0), ("round wake DNS", S_dns, sc_dns)):
        f, df, uv, k = R64.round_wake(S, sc, ck, eta)
        out[name] = metrics(eta, df, uv, k)
    return out


def main():
    emit("Result 71 Amendment 1 (post hoc; verdict stays FAIL): L_nu/width under alternative width definitions")
    hi, lo = profiles(4001, 800), profiles(2001, 400)
    worst = max(abs(hi[f]["ratio"][w] / lo[f]["ratio"][w] - 1) for f in hi for w in WIDTHS)
    emit(f"{'flow':16s} {'L_nu/L':>7s} " + " ".join(f"{w:>9s}" for w in WIDTHS) + "   (widths in units of L)")
    for f, r in hi.items():
        emit(f"{f:16s} {r['Lnu']:7.4f} " + " ".join(f"{r['W'][w]:9.4f}" for w in WIDTHS))
    emit("\nL_nu / width:")
    emit(f"{'flow':16s} " + " ".join(f"{w:>9s}" for w in WIDTHS))
    for f, r in hi.items():
        emit(f"{f:16s} " + " ".join(f"{r['ratio'][w]:9.4f}" for w in WIDTHS))
    core = ("plane wake", "plane jet", "round jet", "mixing layer")
    emit("\nspread max/min:")
    sp = {}
    for w in WIDTHS:
        v = np.array([hi[f]["ratio"][w] for f in core])
        vj = np.array([hi[f]["ratio"][w] for f in ("plane jet", "round jet", "mixing layer")])
        vr = np.array([hi[f]["ratio"][w] for f in hi])
        sp[w] = dict(four=float(v.max() / v.min()), wake_over_jetsML=float(hi["plane wake"]["ratio"][w] / vj.mean()),
                     all6=float(vr.max() / vr.min()))
        emit(f"  {w:9s} pw/pj/rj/ml {sp[w]['four']:.3f}; plane wake / mean(jets, ML) {sp[w]['wake_over_jetsML']:.3f}; "
             f"with round wakes {sp[w]['all6']:.3f}")
    emit(f"\nresolution check (wake 4001/2001, jets/ML 800/400): worst relative change {worst:.2e} -> "
         f"{'CONVERGED' if worst < 0.02 else 'NOT CONVERGED'}")
    OUT.update(hi=hi, lo=lo, spread=sp, worst=worst)
    p = Path(__file__).with_suffix("")
    p.with_suffix(".log").write_text("\n".join(LOG) + "\n")
    p.with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
