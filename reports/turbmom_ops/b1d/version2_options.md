# Version 2: what can it be?

**Status:** paper, 2026-12-23, for the judge. No solver run, no fit. Read at eca9b1f0; P1's result at 0e0773fc is its author's report, audit running. Of the data only the first lines of the uniform-shear files were opened, to see where they start.
**Seen, not used:** direction and size of misses on scored rows. No form, constant or test line below is argued from them, nor from KKH or CPQS values.

> **Judged 2026-12-23** ([gate](../judge/v2_options_gate.md)): page mostly correct, "no option is worth building" is *argued, not shown*; **T-ID NO GO as written**, replaced by [v2_tid.md](v2_tid.md). The direction has been decided since ([second decision](version2_direction.md)). Dated corrections below; the old text is kept.
>
> **Corrections, 2026-12-23**
> 1. *"Only one paper holds the approach" is false.* HOM24 starts from isotropy at S t = 0; HOM25 and Brethouwer's R = 0 runs do too, and HOM20 holds a short approach. I missed them.
> 2. *"The list hardly sets" the constants, "nothing on the list is known to fix it":* true for steady states only. On made-up data the approach and the fast runs remove most of the weak direction with the errors chosen in v2_tid.md (section 5).
> 3. *A frame was missed:* stress equations on the published ω equation, as in SSG/LRR-ω, for which we have a verified solver. "A has no wall frame now" holds for elliptic blending as built in P2 only.
> 4. *"Rotation is the blocker"* is my reading. The map calls supply across the layer the largest ingredient that has a form. A version must repair one broken assumption, not cover rotation.
> 5. *Options missed:* a declared rotating calibration flow (now SPEC section 9, second exception) and a published cubic model as a named yardstick.
> 6. *The reply to the counter-argument is one-sided:* SSG's constants were partly tuned to rotating shear, so a set fitted without rotation would have shown how much of its response was fitted.
> 7. *Smaller:* five constants are SSG without its quadratic slow term. The two cubic models failed in the pipe with the wall treatment and dissipation model used there. "One rate can't mend both" (C) is its author's reading. E dies with A only for the same pressure term.

## Answer
**No option is worth building as new physics today.** Rotation is the blocker: each law has no form for it, or needs a number that nothing on our calibration list can set (smooth channel and pipe, flat-plate layer, isotropic decay, uniform shear without rotation, round wake; SPEC section 9).
**I recommend D, the class-limit report, after one cheap test, T-ID.** If a version must be frozen now, only **B1** is close, and it teaches little.

| | Option | Can be frozen? | Response to rotation |
|---|---|---|---|
| **A** | stress-only law, constants from the list | only if T-ID passes | exact terms, but its strength hangs on constants the list hardly sets |
| **B1** | version 1 + fully rough walls | nearly: prediction and gate owed | none |
| **B2** | version 1 + another mechanism | no: killed, or not ours | - |
| **C** | eddy directions, changed scrambling | no: its size can't be set | exact, plus the new term |
| **D** | stop, class-limit report | not a version | - |
| **E** | stress equations on version 1's length | no: a wall function for every stress | as A |

## A. Stress-only law, constants fitted on the list
**A published model (LRR or SSG form) with reset constants; it must be called that.**
1. *Rests on:* the pressure term depends only on the stress, the mean gradient and ε. *Must survive:* S-A-PAIR; T1 and T2 of the [map](what_a_rule_needs.md); P2's line 15a.
2. *Unknowns:* stresses, one scale, mean flow. *Constants:*
   - g1, g1\*, g3\*, g4, g5: steady shear gives **three** equations for five. Adding the log layer still leaves one direction weak ([singular-value ratio 0.017](../ideas/v2_route_a.md)). **Nothing on the list is known to fix it,** and it sets the response to rotation. The exact symmetries would fix it, but that form failed.
   - Cε2: decay (published exponent). Cε1: uniform shear. σ_ε: log slope. Wall constants: channel and pipe, weakly. g3 = 0.8 is exact.
   - **Nothing on the list fixes** the heat-flux constant or the blocking at a free surface.
