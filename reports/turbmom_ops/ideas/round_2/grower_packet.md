# Packet for the growers of idea round 2: the layer next to a smooth wall

Everything a grower needs from the project is on this page or in the files named here. The same page goes to all growers.

## The facts to explain
*Added for the second round, for all growers at the same moment (judged; the wording is not to be changed):*
> In one 1992 simulation of flow along a cylinder (radius 21 and 43 wall units, one wall, stress-free outer edge), the mixing length at equal y+ from 15 to 30 is the same, within about 0.1 to 0.15 in ln, as in a plane channel at Re_tau 182, and probably shorter, by roughly 0.1 to 0.15, than in a channel at high Re_tau. The total stress at y+ 30 is 0.41 and 0.56 of the wall value, mostly because it spreads over a larger area. Which channel is the right partner is open. The eddy viscosity is lower than in the channel.

*Rules of use:* no constant or form may be set or chosen on it. Nothing beyond y+ of about 40. It says nothing about friction or about an annulus.

**The question.** Next to a smooth wall, what physical mechanism makes the mean shear RISE when the shear stress falls away from the wall faster? Explaining that (B) is a full answer; a mechanism that also gives the shape of the layer at constant stress (A) is welcome.

**Notation.** Wall units (friction velocity, viscosity). y+ distance from the wall; S+ = dU+/dy+ mean shear; -uv+ turbulent shear stress; Re_tau = half height or radius in wall units.
**Exact statements.**
1. S+ + (-uv+) = tau+. In a channel or pipe tau+ = 1 - y+/Re_tau; between plates sliding past each other tau+ = 1 everywhere. At equal Re_tau channel and pipe have the same stress at every height, but the pipe's pressure gradient is twice as large and its wall converges.
2. Mixing length l+ = sqrt(-uv+)/S+: a definition, not a model.
3. At a smooth wall -uv rises at least as fast as y^3.
4. Turbulent energy is produced at the rate -uv S. At constant stress that is largest where S+ = 1/2.
5. At constant density a mean pressure gradient appears in no equation for the fluctuations; it acts only through the mean velocity.
6. A mechanism may not depend on the observer's frame.

**A. Nearly constant stress (channel at Re_tau 5186).**
y+     5     10    15    20    30    40    60    80    100   150   200
S+     0.876 0.558 0.333 0.211 0.105 0.066 0.039 0.029 0.024 0.016 0.013
l+/y+  0.080 0.119 0.163 0.210 0.298 0.363 0.418 0.422 0.415 0.396 0.385
l+/y+ doesn't rise to its far value and stay: it passes a maximum near y+ 80 and comes down again. Several simulations show it; one group's newer pipe and open-channel data show much less.

**B. The same heights when the stress falls (low Re_tau).** Rise of S+ at fixed y+: mean of ln(S+/S+ at Re_tau 5186) over y+ 10 to 40. Simulations of one flow scatter by 0.017.
channel: Re_tau 109 +0.140; 150 +0.073; 182 to 186 +0.057; 543 to 550 about 0
pipe: 180 to 182 +0.110; 361 +0.034; 495 to 550 +0.016 to +0.021
flat plate without pressure gradient: 252 -0.004; 359 -0.018
- The stress falls and the shear rises. With a length that stayed the same, the shear would fall.
- At Re_tau of about 180 and below, l+ is shorter than at 5186 by nearly the same share at every height from y+ 5 to 40: by 0.34 (channel 109), 0.20 (channel 150), 0.24 (pipe 181), as -ln. No power of the stress at the point does that.
- Near Re_tau 181 the pipe's l+ is 4 to 8% shorter than the channel's, at equal stress at every height.
- At equal pressure gradient in wall units the pipe's shear rises less than the channel's; at equal Re_tau it rises more.
- Channel 186 against 2004: the wall-normal stress vv+ falls by 0.42 and -uv+ by 0.19 (in -ln, y+ 10 to 40). Pipe 181 against 1000: 0.45 and 0.21.

**Table by height** *(added for the second round; Clara). Ratios at equal y+ to the channel at Re_tau 5186 (Lee & Moser); l+ = sqrt(-uv+)/S+ with each file's own -uv+. Simulations of one flow scatter by about 0.017 in ln S+: differences of 0.02 mean nothing. Free for a formula, all of them.*
```
y+                    5     7    10    15    20    30    40
channel 109  S+    1.01  1.06  1.12  1.18  1.19  1.15  1.12
channel 109  l+    0.71  0.72  0.72  0.71  0.71  0.72  0.70
channel 150  S+    1.01  1.03  1.07  1.10  1.09  1.07  1.06
channel 150  l+    0.80  0.81  0.82  0.82  0.82  0.83  0.80
pipe 181     S+    1.02  1.06  1.11  1.15  1.15  1.12  1.09
pipe 181     l+    0.77  0.78  0.78  0.78  0.79  0.80  0.80
pipe 361     S+    1.01  1.02  1.04  1.05  1.04  1.02  1.02
pipe 361     l+    0.89  0.90  0.91  0.92  0.92  0.93  0.92
pipe 550     S+    1.01  1.02  1.02  1.03  1.02  1.01  1.00
pipe 550     l+    0.93  0.94  0.94  0.95  0.95  0.96  0.96
pipe 1000    S+    1.01  1.01  1.01  1.01  1.01  1.00  1.00
pipe 1000    l+    0.96  0.96  0.97  0.98  0.98  0.99  0.99
plate 252    S+    1.01  1.01  1.00  0.99  0.98  0.98  1.03
plate 252    l+    0.96  0.98  1.00  1.01  1.01  1.00  0.94
plate 359    S+    1.00  1.00  1.00  0.98  0.97  0.97  0.99
plate 359    l+    0.98  0.99  1.01  1.02  1.03  1.02  1.00
```
Sources: channel 109 and 150: K. Iwamoto, Y. Suzuki, N. Kasagi, THTLAB database CH12__PG.WL6 and WL7; Iwamoto (2002), THTLAB ILR-0201; Iwamoto, Suzuki & Kasagi (2002), Int. J. Heat Fluid Flow 23, 678-689. Pipe: El Khoury et al. (2013). Plate: Schlatter & Örlü (2010).

