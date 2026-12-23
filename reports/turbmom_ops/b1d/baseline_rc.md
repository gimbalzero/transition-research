# B1D side columns: S-A-RC and SST-VRC on family F3

**Names** (NASA's; judge's [gate](../judge/b1d_baseline_rc_gate.md), equations and verification frozen with limits):
the columns are **S-A-RC** and **SST-VRC**. The SST column carries: "SST-VRC, from NASA's page; no published result
reproduced; primary paper not read." Code, test names and logs written before the gate call the same column SST-RC.
In sections 2 and 3, "SST-RC" means NASA's correction as published, which this column puts on the SST-V base.

SPEC section 7: rotation and curvature corrections of the standard models are side columns on F3 (spanwise-rotating
channel, axially rotating pipe, curved channel). They are never scored. This page fixes equations, constants and every
choice **before any solve**. Code: `src/turbmom/b1d_rc.py`. No scored row had been solved when those were fixed; the run and
its table came later (sections 10 to 15, and [rc_table_README.md](rc_table_README.md)).

## 1. Sources

| What | Source read |
|---|---|
| S-A-RC | NASA TMR, Spalart-Allmaras page, "SA-RC" (mirror https://tmbwg.github.io/turbmodels/spalart.html; the NASA host did not answer). It cites Shur, Strelets, Travin & Spalart, AIAA J. 38(5):784-792, 2000, doi:10.2514/2.1058 (**primary not read**, paywalled) |
| SST-RC | NASA TMR, SST page, "SST-RC" (mirror https://tmbwg.github.io/turbmodels/sst.html). It cites Smirnov & Menter, J. Turbomach. 131:041010, 2009, doi:10.1115/1.3070573 (**primary not read**, paywalled) |
| Published result used for comparison | Alletto, OpenFOAM Journal technical note on S-A with rotation/curvature correction, https://journal.openfoam.com/index.php/ofj/article/download/97/96/1719 (rotating channel; also reprints the curves of Shur et al. 2000) |

The TMR mirror's equations are images; their alt text was read. The Alletto note states the same S-A-RC equations.

## 2. Equations as published

Frame quantities: velocities and derivatives are those of the reference frame of the calculation; `Om'` is that frame's
rotation rate. `S_ij = (u_i,j + u_j,i)/2`, `w_ij = [(u_i,j - u_j,i) + 2 eps_mji Om'_m]/2`,
`S^2 = 2 S_ij S_ij`, `w^2 = 2 w_ij w_ij`, and
`N = 2 w_ik S_jk [ DS_ij/Dt + (eps_imn S_jn + eps_jmn S_in) Om'_m ]`.

**S-A-RC** (TMR "SA-RC"). `cb1 St nt` becomes `cb1 (fr1 - ft2) St nt` (that is, the production term of S-A with f_t2
is multiplied by `fr1` and its `ft2` part is not). Nothing else changes.
`fr1 = (1 + cr1) 2 r*/(1 + r*) [1 - cr3 atan(cr2 rt)] - cr1`, `r* = S/w`, `rt = N/D^4`, `D^2 = (S^2 + w^2)/2`.
`cr1 = 1, cr2 = 12, cr3 = 1`. No limit on `fr1`; production may be negative (TMR says so).

**SST-RC** (TMR "SST-RC"). The production `P` in the k and the omega equation is multiplied by
`fr1 = max[min(f_rot, 1.25), 0]`, `f_rot` as `fr1` above with `r* = S/W`, `rh = N/(W D^3)` in place of `rt`,
`D^2 = max(S^2, 0.09 om^2)` (`om` the specific dissipation), `W = w` above. `cr1 = 1, cr2 = 2, cr3 = 1`.
`mu_t`, F1, F2 and the other terms are unchanged.

## 3. Choices (each made before any solve)

| # | choice | reason | other reading, not built |
|---|---|---|---|
| 1 | S-A-RC keeps `ft2` | the baseline is S-A with f_t2; TMR names the form without it SA-noft2-RC | noft2 (built only for the published comparison, as an option) |
| 2 | In `St` (the S-A vorticity) the baseline's vorticity of the velocity in the equations is kept; `Om'` enters only `r*`, `rt` | TMR: the model is the standard one except the factor; same convention as SPEC section 4 | `St` built on the absolute vorticity |
| 3 | SST base is the baseline's SST-V (`P = mu_t W_rel^2`), so the column is, in TMR's naming, SST-VRC. It can change the curved channel, where `S != W_rel` | the side column then differs from the scored column by the correction only | Smirnov & Menter's own base model, production from the strain rate; differs where `S != W_rel` (curved channel) |
| 4 | `Pk = fr1 min(mu_t W_rel^2, 20 b* rho om k)`; `Pw = fr1 al rho W_rel^2` | TMR: `P` "gets multiplied"; the limiter replaces `P` in the k equation by `min(P, 20 b* rho om k)` and is then part of the base term | `min(fr1 P, 20 b* rho om k)` |
| 5 | Limiter constant stays 20 | the base model's | 10 (SST-2003) |
| 6 | `0/0`: `2 r*/(1+r*) = 2S/(S+w)`, taken as 1 where `S = w = 0`; `rt, rh = 0` where `N = 0` | limit of a straight flow; a single node at a symmetry point | none |
| 7 | No k-omega column | no published k-omega-RC in SPEC section 7's sources | |
| 8 | No inertial-frame RC side value | SPEC gives the RC column one value per row | |

Everything else (grids, two starts, tolerances, statuses, wall conditions) is SPEC section 4 and `b1d.py` unchanged.

## 4. The Lagrangian derivative in the three flows

All three flows are steady and fully developed: `dS/dt = 0`. `DS_ij/Dt = u_k dS_ij/dx_k` still does not vanish in
cylindrical coordinates, because the basis `e_r, e_th` turns along a particle path. With `S = Q S_c Q^T`, `S_c(r)` the
cylindrical components and `dQ/dth = Q J`, `J` the matrix of `e_z x`, one gets, in cylindrical components,

`DS/Dt = (u_th / r) (J S_c - S_c J)`.

The frame term is `(eps_imn S_jn + eps_jmn S_in) Om'_m = [A, S]_ij` with `A = [Om' x]`. For `Om'` along the axis,
`A = Om' J`, so the bracket in `N` is `G (J S - S J)` with

`G = u_th/r + Om'` = rate of turning of the strain axes, seen from an inertial frame.

For the rotating channel (Cartesian, `u = U(y)`, `Om' = Om` spanwise) `DS/Dt = 0` and the bracket is `Om (JS - SJ)`,
so `G = Om`. Carrying out the contraction (`a = dU/dr` axial or `dU/dy` streamwise; `s = dw/dr - w/r`;
`q = dw/dr + w/r`; `Q = q + 2 Om'`, the absolute axial vorticity):

| flow | velocity, frame | S | w (absolute) | N |
|---|---|---|---|---|
| curved channel | `w(r)`, at rest | `abs(s)` | `abs(q)` | `G q s^2`, `G = w/r` |
| spanwise-rotating channel | `U(y)`, rotating `Om = Ro/2` (h = 1, u_b = 1) | `abs(a)` | `abs(2 Om - a)` | `Om (2 Om - a) a^2` |
| rotating pipe | `U(r)` axial, `w(r)` relative to the wall, rotating `Om = N` | `sqrt(a^2 + s^2)` | `sqrt(a^2 + Q^2)` | `G [Q s^2 + a^2 (3 s + Q)/4]`, `G = w/r + Om` |

Production in the base models keeps the relative vorticity `W_rel`: `abs(q)`, `abs(a)` and `sqrt(a^2 + q^2)`.

The validation script checks `N` against the published tensor formula with every derivative taken by finite
differences of the three-dimensional Cartesian velocity field (no use of the reduction above).

## 5. What the correction does in each flow

- **Rotating channel.** `N < 0` where `a > 2 Om` (anticyclonic side, wall y = 0): `fr1 > 1` is possible, production is
  raised. `N > 0` where `a < 0 < Om` (wall y = 2h): production is lowered or (S-A) reversed. At the centre `a = 0`:
  `r* = 0`, `fr1 = -1` (S-A), 0 (SST). Where `a` is near `2 Om` (the neutral core) `rh` of SST-VRC changes sign with
  `Q`, so `f_rot` jumps between 0 and 1.25 while `P_k = mu_t a^2` does not vanish: the SST-VRC source is discontinuous
  where `Q` changes sign (section 8 says what is and is not shown about its effect).
  **The correction needs the full width**, so the side column solves y = 0..2h with two walls, not the baseline's half.
- **Curved channel.** `G = w/r > 0`: where `q > 0` (convex, inner side) `N > 0`, production lowered; where `q < 0`
  (concave side) raised. `R -> infinity` gives `fr1 -> 1`. SST-VRC (vorticity production, choice 3, which differs from
  strain-rate production in this flow): at `q = 0`, `rh` jumps, but `P = mu_t q^2` is zero
  there, so the source stays continuous.
- **Axially rotating pipe.** Every eddy-viscosity model here gives solid-body swirl, `w = 0` in the wall frame
  (no azimuthal forcing), so `s = 0`, `q = 0`, `G = Om`, `Q = 2 Om`:
  `N = a^2 Om^2 / 2`, `S = abs(a)`, `w^2 = a^2 + 4 Om^2`, `r* = abs(a)/sqrt(a^2 + 4 Om^2) <= 1`.
  - **Wall at rest (N = 0): inactive by construction**, `N = 0` and `r* = 1`, `fr1 = 1` exactly.
  - **Wall turning (N != 0): active** although the mean swirl is solid-body: `rt > 0` and `r* < 1`, so production is
    lowered everywhere, most near the axis. The baseline without the correction gives rotation no effect at all.
- **Straight non-rotating flows** (all other families): `G = 0`, `S = w`, `fr1 = 1`; inactive.

## 6. Verification (tolerances fixed here, before the first solve)

Cases, none a row (`validation/turbmom_b1d_rc_common.py` checks each against `frozen_inputs.json` before solving):
rotating channel (Re_b 20000, Ro 1.0), (10000, 0.3); rotating pipe (Re_b 50000, N 0.7), (20000, 2.5); curved channel
(Re_b 30000, R 5), (15000, R 8). Comparison case: rotating channel Re_b 2900, Ro 0.5 (Re = 5800 on the full width).

| check | pass |
|---|---|
| option off | `b1d_rc` off gives arrays bit-identical to `b1d.py`; straight flows with it on give bit-identical fields |
| formula | closed form of section 4 against the tensor formula by finite differences: `abs` difference < 1e-6 of the largest `abs(N)` |
| (a) laminar | SPEC section 8.1: every output within 1e-4 of the exact solution |
| (b) manufactured | n = 100..800, max error / max field < 1e-3 at 800 and order log2(e400/e800) >= 1.8 |
| (c) second code | `b1d_second`'s spectral elements with the factor added from the tensor formula (matrices, not section 4's closed form): within 0.1 %, each code settled to 2e-4 |
| grids, starts | `b1d.records` (SPEC section 4 steps 2 to 4) at a relative limit 1e-3: accepted pair, both starts turbulent and equal |

