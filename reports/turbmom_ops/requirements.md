# Requirements every candidate rule must meet

A charter, a sketch or a derivation is checked against this list **on paper before any session is spent on it**. An
idea that fails a hard requirement is rejected or rewritten; it does not get an audition. The scout, the prior-art
checker and the judge (DERIVATION mode) all use this list. Add a requirement only with its source; remove one only
with a dated reason.

## Hard requirements (a violation rejects the idea)

| # | Requirement | Why | Quick paper test |
|---|---|---|---|
| R1 | **Galilean invariance.** The stress depends on velocity differences and gradients, never on the velocity itself. | Mean momentum equation | add a constant velocity to the frame; nothing changes |
| R2 | **Frame and coordinate independence.** Written with tensors or with scalars built from them; no preferred axis except those the geometry supplies. | Navier-Stokes | rotate the axes |
| R3 | **Dimensional consistency with no hidden scale.** Every length, time and velocity scale comes from the flow, the fluid or the geometry. | | list the scales and where each comes from |
| R4 | **One frozen constant set (owner, 2026-12-18, replacing zero fitted constants of 2026-12-16), one code path, no per-flow switch, no validity window.** A coefficient is derived (governing equations, exact limit, integral constraint, stated consistency condition), computed from the flow's own state, or fitted once on calibration flows declared and committed before the fit, then frozen and used unchanged on every row; derived is preferred, and every fitted one is counted. A number our own code computes by solving the governing equations on a parameter-free canonical problem (converged, untuned) counts as derived; a published DNS table counts as measured (owner ruling, 2026-12-16, [goal.md](goal.md)). A number a published theory derives from its premises (not from data) may be used, labelled chosen, once we have checked its derivation and verified no other way is available; the theory stays open to question unless extremely fundamental (owner ruling, 2026-12-16 23:45 UTC). A blend or limiter is allowed only if its argument is a local or declared non-local flow quantity, never a flow label. | The goal ([goal.md](goal.md)) | search the rule for anything that knows which flow it is in; list every number in the rule and where it comes from |
| R5 | **Laminar limit.** The turbulent stress vanishes as the Reynolds number falls, and the molecular stress is untouched. | | |
| R6 | **Realisability where the rule supplies them.** Non-negative energy and dissipation; a non-negative eddy viscosity if one is used, or a stated reason for counter-gradient transport. | | |
| R7 | **Wall asymptotics.** The Reynolds shear stress falls at least as fast as y³ at a smooth wall; the total stress equals the wall stress there. | Continuity and no-slip | expand near the wall |
| R8 | **Exact integral constraints.** The rule's solutions satisfy the momentum integral of each flow (constant momentum flux in a jet, the wake's drag integral, the pipe's linear total stress). | Mean momentum | check the similarity form |
| R9 | **Inputs are available from geometry, fluid properties and driving forces.** No measured turbulence quantity as an input, except an inlet condition the row itself specifies; such a row is run from two inflow stations and must not depend on the choice by more than 2% (2026-12-16). | The goal | list the inputs |
| R10 | **Defined on every benchmark row** without a new choice per geometry: enclosed and unbounded flows, two walls, corners, separation with reversed flow. | D39: Result 61 does not extend uniquely to enclosed 2-D flow | walk through the channel, the jet and the step |
| R11 | **One implementation, machine-checked end to end, in 1-D, 2-D and 3-D (owner, 2026-12-18: every rule and every row is run in all three, plus whatever else a row needs, with SU2 as the solver of record and the in-house solvers as cross-checks; a 2-D or 3-D run of a flow that is 1-D on average must reproduce the 1-D answer).** The rule is written once, in tensor form, as one closure object. The same object runs, unchanged, in the 1-D parallel solvers, the marching boundary-layer and free-shear solvers, and the 2-D RANS solvers (`rans2d`, `rans2d_curv`), with no per-dimension formula, hand extension or switch. Its score on every benchmark row, the separated rows included, comes from one automated pipeline: committed scripts, logs reproduced by `verify_logs`, and the two-grid check, with no manual step between derivation and score. The exact parts of its derivation (algebra, limits, asymptotics, integral constraints) are checked by machine: a symbolic check script, or Lean where the statement is finite or algebraic. Closure assumptions are stated as assumptions, not claimed as proved. | Owner, 2026-12-12; D39 (Result 61 holds in 1-D but has no unique 2-D form, so it cannot score a quarter of the bar) **By dimension (owner, 2026-12-21):** 1-D is scored and checked off on 1-D solves alone, before 2-D and then 3-D; the multi-dimensional checks apply from the 2-D stage and never fail a 1-D row. **Applied by stage (2026-12-16):** a candidate climbs the test ladder ([lines.md](lines.md)) on the 1-D and marched rows first; R11 must be met before it is scored on the separated rows or claims tier 1, not before it is tested at all. | run the closure object in the 1-D channel and the 2-D step from the same code; list every step from the derivation to a scored number and show each one is a committed script |

## Standing entry exam (adopted by the coordinator, 2026-12-13)

