# principle-c1r: version 1 with a fully rough wall. Freeze page for the GATE

**Status: prepared for the judge (GATE), no row solved.** Decision: [version2_direction.md](version2_direction.md), "Third decision" (2026-12-23). Derivation: D90 revision 2
([entry](../../turbmom_derivations.md), [judge](../judge/D90r1_derivation.md): SOUND WITH LIMITS).

**Prediction in one line: 2 of the 7 rows pass. All five pipes miss, with friction 6 to 8% too low, and both channel rows pass.** The six transitional rows cannot run.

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

The registry lies beside version 1's own, in `constants/calibration/`. `tools/constants.py` takes only rules on the scorecard's path, so `constants/principle-c1r.json` would fail its check; a test binds the values to the
code instead.

## 2. Smooth rows are version 1

- `b1d_v1r.solve` hands every smooth case to `b1d_v1.solve`, unchanged (test).
- On all 21 off-row stand-in cases, one or more for each flow version 1 runs, every value and ν_t agrees to the last bit ([check log](../../../validation/turbmom_b1d_v1r_check.log), E).
- `b1d_v1.py`, `sigma.py`, the runner, the adapter and the scorer are byte-identical to those at 19a3702, where version 1 was solved.

So **only the 7 fully rough rows need a run**, and version 1's published results stand for all others. Injection/suction stays closed.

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
| 8 | register lines missing | the nine screens it means are in [versions.md](versions.md) now (20, 55, 30, 12, 4, 15, 12, 14, 30). Still missing: section 7 below |
| 9 | the guard could be skipped with another law | closed (test) |
| 10 | the off-row prediction tests neither revision | stands; no source to test it is known |
| owed | seven-row prediction; GATE | section 4; this page |

## 4. Prediction for the seven rows

Made before any of them was solved, from neighbouring conditions at least 5% away and from theory ([log](../../../validation/turbmom_b1d_v1r_prediction.log)). Error = rule minus measurement.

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
1/√λ = 2 log₁₀(R/k_s) + 1.74, amounts to a constant 4.92 where the rule has 5.30, and to a slope 1/0.407 where the rule has 1/0.401. The rule's rough pipe is therefore 0.48 to 0.58 u_τ too fast. The rough-wall form
passes this error on: **it is A134, the unchanged outer flow, together with κ and B_s taken from different sources, not the wall condition.** No choice of δ consistent with B_s = 8.5 removes it.

- *Zero plane:* if the log law starts above the plane of Nikuradse's diameter, the measured λ is higher than the rule's by up to 5% more at R/k_s 15 and 0.5% at 252. That is why the ranges reach further down for rough pipes.
- *Scatter of the rows about Nikuradse's law:* ± 2%, chosen. It is what the upper ends rest on.
- *Reynolds number:* the rows are fully rough in the rule; λ changes by 0.01% or less from Re 1.05·10⁶ to 2.2·10⁶.

**The channel rows.** The rule gives ΔU⁺ 7.42 and 8.14 near them. The source's own fit gives 7.64 and 8.36 against a smooth law of κ 0.4, B 5.2. The benchmark subtracts from smooth simulations instead, which lie about 0.34 to
0.41 lower, so I expect references near 7.25 and 8.0. The range adds in quadrature: how far the rough simulations lie from the source's fit (0.2, chosen), the smooth fit (0.1, chosen), the two planes (0.18) and the
uncertainty of d (0.05). The limit is read as twice 5% of ΔU⁺ from the row's note.

**What would prove this prediction wrong:** any pipe row that passes, any error of the opposite sign in the pipes, errors that don't shrink from R/k_s 15 to 252, or a channel row that misses.

**Seen:** the input values of all 13 rows; the limits of the five pipe rows and the note on the channel rows' limit; Nikuradse's law as every textbook prints it, and the source's eq. 2.9; D88's heading, with version 1's
friction error on smooth pipe simulations; ΔU⁺ of the cubes. **Not seen:** any centre of the 13 rows, any friction or ΔU⁺ value of the two sources, any scores file, Results 39 and 49.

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
- **Not automatic:** the page holds the 13 roughness rows only. The total is version 1's published count plus the rows passed here, added by hand and shown apart.

## 6. What a gain may be called

"N of the 13 roughness rows pass, all calibration rows." It is **not** a prediction, not evidence for the wall form, and not a gain on rows outside the calibration list, which stays as in version 1. The version has a
validity window and is never a full pass. If all five pipes miss as predicted, that says the outer flow fails there, not that the wall form does.

## 7. Register, for the coordinator to total

Not in `versions.md` yet, all off the rows and without data: 45 (the 15 agreement cases of [rough_equations.md](rough_equations.md) with sand's law, revision 1 and revision 2; solver agreement, but solves of a candidate on listed
flows), 18 (the solves behind section 4: 14 pipe, 4 channel) and 2 (the stand-ins). **Proposed: 65.**

## 8. Not checked

The full test suite; the logs on the second processor class, except the check log of section 2, which is identical with its settings emulated; the second code on the row tool's own grids; the limits' other parts for the channel rows; how the rows' centres were formed.
