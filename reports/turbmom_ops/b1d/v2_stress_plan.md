# Stress transport, constants fitted once on our list: plan page

> **STOPPED by the [judge](../judge/v2_stress_plan.md), 2026-12-23; points 1 and 3 to 9 are not written.** In the judge's words:
> "No version was fitted or scored. One constant set of this linear pressure form didn't follow our list's shear flows within errors we chose, and the set obtained without the fast runs answers rotation differently (stress ratio 1.51 against 1.86), so any refit's answer under rotation would rest on a choice of data made with the outcome known. This does not show that Reynolds-stress models fail, that fast shear is the cause, or that any benchmark row is out of reach."
> *Corrections from the same report:* only the stress ratio passes the limit of 0.15; the lower end moves by 0.13. "No honest way to choose is left" is too strong: fitting all runs makes no choice of data, but the fit plan's stops S1 and S3 have fired. The comparison of S k/ε at y+ 10 means little. The other cut (S t of at least 4.5) is as well motivated, not as good: with a 1/Re² trend it is a misfit too.

**Status, 2026-12-23: point 2, and the honesty question of point 3. The pressure constants can be fixed only after choosing which shear runs to believe, and no honest way to choose is left. I recommend stopping before the other points are written.** Not judged. Nothing fitted to measured data, no flow solved.
Task: [fifth decision](version2_direction.md). Base: [fit plan](version2_fit_plan.md) with its [gate](../judge/v2_fit_plan_gate.md). Scripts: [the shear table](../../../validation/turbmom_v2_stress_ident.py), [fewer constants](../../../validation/turbmom_v2_stress_forms.py), `.log` beside each. The first takes about three minutes.

## Answer

1. **The constants that decide rotation depend on which shear runs one accepts as a failure, not on the list.** T-ID's two printed fits, with and without the fast runs, change the shear stress under rotation by 0.35 of its value without rotation. T-ID's limit for "this matters", frozen by the judge, is 0.15.
2. **Neither table may be used.** With the fast runs the fit is a judged MISFIT. Without them it is what T-ID's page and its audit forbid: choosing the data by the outcome of a leave-out.
3. **It isn't a matter of noise.** On made-up data with one true law and T-ID's error size the check passes: a constant is open *and* matters in at most 1 of 8 sets. With errors twice as large, which the audit doesn't exclude, it is 4 to 8 of 8 without the fast runs.
4. **Fewer constants don't cure it.** They fit acceptably and answer rotation wrongly.
5. **Friction constants can be fixed** (κ and σ near the wall, as before), **diffusion perhaps,** the outer scale equation not.
6. So a refit would carry a number of its own only where the list is already calibration. On rotation and curvature, 27 of the rows outside, its answer would rest on my choice of table.

## 1. Every constant, and what fixes it

Frame as in the fit plan: SSG/LRR-ω equations, one pressure set, published wall treatment and blending.

| Constant | Published, wall / outer | What the list offers | Fixed? |
|---|---|---|---|
| g1, g1\*, g3\*, g4, g5 (pressure) | 3.60, 0, 0, 1.94, 1.16 / 3.40, 1.80, 1.30, 1.25, 0.40 | homogeneous shear, log layer | **no, sections 2 and 3.** g1\* and, without the fast runs, g3\* end on their bound at 0, which the fit plan's stop S3 calls no fit |
| 0.8 before k S | 0.8 | exact at isotropy | theory |
| quadratic slow term | 0 / 4.2 | nothing: no relaxation without shear on the list | goes (0) |
| κ (for α near the wall), σ near the wall | 0.4195, 0.5 | channel and pipe friction | **yes as a pair,** hardly apart: correlation -0.995 (judge). They follow the pressure set: `-uv/k` in the log layer is 0.278 or 0.292 by table, worth 7% in κ at fixed wall constants |
| β near the wall / outer | 0.075 / 0.0828 | decay: n = 1.20 / 1.087 against 1.15 to 1.45 | wall yes; **outer misses the list** |
| α outer | 0.44 | growing shear settles at P/ε = β/(αC_μ) = 2.09; measured 1.28 to 1.84 | **misses the list too;** the list would ask for 0.50 to 0.72. The gate had it held so as not to hide β's fault |
| σ, σ_d outer | 0.856, 1.712 | round wake only, whose two sources differ by a factor 2.5 | **no** |
| D near the wall / outer (stress diffusion) | 0.0675 / 0.22 | channel's energy budget | outer: **probably.** My reading of the budget (constant 1.12 to 1.23 for `k`) gives D of 0.21 to 0.25, a rough conversion. Near the wall: no; 0.22 there was tried on paper and [withdrawn](../judge/v2_inner_length_derivation.md) |
| blending (500, 4, 4th power) | same | nothing | held |
| Pr_t | 0.9 | nothing | held |
| B_s | - | imported by SPEC | 8.5 |