Before a new foundation gets a session it returns, on paper or from a cheap script, its prediction for the measured
targets in [entry_exam.md](entry_exam.md) (script `validation/turbmom_entry_exam_targets.py`): the Couette-over-channel
ratio of N/k and vv/k at matched local state (E1), and the four stress ratios per flow (E2, E3). The tolerances in that
file are adopted as written. A foundation that claims to predict the stresses and cannot return these quantities, or gets the ordering between
flows wrong, is not auditioned. Since 2026-12-16 a foundation that predicts only the mean flow and the shear stress
is exempt from E1-E3 and enters through the test ladder instead; it may not claim anything about the normal stresses. The targets are data readings: passing them is a screen, never evidence for a law.

## Known limits it must reproduce (each is a benchmark row or a committed measurement)

| # | Limit | Source in this repository |
|---|---|---|
| L1 | Logarithmic layer with κ about 0.38-0.41 and the measured additive constant in channel, pipe and boundary layer | wall rows; D7 |
| L2 | Friction in pipe and channel from Re_τ about 200 to 12 000 | wall rows |
| L3 | No Reynolds-number drift of the outer length in the zero-pressure-gradient layer above Re_τ 1300 (l/δ99 0.074-0.080 at η 0.3, 0.081-0.086 at 0.5) | `validation/turbmom_highre_wall_targets.log` |
| L4 | A shorter outer length under adverse pressure gradient (15-25% at β 2-3) | same log; D40, D41 |
| L5 | Plane jet, round jet, plane wake and mixing-layer spreading within their measured ranges **together** (the round-to-plane jet ratio and the wake-to-jet ratio are rows) | free-shear rows; D44 |
| L6 | The wall jet's spreading and the height of its velocity maximum **together** | free-shear rows; D44 |
| L7 | After reattachment the measured length is above κy at 0.15-0.6 step heights and recovers over tens of step heights | D42, D43 |
| L8 | In the separated shear layer no wall-distance form supplies the length | D39, D43 |
| L9 | Plane Couette flow: more drag than every tested model gives (−3 to −17%) | scorecard; D34-D37 |

## What the negatives ledger already rules out (read before proposing)

The ledger [discriminator/assumptions.md](discriminator/assumptions.md) and the derivation log hold the judged
negatives, each worded "of the forms examined". In one line each:

- a local algebraic eddy-viscosity shape law for free shear (Results 54-59, 62, 63, 65-68);
- transported-intensity closures and a carried length with walls as the only limiter on the round wake (Results 53,
  54, 62);
- a streamline lag of the stress on the principle or on Result 61 (Results 14, 15, 41, 48, 50; screen 2026-12-11);
- a streamline relaxation of the length with an eddy-turnover time (screen 2026-12-11, screen-grade);
- an outer cap of the tested forms shared by Couette flow and the channel (D34-D37, Results 87, 89);
- one outer-length constant across wall flows, and a geometric outer length in pressure gradient (D40, D41);
- wall ownership of the separated shear layer and a wall-owned recovery layer of 0.15 step heights or more (D39,
  D42, D43);
- one free-shear constant β for Result 61's front across seven rows (D44, pending its judge review).

A new idea says which of these it avoids and why, in its charter.

## Exact input-sufficiency facts (Navier-Stokes; imported phase work, judged 2026-12-12)

From the imported phase-correlation work ([wake_proof](wake_proof/README.md) and nine notes), both judge AUDITs UPHELD
WITH LIMITS ([1](judge/phase_import_wake_proof_audit.md), [2](judge/phase_import_notes_audit.md)). These facts are
about which inputs suffice for an **exact** closure, in transient or phase-forced flows. They do not refute a rule whose
inputs are geometry, fluid properties and a mean drive on statistically stationary flows. A charter that claims
exactness for a map from reduced statistics must say why its flows avoid them.

- Instantaneous mean, Reynolds stress, dissipation tensor, energy spectrum, the full two-point covariance, and finitely
  many mean-profile moments (even over their whole history) do not determine the stress tendency or the momentum flux
  in general. Exact counterexamples:
  - with the sign of the effect reversed: coupled four-mode ensembles; shear-orientation pairs;
  - in a laminar shear family, for every finite number of moments: wake_proof README.
  
  Any exactness of such a map in turbulence is an assumption about the states the flow visits, and belongs in the
  ledger.
- Truncating to the seeded Fourier modes (triad or Galerkin reasoning) can reverse the sign of the generated stress
  curvature or triad correlation. Shown for an equal-amplitude set and for Gaussian initial curvature; non-generic for
  the triad case.
- Driving described only to second order (mean plus two-time forcing covariance) does not fix the mean force. The
  effect is of order ε⁵ in weakly driven laminar examples, and is negligible in size there.
- Data fact: Moser, Rogers & Ewing's unforced and forced temporal wakes share Re_m and have similar mean shapes, yet
  their spreading β differs by 1.75×. A rule whose only inputs are m, ν and the far-field mean profile cannot match
  both; a wake rule must say what further input separates them.
