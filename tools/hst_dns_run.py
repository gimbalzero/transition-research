"""Run one case of src/turbmom/hst_dns.py to a shear time, with checkpoint and bit-identical resume.

    tools/run_resumable.sh NAME LOG 'NAME.ckpt.npz' -- python tools/hst_dns_run.py --ckpt NAME.ckpt.npz ...

The samples are kept in the checkpoint (state and series are replaced together).  At the end they are written to
CKPT.sealed.csv, and the means (ratios of means, raw sums kept) to CKPT.means.sealed.json.  Only fluctuation levels,
decorrelation times, budget residuals, the remeshing loss, the line modes' shares, k_max eta and the run's cost are
printed: **nothing that gives the mean of b or of a pressure part** (list in `public`), and the sealed files and checkpoints are not opened before the plan allows it.
The time step comes from the CFL number and is a function of the state, so a resumed run takes the same steps."""
import argparse
import csv
import json
import os
import sys
import time
from pathlib import Path

# scipy.fft's thread pool is sized from OMP_NUM_THREADS when scipy is first imported, and tools/run_resumable.sh sets it
# to 1: without this line --workers does nothing there.  BLAS keeps its own variable (OPENBLAS_NUM_THREADS).
os.environ["OMP_NUM_THREADS"] = sys.argv[sys.argv.index("--workers") + 1] if "--workers" in sys.argv else "4"

import numpy as np  # noqa: E402
from scipy.stats import ttest_ind  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import hst_dns  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ckpt", required=True)
    ap.add_argument("--grid", type=int, nargs=3, required=True, metavar=("MX", "MY", "MZ"))
    ap.add_argument("--box", type=float, nargs=3, required=True, metavar=("LX", "LY", "LZ"))
    ap.add_argument("--re-z", type=float, required=True, help="S Lz^2 / nu")
    ap.add_argument("--R", type=float, default=0.0, help="the plan's rotation number; Omega_3 = -R S / 2")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--k-peak", type=float, default=8.0)
    ap.add_argument("--energy", type=float, required=True, help="initial k over (S Lz)^2")
    ap.add_argument("--t-end", type=float, required=True, help="S t")
    ap.add_argument("--every", type=float, default=0.25, help="S t between samples")
    ap.add_argument("--save-minutes", type=float, default=20.0)
    ap.add_argument("--cfl", type=float, default=0.8)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--wall-minutes", type=float, default=0.0, help="save and stop after this long; resume with the same "
                                                                    "command (0: run to the end)")
    ap.add_argument("--discard", type=float, default=0.0, help="S t left out of the statistics")
    ap.add_argument("--max-steps", type=int, default=0, help="save and stop after this many steps (0: no limit)")
    a = ap.parse_args(argv)

    S, Lz = 1.0, a.box[2]
    sim = hst_dns.HST(a.grid, a.box, S=S, Omega=hst_dns.omega_from_R(a.R, S), nu=S * Lz**2 / a.re_z, workers=a.workers)
    if os.path.exists(a.ckpt):
        sim, series = hst_dns.load_checkpoint(a.ckpt, sim)
        print(f"resumed from {a.ckpt} at S t = {sim.t * S:.3f}, step {sim.steps}", flush=True)
    else:
        sim.random_field(a.seed, a.k_peak, a.energy * (S * Lz) ** 2)
        series = [sim.sample()]
    saved = time.time()
    began, first_step = saved, sim.steps
    while S * sim.t < a.t_end - 1e-9:
        sim.step(cfl=a.cfl, dt_max=0.05 / S)
        # the sample times are read off the last sample's time, which is in the checkpoint
        if sim.t >= series[-1]["t"] + a.every / S:
            series.append(sim.sample())
        # a pause only after the sample that was due at this step: resumed, the run takes the same samples
        if (a.wall_minutes and time.time() - began >= 60 * a.wall_minutes) or sim.steps - first_step == a.max_steps:
            hst_dns.save_checkpoint(a.ckpt, sim, series)
            print(f"paused: S t {sim.t * S:.2f}, step {sim.steps}; run the same command again", flush=True)
            return
        if time.time() - saved > 60 * a.save_minutes:
            hst_dns.save_checkpoint(a.ckpt, sim, series)
            saved = time.time()
            print(f"S t {sim.t * S:.2f} step {sim.steps} samples {len(series)} saved", flush=True)   # no flow value
    seconds = time.time() - began
    hst_dns.save_checkpoint(a.ckpt, sim, series)
    if sim.steps > first_step:
        print(f"cost: {sim.steps / (S * sim.t):.1f} steps per shear time (whole run), "
              f"{seconds / (sim.steps - first_step):.3f} s per step (samples included)")
    keys = list(series[0])
    with open(f"{a.ckpt}.sealed.csv", "w", newline="") as f:           # every sample, raw: b and pressure are in it
        w = csv.writer(f, lineterminator="\n")
        w.writerow(keys)
        w.writerows([[repr(row[k]) for k in keys] for row in series])
    used = [r for r in series if S * r["t"] >= a.discard]
    if len(used) >= 8:
        Path(f"{a.ckpt}.means.sealed.json").write_text(json.dumps(means(used), indent=1))
        for line in public(used, S, sim, a.discard):
            print(line)
    print(f"done: S t {sim.t * S:.3f}, {sim.steps} steps, {len(series)} samples, {sim.remeshes} remeshes; means of b and "
          "of the pressure parts are in the sealed files and are not printed")


