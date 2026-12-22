# The solver of version 1 (`principle-c1`) on B1D

Code [`src/turbmom/b1d_v1.py`](../../../src/turbmom/b1d_v1.py), equations as in
[version1_statement.md](version1_statement.md). Rows: `python tools/b1d_run_rows.py start --v1` (**not run**;
the rows as cases: `tools/b1d_v1_rows.py`). Checks:
`validation/turbmom_b1d_v1_check.py` and its log; second code `validation/turbmom_b1d_v1_second.py`; off-row cases
[`v1_cases.json`](v1_cases.json). No benchmark row was solved and nothing was compared with a target.

## The curved channel (10 rows)

The judged page first printed τ = a r + b/r², copied from `validation/turbmom_curved_channel.py` (Result 17) without
being derived. Azimuthal momentum gives τ = a + b/r². The judge ruled it a correction of the mean equation, not of the
rule ([report](../judge/b1d_version1_statement_gate_rev2.md)); the code uses it. On the off-row case the printed form
had differed by −0.98% (convex C_f) and +0.49% (concave).

**Bulk velocity** (SPEC section 4; [judge](../judge/b1d_solver_wall_gate2.md)): u_b is the r-weighted mean
∫u r dr/(r_c H), held at 1 (`CURVED_BULK`). The value with the plain gap mean is solved too, at the scored grid, and
printed beside; it is never scored.

## Where the mean equations come from

- The first code takes them from the judged page. They were re-derived from the momentum equation afterwards.
- The second code **took its forms from the page**. It questioned only the curved channel's. It is therefore an
  independent check of the numerics and of the rule's formulas, not of the mean equations.
- The mean equations are checked by the judge's re-derivation (every flow of section 2), and by a separate derivation
  done without the repository (see below).
- That separate derivation ([v1_mean_equations_derivation.md](v1_mean_equations_derivation.md); a fresh agent that read
  no file) gives the same mean equations as the corrected page for
  every flow of section 2, injection/suction included: no mismatch. It reads the curved channel's "constant pressure
  gradient" as constant ∂p/∂θ, and lists the gap mean and the r-weighted mean as possible bulk velocities without
  choosing.

## Method

| Flow | Method |
|---|---|
| parallel wall flows | the stress law is inverted at each point; trapezoid rule on wall-clustered regions; root search for the wall stresses |
| one-signed two-wall stress | mid-gap; a bracket that closes on the jump is no solution; two roots give "not unique" (start 1 lowest, start 2 highest) |
| supersonic | the same, with a fixed point on the temperature |
| sink flow | two-point problem in (f, total stress), Newton after Picard passes |
| jets, wakes | Runge-Kutta from the axis in √ξ, variable √f; S from f(1) = ½; the page's edge iteration |
| mixing layer | shooting across the turbulent span, whose ends are unknowns; edge iteration |

Steps 2 and 3 of SPEC section 4 are followed per row, from 200 intervals to at most 25600. After an accepted pair
every solve goes on to at least 3200 intervals. Numerical choices of this
code, none of which enters the equations: far-end grading of a wall region (power 4), the fixed root-search ranges (table below), the stop tolerances.

## Held rows (SPEC section 4)

A wall record carries `newton_correction` = `{solve: value}`, the largest over both starts and over every converged
solve of the accepted (or recorded) pair, its check solves and the finer grids; `newton_shift` = `{solve: value}`, the
change of the row's quantity when the full correction is added once, in units of the step-2 limit (the largest of the
flagged solves, or of all if none is above 1e-5); and `failed_checks`, the check solves that failed to iterate. These
are the row runner's field names and units. "inf" stands for a correction that is not finite or cannot be had. Version 1 is not a Newton solver on its wall flows
(a quadrature and a root search), so the measure is taken on the discrete equations: the momentum equation at every
node, the temperature equation at every node in the supersonic flows, and the driving condition; their full Newton
correction, by GMRES, with each field against its largest value and each scalar against itself or the largest wall
stress. The velocity's correction is measured too. The sink flow uses its own Jacobian. The adapter leaves a held row
out of the answers and names it in `.beside.md`.

