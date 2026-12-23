JUDGE REPORT  mode=GATE  item=b1d/version2_options.md (page, T-ID, calibration list)  commit=b463d52d

**VERDICTS**
- **A, the page:** mostly correct. "No option is worth building as new physics today" is **argued, not shown**.
- **B, T-ID: NO GO as written.** Its "A dead" outcome is close to built in, and its main limitation is false.
- **C, calibration list: ALLOWED WITH CONDITIONS.** Rotating shear only; no strain, contraction, decay or curved shear with rotation.

One-sentence reason: with made-up data from a law of T-ID's own class, the kept-set rule returns "A dead" even when that law is exactly right and the errors are only about 0.3 of the between-paper scatter.

## A. THE PAGE

**1. decides. "Only one paper holds the approach" is false.**
- `data/agard_ar345_homogeneous/HOM24/velocity.dat` (Sarkar 1995) starts at S t = 0 with b = 0 and gives k, ε, b and S k/ε at every unit of S t to 12. It is already one of the seven sources, but T-ID would use only its end state.
- Also held:
  - HOM25 from isotropy, at very high shear number;
  - Brethouwer's R = 0 runs, with slow and rapid terms split;
  - HOM20, a laboratory transverse shear, S t 0 to 2.25, with an anisotropic start.

**2. limits. The headline is argued.**
- A and E are undecided by the page's own table; they hang on T-ID and on odds of 20%.
- C rests on P1's report, whose audit is still running.
- What is supported: "none can be frozen today as new physics".

**3. limits. "A has no wall frame now" is too strong.** Only elliptic blending *as built in P2* failed. SSG/LRR-ω runs on an ω equation without elliptic blending, and the repository has a solver for it and has scored it. A or E on that frame is not discussed.

**4. limits. "Rotation is the blocker" is not what the map says.** The map (answer 6) calls supply across the layer the largest single ingredient that has a form. It decides 15 rows and is needed in up to 37 more. The page covers it in one table line. SPEC asks a version to repair one broken assumption, not to cover rotation.

**5. limits. Options missing:**
- stress equations on the published ω frame;
- a declared rotating calibration flow. `ideas/v2_next.md` had already asked this on 2026-12-22;
- a published cubic model as a named yardstick.

**6. limits. The reply to the counter-argument is one-sided.** SSG's constants were partly tuned to rotating shear. A set fitted without rotation would show how much of that response was fitted; `v2_next.md` called A "a fair control".

**7. minor.**
- "SSG form" with five constants drops SSG's quadratic slow term.
- "Two fail in the pipe at Re 20000" omits that this was with the wall treatment and dissipation model used there.
- "One rate can't mend both" (C) is the author's reading, not yet audited.

**By option**

| Option | Ruling |
|---|---|
| A | three equations for five constants, the ratio 0.017, and the ban on picking SSG for its rotation result: correct |
| B1 | correct; matches the D90 revision 2 report |
| B2 | correct as summaries of the reports I opened |
| C | correct that no size can be set from the list. Scope as in 7 |
| D | the claim is worded correctly. T-ID would not add "the list can't" (B2 below) |
| E | same gap as A: correct. "Dies with A": only for the same pressure term |

`turbmom_v2_class_limit` and `turbmom_v2_route_a` reproduce (verify_logs OK).

## B. T-ID

**1. decides. The kept-set rule decides the outcome, not the physics.** "1.5 times the smallest misfit" is not a confidence limit. The width grows with the square root of the misfit, so perfect data always pass and realistic data always fail.

*My check:* made-up data only. The start and times are like Rogers & Moin's, plus three steady papers. Errors are the between-paper scatter (0.026, 0.025, 0.010). My code returns the published windows and plain-shear state.

| Mean-square misfit per paper | Width of lower end (limit 0.2) | Width of share (limit 0.10) |
|---|---|---|
| 0.01 (linearised, three true laws) | 0.13 to 0.18 | 0.06 to 0.14 |
| 0.02 to 0.07 (random walk, 4 cases, one true law) | 0.21 to 0.39 | 0.14 to 0.37 |
| 0.5 to 0.9 (random walk, 4 cases, same law) | 0.55 to 1.15 | 1.3 to 1.8 |
| 1 (linearised, three true laws) | 1.3 to 1.8 | 0.55 to 1.4 |

