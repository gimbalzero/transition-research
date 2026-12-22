# turbmom: where the work stands

One page, rewritten when the state changes. Dated history: [RESTART_history.md](RESTART_history.md).
Last rewritten 2026-12-22.

## Now: finish 1-D

- **Benchmark definition: complete.** 119 scored rows are FROZEN WITH LIMITS (108 wall-bounded, 5 free shear, 6
  transitional roughness): [b1d/SPEC.md](b1d/SPEC.md), judge reports `judge/b1d_spec_draft4_gate.md` and
  `judge/b1d_f7_f5t_gate.md`. No model has been scored on it.
- **Wall-flow solver: UPHELD WITH LIMITS, final file 39a2ce0** ([final check](judge/b1d_solver_wall_final.md)); any edit to `src/turbmom/b1d.py` reopens it. Its logs are being
  made on that file. A wall row with a correction above 1e-5 is "held" until the judge has read it (SPEC section 4 step 3). Branch `claude/b1d-solver-1d`.
- **Free-shear solver: UPHELD WITH LIMITS, final file 2ffc6a8b** ([final check](judge/b1d_solver_free_final.md)); any edit to `src/turbmom/b1d_free.py` reopens it. S-A and
  SST may be scored once the row runner is shown on r = 0.3 and `compare` agrees; k-ω after conditions B to E there. Its long logs are running. Branch `claude/b1d-solver-free`.
- **First scored run** (S-A and k-ω on the wall flows): rules, tick list, accepted limits and the accident of 2026-12-22 (some of these rows
  solved before launch, unseen) in [launch1.md](b1d/launch1.md). The row runner is frozen with limits at 3527e1b, branch `claude/b1d-row-runner`: its tool files must not
  change before SST and free shear are scored. **Done 2026-12-22** ([run1](b1d/run1/README.md), run 34559957053a): S-A 22 of 114, k-ω 20 of 114;
  audit upheld with limits. The accidental run agrees exactly. Open: the Corenflos Couette-type target, which contradicts the
  Couette rows (changing a target or limit is the owner's decision). Next: SST on the wall flows, then free shear.
- **Version 1 (`principle-c1`):** its [statement](b1d/version1_statement.md) is frozen. Its solver is upheld with
  limits at 210b34f ([difference check](judge/b1d_version1_solver_diffcheck.md)); its later changes (883c1cc8, Newton-correction measure) also
  ([difference check 2](judge/b1d_version1_solver_diffcheck2.md), with what is still owed before scoring). Branch `claude/b1d-version1-statement`. Scored on 117 rows only after SST's scores are judged.
- **CI on main** had its first full green run since 2026-12-15 on 2026-12-22 (51026929894). The run, the runner and the wall solver are on
  `claude/upbeat-ptolemy-prz23u`, not on main: they are merged when the wall solver's last supporting logs (sinkfloor, status, residual, curved
  grid) are remade, because CI would replay the old ones and fail.
- **Can all targets be met at once? Not as frozen.** [Check](b1d/target_consistency.md), [judge: upheld with limits](judge/b1d_target_consistency_audit.md).
  The two Corenflos Couette-type rows contradict the Couette rows and the source's own near-wall profile; the other three Corenflos limits (1%) are
  tighter than the source allows; Superpipe and the pipe simulations contradict narrowly. The owner gave this decision to the coordinator (2026-12-22, about
  14:40 UTC). **Decided, not in force until the exact amendment is judged:** (1) the two Couette-type rows stay in the tables but are not scored: the
  source's near-wall points need a friction velocity at least 9 to 12% above its own table; (2) the other affected limits follow SPEC section 5
  plus a stress-balance check on the source's own data, no wall law and no model; (3) the pipe pair gets its cross-source difference. The
  [Gate](judge/b1d_target_amendment_gate.md), [second](judge/b1d_target_amendment_gate2.md): (1) and (2) approved with the judge's wording; (3) must be one rule for every row, computed for all rows
  and judged again. All three then come into force together, before SST is scored if possible. A contradictory annulus pair was found too. The
  coordinator had seen the S-A and k-ω scores before deciding, so: the judge rules from the sources without scores, nobody works out which
  verdicts change before that, the new limits apply to every model alike, and the counts under the old limits stay published beside the new.
- **SST** (wall flows) waits for those supporting logs, the curved grid log above all; estimated at least 4.7 core-hours, most of it in the curved channel.
- **Everything else is paused** by the owner.

## The aim, in the owner's words of 2026-12-22 (about 14:56 UTC)

The rule must pass **everything in 1-D, 100%**, however long it takes. Version 1 is expected to fall short; the derivation goes on until a rule
passes. This changes no research rule: no per-flow case, no fitting to rows, every version reported. Known obstacle: two Corenflos rows contradict two
KKH rows (4.7 and 1.4 limits), so a literal 100% is out of reach until that is settled from the sources
([final gate](judge/b1d_target_amendment_gate_final.md): the amendment is FROZEN WITH CHANGES, 117 scored rows, 14 limits widened; it is being
applied on `claude/b1d-target-consistency`).

## Mandate, 2026-12-22 about 04:05 UTC, for 24 hours (owner)