The records are otherwise the same as before this change: check C compares the off-row records with
`v1_records_before_check_solves.json` (the solver at 6da42297), and all are equal. The curved channel is left out of that check; the
judge compared three curved cases with the solver at 210b34f, and they are equal too
([difference check 2](../judge/b1d_version1_solver_diffcheck2.md)). The sink flow's correction uses one-sided differences, not the central ones SPEC
asks for: accepted for version 1 while its corrections stay below 1e-8.

## Finer grids (SPEC section 4)

A row record carries `finer_grids`: `{solve: [start 1, start 2]}`, each `{start, grids, values, labels}`, with every
grid from 200 on, `values` null where that grid failed, and `labels` holding "finer grid failed" and/or "finer grid
moved more than the limit". A move is a later grid against the **accepted (scored) value**, by more than the step-2
limit. A label changes no status. The curved channel adds `gap_mean`. The adapter accepts these fields (`BESIDE_KEYS`),
prints them in `<answers>.beside.md` and never puts them in the answers. The reference solver branch had not defined
names when these were chosen.

## Checks (SPEC section 8), off-row cases only

| Check | Result |
|---|---|
| A, exact solutions, rule off or constant N | all within 0.01%; the mixing layer against a **numerical reference**, below |
| B, manufactured solutions | second order for wall flows, supersonic and sink; fourth order or round-off for free shear |
| C, two starts, steps 2 and 3, records read by the scorer's `start_state` | pass |
| D, second code | every quantity within 0.1%; largest difference 5e-5 (mixing layer) |
| E, root search next to the no-solution band; mixing at r = 0.02, 0.8 | pass |
| Correction test: every wall solve of C; F, a state moved by 1e-3 on purpose | at most 4e-11; F returns it to within 1e-5 |

**Mixing layer, SPEC section 8 item 1 (accepted by the judge as a numerical reference).** With a constant viscosity the similarity
equation −F f′ = ν f″ has no closed form. The reference is numerical: r = 0.3, ν = 4·10⁻⁴ on [−0.2, 0.2], shot
outwards from η = 0 with scipy's DOP853 at relative tolerances 10⁻¹² and 3·10⁻¹⁴ (S differs by 1e-13 between them).
The solver integrates with its own fixed-step RK4 from the lower end and differs by 8.6e-7. It tests the integrator,
the F(0) condition and S; it does not test the search for the turbulent span's two ends.

- In the manufactured wall cases the constants come from an adaptive quadrature of the rule, using the rule's own
  length and inversion functions. An error in those two formulas is caught by D, not by B.
- The second code was written by a separate agent from the page, SPEC section 4 and the case file, without reading the
  first.
- The second code found one fault in the first (a factor of two in the zero-friction Couette-Poiseuille condition,
  fixed before this log) and the curved-channel error above.
- Not verified: the injection/suction flow (not coded), mixing r = 0 (a row; check E shows convergence at r = 0.02 and 0.8), and any benchmark row.

## What the second code's author saw

A keyword search of SPEC.md for the supersonic settings returned single lines from outside section 4. As the author
lists them from memory of that session (no new search):

| Where | Flow | Seen |
|---|---|---|
| SPEC 12 | supersonic channel, 4 rows | old C_f 0.00608, 0.00499, 0.00418, 0.00982 and new centres 0.00779, 0.00640, 0.00535, 0.00700 |
| SPEC 9 | open channel (the line was cut; Re_τ 994) | a model's error, −0.81% to −0.12% |
| SPEC 9 | supersonic channel CH15B | S-A error "from +29.7% to" (cut) |
| SPEC 5, 12 | supersonic | the Mach 3 band 2.3% (was 1%); Re_b up to 1.7% lower; Pr 0.72; S-A form sensitivity of C_f 0.6 to 1.3% |
| statement 2.3 | mixing layer r = 0.6 | 0.066 and 0.058: two codes' values of **our rule**, not a target (the author took them for one against a target) |