3. *Form:* channel, pipe, annulus, moving walls, rotation, swirl, curvature. *With an added assumption:* open channel, supersonic. *Not written:* free shear, sink flow. *Cannot run:* rough walls.
4. *Ruled out:* the linear form with exact symmetries ([judge](../judge/v2_route_a.md), [screen](screen_route_a.md)); elliptic blending as built ([P2 audit](../judge/v2_p2_audit.md)), so A has **no wall frame** now. The class is open: at one Reynolds number, constants alone remove most of the unstable-wall error ([audit](../judge/v2_rotation_response_audit.md)).
   **Taking SSG's constants for that reason is a choice made off the list, which SPEC forbids.** Cubic forms, published: one loses its energy at zero absolute vorticity, two fail in the pipe at Re 20000 ([prior art](../prior_art_reports/nonlinear_pressure_strain_before.md)).
5. *Decisive test:* T-ID, below.
6. *Novelty:* N0. Ours: one frozen set for all flows, fitted without rotation.
7. *Build:* a wall frame and its derivation, a fit, solver parts for four families, a second code, gate.

### T-ID: can shear without rotation fix the response to rotation?
*Withdrawn 2026-12-23: NO GO. The 1.5-times rule returns "dead" even for made-up data from an exactly right law, and both measures miss a trade of g1 against g1\*. See [v2_tid.md](v2_tid.md).*
The steady state leaves a gap; the *approach* to it may close it.
- **Do:** integrate the stress equations with measured ε/k along the three Rogers & Moin runs, isotropic at S t = 0. Fit the five constants to all b_ij there, and to the steady states of the other papers. Each paper has weight one; the scatter is that between papers or runs. Keep **every** set with misfit up to 1.5 times the smallest.
- **Compute by algebra for each kept set:** the lower end of the rotation window (R = 2Ω/S), and the share of the pipe's source cancelled at N = 1.
- **Reading, fixed now:**

  | Kept sets | Means |
  |---|---|
  | best misfit above 2 per degree of freedom | the form can't follow plain shear: **A dead** |
  | lower ends differ by more than 0.2, **or** shares by more than 0.10 | the list can't fix rotation: **A dead as a law of ours** |
  | both narrower, best set fails P1's line L2 or L3 | fixed, and wrong: **A dead** |
  | both narrower, L2 and L3 pass | A may be derived in full, wall frame first |

- *Limits:* all these data were seen. Only one paper holds the approach, at low Reynolds number. 0.2, 0.10, 1.5 and 2 are chosen. Published LRR and SSG run beside. My odds that both spreads are narrow: 20%.

## B1. Version 1's length law + fully rough walls (D90, revision 2)
1. *Rests on:* a rough wall only shifts the velocity, and the zero plane is the log law's origin. *Must survive:* S-ROUGH-B, which broke "every surface follows sand" in the transitional range.
2. *Constants:* version 1's six (with its calibration rows) and 8.5, **imported: the list can't fix it,** SPEC allows it by name.
3. *Form:* all that version 1 has, unchanged, plus fully rough walls, now calibration rows. *Cannot run:* transitional roughness. Rotating rows run without any response.
4. *Judged:* [sound with limits](../judge/D90r1_derivation.md); never a full pass; data can't tell it from revision 1.
5. *Test:* the owed prediction, two codes. **No source is known that could refute it.**
6. *Novelty:* none claimed. Ours: its place in the length law.
7. *Build:* text corrections, prediction, gate, one wall condition.

