JUDGE REPORT  mode=AUDIT  item=B1D k-omega sink rows, unsolved free stream  commit=14b20bd8

**VERDICT:** Published scores UPHELD. The finding is UPHELD WITH LIMITS: the defect is real and worse than the page says.

**1. One solution; the published value rests on it (decides).**
- **Cause, missed by the page:** the solver's ω variable, φ = ω^(-1/2), is zero or negative at 2 to 3 nodes in the AVX2 start-1 states on 200, 400 and 800 intervals (down to -1.2e-2). ω is undefined there. The code clips φ, so those nodes act like a wall. These states are not k-ω solutions.
- **Published class:** both starts have φ > 0 off the wall on 200 to 3200 intervals.
- **My own solver** (unknowns ln k and ln ω, own grid) reaches one state from either class:

| | Re_θ | H | Peak ν_t/ν |
|---|---|---|---|
| Mine, 2000 nodes | 467.887 | 1.44489 | 19.5 at y+ 789 |
| Published, 400 | 468.018 | 1.44486 | 19.15 at y+ 796 |
| Published, 3200 | 467.877 | 1.44488 | 19.45 at y+ 791 |

- (limits) My 4000-node runs did not converge. The 2000-node runs stalled at step sizes of 3e-6 to 9e-6.

**2. Both verdicts stand: fail.** Re_θ misses by 21.6% (band 3%) and H by 6.2% (band 1%). Values from either class, either start and any grid, false states included, span 467.88 to 468.47 and 1.4447 to 1.4449. None changes a verdict.

**3. The page does not contradict itself (minor).** 1.3e-6 is the largest over all grids and comes from 1600 intervals. 7e-11 refers to the 200-interval solves only. "These two" is ambiguous.

**4. Other published answers.** I replayed all k-ω and SST wall parts except injection/suction, on both classes, and tested the sign and collapse of φ and k.
- **AVX-512:** 174 of 174 parts identical to the records. Only the three known KKH CP3 coarse solves collapse, below their accepted pairs.
- **Emulated AVX2:** the same three, plus this part. No other accepted or check solve is affected.
- **Similar edges:** the three sink cases, for k-ω and SST. All are clean on the published class.
- **S-A:** has no ω. Part B covers it on AVX-512; I did not scan it.
- **Version 1:** algebraic, so not exposed.
- **k-epsilon:** tests the residual at every solve and has a floor on k. Its audit found at most 1.6e-5 in the records.

**5. Correction to my earlier rulings (decides for future runs).** I wrote that the held test catches false states and that correction size is the evidence. That is wrong here: these states have corrections of 3e-12 to 1e-7. The ω residual also reads about 1e-22, because its terms use the clipped φ. Only the k residual at a neighbouring node showed the fault.

Future runs must satisfy, before a value is accepted:
- k and the ω variable are positive at every interior node, on every solve a record rests on;
- the residual is evaluated on the actual unknowns, not clipped ones;
- acceptance does not rest on the correction or its shift alone.

Starts and free-stream values need no change on this evidence. Past results stand regardless.

**6. Sentence:** "On an emulated AVX2 machine, one start of k-ω at K = 2.75e-6 gave states with an invalid ω that the solver called converged; the published values come from valid states, and both rows fail either way."

**MAY NOT CLAIM:** that the held test excludes false convergence, or that the k equation alone was at fault.

**NOT CHECKED:** a real AVX2 machine; S-A and k-epsilon re-solved; free-shear and other sealed records.

**DISCLOSURES**
- To skip injection/suction, my script loaded those two record files and read their row names. Nothing was solved or shown.
- One over-wide search matched other sessions' output files and showed only session metadata.
- My temporary directory is removed.
# k-ω, sink flow K = 2.75e-06: states with an invalid ω, called converged on AVX2

Corrected after the judge's ruling ([b1d_kw_sink_omega_sign](../judge/b1d_kw_sink_omega_sign.md)): the first version
of this page missed the cause. The ruling upholds the published scores and upholds the finding with limits. The sentence
it allows: "On an emulated AVX2 machine, one start of k-ω at K = 2.75e-6 gave states with an invalid ω that the solver
called converged; the published values come from valid states, and both rows fail either way." It may not be claimed
that the held test excludes false convergence, or that the k equation alone was at fault.