**Which of them move the predictions outside the list?** Rotation and curvature (27 rows): the pressure set. Free shear (5): the outer set, which nothing fixes. The others lean on κ, σ and D; how strongly isn't known without solving, which is closed here.

## 2. The pressure set: what the table decides

*Algebra on sets already printed in [tid_stage1.txt](screens/tid_stage1.txt); no refit, no rotating data.* The measures are T-ID's: the lower end of the window of rotation in which shear turbulence grows, and `b₁₂(R = -1/2)/b₁₂(0)`.

| Table | g1 | g1\* | g3\* | g4 | g5 | lower end | b₁₂ ratio | -uv/k, log layer |
|---|---|---|---|---|---|---|---|---|
| whole list | 3.53 | 0 | 0.36 | 0.97 | 0.69 | -0.86 | **1.86** | 0.278 |
| without the fast runs | 2.85 | 0 | 0 | 1.42 | 1.03 | -0.73 | **1.51** | 0.292 |
| *LRR, published* | 3.60 | 0 | 0 | 1.94 | 1.16 | -0.74 | 1.19 | 0.305 |
| *SSG without its quadratic term* | 3.40 | 1.80 | 1.30 | 1.25 | 0.40 | -1.05 | 1.47 | 0.305 |

- The 95% intervals of g5 don't overlap: 0.55 to 0.82 against 0.90 to 1.11. Those of the others do.
- The difference between the tables, 0.35 in the ratio, is as large as that between LRR and SSG (0.28).

**Made-up data, errors of T-ID's size,** eight sets each, T-ID's rule for "open":

| True law | Errors | Whole list: open; open and it matters | Without the fast runs: open; open and it matters |
|---|---|---|---|
| SSG, linear part | as T-ID | 8; 0 | 8; 1 |
| LRR | as T-ID | 0; 0 | 3; 0 |
| between | as T-ID | 0; 0 | 5; 0 |
| SSG, linear part | twice | 8; 6 | 8; 8 |
| LRR | twice | 8; 1 | 8; 4 |
| between | twice | 8; 3 | 8; 4 |

*(Sets out of 8. "Open": a 95% width as large as the difference between LRR and SSG. "Matters": it moves a rotation measure by 0.15 or more.)* What is open at T-ID's error size is mostly g4. The true values lie inside their intervals in 90 to 97% of cases.

- **What speaks for the plan:** if one law held and the errors were right, the best fit without the fast runs would still land close: rms error 0.04 in the lower end and 0.05 to 0.06 in the ratio. The fit isn't noise. **What it can't do is tell us that one law holds,** and T-ID says it doesn't.
- The error size is chosen, not from the sources. The audit doesn't exclude a paper error twice as large. (Here all errors are doubled, which is more.)

**Fewer constants,** same data without the fast runs:

