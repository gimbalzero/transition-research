# principle-c1r: version 1 with a fully rough wall. Freeze page for the GATE

**Status: judged FROZEN WITH LIMITS, go with conditions ([gate](../judge/v1r_gate.md), at 009438f6); corrected to its findings; no row solved.** The predicted values, ranges and calls in section 4 are unchanged since
009438f6. Decision: [version2_direction.md](version2_direction.md), "Third decision" (2026-12-23). Derivation: D90 revision 2
([entry](../../turbmom_derivations.md), [judge](../judge/D90r1_derivation.md): SOUND WITH LIMITS).

**Prediction in one line: 2 of the 7 rows pass. All five pipes miss, with friction 6 to 8% too low, and both channel rows pass.** The six transitional rows cannot run.

**The pipe part of that prediction is not blind.** B_s was read from the same pipes, Nikuradse's law is his own summary of them, and the closed formula ln(R/k_s)/κ + 8.5 − 3.2 gives all five errors within 0.1 point. The run
confirms bookkeeping and scatter; it is not a test of prediction. Any change of form or constant from here on is a new version with these rows counted as seen.

**Baseline on the same 13 roughness rows:** S-A 6, k-ω 3, SST 3 (from the gate report). The predicted 2 is below all three.

## 1. What is frozen

| Item | Value |
|---|---|
| Name | `principle-c1r` |
| Smooth walls, free shear | version 1, unchanged |
| Rough wall, row class `rough_wall` | U = 0 from the zero plane to y = δ, the smooth length above; U₀⁺(δ⁺) = ln(k_s⁺)/κ + B₀ − B_s |
| Row class `rough_wall_transitional` | no form: "cannot run", not passed |
| Constants | the six of version 1, and **B_s = 8.5, imported** ([registry](../constants/calibration/principle-c1r.json)) |
| Calibration rows | version 1's, and **all 13 roughness rows** |
| Broken assumption it repairs | version 1 has no wall condition for a rough wall |

The registry lies beside version 1's own, in `constants/calibration/`. `tools/constants.py` takes only rules on the scorecard's path, so it does not check this registry; only a test
binds the values to the code. Seven constants, one of them new, and three declared choices: the zero plane, the unchanged length, the row class.

## 2. Smooth rows are version 1

- `b1d_v1r.solve` hands every smooth case to `b1d_v1.solve`, unchanged (test).
- On all 21 off-row stand-in cases, one or more for each flow version 1 runs, every value and ν_t agrees to the last bit ([check log](../../../validation/turbmom_b1d_v1r_check.log), E).
- `b1d_v1.py`, `sigma.py`, the runner, the adapter and the scorer are byte-identical to those at 19a3702, where version 1 was solved.

So **only the 7 fully rough rows need a run**: SPEC's "scored on every row" is met by identity, and version 1's published results stand for all others. Injection/suction stays closed.

**How the count is stated**, N being the rows passed here: "30 + N of 115, final check not run: 19 + N of 63 calibration rows, and 11 of 52 outside them." The 11 are the same passes as version 1's 11 of 65; the 65 became 52 only
because 13 roughness rows became calibration rows. On the same 52 rows: S-A 14, k-ω 9, SST 11 (gate report). The number of versions and M (666 on 2026-12-23) stand beside it.

## 3. The judge's findings on revision 2

| # | Finding | State |
|---|---|---|
| 1 | the zero plane as log-law origin is an unlisted assumption | listed as Ap. Since found **false for the two channel rows' source**: its two planes lie 0.30 k_s apart ([page](../ideas/rough_zero_planes.md)) |
| 2 | "at every height above δ" is false | corrected: from about y = k_s upward |
| 3 | C36 may not support it | said in the entry |
| 4 | revision 1 superseded, not refuted; one form fixed before any row prediction | done; fixed 2026-12-22 |
| 5 | force balance correct | nothing owed |
| 6 | sensitivity to the zero plane understated | corrected |
| 7 | nearly the slip form | said |
| 8 | register lines missing | the nine screens it means are in [versions.md](versions.md) now (20, 55, 30, 12, 4, 15, 12, 14, 30). The rest: section 7 below |
| 9 | the guard could be skipped with another law | closed (test) |
| 10 | the off-row prediction tests neither revision | stands; no source to test it is known |
| owed | seven-row prediction; GATE | section 4; [done](../judge/v1r_gate.md) |

## 4. Prediction for the seven rows

