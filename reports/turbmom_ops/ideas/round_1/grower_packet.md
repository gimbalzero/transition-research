# Packet for the growers of idea round 1

Everything a grower needs from the project is on this page or in the files named here. The same page goes to all growers.

## What you may open (nothing else in the repository)
- This page; the seed file named in your prompt.
- `reports/turbmom_ops/ideas/round_1/datapack.txt`: pipe, boundary layer, homogeneous shear without rotation, decay, round wake.
- The data behind it: `data/superpipe_mckeon2004` (**only the 12 conditions printed in the data pack**; the other surveys are kept for tests), `data/bl_dns`, `data/bl_zpg_sillero2013`, `data/wall_budget_dns/zpg`, `data/wall_budget_dns/zpg_sillero`,
  `data/homogeneous_shear_rogers_moin1987`, `data/homogeneous_shear_tavoularis_corrsin1981`, `data/homogeneous_shear_agard_hom21_hom22`, `data/agard_ar345_homogeneous/HOM24` and `HOM25`,
  `data/decay_exponent_review`, `data/round_wake_johansson2003`.
- Smooth plane channel, **as a declared calibration flow**: `data/channel_dns`, `data/channel_dns_lm2015`, `data/channel_dns_bpo2014`, the `LM_Channel_1000_*` files of `data/wall_budget_dns/channel_lee_moser` (not the 5200 ones),
  `data/channel_dissipation_budget_vreman2014`, `data/channel_slow_rapid_gerolymos2013`, `data/channel_spectra_shape` (not the `_blind` files). Profiles, stresses and budgets, **a priori only**: put the measured profile into your form
  and compare inside the flow. No friction or bulk-velocity figure is compared. Write down every file you read and count it.
- `tools/b1d_row_guard.py` (its first 25 lines say how to use it).

## What stays closed
Rotating, curved, annular, open, rough and supersonic flows, Couette and Couette-Poiseuille flow, jets, the plane wake and mixing layers: data, papers' result tables and the repository's pages alike, because those flows are kept for tests.
Homogeneous shear or strain **with** rotation is kept for the examiners: predict it, don't look at it. Also closed: the ledger, results, derivations, judge reports, other idea pages, scores, run pages, `b1d/SPEC.md`, `requirements.md`, `goal.md`,
`map.md`, `b1d/distance.md`, `what_a_rule_needs.md` (the parts that matter are copied below), anything sealed.
Web: papers for the mathematics or the source field are fine; no names or details of the project in a search; no measured results of the closed flows. If you see one by accident, say so in the card.

## Solves
Any wall-flow solve goes through `tools/b1d_row_guard.py`: smooth channel and smooth pipe only, away from the rows. If the guard stops you, choose another Reynolds number. Count every solve. Save nothing in the repository.
Every decisive number is computed twice, by different code. Single-threaded: `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`.

## Forms
An improved form is added **beside** the old one, never in its place: number them F1, F2, F2b and so on, and keep every one in the card, the dropped ones too.
If your seed is a *method*, its forms are procedures, and its test is whether it recovers a known law from data where the answer is known.

---
*What a constant may be set on, copied word for word from the benchmark page (the two exceptions for rough walls and rotating shear are left out: neither is open to you):*

  - **Calibration list, fixed for all versions from 2 on:** the smooth plane channel (incompressible, not rotating, two walls
    at rest, no transpiration) and the smooth pipe (incompressible, not rotating); and flows that are not scored here: the
    zero-pressure-gradient boundary layer, decaying isotropic turbulence, homogeneous shear without rotation, and the
    round wake. No constant is fitted to, or chosen on, any other flow. An addition needs the owner. The passes outside
    the list are always quoted beside the total. A version that keeps a number or choice of an earlier version keeps its
    calibration rows too, and they are left out of that count. "Outside the list" does not mean "never seen". A boundary
    layer used here is a calibration flow in the later 2-D set as well.
  - **Constants.** A new constant needs a judged derivation and is counted. No constant is added only to repair a row.

---
*Copied word for word from the project's requirements page:*

## Hard requirements (a violation rejects the idea)

