"""Result 61's eleven free-shear rows at grid-converged settings, in the scorecard_k per-row table format.

Same rows, quantities and bands as validation/turbmom_scorecard_k_r61.log, and the same marks: ✓/✗ against the band,
* = the primary solve's stop test was not met, † = primary and coarse differ by more than 2%. Model: scorecard 'r61'
(src/turbmom/scorecard.py); nothing in the rule, its constants or any default is changed. Primary / coarse pairs are
real refinements (reports/turbmom_ops/r61_gridcheck.md):
  plane jet, plane wake     unify.symmetric as the scorecard calls it (relax 0.5 / 0.2, cap 900); primary g2 (max_step
                            1e-3, nxi 12000), coarse g1 (2e-3, 6000: the scorecard's). Plane-wake g1 is capped at 300
                            iterates (its S is settled to 5e-6 by then; its stop test is never met, a tolerance artefact).
  round jet                 the Picard iterate has no fixed point (period-4 cycle of the production site); the value is
                            the relax -> 0 estimate: mean of iterates 550-650 at relax 0.05, primary g2, coarse g1; the
                            cycle's min-max is printed; relax 0.1 (g1) gives the trend in relax.  Its stop test is not
                            met by construction, so the cell carries '*'.
  mixing layers             the scorecard's 'mixn' job, mode full_mlconv: primary n 4801, coarse n 2401 (finest two);
                            Richardson limit 2b - a (order 1, the harness's mix_conv_p) and n 9601 in the notes.
  wall jet S, y_m/y_1/2     the scorecard's march on the resolved outer grid: 274 points below y = 2000, primary 7201 /
                            coarse 3601 points above, dx_frac 0.005 (scorecard x_end 6e5 and fit window).
  plane wake, marched       no physical-coordinate march on the r52 path: '–' (as in the scorecard).
  ratios                    from the primary values (coarse ratio from the coarse values).

    python validation/turbmom_r61_free_converged.py > validation/turbmom_r61_free_converged.log   (about 22 min on 3 cores)
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r61_gridcheck_common as C  # noqa: E402
from turbmom import scorecard as SC  # noqa: E402

G = {"g1": (2e-3, 6000), "g2": (1e-3, 12000)}
MIX_R = (0.0, 0.6, 0.9)
MIX_N = (2401, 4801, 9601)


def job(kind, *a):
    if kind == "sim":
        case, g, relax, iters = a
        r = C.sym(case, *G[g], iters, relax)
        S = np.array(r["S_hist"])
        tail = S[550:650] if case == "round_jet" and relax == 0.05 else S[-40:]
        return dict(r, tail_min=float(tail.min()), tail_max=float(tail.max()), tail_mean=float(tail.mean()),
                    S_hist=None, x01_hist=None, wo_hist=None, g=g)
    if kind == "mix":
        r, n = a
        return dict(SC._job(SC.resolve("r61"), "mixn", (r, n), SC.MODES["full_mlconv"]), r=r)
    if kind == "wj":
        (n_out,) = a
        r = C.wj(0.005, 274, n_out)
        return {k: r[k] for k in ("S", "ym", "ok", "de", "n_out")}
    raise ValueError(kind)


JOBS = ([("sim", "round_jet", "g2", 0.05, 650), ("sim", "round_jet", "g1", 0.05, 650), ("wj", 7201),
         ("sim", "round_jet", "g1", 0.1, 600), ("sim", "plane_wake", "g2", 0.2, 900), ("sim", "plane_jet", "g2", 0.5, 900),
         ("wj", 3601), ("sim", "plane_wake", "g1", 0.2, 300), ("sim", "plane_jet", "g1", 0.5, 900)]
        + [("mix", r, n) for r in MIX_R for n in MIX_N])

ROWS = [  # (key, row, quantity, target, flag, lo, hi, format)
    ("pj", "plane jet, self-similar", "spreading rate S", "0.100-0.110", "no", 0.100, 0.110, ".4f"),
    ("rj", "round jet, self-similar", "spreading rate S", "0.086-0.102", "no", 0.086, 0.102, ".4f"),
    ("pw", "plane wake, self-similar", "spreading rate S", "0.060-0.105", "yes", 0.060, 0.105, ".4f"),
    ("wm", "plane wake, marched in physical coordinates, y_1/2 15-30", "spreading rate S", "0.060-0.105", "yes", 0.060, 0.105, ".4f"),
    ("m0", "mixing layer, r = 0 (marched)", "spreading rate S", "0.06-0.11", "yes", 0.06, 0.11, ".4f"),
    ("m0.6", "mixing layer, r = 0.6 (marched)", "spreading rate S", "0.06-0.11", "yes", 0.06, 0.11, ".4f"),
    ("m0.9", "mixing layer, r = 0.9 (marched)", "spreading rate S", "0.06-0.11", "yes", 0.06, 0.11, ".4f"),
    ("wjS", "wall jet, marched", "spreading rate S", "0.073-0.081", "yes", 0.073, 0.081, ".4f"),
    ("wjy", "wall jet, marched", "y_m/y_1/2", "0.13-0.17", "yes", 0.13, 0.17, ".3f"),
    ("wj_pj", "ratio, self-similar", "S_wake / S_plane jet", "0.55-1.05", "no", 0.55, 1.05, ".3f"),
    ("rj_pj", "ratio, self-similar", "S_round / S_plane", "0.82-1.0", "no", 0.82, 1.0, ".3f"),
]

if __name__ == "__main__":
    out = C.pool_map(job, JOBS, procs=3)
    R = dict(zip(JOBS, out))
    sim = lambda case, g, relax, it: R[("sim", case, g, relax, it)]
    pj2, pj1 = sim("plane_jet", "g2", 0.5, 900), sim("plane_jet", "g1", 0.5, 900)
    pw2, pw1 = sim("plane_wake", "g2", 0.2, 900), sim("plane_wake", "g1", 0.2, 300)
    rj2, rj1, rj1b = sim("round_jet", "g2", 0.05, 650), sim("round_jet", "g1", 0.05, 650), sim("round_jet", "g1", 0.1, 600)
    w7, w3 = R[("wj", 7201)], R[("wj", 3601)]
    mix = {(r, n): R[("mix", r, n)] for r in MIX_R for n in MIX_N}

    rj_unc = max(0.5 * (rj2["tail_max"] - rj2["tail_min"]), abs(rj1b["tail_mean"] - rj1["tail_mean"]))
    V = {  # key -> (primary, coarse, primary stop test met)
        "pj": (pj2["S"], pj1["S"], pj2["converged"]),
        "rj": (rj2["tail_mean"], rj1["tail_mean"], False),
        "pw": (pw2["S"], pw1["S"], pw2["converged"]),
        "wjS": (w7["S"], w3["S"], True),
        "wjy": (w7["ym"], w3["ym"], True),
    }
    for r in MIX_R:
        V[f"m{r:g}"] = (mix[(r, 4801)]["S"], mix[(r, 2401)]["S"], mix[(r, 4801)]["conv"])
    V["wj_pj"] = (V["pw"][0] / V["pj"][0], V["pw"][1] / V["pj"][1], V["pw"][2] and V["pj"][2])
    V["rj_pj"] = (V["rj"][0] / V["pj"][0], V["rj"][1] / V["pj"][1], False)

    print("Result 61 free-shear rows at grid-converged settings (scorecard model 'r61'; reports/turbmom_ops/r61_gridcheck.md)")
    print("cell: primary value, * = the primary solve's stop test was not met, † = primary and coarse differ by more than 2%,"
          " ✓/✗ = inside/outside the band; – = no solver on this path")
    print()
    print("| Row | Quantity | Target | Flag | Result 61 |")
    print("|---|---|---|---|---|")
    passed = 0
    for key, row, qty, tgt, flag, lo, hi, fmt in ROWS:
        if key == "wm":
            cell = "–"
        else:
            p, c, conv = V[key]
            dag = abs(p / c - 1) > 0.02
            ok = lo <= p <= hi
            passed += ok and conv and not dag
            cell = f"{p:{fmt}}{'' if conv else '*'}{'†' if dag else ''} {'✓' if ok else '✗'}"
        print(f"| {row} | {qty} | {tgt} | {flag} | {cell} |")
    print()
    print(f"rows passed (✓ without * or †): {passed}/11")
    print()
    print("notes (primary / coarse; reason for each mark)")
    print(f"  plane jet: g2 {pj2['S']:.5f} / g1 {pj1['S']:.5f} ({100 * (pj2['S'] / pj1['S'] - 1):+.2f}%); stop test met g2 {pj2['converged']}, g1 {pj1['converged']}")
    print(f"  round jet: relax 0.05, iterates 550-650: g2 mean {rj2['tail_mean']:.5f} (cycle {rj2['tail_min']:.5f}-{rj2['tail_max']:.5f}) / "
          f"g1 mean {rj1['tail_mean']:.5f} (cycle {rj1['tail_min']:.5f}-{rj1['tail_max']:.5f}); relax 0.1 g1 mean {rj1b['tail_mean']:.5f} "
          f"(cycle {rj1b['tail_min']:.5f}-{rj1b['tail_max']:.5f})")
    v = V["rj"][0]
    edge = abs(v - 0.086) <= rj_unc or abs(v - 0.102) <= rj_unc
    print(f"    value {v:.5f} ± {rj_unc:.5f} (larger of half the relax-0.05 cycle and the relax 0.1 -> 0.05 shift of the mean); "
          f"'*': no fixed point (period-4 cycle of the production site), stop test unmet by construction"
          + ("; ON THE BAND EDGE within its uncertainty, marked ✗ (outside the band at the estimate)" if edge else ""))
    print(f"  plane wake: g2 {pw2['S']:.5f} (stop test met {pw2['converged']}, {pw2['n_it']} iterates) / g1 {pw1['S']:.5f} "
          f"(stop test met {pw1['converged']}, last-40 spread {pw1['tail_max'] - pw1['tail_min']:.1e}) ({100 * (pw2['S'] / pw1['S'] - 1):+.2f}%)")
    print("  plane wake, marched: no physical-coordinate march on the r52 path")
    for r in MIX_R:
        a, b, c = (mix[(r, n)]["S"] for n in MIX_N)
        print(f"  mixing layer r = {r:g}: n 4801 {b:.5f} / n 2401 {a:.5f} ({100 * (b / a - 1):+.1f}%: "
              f"{'† grids differ > 2%' if abs(b / a - 1) > 0.02 else 'grids agree'}); Richardson (order 1) 2b - a = {2 * b - a:.5f}; "
              f"n 9601 {c:.5f}; stop tests met {all(mix[(r, n)]['conv'] for n in MIX_N)}")
    print(f"  wall jet S: outer 7201 {w7['S']:.5f} / 3601 {w3['S']:.5f} ({100 * (w7['S'] / w3['S'] - 1):+.2f}%), dx 0.005; "
          f"momentum monotone {w7['ok']}/{w3['ok']}")
    print(f"  wall jet y_m/y_1/2: 7201 {w7['ym']:.4f} / 3601 {w3['ym']:.4f} ({100 * (w7['ym'] / w3['ym'] - 1):+.2f}%)")
    print(f"  wake / plane jet: {V['wj_pj'][0]:.4f} / {V['wj_pj'][1]:.4f}")
    print(f"  round / plane jet: {V['rj_pj'][0]:.4f} / {V['rj_pj'][1]:.4f}; '*' inherited from the round jet")
    json.dump({"V": {k: list(v) for k, v in V.items()}, "rj_unc": rj_unc,
               "mix": {f"{r:g}_{n}": mix[(r, n)] for r in MIX_R for n in MIX_N}},
              open(Path(__file__).with_suffix(".json"), "w"), indent=1)
