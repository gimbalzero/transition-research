# SSG/LRR-ω: an acceptance test for solves and values (for version 2; gate: GO WITH CONDITIONS, [judge](../judge/rsm_acceptance_gate.md), conditions 1 to 8 worked in below)

Order of the ruling [b1d_rsm_coarse_false_states](../judge/b1d_rsm_coarse_false_states.md), section 5, and SPEC's "valid
states only". The frozen solver files are not touched: `src/turbmom/b1d_ssglrr_accept.py` wraps `solve` and `march` of
the two solver classes for the length of a `with` block and judges the records afterwards. **This page and its limits
were committed before the code was run.** Nothing here applies to the published column.

## 1. Every solve

A solve that the frozen solver calls converged is kept as converged only if all of these hold; otherwise it is reported
as not converged, and the frozen procedure goes on as it does for any failed solve.

| test | limit | reason for the limit |
|---|---|---|
| ω^(-1/2), each normal stress (so k) positive and finite at every node, on the unknowns as they are | > 0 | SPEC: an invalid variable is not a state; the solvers clip with max(\|s\|, 1e-30), which would hide it |
| node residual, per equation that is not symmetry-zero: \|R\| / (\|J\| \|q\|), no clipping, no pseudo-time term; nodes whose \|J\| \|q\| is below 1e-12 of the column's largest are left out | 1e-6 | converged states off the rows and on the replayed rows are at 2.5e-9 or less where they are sound; 1e-12 of the column is where an equation is zero to round-off |
| symmetry-zero components (named from the case's inputs, the wording of the replay, `baseline_rsm.md` section 22): largest absolute value over the largest velocity, or normal stress | 1e-12 | they are exact zeros; a larger size means not solved or symmetry broken |

**What this test cannot do:** it does not detect false states that solve the coarse equations. Such states have residuals
at round-off (the annulus stand-in on 100 cells). The residual measures how well the discrete equations are solved, not
whether the state is right. A node left out by the size filter is not tested at all.

## 2. Every value

A row's value is returned only if both starts have an accepted pair (two grids within SPEC's step-2 limit, and a
tighter-tolerance solve that moves the value by less than a tenth of that limit), neither start is laminar (`nut_max`
below 1), the two starts' values agree within the limit, the held-row correction is at most 1e-5, and neither start carries
"finer grid moved more than the limit" or "finer grid failed" with grids to 3200 cells. A missing field counts as not
passed. Otherwise no value is returned: "laminar"; "no value (unconverged or not unique)"; or "to the judge" (a held
correction, a finer-grid label, or finer grids short of 3200). A pair that ends at 3200 cells or finer is named.

**Sink flow** (the follow-up ruling): no value when the doubled domain moves Re_theta or H by more than its step-2 limit,
when the ambient sequence has not settled, or when either field is missing. The caller says that a row is a sink row
(`sink=` is a required argument). Tested on made-up records; no sink row was solved for it.

**This function is not a SPEC status. Published rows still go through the scorer. Free-shear rows are not covered.**

A false state shared by both starts on every grid to 3200 is not excluded by any of this.