A check that fails is reported as failed; no tolerance, grid or constant is changed to get it through.

**Not independent:** the factor in both codes was written by one author; what differs is the discretisation and the
route from the tensor formula to the number.

## 7. Published comparison

Rotating channel, Re 5800 (full width), Ro 0.5: `U/Um` and `nu_t/nu` of S-A-RC against the curves of Shur et al. 2000
as reprinted by Alletto, and Alletto's own (OpenFOAM's S-A has no ft2). Read off raster figures, so screen-grade; no
tolerance is set and no choice above is changed because of it. No published 1-D SST-VRC or SST-RC number was obtained.

## 8. Results of the checks (none of them a row)

Scripts `validation/turbmom_b1d_rc_*.py`, logs beside them; `tests/test_turbmom_b1d_rc.py`.

| check | result |
|---|---|
| formula (`_formula`) | closed form and matrix form both match the finite-difference tensor formula below 1e-6: PASS |
| option off, straight flows | outside the block the frozen solver is restored; channel, pipe, annulus bit-identical for both models. Pipe at rest: SST-VRC bit-identical, **S-A-RC not (FAIL)**: round-off swirl of about 1e-35 makes `2S/(S+w)` noise on the axis and the fields move by 2e-9. No row has N = 0 |
| (a) laminar (`_laminar`) | all outputs within 0.31e-4: PASS |
| (b) manufactured (`_mms`) | all 34 unknowns, both strengths, order 1.96 to 2.01, largest error at 800 7.7e-6: PASS |
| (c) second code (`_compare`) | 18 outputs agree within 0.007 %: PASS. SST-VRC on the rotating channel: **not compared** |
| grids, starts (`_grids`) | accepted pairs and equal turbulent starts in every case but those below |
| `run_case` (`_runcase`) | finer grids to 3200 and check solves on off-row stand-ins: no labels, no failed checks, none held |
| published (`_published`) | see below |

