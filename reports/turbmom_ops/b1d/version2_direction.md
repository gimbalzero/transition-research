# Version 2: direction (step 3 of the loop)

Decided 2026-12-23 by the coordinator, after the last standard model was scored and [audited](../judge/b1d_rsm_run_audit.md). **A decision and a reading, not a result; not judged.**
The scores say which physics is missing. No size of an error sets a constant or a form.

## What the scores say together

| | Models with an eddy viscosity (S-A, k-ω, SST, k-ε, version 1) | Stress transport (SSG/LRR-omega) |
|---|---|---|
| Rotation, 17 rows | response absent or far too small: friction mostly too high | response too large: friction too low in the channel and in the pipe at N = 1. No converged answer at the highest rates |
| Curvature, 10 rows | convex wall too high | smaller errors on most rows; one passes, as a crossing |
| Couette, 6 rows | none passes | none passes, 4 to 8% low |
| Low Reynolds number | version 1 and k-ω pass most plain channel and pipe rows | worst at the lowest Reynolds number |

1. **Rotation needs the stress equations, but not with this pressure term.** Exact production and Coriolis terms give a strong response. Something must hold it back.
2. **The likely something was measured before these scores existed:** in the rotating pipe at N = 1 the pressure must cancel about 95 to 105% of the source of u_θu_z (our reading, transport left out), and the published
   term cancels 20% ([map](what_a_rule_needs.md), conditions 4 and T3). A term that is linear in the stress can't exceed 65.5% once it matches plain shear.
3. **So the state must carry more than the stress:** which way the eddies lie. That class is the only one still open for rotation on the map.
4. **Guess, not shown:** that the same fault explains the rotating channel. Rivals: the scale equation, the wall treatment, or the laminar limit of the model. A separate agent designs the test that tells them apart.

## The frame

Stress transport with one more carried quantity, a wall layer and a scale equation of our own calibration. Constants come from the calibration list only (SPEC section 9), no rotating case among them.
This reopens route A only as a frame; its judged closure stands for the forms tried ([judge](../judge/v2_route_a.md)). Building a structure model may turn out to be renaming a published one ([page](../ideas/v2_structure_system.md)):
then it is called by its published name, and what is ours is one frozen set across all flows.

## Work packages, started together

| | Job | Must pass before anything is joined | Stops if |
|---|---|---|---|
| **P1** | carrier: stress plus eddy direction, homogeneous turbulence first | conditions 1 to 5, 7 and 8 of the map, one set, lines committed first | plain shear and either R = -1 or the pipe's share can't be met together |
| **P2** | the non-rotating frame: wall layer, scale equation, transport across the layer | channel and pipe, conditions 9, 10, 14, 15, 16 | the length at y⁺ 60 to 100 or the pipe-channel difference has no form |
| **P3** | rival: a law that isn't a local balance (stress as an integral over eddies of all sizes) | plain channel and pipe, then the same conditions as P1 | it needs a choice that nothing on the list fixes |
| **D** | which term makes the published model respond too much: pressure, scale equation or wall treatment | off the rows only | - |

Joined, the parts are one derivation: judged, frozen, scored once. Rolls, the six transitional rough rows and free shear have no form in any package. **So version 2 can't be a full pass as things stand;** it is meant to win the
27 rotation and curvature rows without losing the plain ones. My odds: 15% that P1 passes its line, under 2% for a full pass by any version we can name today.
The two injection rows stay closed for all packages.