A finding for the judge. Rows `sink_flow.Re_theta.K2.75e-06` and `sink_flow.H.K2.75e-06`, part `kw 81` of run 1, frozen
solver. Facts only. Script: `validation/turbmom_b1d_sink_kw_free_stream.py`; its output on AVX-512 is the `.log`, on
AVX2 the `.x86v3-haswell.log` (AVX2 here is emulated on an Intel Xeon; not run on an AMD machine). It was found by part B's
replay (`turbmom_b1d_residual_b.py`) on AVX2: four more solves above the criterion than on AVX-512 (three counted as
accepted, one as check).

## The cause

The solved variable for ω on a smooth wall is φ = ω^(-1/2). In the AVX2 states of start 1, φ is zero or negative at
interior nodes, where ω is not defined. `b1d.py` clips φ at 1e-60 in the equations (ω = φ^-2 becomes huge there), so
those nodes act like a wall. These are not k-ω solutions.

| intervals | solves a record rests on with φ <= 0 | nodes | lowest φ |
|---|---|---|---|
| 200 | 2 of 4 | 3 | -1.2e-2 |
| 400 | 2 of 4 | 2 | -2.4e-6 |
| 800 | 1 of 4 | 2 | -1.6e-8 |
| 1600, 3200 | none | | |

On AVX-512 every solve a record rests on, 200 to 3200 intervals, both starts, has φ > 0 and k > 0 at every interior node.

**What did not catch them.** The reader's `newton_correction` on these five solves is 3e-12 to 1e-7 (held above 1e-5).
The scaled residual of the φ equation itself reads 1.6e-23 to 2.1e-19, because its terms use the clipped φ. Only the k
residual at a neighbouring node showed the fault.

## The four solves above part B's criterion

All in start 1, all solves a record rests on. Measures as in part B and D: `rel` (criterion 1e-4), `glob`, and the change
of the row's quantity on adding one full correction, in units of its step-2 limit. Start 2 has none of them.

| intervals | role | rel | glob | equation, node, y+ | nut/nu at the node | effect of the correction |
|---|---|---|---|---|---|---|
| 200 | ambient level 1 (k_inf 2.25e-7) | 1.8 | 1.0 | k, 129, 839 | 5e-23 | 4.5e-9 |
| 200 | ambient level 2 (k_inf 2.25e-8) | 1.8 | 1.0 | k, 129, 839 | 8e-26 | 2.4e-13 |
| 400 | accepted-pair grid (the scored value) | 1.5 | 4e-25 | k, 260, 847 | 2e-24 | 9.3e-10 |
| 400 | tighter-tolerance check | 1.5 | 8e-26 | k, 260, 847 | 4e-25 | 1.3e-12 |

- At the node, k is 4e-24 to 7e-27 of its largest value, and nut/nu is far below its free-stream value (8e-3 and 8e-4):
  the state has a hole in k inside the outer layer. The solver reports these solves converged.
- The reader's `newton_correction` on these four is 3e-12 to 2.4e-9 (held above 1e-5).
- On AVX-512 the solves of the same role have `rel` from 1.9e-25 to 1.7e-5 and `glob` at most 1.5e-10.
- Finer grids (800 to 3200) are above the criterion on both classes (the logs list them); they are not the scored value.
  On AVX2 one more, at 1600, is a step of the outer-edge iteration that no record rests on.

## What it changes in the record

| | AVX-512 | AVX2 |
|---|---|---|
| nut_max, start 1 (400 intervals) | 19.1484 at y+ 796 | 20.0371 at y+ 520 |
| nut_max, start 2 | 19.1484 | 19.1484 |
| Re_theta: step 2, start 1 (met at <= 1) | 0.919 | 0.943 |
| Re_theta: domain doubling, start 1 | 0.205 | 0.226 |
| Re_theta: the two starts apart | 0.000 | 0.020 |
| H: step 2, start 1 | 0.050 | 0.068 |
| H: the two starts apart | 0.000 | 0.016 |
| newton_correction, both rows, largest over all grids (from 1600 intervals) | 1.3e-06 | 1.3e-06 |