- A pass needs errors of roughly a tenth of the scatter.
- An ordinary ±2σ rule with independent points gives 0.44 to 0.56 and 0.18 to 0.43 at misfit 1. That also fails, but by two to four times less.
- The weak direction is real: singular-value ratio about 0.01. Adding a second approach paper narrows the widths by only about a quarter.

**2. decides. A fail does not mean "the list can't fix rotation".** T-ID leaves out the log layer, channel and pipe, which are on the list. It also covers only a slow term linear in the stress.

**3. decides. The error is undefined, and the scatter between runs is not noise.**
- The three runs have the same start field and S k/ε (2.36). They differ in Reynolds number: k²/(νε) is 534, 134 and 33.
- Their b_11 separates steadily: 0.18, 0.21, 0.34 at S t 14.
- The scatter of b_12 falls to 0.002 at S t 6 and is zero at the start, so weights are arbitrary.
- "Per degree of freedom" has no meaning with one weight per paper and correlated times.

**4. decides. Both rotation measures miss the constant that matters most.**
- At fixed P/ε, neither the lower end nor the share changes when g1 is traded against g1\*. I checked this.
- The rotation audit found C1\* (that is, g1\*) alone moves the unstable-wall error by about 22 points, and that the share is "not the lever".
- In my cases g1\* ranged over 1.7 to 3.7 at the *small* misfits.
- For the mean plain shear, both measures follow one number, l. They are nearly one measure, not two.

**5. limits. Forks:**
- P/ε for the window (small effect: −1.06 to −1.04 over 1.28 to 1.84);
- bounds on the constants, g5 < 0 included;
- interpolation of ε/k between points 2 shear times apart, where b changes fastest;
- one fit for all runs, or one each;
- Cε1 and Cε2 for L2 and L3, which need the ε equation that T-ID does not fit.

**6. Measured ε/k is fair** for isolating the pressure term. It says nothing about the scale equation, and at these Reynolds numbers it lumps in uneven dissipation.

**7. limits. Row 3 is weak.** L2 is passed by linear theory. The published stress model fails L3 (0.73 at R = −3/2, limit 0.55). Only the best set is tested, although all kept sets count as equal.

**8. The limits 0.2 and 0.10** have no source and are not tied to any effect on a flow. The page admits they are chosen.

**Changes needed before it runs:**
1. Correct the data statement. Use HOM24's approach, and say why HOM20, HOM25 and Brethouwer R = 0 are in or out.
2. State one numeric error per component. Treat the Reynolds-number trend apart from scatter.
3. Replace 1.5 × minimum with a stated confidence rule that allows for correlated times. Show on made-up data, committed first, that it can both pass and fail.
4. Include the log layer, or reword the reading to "uniform shear alone can't".
5. Add the upper end and a measure that responds to g1\* at fixed g1 + g1\* P/ε.
6. Fix P/ε, bounds, interpolation, optimiser, Cε1 and Cε2.
7. Apply L2 and L3 to all kept sets, or give them no verdict.
8. Limit "dead" to five constants, slow term linear in the stress, on this list. Name the quadratic term as untested.
9. Source the limits 0.2 and 0.10, or report the widths without a verdict.
10. Gate it again.

## C. THE CALIBRATION LIST

**1. Legitimate or rescue?**
- *Authority:* SPEC says "an addition needs the owner". AGENTS.md gives the coordinator that authority, with a judged and written reason. The 8.5 exception is the precedent.
- *For:* the gap was on paper before the later failures. `v2_next.md` asked the question at 16:31 on 2026-12-22 and route A listed both lists at 16:58, before S-A-PAIR (17:13), P2 and P1.
- *Against:* the decision itself would come after those failures, and all the data have been seen.
- **Legitimate if the reason is that constants are undetermined. A rescue if it reopens a closed form or sizes a term on the flow it failed.** Sizing option C's new term on HOM12 would be exactly that.
- *State with it:* the date; one version scored, 490 screens, P1 to P3 ended; all data seen; Brethouwer's README now says "nothing is fitted to it" and must be changed openly.