The coordinator directs the 1-D research, with the aim that our rule, in whatever form the derivation takes, passes all of
B1D. Included: the choice of foundation, derivations, screens, freezes, helper tasks, and scoring judged versions.
The coordinator reads it as not including: a changed target, limit or row; the sealed set; 2-D or 3-D; our rule scored
before the three standard models; other models than the standing rules allow. The research rules hold. The limit of three
helper sessions is lifted for these 24 hours (owner).
The owner then gave full authority over the decisions in between. Used so far: the conditions for versions in SPEC section 9.
Register of versions and screens: [b1d/versions.md](b1d/versions.md).
Physics so far (screen-grade): no single ingredient was found that repairs rotation, curvature and the moving wall. Factors on
the principle's length (C1, C2) are killed: on the destabilised side the simulated stress is carried at a small mean
gradient, which no factor tested on a mixing length gives. The published stress-transport model
(EB-RSM, C3) is not adopted ([screen](b1d/screen_rsm.md)): at mild rotation it responds too strongly on the calmed wall, and at mild
curvature too weakly. Its failing term is not named. A roll equation on the straight-channel eddy viscosity is killed
([report](ideas/inventor/2026-12-22_roll_carried_stress.md)); the inventor argues that rotation and curvature can drive rolls by a
linear instability and plane Couette cannot, so one such mechanism does not cover both. The same roll equation on
the stress model's own viscosity is killed too ([screen](b1d/screen_roll.md)): rolls grow and could repair the concave wall, but do nothing for the convex one. The published stress model's errors are its own: a second code agrees within 0.05% and 12 of 12 published values are reproduced (
[second code](b1d/rsm_second_code.md)); near Ro 0.15 it has a fold and an oscillating state. In the rotating pipe its pressure-strain for the shear stress is
the failing term ([report](ideas/inventor/2026-12-22_stabilised_walls.md)): it turns the axial stress into the azimuthal one too strongly. The simulated u_θu_z is only 0.04 to 0.08 of the model's (Ashton et al. 2019), which confirms that; but the
lead drawn from it, less turning of elongated eddies, is dead ([follow-up](ideas/inventor/2026-12-22_stabilised_walls_followup.md)). A new rapid-pressure model must first pass two
numbers on the pipe: cancel nearly all of the Coriolis source of u_θu_z, and raise the loss of u_zu_r by about 2Ωk/ε. The stable and the convex wall err in opposite
directions, so no single added term is known. Next choice of mechanism: after version 1's scores show where it misses. No candidate at hand is expected to pass every row.

## Next, in order

0. Sink flow: Jones & Launder added to the bands (judge: FROZEN WITH LIMITS); then four centres corrected on the owner's
   approval (b1d/SPEC.md section 12). Two judges: the six sink rows may be scored.
1. The owed solver fixes above, a difference check by the judge, and the audit of the free-shear solver; then merge both, with the
   adapter and the row runner.
2. S-A, k-ω 2006 and SST are scored on B1D in their own document (119 rows), and the judge reads the result.
3. **Then version 1**, on 117 rows (owner's go, 2026-12-22). It has no form on 13 rough-wall rows, so it cannot pass them all.
4. Misses go back to the 1-D derivation. Each new version is judged, frozen and scored once on every row, and every
   version is reported (b1d/SPEC.md section 9). Stop and report to the owner at a full pass, or when stuck. The owner
   decides when 1-D is done.
5. Then 2-D, 3-D and checks across dimensions. Each dimension first gets the same setup as 1-D (owner, 2026-12-21):
   the six steps in [parked_2d_3d/README.md](parked_2d_3d/README.md).

## What is known

- No rule has been found that covers the benchmark. On the older in-house bar (v7, Result 116) `principle-c1` reads 39.2%
  (up to 42.2%), k-ω 37.6%, S-A 30.5%; the lead over k-ω is about two cells.
- Known 1-D misses of our rule in the older in-house readings: plane Couette 5 of 6 rows low by 3.5-7%, the
  moving-wall cases (KKH), the open channel at Re_τ 181, and free-shear spreading.
- What is ruled out: [requirements.md](requirements.md) and the [ledger](discriminator/assumptions.md). All foundations
  are benched ([lines.json](lines.json)).

## Owed

- **After 1-D:** a solver verification suite (owner yes, 2026-12-21), per dimension: exact laminar and manufactured
  solutions with observed order, including model source terms; NASA TMR cases with CFL3D as second code; mesh convergence
  and a fixed stop criterion; momentum and mass balance and cross-dimension checks; a regression suite in CI. Tolerances
  are committed before any run.
- New PDFs to file in the owner's Drive; missing primary sources (Kuroda, Corenflos, Cheng, Porpora, Sumitani & Kasagi) to
  the "Wanted papers" document.
- The open-channel Re_τ 994 data error on the v7 bar; the R86 replay on an AVX2 machine; the after-stage novelty check
  for D88; the referee for R119, and for R120 if a PASS is wanted; replay of the SU2 patch checks
  (`claude/b1d-su2-patches`).
- A README benchmark display split into 1-D, 2-D and 3-D.
