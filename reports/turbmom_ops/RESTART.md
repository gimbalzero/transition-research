# turbmom: where the work stands

One page, rewritten when the state changes. Dated history: [RESTART_history.md](RESTART_history.md).
Last rewritten 2026-12-22.

## Now: finish 1-D

- **Benchmark definition: complete.** 119 scored rows are FROZEN WITH LIMITS (108 wall-bounded, 5 free shear, 6
  transitional roughness): [b1d/SPEC.md](b1d/SPEC.md), judge reports `judge/b1d_spec_draft4_gate.md` and
  `judge/b1d_f7_f5t_gate.md`. No model has been scored on it.
- **1-D solver: sent back by the judge at d9f8042** ([report](judge/b1d_solver_wall_gate1.md)): the equations are right,
  but k-ω can fall to a false laminar answer in the solver's warm-up, the rough-channel status looks at one of two solves,
  and SST fails on the roughest pipes. Being fixed on `claude/b1d-solver-1d`, with a sweep committed first. Free shear:
  `claude/b1d-solver-free`, not verified, same shared code.
- **Scoring script: FROZEN WITH LIMITS** (4979057, [b1d/scoring.md](b1d/scoring.md)). The solver does not yet write its
  answers format; that adapter comes after the audit.
- **Everything else is paused** by the owner.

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
gradient, which no factor tested on a mixing length gives. Work now: a transported-stress foundation (C3), first
reproduced as published on the channel and pipe, then reduced to fewer constants by derivation. Prior art says it also
misses the jets' ratio, strong rotation and Couette rolls, so a full pass is not expected from it alone.

## Next, in order

0. Sink flow: Jones & Launder added to the bands (judge: FROZEN WITH LIMITS); then four centres corrected on the owner's
   approval (b1d/SPEC.md section 12). Two judges: the six sink rows may be scored.
1. The solver fix and its sweep; the judge again, with the five solver details added to SPEC section 4 on 2026-12-22;
   then the adapter from solver to scoring script.
2. S-A, k-ω 2006 and SST are scored on B1D.
3. **Then our frozen rule (`principle-c1`); the owner's go was given on 2026-12-22.** First it needs its own edge and start statement for free
   shear, and one calibration-label standard for all rows.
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