Every test behind the status is met on both classes. The scored values of the two classes differ by 2.0% (Re_theta) and
1.6% (H) of the step-2 limit (part B's replay).

## Does nut_max or the free-stream k enter a scored value?

- Re_theta and H are integrals of the velocity alone (`b1d.outputs`). k enters them only through the eddy viscosity in
  the momentum equation.
- The reader uses `nut_max` in one test, laminar if below 1. Its value here is about 20.
- The free-stream k is the ambient value k_inf. The ambient sequence (k_inf divided by 10) must change both quantities by
  no more than the step-2 limit; it changes them by 0.000 of it on both classes.

## Can a 200-interval solve decide a scored value or a held verdict?

Yes, both, by the reader's rules; here it did neither.

- The accepted pair is (200, 400). The 200-interval value is one half of step 2. Had it failed, the doubling would have
  gone on and the scored value would be that of a finer grid, or the start "unconverged". Re_theta's step 2 stands at
  0.92 to 0.94 of the limit.
- The ambient sequence is formed on 200 intervals; if it did not settle the row would be "cannot run".
- `newton_correction` is the largest over the converged solves a record rests on, the 200-interval ones included, so one
  of them above 1e-5 would hold the row. The largest on the two flagged 200-interval solves is 7e-11 (the 1.3e-6 in the
  table above comes from 1600 intervals).

## Proposal for the next solver version (not applied; `b1d.py` stays frozen)

The smallest acceptance check that would have rejected these states:

1. On every solve a record rests on (accepted pair, check solves, ambient and domain members, finer grids), k and the ω
   variable (φ, or ω on rough walls) are positive at every interior node. A solve that fails it is not converged.
2. The residual of the acceptance test is evaluated on the unknowns as solved, not on clipped ones.

The correction or its shift alone is not enough for acceptance.
../../validation/turbmom_apg_damping_r73.x86v3-haswell.log
../../validation/turbmom_apg_outer_r84.x86v3-haswell.log
../../validation/turbmom_b1d_ke_old_states.x86v3-haswell.log
../../validation/turbmom_b1d_ke_sinkfloor.x86v3-haswell.log
../../validation/turbmom_b1d_residual_a.x86v3-haswell.log
../../validation/turbmom_b1d_residual_b.x86v3-haswell.log
../../validation/turbmom_b1d_sink_kw_free_stream.x86v3-haswell.log
../../validation/turbmom_b1d_solver_curved.x86v3-haswell.log
../../validation/turbmom_b1d_solver_free_residual.x86v3-haswell.log
../../validation/turbmom_b1d_solver_free_residual_detail.x86v3-haswell.log
../../validation/turbmom_b1d_solver_free_residual_kw.x86v3-haswell.log
../../validation/turbmom_b1d_ssglrr_cpqs_starts.x86v3-haswell.log
../../validation/turbmom_b1d_ssglrr_graded.x86v3-haswell.log
../../validation/turbmom_b1d_ssglrr_node_residual.x86v3-haswell.log
../../validation/turbmom_b1d_ssglrr_residual.x86v3-haswell.log
../../validation/turbmom_b1d_ssglrr_walls_near_zero.x86v3-haswell.log
../../validation/turbmom_d55_f1_ns.x86v3-haswell.log
../../validation/turbmom_d70_t2p.x86v3-haswell.log
../../validation/turbmom_d79_k2_inner.x86v3-haswell.log
../../validation/turbmom_flow3d_rans_check.x86v3-haswell.log
../../validation/turbmom_outer_screen_r84.x86v3-haswell.log
../../validation/turbmom_r105_s1.x86v3-haswell.log
../../validation/turbmom_r117_identity.x86v3-haswell.log
../../validation/turbmom_r61_free_converged.x86v3-haswell.log
../../validation/turbmom_r62_wakes.x86v3-haswell.log
../../validation/turbmom_rkein_conv.x86v3-haswell.log
../../validation/turbmom_scorecard_unified.x86v3-haswell.log
../../validation/turbmom_selfsimilar_r86.x86v3-haswell.log
../../validation/turbmom_sketch_baumert_wall.x86v3-haswell.log
../../validation/turbmom_unify_engulf.x86v3-haswell.log
../../validation/turbmom_unify_front.x86v3-haswell.log
JUDGE REPORT  mode=GATE  item=B1D SPEC section 4 check solves, faults, held  commit=3346e16

**VERDICT: NOT TESTABLE as written.** The intent is sound and no target, band or row moves. But two sentences contradict other rules, several details fork, and "accept" has no criterion. With the four texts below I would call it FROZEN WITH LIMITS.

I read the commit and SPEC, and ran no solver.

## FINDINGS

**(a) Same status for two readers? Not in every case.**

| Case | Settled? |
|---|---|
| Wall tight solve fails on 400 | Mostly. Open: may 400 still be the coarse half of the pair 400/800? This decides the row if the failure is at 12800 |
| Free level 0 fails | No. Level 0 and its domain trips are not clearly "ambient levels" |
| Free or sink ambient step fails | No. Either the whole sequence restarts on the next grid, or only the failed level does. The two can stop at different levels |
| Doubled domain fails | No. It uses twice the intervals, so it can pass 25600. Whether that is allowed is not said |
| Delta U+ | No. If only the smooth check fails, it is not said whether the rough solve moves on too |

**(b) Contradictions.**
1. [decides] "A check solve that converges and moves the value … is unconverged." An ambient step that moves the value is normal: the rules say go to the next level, and "cannot run" only after the last. A free-shear domain that moves S is doubled again. "As written above and below" does not repair this.
2. [decides] Step 4, "or fails to converge: unconverged", still reads as ending the row at once.
3. [limits] Section 5 gives each row "exactly one status", but has no "held". It also defines "not run" as "nobody has run it yet", which is false after a machine fault.

**(c) Failure into pass?** Not by itself. The pair, tight solve, ambient, domain and both starts must still pass together on one grid.
- [limits] It does give up to seven chances, so a model that iterates only by luck on one grid could pass.
- The existing labels cover only grids after acceptance. Earlier failed checks must be printed too.

**(d) Held: not safe yet.**
- [decides] **No criterion for "accept".** The judge has free choice after the values exist.
- [decides] **Not blind.** The record itself holds `value_centre` and `w` beside the values.
- [limits] **Which solves count** is open (finer grids, rejected grids, side solves). The known off-row case, SST on a rough wall at 3200 intervals, depends on this.
- [limits] **"Relative to the local value" is not what was tested.** The script scales u, w and temperature by the field maximum, and k and nu~ with a floor.
- The threshold is acceptable. It was set after off-row states were seen (736 of 740 at or below 1.1e-7) but before any row, and exceeding it only delays a verdict.
- "Accept" cannot score a row that has no value.

**(e) Targets, bands, rows:** none changed. Statuses can change, from "unconverged" to pass or fail, for every model.

## EXACT WORDS

**1. Replace "Check solves":**
> *Check solves* are the tighter tolerance and, where a flow has them, level 0, the ambient levels and the domain solves. If one **fails to iterate**, that grid gives no accepted pair, and the whole procedure for that start, from level 0 or the first ambient value, is repeated on the next grid. If only the tighter solve failed, the grid's ordinary value may still be the coarse half of the next pair. For ΔU⁺ the smooth and rough solves move on together. A doubled domain has twice the intervals and may exceed 25600; the grid it checks may not. The start is "unconverged" only if no grid up to 25600 passes. Every failed check solve is printed with the row. If a check solve converges and moves the value: tighter tolerance or sink domain, "unconverged"; ambient level or free-shear domain, the rules of that flow below.

**2. Step 4:** replace "or fails to converge" with "or has no accepted grid up to 25600".

**3. Replace "Machine faults":**
> *Machine faults* (disk, memory, a killed process, an unreadable saved file) are never a status of the model. The solve is repeated with the same source and settings, and the fault and the repeat are logged. Until then the row is "not run: machine fault".

**4. Replace "Held" from its first sentence:**
> *Held.* The correction is the "newton" measure of `validation/turbmom_b1d_solver_residual.py`, with its scales. It is taken over every converged solve of the accepted grids, their check solves and the finer grids; side solves do not count. A wall row above 1e-5 is **held**, whatever its status: no score is reported for its family, and it is named, with the correction, above the published tables. The judge gets the record without value, centre, band or error. "Accept" if, for every flagged solve, adding the full correction once changes the row's quantity by less than a tenth of the step-2 limit; the status worked out from the record then stands. Otherwise "unconverged". The ruling is filed with the record's hash before any comparison is shown. Nothing is solved again.

Add to the section 5 table:
> | held | section 4 step 3, awaiting the judge | no score is reported for its family |

**MAY NOT CLAIM:** that an accepted row is proven to have an exact solution.

**NOT CHECKED:** any code for these rules; whether version 1's frozen solver meets them, although the text applies to it as well; how often any case occurs on the rows.