| True law | Form fitted | χ²/dof | rms error, lower end | rms error, ratio |
|---|---|---|---|---|
| SSG, linear part | 5 constants | 0.70 to 1.01 | 0.04 | 0.06 |
| | 3 (g1, g4, g5) | 1.07 to 1.19 | **0.28** | **0.16** |
| | 2 (LRR's c1, c2) | 1.07 to 1.31 | **0.31** | **0.24** |
| between | 3 | 0.93 to 1.06 | **0.17** | **0.18** |
| | 2 | 0.92 to 1.13 | **0.18** | **0.22** |
| LRR | 3 or 2 | 0.71 to 1.01 | 0.01 to 0.02 | 0.06 to 0.07 |

Where the true law has the missing terms, the short form passes the 1.3 limit almost always and is wrong under rotation. So the number to argue for is five, if any.

## 3. Why showing the fast runs as a "known failure" isn't honest enough

The runs would stay in the table, marked as failed. The reader would see the failure. What the reader would *not* see is that the set was chosen by it. Reasons, the first two from judged pages:

1. **It is forbidden in words.** T-ID, section 10: "It may not be done: dropping the fast runs now and fitting again. The assumption that broke has to be named first, in a judged derivation." Its audit: the leave-out numbers "may not be used to choose data for a new fit".
   Printing the runs as failures doesn't change what the fit was made on.
2. **The assumption isn't named.** Ledger 140 shows that constant coefficients fail in fast shear *from isotropy*, and says in the same line that this caused T-ID's misfit "is not shown". Shear number is one of seven candidates in the audit.
3. **The runs aren't outside the range of use.** The decision notes that steady flows have P/ε up to 1.73 and the fast runs 4.5. But the shear number S k/ε is 14 to 18 in the fast runs and 18 at y⁺ 10 in a channel ([swap audit](../judge/v2_swap_test_audit.md)). Every wall flow passes through it. (Steady and next to a wall, so not the same case; but no ground for exclusion.)
4. **Another cut is as defensible and gives another set.** The exact argument of ledger 140 is about the start from isotropy, and *all* runs but one start there. Cutting the first shear times instead makes the whole list pass with one form of the trend and fail with the other, with g1 of 6 to 8 instead of 2.9 to 3.5 (audit, finding 8).
5. **I know the outcome of each cut.** So do all of us. No choice among them can be made blind now.

*What would change this:* a judged derivation that names the assumption and says, from equations, for which flows a constant set may be used; or a new source of steady shear that decides between the two sets.

## 4. What is left, and my advice

| Way on | Honest? | Worth it? |
|---|---|---|
| Fit without the fast runs | no, section 3 | - |
| T-ID's whole-list set as it is | no choice of data, but a judged MISFIT; the fit plan stops there by its own table | no: its constants are a compromise between runs it fits neither of |
| Published pressure constants, only κ and σ fitted | yes | hardly: plain friction is calibration, the rest is the published model. By the decision's own line it shows nothing |
| **Stop** | yes | **my advice** |

**The strongest argument against stopping:** every published stress model was calibrated with the same kind of choice, and a scored version teaches more than none. On made-up data the slow table does find the right law when there is one. Against it: SPEC and T-ID's rules exist because we know the results, and a pass on a rotating row could then not be told from a lucky table.

**Points 1 and 3 to 9 of the task aren't written.** The cost run of point 8 wasn't made.

## 5. Not checked, and seen

- **Not checked:** how strongly D, κ and σ move the rows outside the list; the conversion of the budget into D beyond a rough estimate; whether the 0.35 carries over to friction in a rotating channel (algebra for homogeneous shear only); the second form of the Reynolds trend on made-up data.
- **Seen by me:** the counts by family in the fourth and fifth decisions; errors of published models under rotation off the rows quoted in the fit plan and the S-ROT audit; older in-house errors listed in [v2_supply_law.md](v2_supply_law.md), section 6; the sizes in the free-shear table of SPEC section 9. No scores file, sealed file or injection data.