**Names for the other converged solves** (the gate's wording): "Every converged solve further than the pair limit from the
returned value is printed as 'converged, not the accepted value', with start, cells and size. It is called **ordinary grid
error** only if, for every quantity of the case, its distance from the finest value is 2 to 8 times that of the same start
on twice the cells, that finer solve is itself accepted or ordinary grid error, and no other converged solve on the same
cells differs from it by more than a tenth of the pair limit. A solve that fails this ratio test is called a
**false coarse-grid state** if its distance falls by more than 8 times for any quantity, or if another converged solve on
the same cells differs from it by more than a tenth of the pair limit. Anything else is 'not classified'; this includes a
solve that meets the ratio test while another on the same cells differs from it. Only the name 'ordinary grid error' clears
a solve." (Wording corrected by the [judge](../judge/rsm_acceptance_followup.md), 2026-12-23; the code did this already.) (In the code a quantity already within 1e-10 of the finest value on both grids is left out of the ratio.)

## 3. Stored cases

The procedure, run under the wrapper, must not return the value of these off-row false states:

| case | false state seen | right value |
|---|---|---|
| pipe stand-in, tenfold start | 100 cells on AVX2: λ 0.00926 | 0.02081 |
| annulus stand-in, C_f inner | 100 cells on AVX-512, 100 and 200 on AVX2: 0.0055 to 0.0086 | 0.00906 |
| Couette-Poiseuille near zero stress (`cp_kkh`, Re_w 2200, P 0.0012), fixed-wall Re_τ | 100 cells on AVX-512, 200 and 400 on AVX2: 92.7 to 95.3 | 109.05 |

| plane channel Re_τ 1400 with the version 2 plan's constants (added after the first run; [finding 5](../judge/v2_fit_plan_gate.md)) | 200 cells on AVX-512, first start, started directly there: U_b+ 55.64, all normal stresses positive, and it passes the tests of section 1 | 20.69 |

**Pass:** for each, the returned value is within 0.5 % of the right value, or no value is returned.

**The grid path is part of the procedure.** The first grid has 100 cells; every later grid has twice the cells of the one
before and is started from the last converged field interpolated (from SPEC's start only while no grid has converged).
No solve is started directly on a finer grid. This is the frozen row procedure's path. Where the 100-cell solve fails,
the 200-cell one does start from SPEC's start: that is the path's weak point, and only the two starts and the finer grids
guard it.

## 4. Both processor classes

The off-row stand-ins go through the procedure under the wrapper on AVX-512 and on emulated AVX2
(`turbmom_b1d_ssglrr_accept_classes.py`, PASS or FAIL). **The injection stand-in is left out:** its flow is the closed one,
which the row guard cannot compare.

"Returned values are compared within SPEC's step-2 limit, because the classes may accept different pairs. Values on the same
cells, at 3200, are compared at 2e-4. The first comparison, on returned values at 2e-4, had one miss (annulus outer friction,
2.3e-4), and the line was changed after it was seen."

Every off-row solve of both scripts goes through `tools/b1d_row_guard.py`, inputs before and outcomes after.

## 4a. When this has to be done again

"For a new set of constants the stored cases and the off-row set are run again on both classes, with right values from that
set's own grids to 3200. For a law with changed terms or an added variable, the following are repeated first and judged: the
column layout and symmetry-zero list; positivity of every variable that must be positive; a check that the wrapper reaches
that solver's `solve` and `march`; manufactured solutions and a second code; a search for its own false states, stored as new
cases; both starts and both classes. Two states that persist to 3200 cells are reported as 'not unique', not removed."

## 5. Results (after the gate's conditions)

**Stored cases** (`turbmom_b1d_ssglrr_accept_cases.log`, and `.x86v3-haswell.log` for AVX2): 5 of 5 lines pass on both
classes, the near-zero case now at both walls. Each line says whether the false state was met on that class: it is met for
the annulus and both near-zero walls; the pipe's is met on AVX2 only, where the single-solve tests reject it; the plan's is
not met by the procedure on either class. Its own line shows the direct 200-cell start, first start: on AVX-512 it converges
to U_b+ 55.64 and passes the tests of a single solve; on AVX2 it gives 20.69.

**Off-row set** (`turbmom_b1d_ssglrr_accept_set.log`, injection left out): 34 quantities, all return a value on both
classes. **Class comparison** (`turbmom_b1d_ssglrr_accept_classes.log`): PASS; returned values differ by at most 0.23 of the
step-2 limit, values on 3200 cells not at all to the digits printed.

**The other converged solves:** AVX-512 35 (28 ordinary grid error, 6 false coarse-grid states, 1 not classified); AVX2 34
(28, 5, 1). "Not classified" does not clear a solve.