Its choices (author's account): supersonic method, grid, relaxation, tolerance and first guess rest on generic
numerics, and the definitions on SPEC section 4; nothing was fitted to or compared with those C_f values, and its grid
stop is n against 2n. No jet, wake, sink or curved-channel value was seen. For the mixing layer it cannot exclude that
0.066 or 0.058 coloured its sense of a plausible size; three starting guesses give the same S to 1e-14. Its supersonic
answer agrees with the first code's, written without those lines in that search, to 5e-7. **The first code's author
(this session) had read more: Result files with this rule's errors, and SPEC in full.**

## What the two starts do, and do not

| Flows | Start 1 and start 2 |
|---|---|
| one-wall flows, plane Couette, KKH, CPQS, Cheng, Corenflos, supersonic | every root of the constraint in a **fixed** range is found (wall stresses 1e-8 to 1; supersonic Re_τ from Re_b/400 to Re_b/4); start 1 takes the lowest, start 2 the highest |
| annulus, curved channel | two Newton solves from SPEC's ν_t and ten times it |
| sink flow | two iterations from SPEC's ν_t and ten times it |
| jets, wakes, mixing layer | **empty**: the two starts are the same iteration (similarity rescales ν_t), so their agreement is no evidence of uniqueness; other free-shear branches exist (Result 50) |

- The start does not only set a first guess: among several roots it chooses one, and it sets the grid's first cell on
  the one-wall flows. It does not enter the range searched.
- **Corenflos** (the audit's fault, fixed): the earlier search dropped any interval next to the region with no solution,
  and its points moved with the start, which comes from the row's values. The edges of that region are now found by
  bisection, the points are fixed, and check E covers both sides of the band with four starts and three grids.
- **Free-shear domain:** the record's doubled-domain value is equal by construction (l = 0 and U = the stream value
  beyond the edges). It is **not a test** and is not claimed as one.
- A **named numerical failure** (`NoSolution` and its kinds: bracket, iteration, singular system; or numpy's
  `LinAlgError`) goes on to the next grid, and its reason is kept in the record (`finer_grids ... failures`). Every
  other error, a fault of the machine included, stops the part: no record, no status. A failed gap-mean solve is
  recorded and printed (`gap_mean_failed`).
- **Check solves** (SPEC section 4 step 3): the tighter tolerance, the sink's doubled domain (twice the intervals, past
  25600 if need be) and the free-shear domain. If one fails to iterate, that grid gives no accepted pair and the
  doubling goes on; its ordinary value may still be the coarse half of the next pair if only the tighter solve failed.
  The start is "unconverged" only if no grid up to 25600 passes. Each failure is printed with the row. Version 1 has no
  level 0 and no ambient levels. Its jets and wakes stop at their own edge, so their doubled domain adds no intervals.
- In the manufactured one-wall cases the added stress creates further roots; check B searches only around its own.

## Adapter and runner

`tools/b1d_adapter.py --model v1` and `tools/b1d_run_rows.py --v1` carry version 1. The reference models' records and
answers are byte-identical to those of the tools before the change (`tests/test_b1d_v1_tools.py`); `b1d_score.py` is
not touched.

```
python tools/b1d_run_rows.py start --v1 --out DIR --run-rows          # not before SPEC section 9 allows it
python tools/b1d_adapter.py --records DIR/records --model v1 -o v1.json   # writes v1.json.beside.md too
python tools/b1d_score.py v1.json --md tables.md --json tables.json
```

- **Rough walls (13):** recorded as "cannot run", in the frozen scorer's words.
- **Injection/suction (2):** never planned or solved; a record for one is refused. The frozen scorer has no "held back"
  status, so the rows have no answer and read **"not run"** (SPEC section 9's own word). F4 then drops out of that
  document's headline, which is the headline of the 117. Scoring version 1 in one document with the reference models
  drops F4 from their headline too (their 117 figure); their 119 figure needs their own document.
- **Section 8 status** comes from `turbmom_b1d_v1_check.log`; second-code differences from its D lines.
- **Beside the score:** `v1_beside_score.json` (free-shear branches, the 50 calibration rows, "of 117, final check not
  run", the curved bulk and mixing reference notes). `b1d_adapter.beside_text(path, tables)` also splits the rows
  passed by the calibration list.
- **Calibration marks in the scorer's tables:** the row files carry a `principle-c1` label on the free-shear rows and
  "not a calibration row (no roughness data)" on the transitional ones. Its other tables print "no label".

Before injection/suction can be run, its code has to be written (page section 2.1) and checked away from the rows'
parameters, and the meaning of Re_m and V/U_m taken from the reference columns' definitions.