def means(rows):
    """every raw quantity averaged first; ratios are of those means (never means of ratios)."""
    m = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
    k = sum(m[f"R_{n}"] for n in hst_dns.NAMES[:3]) / 2
    eps = sum(m[f"eps_{n}"] for n in hst_dns.NAMES[:3]) / 2
    out = dict(raw=m, k=k, eps=eps, samples=len(rows))
    out["b"] = {n: m[f"R_{n}"] / (2 * k) - (1 / 3 if n[0] == n[1] else 0) for n in hst_dns.NAMES}
    out["P_over_eps"] = sum(m[f"P_{n}"] for n in hst_dns.NAMES[:3]) / 2 / eps
    return out


def public(rows, S, sim, discard=0.0):
    """what may be read before the sealed files are opened.  Nothing here gives the mean of b or of a pressure part:
    no k, Re_lambda, P/(S k), eps/(S k) or S k/eps (at R = -1 any of the last three, or k with -uv, gives b12; and
    Re_lambda with k_max eta would give k).  Fluctuations are deviations without their means."""
    t = np.array([r["t"] for r in rows])
    k = np.array([r["k"] for r in rows])
    out = [f"samples used {len(rows)}, S t {S * t[0]:.1f} to {S * t[-1]:.1f}"]
    R = {n: np.array([r[f"R_{n}"] for r in rows]) for n in hst_dns.NAMES}
    series = {"k": k, "eps": np.array([r["eps"] for r in rows])}
    for n in ("11", "22", "33", "12"):
        series[f"b_{n}"] = R[n] / (2 * k) - (1 / 3 if n[0] == n[1] else 0)
        for part in ("Pi_rapid", "Pi_slow", "eps"):
            series[f"{part}_{n}/Sk"] = np.array([r[f"{part}_{n}"] for r in rows]) / (S * k)
    series["Pi_rapid_11-22/Sk"] = series["Pi_rapid_11/Sk"] - series["Pi_rapid_22/Sk"]
    step = S * (t[-1] - t[0]) / (len(t) - 1)
    for name, x in series.items():
        out.append(f"  {name:14s} fluctuation (std) {np.std(x):.2e}; decorrelation S t {decorrelation(x) * step:.1f}")
    worst = max(max(abs(r[f"residual_{n}"]) for n in hst_dns.NAMES)
                / max(max(abs(r[f"P_{n}"]) for n in hst_dns.NAMES), r["eps"]) for r in rows)
    loss = [(rows[-1][f"dropped_{n}"] - rows[0][f"dropped_{n}"]) / (t[-1] - t[0]) / (S * k.mean()) for n in hst_dns.NAMES]
    out.append(f"  budget residual, largest over samples: {worst:.1e} of production or dissipation")
    out.append("  remeshing loss rate over S k (limit 0.002), 11 22 33 12 13 23: " + " ".join(f"{x:.1e}" for x in loss))
    share_uv = np.mean([r["R_line_12"] for r in rows]) / R["12"].mean()
    out.append(f"  modes without x and y dependence: share of k mean {np.mean([r['line_share'] for r in rows]):.3f} "
               f"(largest {max(r['line_share'] for r in rows):.3f}), share of -uv {share_uv:.3f}")
    out.append(f"  k_max eta {sim.kmax_eta(np.mean([r['eps'] for r in rows])):.2f}")
    p = drift_p(rows, S, discard)
    out.append("  drift test in ln k (plan, line 11): not applicable (the record is not the pilot's 300 shear times)" if p is None
               else f"  drift test in ln k (plan, line 11): p = {p:.3g}  {'pass' if p > 0.01 else 'FAIL'}")
    return out


def drift_p(rows, S, discard):
    """the pilot's drift test (plan section 5, commit 7003e27c): 300 shear times from the discard; five blocks of 30 in
    each half; a block's value is the mean of ln k; two-sample t test, pooled variance (8 d.o.f.), two-sided.  None for
    any other record length.  "300" is read to within one shear time at the end (the last step need not land on it)."""
    t = S * np.array([r["t"] for r in rows]) - discard
    if t[0] < -1e-9 or t[0] > 1.0 or not 299.0 <= t[-1] <= 301.0:
        return None
    lnk = np.log([r["k"] for r in rows])
    blocks = [lnk[(t >= 30 * i - 1e-9) & (t < 30 * (i + 1) - 1e-9 if i < 9 else t <= 301.0)].mean() for i in range(10)]
    return float(ttest_ind(blocks[:5], blocks[5:]).pvalue)


def decorrelation(x):
    """integral time of the autocorrelation, in samples, summed to its first zero."""
    y = x - x.mean()
    var = float(np.dot(y, y))
    if var == 0:
        return 0.0
    total = 1.0
    for lag in range(1, len(y) // 2):
        c = float(np.dot(y[lag:], y[:-lag])) / var
        if c <= 0:
            break
        total += 2 * c
    return total


if __name__ == "__main__":
    main()
