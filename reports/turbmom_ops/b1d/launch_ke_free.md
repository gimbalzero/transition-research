# B1D: launch of the k-epsilon yardstick on the five free-shear rows (F7)

Model page: [baseline_ke.md](baseline_ke.md), section 5. Not launched: the judge's gate comes first. No value of a
free-shear row has been solved with this model, and none is opened until the coordinator says so; these rows are published
after those of S-A, k-omega and SST.

## Fixed text (SPEC section 13, verbatim)

- **Free shear.** A pass means "inside the scatter of measured spreading rates", not accuracy and not prediction: these are
  calibration flows. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the
  jet averaging window were not set blind.

- Not a blind or unseen calibration. What the authors of the 1974 model fitted it on was not read: **unknown**. The
  family's constants are commonly traced to decaying grid turbulence, the log layer and free shear flows, so any of the
  five rows may be a calibration flow of it.
- Nothing is tuned; there is no round-jet, vortex-stretching or other correction.
- The second code was written from the same model page and covers the mixing layer only.

## Rows, starts, order

| Part | Row |
|---|---|
| 000 | free_shear.S.plane_jet |
| 001 | free_shear.S.round_jet |
| 002 | free_shear.S.plane_wake |
| 003 | free_shear.S.mixing_r0 |
| 004 | free_shear.S.mixing_r06 |

The two reported flows (round wake, mixing r = 0.9) are not solved. Each part has the two starts of SPEC section 4, x1
and x10: `f` as the frozen solver's, `k = 0.01 U_s^2` inside `|eta| < 2 L0`, `nu_t = 0.02 U_s L0` times the start,
`eps = Cmu k^2/nu_t`, and the edge values of level 0 outside.

**Ambient statement, for k and eps.** At every free edge, levels j = 0, 1, 2, ...: `omega_e = 10^-(2+j) U_s/L`,
`nu_t,e = 10^-(3+j) max nu_t`, `k_e = nu_t,e omega_e`, `eps_e = Cmu k_e omega_e`. No free stream decay term and no floor
on `k` or `eps` in the first code (the iteration keeps them positive). The level and domain rules are the frozen solver's.

**Laminar statement.** SPEC section 4 unchanged: `max nu_t/(U_s L) < 1e-4` is laminar. The momentum and continuity
operators are the frozen solver's, and the model enters them only through `nu_t = Cmu k^2/eps`; the frozen solver's exact
solutions for them are inherited (`claude/b1d-solver-free`).

## Code and checks

- Solver: `src/turbmom/b1d_free.py` as at 6b64fb3e, unchanged (sha256 f6d1676bf7a444ff...; identical to the file the
  earlier free-shear checks were made with), with `src/turbmom/b1d_ke_free.py` on top. Runner:
  `tools/b1d_ke_rows.py --free`, which solves through the reference runner's `free_part` (imported, not edited).
- Also copied unchanged from 6b64fb3e: `b1d_second_free.py`, `tools/b1d_free_tag.py` and the solver's own verification
  scripts and logs (`validation/turbmom_b1d_solver_free_*`); the frozen adapter's test reads them once the solver is in
  the checkout.
- Accepted solve: the frozen solver's tests (step, and residual scaled with its Jacobian, below 1e-8) and, new, the
  residual condition of the wall code with no Jacobian: each equation at each node over the sum of its own terms'
  sizes, limit 1e-4. A record carries it in `scaled_residual`.
- Manufactured solutions, plane and round jet, plane and round wake, mixing: all pass at order 2
  (`validation/turbmom_b1d_ke_free_mms.log`).
- Off-row status, mixing r = 0.3: turbulent from both starts, S 0.0707575; residual condition: 18 solves, none refused,
  largest 2.0e-8 (`validation/turbmom_b1d_ke_free_status.log`).
- **What is not checked.** No jet or wake is solved off the rows: every defined jet and wake is a frozen case. For them
  the new residual condition was checked only for completeness of its terms (`tests/test_b1d_ke_free.py`), and there is
  no second code. A genuine solution refused by it would show as a failed solve, not as a wrong value.

**The second code's floors** (the model page states none): `k >= 0.5 k_e`, `eps >= 0.5 eps_e` and
`eps >= 0.3 k eps_e/k_e` in the coefficients, active at 235 quadrature points at the accepted solution. It cannot do
without them: cut to 1/10 its iteration fails (the two starts give 0.068 and 0.0003) and removed it finds no solution.
At 1/100, 4 points touch them and S is 0.070772 against 0.070763 (+0.012 %), a run its own settling test does not pass
(`turbmom_b1d_ke_second_floors.log`). The first code has no floor and gives 0.070757, 0.008 % from the second code as it
stands.

## Launch

Detached checkout of the judged commit, permission file naming that checkout, commit, `ke` and a fresh output directory,
then `python tools/b1d_ke_rows.py start --free --out DIR --run-rows --jobs 4`. Refused without the permission file
(`tests/test_b1d_ke_rows.py`). One record per row, each sealed by its hash in the run list `ke_runs.jsonl`. A part that
is stopped is solved again from its start. Permission file removed at the end.

The reader `tools/b1d_ke_answers.py` handles wall records only: the step from free-shear records to the scorer's answers
is not written yet. It is needed before these rows are opened, not before they are run.