| # | Requirement | Why | Quick paper test |
|---|---|---|---|
| R1 | **Galilean invariance.** The stress depends on velocity differences and gradients, never on the velocity itself. | Mean momentum equation | add a constant velocity to the frame; nothing changes |
| R2 | **Frame and coordinate independence.** Written with tensors or with scalars built from them; no preferred axis except those the geometry supplies. | Navier-Stokes | rotate the axes |
| R3 | **Dimensional consistency with no hidden scale.** Every length, time and velocity scale comes from the flow, the fluid or the geometry. | | list the scales and where each comes from |
| R4 | **One frozen constant set (owner, 2026-12-18, replacing zero fitted constants of 2026-12-16), one code path, no per-flow switch, no validity window.** A coefficient is derived (governing equations, exact limit, integral constraint, stated consistency condition), computed from the flow's own state, or fitted once on calibration flows declared and committed before the fit, then frozen and used unchanged on every row; derived is preferred, and every fitted one is counted. A number our own code computes by solving the governing equations on a parameter-free canonical problem (converged, untuned) counts as derived; a published DNS table counts as measured (owner ruling, 2026-12-16, [goal.md](../../goal.md)). A number a published theory derives from its premises (not from data) may be used, labelled chosen, once we have checked its derivation and verified no other way is available; the theory stays open to question unless extremely fundamental (owner ruling, 2026-12-16 23:45 UTC). A blend or limiter is allowed only if its argument is a local or declared non-local flow quantity, never a flow label. | The goal ([goal.md](../../goal.md)) | search the rule for anything that knows which flow it is in; list every number in the rule and where it comes from |
| R5 | **Laminar limit.** The turbulent stress vanishes as the Reynolds number falls, and the molecular stress is untouched. | | |
| R6 | **Realisability where the rule supplies them.** Non-negative energy and dissipation; a non-negative eddy viscosity if one is used, or a stated reason for counter-gradient transport. | | |
| R7 | **Wall asymptotics.** The Reynolds shear stress falls at least as fast as y³ at a smooth wall; the total stress equals the wall stress there. | Continuity and no-slip | expand near the wall |
| R8 | **Exact integral constraints.** The rule's solutions satisfy the momentum integral of each flow (constant momentum flux in a jet, the wake's drag integral, the pipe's linear total stress). | Mean momentum | check the similarity form |
| R9 | **Inputs are available from geometry, fluid properties and driving forces.** No measured turbulence quantity as an input, except an inlet condition the row itself specifies; such a row is run from two inflow stations and must not depend on the choice by more than 2% (2026-12-16). | The goal | list the inputs |
| R10 | **Defined on every benchmark row** without a new choice per geometry: enclosed and unbounded flows, two walls, corners, separation with reversed flow. | D39: Result 61 does not extend uniquely to enclosed 2-D flow | walk through the channel, the jet and the step |
| R11 | **One implementation for every dimension, checked by machine.** The rule is written once as a tensor closure and runs unchanged in 1-D, 2-D and 3-D, with no per-dimension formula, hand extension or switch; a multi-dimensional run of a flow that is 1-D on average reproduces the 1-D answer. Scores come from committed scripts whose logs `verify_logs` reproduces, with the two-grid check and no manual step. The exact parts of the derivation are checked by a symbolic script, or in Lean where the statement is finite or algebraic. Closure assumptions are stated as assumptions. **Applied by stage (owner, 2026-12-21):** 1-D is scored and finished first, on the verified 1-D solver ([SPEC.md](../../b1d/SPEC.md)), and a missing or failed 2-D or 3-D form never fails a 1-D row. From the 2-D stage on, SU2 scores the rows, the in-house solvers are cross-checks, and the whole requirement applies. | Owner, 2026-12-12, 12-18 and 12-21; D39 (Result 61 holds in 1-D but has no unique 2-D form) | in 1-D: write the tensor form, or say what blocks it; from 2-D on: run the closure object in the 1-D channel and the 2-D step from the same code |

---
*Copied word for word, section 2 only, from the page of conditions a rule can be checked against. (R = 2 Omega/S; R > 0 is the stabilised side; R = -1 is zero absolute vorticity. Grades: X exact, M measured, O a reading.)*

## 2. Necessary conditions
Each can be checked in minutes with the numbers given. Passing them all is not sufficient: walls and friction are not in them.

