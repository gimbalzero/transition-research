JUDGE REPORT  mode=AUDIT  item=B1D solver check of runs 1 and 2, six starts, RSM page  commit=182b11b
(also dc4995f, ae0e1e69)

VERDICT: A UPHELD WITH LIMITS. B: published three-model result UPHELD WITH LIMITS, rule below. C UPHELD (closed).
No published status or score is affected. "Solver check pending" may be dropped.

**A. FINDINGS**
1. (decides) I replayed the eight accepted sink solves and formed the correction with my own Jacobian (central, node-relative step 1e-6). It is 5e-8 to 3.3e-7, against the solver's 4e-8 to 4.3e-7. Quantities move by at most 4.4e-8 of the limit. The flagged nodes are at the free-stream edge.
2. (decides) My sample of flagged finer grids covers sink k-omega and SST, plus five SST flows. The largest shift is 1.0e-4 of the limit. The closest score to a band edge is 0.097 of a limit (SST, CPQS C3000a).
3. (decides) KKH CP3: the three coarse solves are false states. My correction is about 3e280; good grids give 1e-9 or less.

| Solve | False Re_τ fixed / moving | True |
|---|---|---|
| k-omega n=200, start 1 | 132.1 / 80.6 | 151.7 / 30.5 |
| k-omega n=400, start 2 | 131.2 / 82.0 | 151.7 / 30.5 |
| SST n=200, start 2 | 152.04 / 28.69 | 152.23 / 27.70 |

   The procedure held: all accepted pairs are true states.
4. (limits) Could a pair come from false states? Step 2 alone does not exclude it. SST's false and true fixed-wall values differ by 0.12%, against a limit of at most 0.1%. The held test (correction above 1e-5) does catch it, because it covers both grids of the pair and their checks. All 264 records carry it; the largest is 3.3e-6. The code cites SPEC section 4 for this test, but I found no such text in SPEC.
5. (limits) Part D's "harmless" reading (glob and shift) cannot detect a false state: it calls the SST CP3 one harmless (log line 104). The evidence is the correction size, not the shift.
6. (limits) The 1e-4 criterion was failed by 8 accepted solves; the explanation came afterwards. Say so.
7. (minor) The 28 rotating-pipe side values fail part D's own reading. They are unscored; I did not diagnose them.

**B. RULING**
1. SPEC as it stands: both starts use each wall's own reference value. Double to 25600 despite failures. If either start still fails, the row is "unconverged", whatever the other gives. Copying is allowed only where no reference value exists (solver_equations.md choice 10). This binds all four models and your own rule.
2. S-A, k-omega, SST: the published result stands, with the copied start disclosed as a deviation. Part C reran identically here: same statuses, difference at most 0.029 of the limit.
3. SSG/LRR-omega: run 4938d144. Its six results count, whatever they are; the earlier ones are only printed beside.
4. (limits) The x1 failure depends on the grid. My off-row runs, x1, 100 to 1600 cells:

| Upper wall | Grid from scored wall (as prepared) | Grid from both walls |
|---|---|---|
| 0.003 | fails on all | converges from 200, to 406.62 |
| 0.007 | converges from 400 | converges on all |

   The rows' wall ratios are 0.035 to 0.081 (CPQS) and 0.26 (Corenflos). "Unconverged" there must be worded as this iteration on this grid, not as the model having no solution.
5. Dropping x1, scoring x10 alone, reverting to copied starts, or changing the grid after a failure is another reading. It needs a judged amendment for all models, before anything is opened.
6. (limits) Starts are not harmless in general: in part A's plane Couette control, k-omega from unequal starts settles at Re_τ 139.9 instead of 232.9.

**C.** The front text says 112 rows with the layers and 99 without. The count line's code gives "of 112". The other-wall wording is right with and without `--add`. Eight tests pass.

**Version 1:** not affected, by reading and my earlier audit. It is algebraic, with roots searched over fixed ranges, so there is no transported equation to leave unsolved. The CPQS and Corenflos starts do not enter it.

MAY CLAIM: scores of runs 1 and 2 are free of false convergence as tested.
MAY NOT CLAIM: that the solver cannot falsely converge, or that starts never matter.
NOT CHECKED: full replay of 264 parts and of part D; the remaining finer grids; the join on complete invented records; 4938d144 beyond 1600 cells. No SSG/LRR-omega record, answer or score was opened. Temporary worktrees removed.

---

## Coordinator's notes and decision, 2026-12-22, about 20:55 UTC

- Finding 4 says that SPEC holds no text for the held test. It does: section 4, step 3, "Held.", in the second edition.
- "Solver check pending" is dropped from runs 1 and 2. To be said with them: six rows (five CPQS, Corenflos intermediate) were started with
  the scored wall's friction velocity on both walls, a deviation from section 4 step 4; own-wall starts give the same statuses within 0.029 of the limit. Eight
  accepted sink solves failed the residual criterion fixed beforehand; the explanation (free-stream nodes, no effect) came afterwards.
- SSG/LRR-omega: the prepared run of the six rows (4938d144) grades both walls' grid by one wall's friction velocity. Decided before any of the six was solved from
  its own starts, and on off-row evidence only: the grid is graded at each wall by that wall's value. This is an amendment of that model's page and goes to the judge
  before it runs. Reason: a yardstick must not fail through our grid; that would flatter our own rule.
