# The solver of version 1 (`principle-c1`) on B1D

Code [`src/turbmom/b1d_v1.py`](../../../src/turbmom/b1d_v1.py), equations as in
[version1_statement.md](version1_statement.md). Rows: `tools/b1d_v1_rows.py` (**not run**). Checks:
`validation/turbmom_b1d_v1_check.py` and its log; second code `validation/turbmom_b1d_v1_second.py`; off-row cases
[`v1_cases.json`](v1_cases.json). No benchmark row was solved and nothing was compared with a target.

## The curved channel (10 rows)

The judged page first printed τ = a r + b/r², copied from `validation/turbmom_curved_channel.py` (Result 17) without
being derived. Azimuthal momentum gives τ = a + b/r². The judge ruled it a correction of the mean equation, not of the
rule ([report](../judge/b1d_version1_statement_gate_rev2.md)); the code uses it. On the off-row case the printed form
had differed by −0.98% (convex C_f) and +0.49% (concave).

**Open:** which mean velocity Re_b is built on. The code holds the gap mean ∫u dr/(r_o − r_i) at 1, the named setting
`CURVED_BULK`; `"r-weighted"` is ∫u r dr/∫r dr. The page writes u_b without saying which. With the judge.

## Where the mean equations come from

- The first code takes them from the judged page. They were re-derived from the momentum equation afterwards.
- The second code **took its forms from the page**. It questioned only the curved channel's. It is therefore an
  independent check of the numerics and of the rule's formulas, not of the mean equations.
- The mean equations are checked by the judge's re-derivation (every flow of section 2), and by a separate derivation
  done without the repository (see below).
- That separate derivation (a fresh agent that read no file) gives the same mean equations as the corrected page for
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

Steps 2 and 3 of SPEC section 4 are followed per row, from 200 intervals to at most 25600. Numerical choices of this
code, none of which enters the equations: far-end grading of a wall region (power 4), the root-search range (300 times
the start's stress each way), the stop tolerances.

## Checks (SPEC section 8), off-row cases only

| Check | Result |
|---|---|
| A, exact solutions, rule off or constant N | all within 0.01%; **none for the mixing layer** (no closed form) |
| B, manufactured solutions | second order for wall flows, supersonic and sink; fourth order or round-off for free shear |
| C, two starts, steps 2 and 3, records read by the scorer's `start_state` | pass |
| D, second code | every quantity within 0.1%; largest difference 5e-5 (mixing layer) |

- In the manufactured wall cases the constants come from an adaptive quadrature of the rule, using the rule's own
  length and inversion functions. An error in those two formulas is caught by D, not by B.
- The second code was written by a separate agent from the page, SPEC section 4 and the case file, without reading the
  first. While searching SPEC it saw some reference values and reference-model errors; it used none.
- The second code found one fault in the first (a factor of two in the zero-friction Couette-Poiseuille condition,
  fixed before this log) and the curved-channel error above.
- Not verified: the injection/suction flow (not coded), mixing r = 0 (a row; only r = 0.02 and 0.8 were seen to converge
  off-row), and any benchmark row.

## For the start and the score

- Starts. For an algebraic rule SPEC's ν_t start moves only the first guess. In free shear the second start's ten times
  ν_t cannot change the answer (page, section 2.3).
- Start friction velocities come from the rows' reference values, as SPEC section 4 says; they centre a search.

## What the adapter needs for this model

`tools/b1d_adapter.py` refuses these records today. It needs:

1. A `MODELS` entry `v1` with its column name, `cal_key` "principle-c1" and `reference` null.
2. `SOURCES` for it: `src/turbmom/b1d_v1.py` and `src/turbmom/sigma.py` (the constants), from one checkout for both
   "wall" and "free" records.
3. Its section 8 results and second-code differences read from `turbmom_b1d_v1_check.log` (lines `A`, `B`, `D`), not
   from the reference solvers' logs.
4. Held-back rows allowed to be absent: injection/suction has no record, so it reads "not run". It now refuses a
   missing scored row.
5. Nothing for rough walls: their records declare "no defined form" in the frozen scorer's words.

Two things the frozen scorer cannot carry, so they go in the register with each score: the other free-shear branches
(`FREE_SIDE`, printed by the runner; `side` has no field for them), and the calibration rows (50, page section 4), of
which the row files label only the free-shear ones for `principle-c1`.

Before injection/suction can be run, its code has to be written (page section 2.1) and checked away from the rows'
parameters, and the meaning of Re_m and V/U_m read from that data directory.
