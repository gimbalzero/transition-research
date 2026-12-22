# turbmom: where the work stands

One page, rewritten when the state changes. Dated history: [RESTART_history.md](RESTART_history.md).
Last rewritten 2026-12-22, about 16:35 UTC. Everything below is on `claude/upbeat-ptolemy-prz23u`; main is behind it (see "Merging").

## Who decides, and the aim

- The coordinator has the owner's full authority until it is taken back (`AGENTS.md`, working rules, with the few things still asked first).
- The aim: our rule passes **everything in 1-D, 100%**, however long it takes, without fitting to rows and without per-flow cases. Then 2-D,
  then 3-D, each with the same six-step setup first ([parked_2d_3d](parked_2d_3d/README.md)). Everything outside 1-D is paused.
- The loop between versions: [b1d/versions.md](b1d/versions.md). The two injection/suction rows are the final check and stay closed.

## 1-D benchmark and the standard models

- **Edition 2 of [SPEC](b1d/SPEC.md) is in force:** 117 scored rows (106 wall, 5 free shear, 6 transitional roughness). Every change is in
  SPEC's change table with its reason and judge report.
- **Run 1** (wall flows, 112 rows that run; edition 1 in brackets): S-A 26 (22 of 114), k-ω 25 (20 of 114).
  [Scores](b1d/run1/scores_edition2.md). Edition 2 was not blind to run 1; that is stated there.
- **Run 2, SST on the wall flows: published once and [audited](judge/b1d_run2_audit.md), upheld with limits:** 18 of 112. Read
  [run2/README.md](b1d/run2/README.md) with the [scores](b1d/run2/scores.md): the rough-wall misses belong to the form used (no F3 term). None of the
  three standard models passes a rotation or curvature row; 65 of 112 rows are passed by none.
- **Free shear:** the solver is upheld with limits (branch `claude/b1d-solver-free`); its last check log is being finished. Then S-A, k-ω
  and SST are scored on the five rows.
- Until free shear is scored, these files may not change: `b1d.py`, `b1d_free.py`, `b1d_second.py`, `b1d_rows_map.py`,
  `b1d_run_rows.py`, `b1d_adapter.py`, `b1d_publish.py`.

| Extra yardstick | Branch | State |
|---|---|---|
| SSG/LRR-omega (stress transport) | `claude/b1d-baseline-rsm` | [wall rows judged](judge/b1d_baseline_rsm_wall_gate.md): four flows may run after small changes, rotating flows after the laminar test is amended. **First in the queue: its scores decide whether route A below is built** |
| Launder-Sharma k-ε | `claude/b1d-baseline-ke` | checks running; not judged |
| Algebraic structure-based model (Langer & Reynolds 2003) | `claude/b1d-baseline-asbm` | page being written; channel, Couette, rotating channel first. Its rotation constants were tuned on spanwise rotation |
| S-A-RC, SST-VRC (side columns on F3, never scored) | `claude/b1d-baseline-rc` | [judged with limits](judge/b1d_baseline_rc_gate.md); permission given for one run at 214ddad |

## Our rule

- **Version 1 (`principle-c1`):** [statement](b1d/version1_statement.md) frozen, solver upheld with limits. Scored once, wall rows
  first, by [launch3.md](b1d/launch3.md) (with the judge). It has no form on the 13 rough rows, so it cannot pass everything.
- **Version 2: no candidate stands.** What was learnt today, all screen-grade:
  - One rotation-blind life per eddy with isotropic return fails the rotating pipe ([audit](judge/v2_screen_result_audit.md)) and can't carry
    enough shear stress ([judge](judge/v2_rival_and_renew.md)). The direction-dependent law fails 13 of 17 checks on record; its last
    test (S-RENEW, branch `claude/b1d-v2-rival`) is running as frozen.
  - The loss term isn't along the stress in strongly sheared turbulence; at our shear the one channel read is undecided
    ([1](judge/v2_requirements_audit.md), [2](judge/v2_slow_term_audit.md)).
  - Computing the loss from triads is sound on paper but changes nothing for wall flows now: not run ([gate](judge/v2_triads_gate.md)).
  - The two-point pipe route is closed as S-V2-3; the new pipe operator is correct ([audit](judge/v2_pipe_operator_audit.md)).
- **Open routes:** [ideas/v2_next.md](ideas/v2_next.md) (its author's odds: about 2% for a full pass by all of them together). **Decided 2026-12-22:**
  - **B, rapid pressure from the eddies' structure: stopped as a new expression** ([judge](judge/v2_rapid_pressure.md)); its honest name is the
    published structure-based model. The complete public version is built as a yardstick instead (yardstick table above).
  - **A, own stress transport: not built** ([page](ideas/v2_route_a.md), [judge](judge/v2_route_a.md)): no reason found why it would beat the published elliptic
    model, but one form was passed over (exact symmetry with a size-dependent pair). An algebraic screen of that form decides.
  - **C, linear response across the layer: not run** ([judge](judge/v2_route_c_gate.md)): the mean flow gives nothing to the rolls' own
    motion, so it can't say why Couette has stronger rolls. What moving walls need is a source for the rolls; next page.
  - **Moving walls (24 rows) are two problems.** Large rolls matter for about 8, 1 is undecided, 15 need supply of turbulence across the layer
    (stress changes sign, or one wall near zero stress). Paper reading, not judged. No new roll idea now
    ([judge](judge/v2_rolls_gate.md)); supply was
    worked out ([page](ideas/v2_supply.md), [judge](judge/v2_supply.md)): no law of ours came out of it; S-A nearly has the square-root layer and
    still misses these rows. Left over, not judged: memory of the stress where it changes sign (8 rows), which stress-transport models have.
  - **Class limit for rotation** ([map](b1d/what_a_rule_needs.md), [judge](judge/v2_class_limit.md)): the algebra is right, the page claimed too much and
    is being corrected. What may be claimed is one sentence on homogeneous shear, not on our rows. The range formula is known since 1989.
  - **Length equation 1/l** ([judge](judge/v2_length_equation.md), [prior art](prior_art_reports/length_scale_equation_before.md)): sound with limits, not
    built. An option if a route needs a length equation; no gain over S-A shown.
  - **No new paper ideas until scores are in.** Order: SST, version 1, SSG/LRR-omega. Side columns run at 214ddad of claude/b1d-baseline-rc.
    Candidate yardstick later: Knopp 2023 (modified SSG/LRR-omega).
  - Fallback, not plan: a report on which rows this class of rule cannot reach.
- The 13 rough rows have no form in any route; separate line D90 ([page](ideas/rough_wall.md)).
- What is ruled out for good: [requirements.md](requirements.md) and the [ledger](discriminator/assumptions.md).
- On the older in-house bar (v7, Result 116): `principle-c1` 39.2%, k-ω 37.6%, S-A 30.5%.

## Next, in order

1. Version 1 on its wall rows (launch 3).
2. Side columns S-A-RC and SST-VRC on F3; audit.
3. Free shear for the three standard models, then for version 1.
4. SSG/LRR-omega and the other yardsticks; then decide route A.
5. The structure model's scores; then version 2's derivation is chosen, judged, frozen and scored once.

## Merging

Main gets this branch in this order: wall solver, version 1 and row runner, runs 1 and 2 with edition 2, then the free-shear solver. The
sink-floor log is remade (ab3ef15); the check of the 25 wall logs on the other processor class is running.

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
