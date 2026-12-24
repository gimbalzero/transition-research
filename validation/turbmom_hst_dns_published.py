"""Check 5 of reports/turbmom_ops/b1d/hst_dns.md: our run against one published stationary run, same box and Re.

Box A_xz 3, A_yz 2, Re_z 2000 (database run 98 of data/homogeneous_shear_stationary).  Reads the run's samples
(validation/turbmom_hst_dns_published.csv.gz, written by tools/hst_dns_run.py), discards S t < 40, needs at least 400
shear times, forms ratios of means, takes our error from blocks of 25 shear times and theirs as ours scaled to their
450 shear times, and asks |ours - theirs| <= 2 sqrt(s_ours^2 + s_theirs^2) for each of six numbers.  Also k_max eta
>= 1.5.  Limits committed before the run."""
import csv
import gzip
import io
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1] / "validation"
SERIES = HERE / "turbmom_hst_dns_published.csv.gz"
PUBLISHED = HERE.parent / "data" / "homogeneous_shear_stationary" / "runs.csv"
RUN, DISCARD, NEEDED, BLOCK, THEIR_T = "98", 40.0, 400.0, 25.0, 450.0
GRID, BOX, NU = (240, 160, 80), (6.0, 4.0, 2.0), 4.0 / 2000.0


def numbers(m):
    """the six numbers from means of the raw quantities (ratios of means)."""
    k = (m["R_11"] + m["R_22"] + m["R_33"]) / 2
    eps = (m["eps_11"] + m["eps_22"] + m["eps_33"]) / 2
    return dict(b11=m["R_11"] / (2 * k) - 1 / 3, b22=m["R_22"] / (2 * k) - 1 / 3, b33=m["R_33"] / (2 * k) - 1 / 3,
                b12=m["R_12"] / (2 * k), Sk_over_eps=k / eps, P_over_eps=-m["R_12"] / eps), k, eps


def main():
    with gzip.open(SERIES, "rt") as f:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(io.StringIO(f.read()))]
    used = [r for r in rows if r["t"] >= DISCARD]
    span = used[-1]["t"] - DISCARD
    mean = lambda rs: {k: float(np.mean([r[k] for r in rs])) for k in rs[0]}  # noqa: E731
    ours, k, eps = numbers(mean(used))
    blocks = []
    for i in range(int(span // BLOCK)):
        inside = [r for r in used if DISCARD + i * BLOCK <= r["t"] < DISCARD + (i + 1) * BLOCK]
        blocks.append(numbers(mean(inside))[0])
    with open(PUBLISHED, newline="") as f:
        theirs = next(r for r in csv.DictReader(f) if r["icase"] == RUN)
    ref = {q: float(theirs[q]) for q in ("b11", "b22", "b33", "b12", "P_over_eps")}
    # the database record's S k/eps column is a ratio of its means, as ours is
    ref["Sk_over_eps"] = float(theirs["Sk_over_eps"])
    kmax = min(2 * math.pi * ((m - 1) // 3) / L for m, L in zip(GRID, BOX))
    keta = kmax * (NU**3 / eps) ** 0.25
    print(f"check 5: {len(used)} samples, S t {DISCARD:g} to {used[-1]['t']:.0f} ({span:.0f} shear times, at least "
          f"{NEEDED:g}), {len(blocks)} blocks of {BLOCK:g}; k_max eta {keta:.2f} (at least 1.5); Re_lambda "
          f"{2 * k * math.sqrt(5 / (3 * NU * eps)):.1f}")
    print("   quantity       ours     published   difference   limit      verdict")
    good = span >= NEEDED and keta >= 1.5
    for q in ("b11", "b22", "b33", "b12", "Sk_over_eps", "P_over_eps"):
        s = float(np.std([b[q] for b in blocks], ddof=1) / math.sqrt(len(blocks)))
        limit = 2 * math.hypot(s, s * math.sqrt(span / THEIR_T))
        ok = abs(ours[q] - ref[q]) <= limit
        good &= ok
        print(f"   {q:12s} {ours[q]:+9.4f}  {ref[q]:+9.4f}   {abs(ours[q] - ref[q]):9.4f}  {limit:9.4f}   "
              f"{'PASS' if ok else 'MISS'}")
    print("check 5 passed" if good else "check 5 MISSED")


if __name__ == "__main__":
    main()
