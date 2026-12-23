# SSG/LRR-ω: an acceptance test for solves and values (for version 2; not yet judged)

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

A row's value is returned only if both starts have an accepted pair (two grids within SPEC's step-2 limit and the
tighter-tolerance solve), the two starts' values agree within that limit, and neither start carries "finer grid moved more
than the limit" or "finer grid failed" with grids to 3200 cells. Otherwise no value is returned:

- no pair in a start, or starts that differ: "no value (unconverged or not unique)";
- a finer-grid label: "to the judge". SPEC says labels never change a status, so this needs a judged amendment before it
  may count; until then it is this wrapper's output, not a status;
- a pair that ends at 3200 cells or finer is named: no finer grid tests it.

A false state shared by both starts on every grid to 3200 is not excluded by any of this.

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

The off-row stand-ins of all runners go through the procedure under the wrapper on AVX-512 and on emulated AVX2.
**Compared:** per stand-in and quantity, the outcome (value, no value, to the judge) and, where both return a value, the
values to 2e-4 relative (a fifth of SPEC's usual pair limit of 0.1 %: the two classes solve the same grids, so they
should agree far better than two grids do). A difference is reported before any row is solved. Residuals are not compared.

## 5. Results

(to be added after the runs)