Made before any of them was solved, by **interpolating around the rows**: solves at R/k_s 7% and Re_τ 8% either side, and the middle taken ([log](../../../validation/turbmom_b1d_v1r_prediction.log)). `lessons.md` says not to do
this, because the rule's side of each row is then known. One solve, the smooth half at Re_τ 920, is 1.5% from a plane-channel row. Error = rule minus measurement.

| Row | Limit | Predicted error | Range | Verdict |
|---|---|---|---|---|
| pipe, R/k_s 15 | 2% in λ | **−7.9%** | −13 to −5 | **miss** |
| pipe, 30.6 | 2% | **−7.2%** | −10 to −5 | **miss** |
| pipe, 60 | 2% | **−6.7%** | −9 to −4.5 | **miss** |
| pipe, 126 | 2% | **−6.3%** | −8.5 to −4 | **miss** |
| pipe, 252 | 2% | **−6.0%** | −8 to −4 | **miss** |
| channel, Re_τ 750 | about 0.7 in ΔU⁺ | **+0.2** | −0.15 to +0.5 | **pass** |
| channel, Re_τ 1000 | about 0.8 | **+0.1** | −0.2 to +0.45 | **pass** |

**Where the pipe miss comes from.** With B_s and k_s given, U_b⁺ = ln(R/k_s)/κ + 8.5 − D, with D the outer flow's velocity defect. The rule's own core has D = 3.20 at every R/k_s. Nikuradse's fully rough law,
1/√λ = 2 log₁₀(R/k_s) + 1.74, amounts to a constant 4.92 where the rule has 5.30, and to a slope 1/0.407 where the rule has 1/0.401. The rule's rough pipe is therefore 0.48 to 0.58 u_τ too fast.
**Which part is at fault is not identified:** the combination of B_s = 8.5, the supplied k_s and plane, κ and the unchanged outer flow gives this. An earlier wording blamed the outer flow and is withdrawn. The judge's smooth
pipes, off the rows, account for about half of the excess by one friction law and nearly all by another, and a B_s of 7.92 to 8.02, the wall form's own constant, would remove it.

- *Zero plane:* if the log law starts above the plane of Nikuradse's diameter, the measured λ is higher than the rule's by up to 5% more at R/k_s 15 and 0.5% at 252. That is why the ranges reach further down for rough pipes.
- *Scatter of the rows about Nikuradse's law:* ± 2%, chosen. It is what the upper ends rest on.
- *Reynolds number:* the rows are fully rough in the rule; λ changes by 0.01% or less from Re 1.05·10⁶ to 2.2·10⁶.

**The channel rows.** The rule gives ΔU⁺ 7.42 and 8.14 near them. The source's own fit gives 7.64 and 8.36 against a smooth law of κ 0.4, B 5.2. The benchmark subtracts from smooth simulations instead, which lie about 0.34 to
0.41 lower, so I expect references near 7.25 and 8.0. The range adds in quadrature: how far the rough simulations lie from the source's fit (0.2, chosen), the smooth fit (0.1, chosen), the two planes (0.18) and the
uncertainty of d (0.05). The limit is read as twice 5% of ΔU⁺ from the row's note.

**The two limits given for the channel are estimates** from the row's note. The frozen scorer reads the row's own limit, and that alone decides.

**What would prove this prediction wrong:** any pipe row that passes, any error of the opposite sign in the pipes, an error at R/k_s 252 that is not smaller in size than the one at R/k_s 15 (the two ends only, not every
step), or a channel row that misses. **Any error outside its stated range, pipe or channel, is reported as a miss of the prediction**, whatever the row's verdict.

**How the ranges were made:** by hand, no script computes them. They merge the uncertainty of the prediction with the scatter of the measurements. The upper end at R/k_s 15 does not follow from the ± 2% above. The two-grid error of the
solves behind them was not printed.

**Seen:** the input values of all 13 rows, k_s⁺ of the pipe rows included as worked out from Nikuradse's law (with Re and R/k_s it gives a rough λ); the limits of the five pipe rows and the note on the channel rows' limit; Nikuradse's law as every textbook prints it, and the source's eq. 2.9; D88's heading, with version 1's
friction error on smooth pipe simulations; ΔU⁺ of the cubes. The channel rows' note lies in the same record as their centre; only the note was printed. **Not seen:** any centre of the 13 rows, any friction or ΔU⁺ value of the two sources, any scores file, Results 39 and 49.