**Off-row extremes** (`_extremes`, added at the judge's gate; no row, checked against the frozen inputs): 14 outputs
agree within 0.007 %: PASS. Turbulent: pipe Re_b 1e5, N 0.3; curved Re_b 80000, r_c/H 3.5 and 35. **Laminar in both
codes, so they do not test the correction in turbulence:** S-A-RC rotating channel Re_b 30000, Ro 2.5; both models,
pipe Re_b 1e5, N 3. 
**At the laminar switch** (max mu_t/mu = 1, SPEC section 4; same script and log), located with the first code off-row
and then computed by both codes just below and above it:

| column, flow | last turbulent / first laminar tried | max mu_t/mu, both codes |
|---|---|---|
| S-A-RC, rotating channel, Re_b 25000 | Ro 1.90 / 1.91 | 1.015, 1.014 / 0.991, 0.991 |
| S-A-RC, rotating pipe, Re_b 1e5 | N 0.97 / 0.98 | 1.069, 1.069 / 0.930, 0.930 |
| SST-VRC, rotating pipe, Re_b 1e5 | N 1.84 / 1.86 | 1.027, 1.027 / 0.955, 0.955 |

Both codes put each switch in the same interval, and the 8 outputs on both sides agree within 0.007 %: PASS. So the
codes are compared in the turbulent state up to the highest N and Ro at which there is one. "Laminar" here is the
threshold: the eddy viscosity has not vanished just above it.

**Not verified / failures**

- **SST-VRC on the spanwise-rotating channel did not converge** in the three off-row cases (Re_b 20000 Ro 1.0,
  10000 Ro 0.3, 2900 Ro 0.5), both starts, on 200, 400 and 800 intervals (nothing above was run for this table).
  **The cause is only partly shown.** The published factor is discontinuous where dU/dy = 2 Om (section 5). The judge
  smoothed that jump (off-row, one start): Re_b 2900, Ro 0.5 then converged at every width tried (200 or 400
  intervals), so there the jump is a cause; Re_b 20000, Ro 1.0 still failed at both widths tried (200 intervals), so
  there it is not shown to be the only one. In the first case the factor switches once, at the edge of the core.
  Nothing here says that no solution exists. No smoothing is in the column.
- **Grid cap** (SPEC section 7): SST-VRC on the rotating channel is tried to 3200 intervals, both starts; without an
  accepted pair the row prints "not converged to 3200 intervals; SPEC's 25600 not tried". This is not SPEC's
  "unconverged". A pair accepted earlier is treated as SPEC says.
- S-A-RC and SST-VRC both return the **laminar** solution on the off-row pipe at Re_b 20000, N 2.5 (both codes).
- No published 1-D SST-VRC or SST-RC solution was reproduced. Neither primary paper was read.

**Published comparison** (rotating channel Re 5800, Ro 0.5; raster figure, screen-grade): S-A-RC against the curves of
Shur et al. 2000: `U/Um` rms 0.026, max 0.045; peak `nu_t/nu` 15.6 against about 14.9; `nu_t/nu` rms 2.0, max 2.7.
Against Alletto's reimplementation: `U/Um` rms 0.017; its peak `nu_t/nu` is 22. With and without `ft2` the results
are the same to the printed figures. Without the correction the profile is symmetric and `U/Um` misses by up to 0.30.

## 9. Cost per F3 row, and how to run

Run time on one core of this machine, one case, one model, both starts, `run_case` or the grid sequence, at
**off-row** Reynolds numbers (rows are higher, so expect somewhat more):

| flow (cases, rows) | S-A-RC | SST-VRC |
|---|---|---|
| rotating channel (6 cases, 2 rows each) | about 40 s | 18 min to 800 intervals, not converged; to the 3200 cap about 80 min (judge's extrapolation) |
| rotating pipe (5 cases, 1 row each) | 1 min or less | about 4 min |
| curved channel (5 cases, 2 rows each) | about 40 s | under 10 s |

`turbmom.b1d_rc.run_case(case, rows, model)` returns what `b1d_rows_map.run_case` does, for F3 rows and models `sa`
and `sst` (`with b1d_rc.corrected():` around `b1d.records` also works). There is no k-omega column. (Written before the launch; the rows
were solved afterwards, section 13.)

The runner for the columns is `tools/b1d_rc_rows.py` (`plan`, `start`, `shard`, `part`; models `sa_rc`, `sst_vrc`).
Without `--run-rows` it solves off-row stand-ins. With it, the F3 rows, and only with the permission of the launch: the
lock and the frozen-row recognition are imported from `tools/b1d_run_rows.py`, and the permission must name `sa_rc` /
`sst_vrc`, so one given for the scored run does not open these. Records go to `side_records/` in their own format with
their own run list (`rc_runs.jsonl`); the adapter refuses them. `--flows` leaves a flow out ("not run"). The names, what each
column carries, the one cap (3200) and the limits of the rotation label below are fixed in the file, which is hashed into every record; no option changes a
grid or a tolerance. Tests: `tests/test_b1d_rc_rows.py`.

**Rotation label** (judge's second report): a turbulent row above the highest rotation at which the codes were compared
turbulent carries "no turbulent two-code comparison at this rotation". With the switch cases of section 8 the limits
are Ro 1.90 (S-A-RC), N 0.97 (S-A-RC) and N 1.84 (SST-VRC). SST-VRC was never compared on the rotating channel, so
every turbulent SST-VRC row there carries it (stricter than the report's Ro 1.0).

**Launch** (judge): only after SST's run 2 is published, with a permission naming `sa_rc` and `sst_vrc`. The first
capped SST-VRC record is inspected before the rest start: `part --model sst_vrc --index 0 --run-rows --out DIR`, then
`start` with the same `--out` (a written part is not solved again).

## 10. Two breakdowns in the F3 run, and the matrix guard

**What happened** (launch at 214ddad). Two parts ended with SuperLU's `failed to factorize matrix`, after overflow and
invalid-value warnings. Neither wrote a record; the run list keeps both `failed` events. From their saved solves:

| part | rows (both sides) | broke off at | not tried |
|---|---|---|---|
| `sst_vrc 005` | rotating channel, Ro 2.7 | start 10, 1600 intervals | finer grids |
| `sst_vrc 013` | curved channel, R3 | start 1, 6400 intervals | finer grids, and start 10 |

SPEC section 4 step 3 says a grid whose solve fails gives no accepted pair and the next grid is tried; the uncaught
error stopped that.

**The guard** (`b1d_rc.guarded_splu`, in place only inside `corrected()`; `b1d.py` is unchanged). A matrix with a
non-finite entry is not handed to SuperLU, and SuperLU's factorisation error is caught; both are raised as a singular
matrix: the guard makes no finite step, it turns the error into a failed iteration on that grid, which the frozen solver
already handles (Newton: not converged; march: shorter step; Newton correction: inf). Any other error is passed on. Tests: `tests/test_turbmom_b1d_rc.py`; off-row identity against
the launch commit: `validation/turbmom_b1d_rc_guard.py` and its log (six stand-in runs identical; the guard fired in
none of them, so its firing path is tested by the unit tests only).

**Every other part was solved without the guard** and is labelled so. Results with and without it are bit-identical
only where no matrix has a non-finite entry. The judge's test: SuperLU raised on a matrix with a NaN but returned a
finite answer for one with an infinite entry, so a solve at 214ddad could have stepped through such a matrix, and its
Newton-correction check could look small.

**The repeat** (judge: frozen with limits, at 723cddba): `sst_vrc 005` and `013` once each, whole, the failed events
kept, the outcome printed whatever it is.

**Judge's general rule, for every part, past or future.** A part is repeated whole, once, at 723cddba if (a) it ran at
214ddad and left no record, and (b) its event is `failed`, `fault` false, with exactly `RuntimeError: failed to
factorize matrix`. Not covered: `Factor is exactly singular` (already handled at 214ddad) or any other text, which goes
to the judge first. A second breakdown stays "not finished".

Under this rule `sst_vrc 008` (rotating pipe N1; broke off at start 10 on 25600 intervals, the last grid, continued
from 12800) is repeated once.

**Machine fault.** The container restarted at 2026-12-22 23:34:53 UTC and killed the running repeats of `sst_vrc 008`
and `013` (no record, no `failed` event). This is not a breakdown and does not use up the one repeat. Both were resumed
with the same command at 723cddba from their saved solves; the run list shows a further `start`, attempt 3. At that time no
committed log showed that a part resumed from saved solves equals an uninterrupted one bit for bit;
`validation/turbmom_b1d_rc_resume.log` (made afterwards, off the rows, one SST-VRC curved-channel part) shows it, killed
between solves and in the middle of one. The run list names the saved solves of 008 and 013 made before the restart.
A second restart, 2026-12-23 00:52:17 UTC, cut `sst_vrc 008` again (`013` had been written); it was resumed the same
way, attempt 4, and the run list names its saved solves from before that restart too.

**Exception to the 20-30 minute saving rule** (coordinator): `sst_vrc 008` is saved after every solve, not inside one;
its longest single solve took 57 minutes, and a restart inside it loses that solve.

## 11. Equation residual of converged solves, off the rows

`validation/turbmom_b1d_rc_residual.py`, criterion committed before the run. **Verdict: FAIL** (42 solved, 2 harmless,
15 not harmless). Cases: rotating channel Ro 1.0 and 2.2, rotating pipe N 0.7, curved channel R 5; grids 200 to 3200.

- **All 15 are `w` of the rotating pipe** (both columns). In the rotating frame the exact swirl of an eddy-viscosity
  model is zero; `turbmom_b1d_rc_residual_swirl.py` (written after the verdict, changes none of it) shows `|w|` at most
  2e-21 of `|u|`, so every term of that equation is round-off and `rel` is 1 by construction. The other unknowns of the
  same solves have `rel` <= 2.3e-9. The verdict above is left as the criterion gives it.
- The 2 harmless are S-A-RC on the channel at Ro 2.2, 400 intervals (`nt`, `glob` <= 4e-15).
- **SST-VRC on the rotating channel: no grid converged at either rotation or start**, so nothing was checked there.
- Curved channel: every solve is solved.
- Added after the judge's ruling on the same measure (`b1d_class_logs_ke_residual_d.md`, B1 and B3; counts only, criterion
  unchanged): no converged SST-VRC solve has `k <= 0` or `phi <= 0` inside (0 of 19); all 15 pipe lines have `w` zero to
  rounding, so their `w` measure is undefined, and the old word and count stay; no converged S-A-RC solve has `nu~ < 0`
  inside (0 of 40). The 2 harmless lines are a decayed tail of `nu~` (3e-42 of its largest value, wall distance 0.20,
  not negative): the equation is not solved at that node on 400 intervals, with no effect on the scored quantities ([judge](../judge/b1d_rc_residual.md)). By its frozen criterion the check reads FAIL.

Not looked at: grids above 3200, the tighter-tolerance check solves, and any row.

**Does the second code converge there?** No (`validation/turbmom_b1d_rc_second_channel.py`, off the rows, Ro 1.0 and
2.2). Without the correction it converges at both (the control); with SST-VRC it converges at neither, on either
processor class. What an unconverged solve prints differs between the classes and is not reported. So two different discretisations, each with its
own Newton-type iteration, fail on the same discontinuous source. That does not decide between the model (no steady
solution) and both iterations (a solution neither reaches); nothing here shows that no solution exists. The criterion
was committed before the run; the control was corrected to two walls before the run too, but that edit was committed
only afterwards.

**Free-shear rows (F7).** Identical to the parent model by derivation: [baseline_rc_free.md](baseline_rc_free.md).

## 12. The check for false coarse-grid states, over every row (frozen before it reads a record)

A converged state with a small residual can still be a false coarse-grid state (found for a stress model, judge
`b1d_rsm_failing_parts.md`, question 3). `tools/b1d_rc_holes.py` (tested on invented records,
`tests/test_b1d_rc_holes.py`; after `tools/b1d_rsm_holes.py` of 55bb7aab) asks per row, yes or no, without values:

- **(a)** both starts have an accepted pair, and their values agree within the step-2 limit;
- **(b)** neither start carries "finer grid moved more than the limit" or "finer grid failed", with grids up to 3200.

**(a) and (b) yes:** the row stands. **(a) no:** SPEC's status applies, never "the model has two solutions". The name
"possibly a coarse-grid state" fits only a row where some start has a state to name (judge,
`../judge/b1d_rc_open_gate.md`, finding 4): here the convex row of `sst_vrc 013`; its concave row has no accepted pair (`rc_pairs.txt`, an earlier
sentence here gave both rows one, unchecked). **(a) yes, (b) no:** to the judge. A part whose sign replay is not identical,
not complete or has a bad node also goes to the judge. An accepted pair ending at 3200 or finer is said to be one that no
finer grid tests. The check cannot exclude a false state shared by both starts on every grid to 3200.

## 13. The run as sealed (no value or status read)

- **Records:** all 32 parts written, in `rc_run/` with their logs and `SHA256SUMS`; hashes in `rc_record_hashes.txt`, run
  list in `rc_runs.jsonl`. A third container restart (2026-12-23 01:00:59 UTC) cut `sst_vrc 008` once more; it was
  resumed the same way (attempt 5) and written at about 04:10 UTC.
- **Signs** (`rc_signs.txt`, `validation/turbmom_b1d_rc_signs.py`): 25 parts replayed identical to their records with no
  interior node of `phi <= 0`, `k <= 0` or `nu~ < 0` in any accepted or check solve; 7 have no accepted or check solve
  (none to check).
- **Check of section 12** (`rc_holes_check.txt`, 54 record rows): S-A-RC 27 stand; SST-VRC 11 stand, 15 have SPEC's
  status (13 have no accepted pair in either start: the rotating channel's 12 and the pipe at N 1; of the 2 of
  `sst_vrc 013`, the convex row has one in one start and the concave row has none, `rc_pairs.txt`), 1 goes to the judge (`sst_vrc 010`, rotating pipe N4). No accepted pair ends at
  3200 or finer.
- The launch's permission files were removed after the last replay.

Notes on the sealed files (judge's finding 5, no new seal). `rc_run/SHA256SUMS` names 46 files that are not in the
repository under those names: two logs are there as `.gz`, the run list sits one level up (`rc_runs.jsonl`), and the rest
are saved solves, `.runs` files and `out_id`. `rc_run/breakdowns.json` was written by hand afterwards and is not in it.
The run list has no note naming the saved solves of `sst_vrc 008` from before the third restart. Finer grids were not
checked for signs.

## 14. Residual criterion for the rows (fixed before any record is opened; applied later)

The judge's condition (`../judge/b1d_rc_open_gate.md`): committed before opening; SPEC does not ask this reading of
sealed runs, and it can follow. It reads every converged solve on the accepted grids and their tighter-tolerance checks,
made again as for the signs (record reproduced bit for bit, otherwise that part is reported and not read), with the terms
of `validation/turbmom_b1d_rc_residual.py`:

- A solve is **solved** when `rel <= 1e-4` and `shift <= 0.01`; one with `rel > 1e-4` is **harmless** only if
  `glob <= 1e-4` and `shift <= 0.01`; otherwise the row is marked.
- **Rotating pipe, swirl `w`:** the exact relative swirl is zero, so every term of its equation is round-off and `rel`
  is 1 by construction. Where `max|w| <= 1e-12 max|u|`, `w` is left out of `rel` and `glob` (and its size is printed);
  where it is larger, `w` is read like any other unknown.
- A row that fails is marked. It is never solved again for a new value.
- In a laminar row, a mark that comes only from the turbulence variables is named as such and does not change the status.

## 15. The table script's refusal

Built once, the script refused on `curved_channel.Cf_concave.R3.Re87000` (SST-VRC) and printed nothing: the judge's
label for curved R3 says one start has an accepted pair, and this row has none. `tools/b1d_rc_pairs.py` then listed all
54 rows without values (`rc_pairs.txt`): that row is the only one no label fits. The convex partner row, solved by the
same part, has a pair in one start. The list (`rc_pairs.txt`) belongs to bc50a66: the table script was changed after it
for the concave row, and with that script the list shows no misfit.

The table (`rc_table.md`) was then built once, at b86c16a7c (the concave row added as the judge ruled,
`../judge/b1d_rc_r3_label.md`), from `rc_run/` and the published score files of the session branch at 47161a18d (sha256
`a0ff6411b29f9b34874342e2f1f038248ecbab81adc8d21beeef59d5c745086b` for `run1/scores_edition2.md`, `e8b72c483ee334bb8916fe08d2f314ed4158415892e98d2bb0c67db376c758a5` for `run2/scores.md`). No script changed after a value was seen. The audit is
still to come: nothing in it is quoted before that.

**Audit** (judge, at e00f653): upheld with limits, `../judge/b1d_rc_audit.md`; read the table with
[rc_table_README.md](rc_table_README.md). The equation-residual reading of the rows (section 14) has not been done by
anyone.