## B2. Version 1 + another mechanism: none can be frozen
| Mechanism | Why not |
|---|---|
| local rotation factor | killed at r_c/H ≤ 10, blind to the pipe's swirl; its transported version killed too ([register](versions.md)). Constants from the literature, not the list |
| exchange between walls | as energy diffusion the standard models have it ([judge](../judge/v2_supply.md)); as memory of the stress it needs A or E |
| low-Reynolds damping | two forms closed; no factor of at most 1 gives the measured length ([audit](../judge/v2_low_re_audit.md)) |
| rolls | no source for them found ([gate](../judge/v2_rolls_gate.md)) |

## C. Eddy directions, changed scrambling term
*Coordinator, 2026-12-23, after [P1's audit](../judge/v2_p1_audit.md):* **closed as stated here.** Scrambling by mean rotation moves the contraction away from the data at every strength tried; "one rate can't mend both" is not a finding.

1. *Rests on:* mean rotation scrambles eddies' velocities even when stress and directions are aligned. *Must survive:* P1's L8 **and** L2.
2. *Constants:* P1's four, set by decay and plain shear. **The new term's size: nothing on the list can fix it.** Without rotation it vanishes or can't be told from the present term.
3. *Form:* homogeneous turbulence only. **No wall layer, so it can't run any wall row today.**
4. *Ruled out, by the author's report:* the published closure with either constant set. L8 asks for more scrambling, L2 for less loss; one rate can't mend both. The [rotation test](../judge/v2_rotation_response_audit.md) removed the channel's reason for directions; the pipe's is undecided.
5. *Test, on paper:* derive the term's form **and size** from pure rotation. Size left free: C is closed.
6. *Novelty:* the model is Kassinos & Reynolds'; the term not searched.
7. *Build:* that derivation, a wall layer over directions, a new solver, a second code. The largest.

## D. Stop, with a class-limit report
1. *Rests on:* what plain shear allows a stress-only law to do under rotation. *Must survive:* the [judge's](../judge/v2_class_limit.md) counter-examples.
2. *Constants:* none. 3. *Rows:* none, no score.
4. *May claim:* one sentence on homogeneous shear, for linear models with exact symmetries; not "no stress-only law can". Beside it, as negatives with their scope: P2, the rotation test and, once audited, P1.
5. *Test:* T-ID, which would add "the list can, or can't, fix rotation". Speziale, Younis & Berger 2000 must be read first.
6. *Novelty:* the window formula is known since 1989; eliminating the constants by plain shear was not found.
7. *Build:* writing, one small fit, one prior-art check. **It doesn't give up the goal; that is the owner's decision.**

## E. One more: stress equations on version 1's length
1. *Rests on:* geometry and stress set the length; the stresses obey their own equations. No scale equation, which is where P2's length went wrong. *Must survive:* the killed transported factor of B2, its shortest form.
2. *Constants:* A's five with the same gap; transport strength, weakly set by the channel's core; **a wall function for each stress,** which is a function fitted, not a constant.
3. *Form:* as A. The rule for which wall owns a point stays, so stress near zero stays a weak spot.
4. *Ruled out:* nothing directly; all of A's limits. 5. *Test:* T-ID; if A dies, so does E.
6. *Novelty:* old idea (from memory). Ours: this length. 7. *Build:* as A, wall functions instead of a scale equation.

## Recommendation
**D, with T-ID first.** T-ID is small, stays on the list and settles A and E together. If it closes them, it is the strongest part of the report; if it passes, A becomes the first option with an honest prediction for rotation. B1 joins whichever version comes next: alone, every row outside the fully rough ones would repeat version 1's number.

**The strongest argument against:** the loop learns from scored versions, and D scores nothing. Three packages have ended without one. A frozen A, even with a weakly set constant, would show on every row what stress equations of ours do.
*Reply:* SSG/LRR-ω is a frozen stress-only law and is already [scored on the wall rows](rsm_column/README.md). A second one, whose response to rotation is fitting noise, would mostly teach us about the noise. **If the judge finds that too weak, B1 is the honest version to freeze.**