| # | Condition | Number | Grade |
|---|---|---|---|
| 1 | **Plain shear.** Steady b_11, b_22, b_12 | mean +0.212, -0.157, -0.156; between sources ±0.049, ±0.035, ±0.010; P/eps 1.28 to 1.84. Seven sources, `screen_route_a.md` | M |
| 2 | **Turbulence survives at R = -1** | rotating shear, simulated: energy 4.4 times its start at St 14 | growth to St 14: M (one paper, two runs, low Reynolds number). A lasting equilibrium: **O** |
| 3 | **Upper end of the window** | below R = +1/2: there the energy falls to 0.60 by St 8. "At least +0.35" was our screen's line, not a measurement | M for the first, O for +0.35 |
| 4 | **Rotating pipe, N = 1:** share of the source (2 Omega + A) u_r u_z that the pressure cancels | 0.95 to 1.05 for the **total** pressure term | O: from a local balance with transport left out. **Unproven, not refuted** ([judge](../../judge/v2_p1_carrier.md), 2026-12-23): transport was never measured there. Integrated from axis to wall, with a Rotta-type slow term and estimated dissipation, the rapid share needed is 0.89 to 1.11 at Re_b 19000 and 0.74 to 1.26 at 5300 (screen-grade). No verdict may rest on the local form |
| 5 | the same: u_theta u_z over u_r u_z | 0.07 to 0.35 at N 0.5 and 1; 0.67 and 1.65 at N 3 (Re_b 19000 and 5300) | M. Corrected 2026-12-23: nothing was measured at N 0.25, 2 or 4. A homogeneous run can't be scored against it, transport is left out |
| 6 | **Swirl:** u_r u_theta over u_r u_z | near zero (viscous only) | X |
| 7 | **HOM14** (strain with rotation), rms error of the stresses over q² | better than 0.066, the published elliptic model | M; its files state no uncertainty |
| 8 | **Contraction with rotation** (HOM12) | exit effect +0.037, +0.039 in uu/q². **Exactly zero in any model whose only state is the stress, unless a coefficient depends on rotation** | M; the zero is X |
| 9 | **Pipe without rotation:** u_r u_z proportional to r, at the right level | exact; level within the simulation's | X; M |
| 10 | **Log layer:** stress and dissipation scale on y; no constant may carry a Reynolds number | pressure-strain -4/3, +2/3, +2/3 of eps | X under two stated assumptions; approached at Re_tau 2000 |
| 11 | **Rolls:** a streamwise-constant roll gets nothing from the mean flow. The stresses must do positive work on it | linear models: none. Eddy viscosity: always negative work | X (rolls page: `ideas/v2_rolls.md`, branch `claude/b1d-v2-rival`) |
| 12 | **Moving walls:** ww higher in Couette than in the channel at equal y/h | +0.8 u_tau² at y/h 0.1, three pairs. Identical streamwise-constant rolls can't give it | M. **Seen before it was written.** [v2_couette_bound.md](../../ideas/v2_couette_bound.md) |
| 13 | **Equal lives and isotropic rebirth** can't be used | -uv/k at most 0.281; needed 0.28 to 0.33 | X for that class |
| 14 | **Pipe against channel at equal stress:** mixing length over y⁺ 5 to 40 near Re_τ 181 | 4 to 8% shorter in the pipe. A rule with one solution that uses only wall distance, viscosity, half-width, stress and wall-normal derivatives of U can't be exact in both | M, X for the consequence ([audit](../../judge/v2_low_re_audit.md)); shown at that Re_τ only, and such a rule may still pass a row. The pipe's fall matches a channel's at a Re_τ about 1.1 to 1.35 times lower: more than the stress slope alone would give (one pair of nine disagrees), less than the pressure gradient alone. Which part of the geometry acts isn't shown; a rule using both slope and pressure gradient isn't excluded |
| 15 | **Constant-stress layer:** mixing length above κy at y⁺ 60 to 100 | by 5 to 8% with κ 0.401; the size depends on κ. No damping factor of at most 1 gives it | M (same audit) |
| 16 | **No low-Reynolds-number fall in plane Couette flow:** mixing length over y⁺ 5 to 15, Re_τ 93 to 260 | none (0.01 to 0.03 longer than the reference); about 0.2 to 0.35 shorter in ln for the channel at Re_τ 109 to 150. A factor of y⁺ and Re_τ, or y/h, used alone is excluded. A stress that falls across the layer, or what comes with it, is needed | M, three groups (same audit). Which part acts is not shown |

**A check on proposals, not a physical condition** ([judge](../../judge/v2_identifiability_ratio.md), 2026-12-23; wording by the judge):
> *Identifiability (X; boundary layer and wake to thin-layer order, wake axis excepted).* Every sheared flow on the calibration list has the mean gradient of plain shear. A term, or a coefficient's departure from its plain-shear value, that vanishes for that gradient is not set by the list. Constants that act in plain shear are constrained by it, and with the form they predict rotation. The list does not test that form away from plain shear.

It doesn't reopen a refused fit or SPEC's second exception. Not new.