## 5. How it runs

    python tools/b1d_v1r_rows.py plan
    python tools/b1d_v1r_rows.py start --out DIR --run-rows          # needs the launch's permission, model "v1r"
    python tools/b1d_v1r_rows.py answers DIR --blind B.json           # held rows for the judge, no value
    python tools/b1d_v1r_rows.py answers DIR --answers A.json --page P.md

- **No frozen file changes.** [`b1d_v1r_rows.py`](../../../tools/b1d_v1r_rows.py) is new and imports the frozen runner (permission, frozen-row recognition, run list) and the frozen scorer. The frozen `--v1` route can't carry this version: it
  answers every rough row "cannot run" and labels the column `principle-c1`.
- The solver [`b1d_v1r.py`](../../../src/turbmom/b1d_v1r.py) follows SPEC section 4: two starts, grid pairs to 0.1%, tighter tolerance, finer grids to 3200, the Newton correction. For ΔU⁺ the smooth and rough solves and
  their difference move on together.
- SPEC section 8, off the rows: exact laminar solution, manufactured solution with order 2.00 (planar and in r), and the second code within 4·10⁻⁷ on six cases.
- Tried on two off-row stand-ins from solve to answers, and on invented records for all 13 rows through the frozen scorer. Without the permission the rows are refused (tested).
- **Launch:** the run list `v1r_runs.jsonl` is committed empty, because the tool refuses a list that doesn't exist. One run, published whatever it gives, then an audit.
- **Text above the tables:** [v1r_front.md](v1r_front.md) stands above the tool's output when it is published; the tool doesn't print it.
- **Not automatic:** the page holds the 13 roughness rows only. The total is version 1's published count plus the rows passed here, added by hand and shown apart.

## 6. What a gain may be called

- A gain: "N of 13 roughness rows pass, all calibration rows."
- A pipe miss: "the combination of B_s = 8.5, the supplied k_s and plane, κ and the unchanged outer flow fails on these pipes; which part is not identified."
- **Neither may be called** a prediction, evidence for or against the wall form alone, a failure of the outer flow, or progress outside the calibration list.

The version has a validity window and is never a full pass.

## 7. Register

The gate counts 83 solves and paper estimates that were missing, now in [versions.md](versions.md): 45 agreement solves (27 of them not on section 3 flows), 20 off-row solves of this page and 18 paper estimates of the zero plane.
M goes from 583 to **666**. (The gate report says 582 to 665; one solve of another line was entered after it.)

## 8. Not checked

The full test suite; the logs on the second processor class, except the check log of section 2, which is identical with its settings emulated; the second code on the row tool's own grids; the limits' other parts for the channel rows; how the rows' centres were formed.

## After the run

*Written 2026-12-23, after the result ([run](v1r_run/README.md)) and with the row records open. Nothing above this heading was changed; no new solve.* Both channel errors fell outside my ranges, with the opposite sign, because I put the references too
low by 0.74 at Re_τ 750 and 0.90 at 1000 ([split](../../../validation/turbmom_b1d_v1r_after.log), which returns both row centres to 0.001). **The main fault, 0.54 and 0.73 of it, was using the source's fit, its eq. 2.9, as the rough-wall shift in
the benchmark's window.** The source reads its shift at a single height, y_c = 0.4 L_z. Its rough profiles are not parallel to its smooth law: the shift falls steadily with height, from 8.3 to 8.1 across the window (0.2 to 0.3 H) and to 7.4 at 0.8 H for
Re_τ 750, and from 9.2 to 9.0 and to 7.5 for 1000. In the window it averages 8.18 and 9.09, where the source prints 7.57 and 8.58 and its fit gives 7.64 and 8.36. I had allowed 0.2 for this step. **The smaller fault, 0.19 and 0.16, was the smooth
side:** I put the smooth simulations 0.39 and 0.36 below that law, from a logarithmic fit with κ 0.384; they lie only 0.19 below it in the window, and I had allowed 0.1. The planes are not the main cause: 0.18 was my whole allowance for them. A zero plane set slightly
too low would also make the shift fall with height, and these data don't say how much of the fall is that. The lesson: a roughness function taken from a source must be read in the benchmark's own window before it stands in for a row.
This explains the estimate, not the rule: the rule's own numbers came out as expected, and both rows pass at 71% and 84% of their limit.

**Added from the [audit](../judge/v1r_audit.md).** The smooth simulations also leave the log law with height, so the fall of the shift to 7.4 and 7.5 is not all due to the rough wall; smooth minus rough falls by 0.12 and 0.17 inside the window. None of this is a ground to move a centre.