**2. What is lost**

| Item | With rotating shear only | If strain or contraction were added too |
|---|---|---|
| Map conditions 2 and 3; L2, L3 | lost: same runs | lost |
| Condition 7, L7 (HOM14) | kept | lost |
| Condition 8, L8 (HOM12) | kept | lost |

- Also lost: "rotation predicted from flows without rotation".
- The 27 rotation and curvature rows stay unfitted, but they become a *transfer* from homogeneous shear to walls. They were never blind.
- The transfer is longer for the pipe (axial rotation plus swirl shear) and for curvature.
- The sealed set tests nothing on rotation, so no unseen rotation test remains.

**3. Data**

| Data | Quality | Use |
|---|---|---|
| Brethouwer 2005: five rates, two runs each | one paper, read from figures, Re_λ 32 at the start, no stated uncertainty. S k/ε about 9 to 18, above most of our flows. ε for R = 0 and −1 (series B) only, otherwise a range | the only candidate, and weak |
| HOM14 | experiment, ε from the energy balance, no uncertainty | keep out as a test |
| HOM12 | the same; axisymmetric, so a stress-only law with fixed coefficients can't feel its rotation | keep out as a test |
| HOM27, curved shear | experiment, already used in our tests | keep out as a test |
| Decay with rotation | **none held** | can't be added |

Series A and B are not independent papers. Leaving out one Brethouwer rate is a check inside one source, not a test. S-ROT's screen-grade check found no fixed set of the published rapid term that fits all five rates, so the fit may simply fail.

**4. Narrowest acceptable wording for SPEC section 9**

> Second exception, from version 2 on (coordinator, under the owner's authority, [date]; decided after one scored version, [M] screens and packages P1 to P3, all data seen): a version that carries equations for the Reynolds stresses may declare one more calibration flow, homogeneous shear with spanwise rotation, from `data/rotating_homogeneous_shear_brethouwer2005` only. Its derivation must first show, by a judged test, that the list above leaves a named constant undetermined. The flow may set only constants that also act in shear without rotation; no term or constant that vanishes without rotation may be sized on it. Rates, components, times, errors and script are committed before the fit. Strain, contraction and decay with rotation, curved shear, and every rotating or curved channel or pipe stay excluded; HOM12, HOM14 and HOM27 are reported beside every such version as tests. For such a version, map conditions 2 and 3 are calibration results. Its rotating-channel, rotating-pipe and curved-channel rows are counted apart, labelled "rotation response calibrated on homogeneous shear", and are never called predictions from flows without rotation. This exception reopens no form closed before its date. Version 1 and the reference models are unaffected.

**5. Does C change whether T-ID comes first?** Yes.
- With C available, "the list can't fix rotation" no longer kills A. It only shows that C is needed. The "A dead" readings must then be rewritten.
- Order: decide and commit C first, conditional on the test; then run a repaired T-ID. Deciding C after seeing T-ID's result would look like a rescue.
- If a repaired T-ID finds the constants determined, C has no reason and must not be used.
- If C is refused, T-ID is worth only a reported width.

**WHAT MAY BE CLAIMED:** today no option can be frozen as new physics; plain shear leaves one weak direction in the five-constant linear form.

**WHAT MAY NOT BE CLAIMED:** that A is dead, that the list can't fix rotation, that only one paper holds the approach, or that the 27 rows would still be predictions from non-rotating flows under C.

**NOT CHECKED**
- T-ID was not run and no model was fitted to real data. I did print b from the three Rogers & Moin runs beside HOM24, to see the scatter.
- My check used one shear-number history per law, no log layer and no error in ε/k. The random walk covered one law only; I stopped it before the other two, and its widths are lower bounds.
- P1's result (not audited, as instructed); papers against the digitised data; S-ROUGH-B and P3 beyond their summaries; the odds.
- No injection/suction data, sealed file or such score rows were opened. My worktree and scripts are removed; nothing was committed.