**Rules of the game.** No test that asks which flow it is. Few constants. The picture must have a meaning where the wall stress is zero, on a curved wall, and far from any wall, and it must make sense from a moving or turning point of view.

**What a card must say beside the usual things:** which common assumption about wall layers the idea replaces; how it gives B, or A and B from one cause; which number is exact, which assumed, which constant is left; what it says for a channel and a pipe at equal stress, and why nothing happens on the flat plate;
what every height or strength becomes where the wall stress is zero, on a curved wall and far from any wall; what it says about friction (solve the mean profile, not only a local quantity); the nearest published idea you know, by name.

## What you may open (nothing else in the repository)
- This page; `ideas/round_2/chooser.md` **sections 3 and 4 only for your own pick**; the seed files named in your prompt, your seeds only; `ideas/round_1/datapack.txt`.
- **Free for a formula** (choose Reynolds numbers so that the whole range a solve may search is clear of the rows):
  - channel 5186: `data/wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat`, `_vel_fluc_prof.dat`, `_RSTE_k_prof.dat`
  - channel 109 and 150: `CH12__PG.WL6` and `CH12__PG.WL7` from <https://thtlab.jp/DNS/>, saved into `data/sources/kasagi/` (ignored by git). By the database's terms print and commit ratios only, no values. If the site can't be reached, use the brief's numbers and say so.
  - pipe 181, 361, 550, 1000: `data/wall_budget_dns/pipe_el_khoury/pipe_180.dat`, `pipe_360.dat`, `pipe_550.dat`, `pipe_1000.dat` (the last misses its own momentum balance by up to 0.018, the others by at most 0.004)
  - flat plate 252 and 359: `data/bl_dns/vel_0670_dns.prof`, `vel_1000_dns.prof`. Take the stress from the file.
- **Data only:** `data/channel_dns_lm2015/`, `data/wall_budget_dns/channel_lee_moser/LM_Channel_1000_*`, `data/channel_dns/`, `data/pipe_dns/` (pipe 495 and the rest). Their READMEs give columns and sources.
- Decay, homogeneous shear without rotation, round wake and pipe at high Reynolds number: the files behind the data pack, as named in `ideas/round_1/grower_packet.md` (first list).
- `tools/b1d_row_guard.py`, first 25 lines.

## What the card hands in
**One complete law,** from the wall to the centre or edge, for channel, pipe and flat plate, written so that a stranger can code it, beside the other forms. It names **at most one constant, with its bracket,** to be set on the friction of the channel at 5186; every other number is exact, derived or stated as assumed.

## Data only
Channels near Re_tau 182 to 186, 543 to 550, 934 to 1000, 2000 and 4180 and the pipe at 495 lie at conditions of benchmark rows. Read their numbers in the table above, but evaluate and fit **no formula of yours** there, not even by hand, and solve nothing there. Free for a formula: the conditions named as free above.
**Solve only through `ideas/round_2/starter.py`:** it refuses these conditions and asks the row guard before and after every solve, search points included. If the guard stops you, choose another Reynolds number. Count every evaluation and every solve.

## What stays closed
Rotating, curved, annular, open, rough and supersonic flows, Couette-type flows with a pressure gradient, jets, the plane wake and mixing layers: data, papers' result tables and the repository's pages alike. In plane Couette flow the brief states one fact (no such fall of the length at Re_tau 93 to 260 over y+ 5 to 15): it may refute, it may not shape.
Homogeneous shear or strain with rotation: predict it, don't look at it. Also closed: the ledger, results, derivations, judge reports, scores, run pages, maps and distance tables, `b1d/SPEC.md`, `requirements.md`, `goal.md`, `what_a_rule_needs.md`, every other page under `ideas/` (other rounds' cards, librarian, logs, `wall_layer*`, `wall_layer_exam/`,
`wall_layer_*`, `round_2/wall_layer_lines*`, `round_2/edda_*`, `brief_wall_layer.md`), `b1d/thin_cylinder_check.md`, `b1d/fast_falling_stress_held.md`, `data/thin_cylinder_neves1992/`, `judge/thin_cylinder_reading_audit.md`, `b1d/direction_two_walls.md`, anything sealed. AGENTS.md is in your context; don't follow its links there.
Web: papers for the mathematics or the source field are fine; no names or details of the project in a search; no measured results of the closed flows. If you see one by accident, say so on the card.

## Forms and numbers
At least three forms built in different ways. An improved form is added **beside** the old one, never in its place: F1, F2, F2b ...; every one stays on the card, the dropped ones too. Every decisive number twice, by different code. Constants are sketches: a surviving idea is fitted anew in a judged plan.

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
