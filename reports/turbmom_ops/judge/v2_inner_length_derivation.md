JUDGE REPORT  mode=DERIVATION  item=v2_inner_length  commit=5e300882

VERDICT PER PART

| Part | Verdict |
|---|---|
| 1. Target | SOUND WITH LIMITS |
| 2. Derivation | Exact shift and ln(y)/y term: SOUND. Transport-mode numbers and the "set below y+ 60" attribution: UNSOUND as written |
| 3. D = 0.22 "follows" | UNSOUND |
| 4. Tests | B1: UNSOUND as "decisive". B2: SOUND WITH LIMITS. B3: UNSOUND as a derived prediction |
| 5. Use for version 2 | The page settles nothing that a fit needs. A fit with the miss declared is allowed, on the conditions in part 5 |

**One-sentence reason:** the shift algebra is right, but the only change said to follow contradicts the published model's own calibration, and on the page's own algebra it has the wrong first-order sign.

All three logs reproduce with `verify_logs.py`.

## FINDINGS

**1. decides (parts 2, 3). The "transport mode" in the log is rounding noise.**
- `turbmom_v2_inner_length_log.py` reports a real mode m = 3.142 (1.740 with D = 0.22) "scaled to eps/P = +1: l +0.47, k +0.55 ...".
- I recomputed its null vector. k, ω, S and uv are zero to rounding, and ε/P − 1 is 3e-16 (2e-15 with 0.22). The script divides by that number.
- The mode only redistributes uu, vv and ww. It carries no energy imbalance.
- The modes that do carry ε/P are complex:

| D | Real mode (no ε/P) | Modes carrying ε/P | l per unit ε/P |
|---|---|---|---|
| 0.0675 | 3.142 | 3.125 ± 0.798i | 0.52 + 0.20i |
| 0.22 | 1.740 | 1.731 ± 0.442i | 0.29 + 0.25i |

- The page says "Complex modes were not searched" and calls the real one "the only other decaying real mode ... carries ε/P". The second half is false.
- The 5% and 19% survive by luck, because the decay rates are nearly equal. The printed l, k, ω and ε amplitudes do not.

**2. decides (part 3). In the model's own field, more diffusion acts the wrong way.**
- *Forced part, by hand from the k equation.* k = k0(1 − 2.42/y+) gives P/ε − 1 = +0.44/y+ with 0.0675 and +1.44/y+ with 0.22. Over y+ 60 to 100 that is +0.6% and **+1.8%**. The page's log prints both coefficients; the page does not mention them.
- *Replay of the published model at Re_τ 5186 (200 and 400 cells).*
  - k rises outward: 2.89, 3.08, 3.12 at y+ 30, 60, 100. In the simulation it falls: 5.60, 5.02, 4.78.
  - ε/P − 1 is negative at every height I read: −0.029, −0.012, −0.008 at y+ 30, 60, 100.
  - So the model's gradient flux carries energy toward the wall there.
- The support for 0.22 (+0.065 to +0.093 of ε) uses the simulated k and vv, which this model does not have.
- B3's +0.01 to +0.07 therefore follows from nothing on the page. The forced term has the opposite sign, and the free amplitude is unknown.

**3. decides (part 3). The change contradicts the frame's own calibration.**
- I opened NTRS 20160006056, p. 5. It says c2(LRR) and the generalised diffusion coefficient "have been re-calibrated for better agreement with the log-law velocity profile in a zero pressure gradient boundary layer".
- `baseline_rsm.md` lists that section as read. The page doesn't mention it.
- *0.22 is not argued from outside.* The value exists elsewhere, but it was chosen here from the channel budget at y+ 60 to 100. The page half says so. Its first source is untraced. By the prior-art report, LRR give 0.25 for this form, tuned on flows that include plane channels (I did not open LRR).
- *"One constant fewer"* is true only as a count of D values. The blending F1 stays for the other coefficients. c2 was tuned together with 0.0675, so it would have to be refitted. D must be labelled calibrated or chosen, never derived.
- *The "must stay true" table* leaves out what D does change: the additive constant, low-Reynolds-number friction and the boundary-layer log law.

**4. decides (part 2). "That distance is set below y+ 60" is not exact, and the page's own log term contradicts it.**
- A ln(y)/y term means that the displacement keeps growing through the window.
- I solved the ω equation alone (d'' − 2d/y² = −F/y³, checked numerically), with molecular diffusion acting only above a given height:

| Acting only above y+ | Rise of ω, mean over 60 to 100 |
|---|---|
| 30 | +5.4% |
| 40 | +4.2% |
| 60 | +2.5% |

- The momentum term offsets part of this. The net logarithmic growth from y+ 30 to 78 is 2.4 points; ω diffusion alone gives 4.0.
- So a sizeable part of a 7-point ε excess can be made inside or just below the window. "Not a fault of the equations at y+ 60 to 100 (exact for this class)" must be withdrawn.
- What is exact: the shift mode leaves P/ε unchanged. This does not show that the 7 points *are* the shift mode.

**5. limits (part 2). What I re-derived and confirm.**
- The shift is exact for equations without y at constant total stress, viscosity included, and P/ε is unchanged.
- A_ω = −2ω₀/(3σk) = −3.30 is right. So is the equality of 2νν_t U''² and νε'' in the log layer.
- *Sign:* negative above y₀. *Size at y+ 78:* not derived, since y₀ is free.
- *First order:* usable for sign and scaling at y+ 60 to 100. It is not good to better than 1 to 2 points, with a 15% deviation.
- *The Re_τ 5186 check does not discriminate.* The same fit gives −4.4 (net), −3.5 (plain 1/y) and −5.0 (ω diffusion alone), against −5.2 printed. "Checked" should become "not contradicted".

**6. limits (part 2). The split is an identity, and one comparison mixes references.**
- 9.6 / 7.0 / 0.5 is arithmetically right. It assigns no cause. Section 0 point 2, "split ... into about 10 of energy transport", must read "of P/ε".
- "−2.9% (simulation) and −10.4% (model)" compares the simulation with its value near y+ 200, and the model with its asymptote at infinite Reynolds number. With one window (200 to 519) for both:

| Dissipation length against own layer | Simulation | Model |
|---|---|---|
| (−uv)^1.5/(εy) | −3.4% | −7.4% |
| total-stress form | −0.1% | −3.4% |

- "A quarter to a third of the published set's" displacement must go.

**7. limits (part 1). The target follows rule 8 only in part.**
- *Part a is never stated.* No value or "none" is printed for any source.
- *Part c is computed, then dropped* ("only b is used"). SPEC section 5 takes the largest of a, b and c, and point 4 of the page's own rule promised the band with and without c.
  - With c: 3.3% at 5186, 17% for the El Khoury pipe, 10.6% for the open channel at 994.
  - Excluding c as ill-conditioned is reasonable, but it is an exception to be declared.
- *"All held sources" is not true.* Left out: the boundary-layer LES (Eitel-Amor), three of six Sillero profiles, Knoop PIV, Superpipe and Vallikivi. I computed all but Vallikivi:

| Source | Q1 |
|---|---|
| Eitel-Amor LES, Re_τ 957 to 2479 | 2.30 to 2.33 |
| Sillero, all six | 2.29 to 2.30 |
| Knoop PIV, coarse fit | 2.24 to 2.34 |
| Superpipe, coarse fits of 5 to 7 points | 2.10 to 2.46, mostly 2.23 to 2.39 |

  - The conclusion stands. The wording should be "all held DNS sources used; the others listed with their reason".
- *Pipe b of 4.5%* interpolates between Re_τ 496 and 1132, where Q1 bends strongly. The interpolation-error test that the SPEC demands is missing. The nearest value gives 3.8%.

**8. limits (part 1). The own-log-layer reference is not well defined at Re_τ 3000.**

| Flow, Re_τ | Q2 as the window changes |
|---|---|
| Pipe 3027 | −11.4 to −15.4% |
| Open channel 3009 | −8.9 to −11.0% |
| Channel 5186 | −9.1 to −10.8% |
| Pipe 12055 | −7.9 to −8.7% |

- At 3000 the window is y+ 200 to 300, where the slope is still rising. The pipe's −12.7, −10.6, −8.3 is a trend with Reynolds number, not scatter.
- Q2 is usable from about Re_τ 5000, and only against the same flow, Reynolds number and window. The −8 to −13% wide band mixes that trend into the spread.

**9. limits (part 1). Passing, closing and blindness.**
- *Closing:* usable. A candidate outside the wide Q1 band (2.29 to 2.46), or with Q2 at or above 0 at Re_τ 5000 and up, misses. The published model has Q1 about 2.76 and Q2 about +9%.
- *Passing:* not on the wide band. A plain log law with κ 0.4195 gives 2.38, inside it. A pass needs Q1 in the band of its own flow at Re_τ 1000, 2000 and 5186, **and** Q2 at 5186 inside the same-flow spread. Even then it is "consistent with", not "predicted".
- *Not blind.* The author says so for the line-15a table. The audit had also already printed the own-layer excess (7 to 13%). Q1 was declared primary, and Q2 became "the sturdy form" only after the numbers. The mechanical band is acceptable; the promotion must be disclosed. Neither quantity is a held-out test for this author.

**10. decides (part 4). B1 does not separate what the page says it separates.**
- Any small disturbance below y+ 30 must arrive as the shift mode. The other modes fall to 11% by y+ 60 and 2% by y+ 100. A pass is almost guaranteed by the algebra.
- It shows how an *imposed* disturbance travels, not where the model's *own* error is made. Finding 4 is compatible with a pass.
- The sink's shape and strength are not given, so two people would run different tests.
- "Diagnosis only" is **not** said. It must be, along with "this sink may never enter a version".

**11. limits (part 4). B2 and B3.**
- *B2* is the only test of the new content, the size of A.
  - It can return both answers: no viscous term gives 0, momentum alone −1.6, net +2.4, ω diffusion alone +4.0.
  - "Fails above 4" does not reject ω diffusion alone.
  - It says nothing about y₀ or the 7 points.
- *B3* can return both answers, but its range is not derived. The gaps are unassigned: 15a between −6 and −4%, or below −10%.

**12. limits (part 4). Rows and register.**
- *B1 and B3:* channel at Re_τ 5186, bulk Reynolds number about 122,500 in the open-channel convention. The nearest rows are 68,600 and 148,000 (17% away) and channel Re_τ 4179 (19%). Re_τ is imposed, so there is no friction search. Clear.
- *B2:* Re_c is about 3.4 million; the largest Couette row is 46,738. The plate-speed search starts at that size. Clear, also at Re_τ 30,000, if no start is continued up from low Reynolds number.
- *The guard is weaker than the page assumes.* `check_not_a_row` compares only the same flow name. If called for Couette flow with Re_τ it finds no shared input and passes silently. Call it with Re_c, and compare across flows by hand.
- *Register:* B1 and B3 are screens under SPEC section 9. **The choice of 0.22 from channel budgets is already one**, since reading a flow's data to choose a constant counts. The register at this commit stands at 566 with no line for it. B2 solves a published model only; log it as a diagnosis.

**13. minor.**
- The shift of a constant-stress model solution is used by Aupoix for roughness (prior-art report; I did not open the paper). Cite it.
- "Not held here" for the ε budget is right. The report names an open one at Re_τ 590. There y+ 100 is y/h 0.17, so constant stress would be a poor assumption.
- "If B1 fails, B3 loses its reason" does not follow. B3 concerns P/ε, which the shift does not touch.

## EXACT, ASSUMED, CALIBRATED
- **Exact:** the identity for l; the shift mode at constant stress; A_ω and A_uv at first order for given constants.
- **Assumed:** constant stress at finite Re_τ; first order; that the model's 7 points are the shift; that a closure evaluated on simulated fields tells what a solve will do.
- **Calibrated:** σ, α, β, c2 and D = 0.0675. D = 0.22 is chosen on these data.

## PART 4: WHICH TESTS, IN WHAT ORDER
1. **B2 first, if any.** Pass 1.7 to 3.1. Fail below 1.0 or above 3.5. Undecided between. The numerical error of the rise must be at most 0.2, stated separately.
2. **B1 optional, diagnosis only.** State the sink's formula and strength beforehand. Keep the page's limits and call the gaps undecided. A pass may claim only "a disturbance below y+ 30 reaches the window as a shift".
3. **B3 not on the present reasoning.** It could run only as a registered screen labelled "effect of D, sign not derived": useful if ε/P − 1 is above 0 at y+ 60 to 100, useless if not, with 15a reported and not judged.

None of the three has to run before version 2 proceeds.

## PART 5: WHAT THIS ALLOWS FOR VERSION 2
- **Constants may be fitted on this frame with the miss declared, if:**
  1. The coordinator openly replaces the recorded condition ("no constant is fitted before a derivation says where the missing length comes from"). This page does not meet it.
  2. T-ID is in.
  3. The published inner and outer D stay, or D is declared a calibrated constant and refitted together with c2.
  4. Q1 and Q2 are printed for the fitted set as a declared miss, and are not in the objective.
- **Time is better spent elsewhere.**
  - A shift changes the slope by a/(κy²). Integrated, that is a finite offset of the log law's additive constant; κ is untouched. Any fit to channel and pipe friction absorbs such an offset.
  - The mode is derived for constant stress without rotation. It says nothing about rotation, curvature or the pressure term, which version 2 is meant to repair.

## WHAT THE PAGE MAY CLAIM
- "In the held DNS above Re_τ 900 the slope at y+ 60 to 100 is 2.29 to 2.46. From Re_τ 3000 it is 8 to 13% below the profile's own layer with the stated window."
- "At constant stress a displaced log layer costs nothing in the energy budget, and molecular diffusion of ω forces a ln(y)/y shortening with coefficient −3.30."
- "The published inner diffusion constant, evaluated on simulated fields, gives about a third of the measured gain."

## WHAT IT MAY NOT CLAIM
- That any change follows for transport, that 0.22 is derived or independent, or that it would raise ε/P in a solve.
- That the dissipation part is made below y+ 60, or is shown to be the shift mode.
- That 10 points are caused by transport.
- That B1 is decisive.

## NOT CHECKED
- B1, B2 and B3 were not run, on purpose, to keep them blind.
- Second-order terms; the stress budget table beyond replay.
- Daly & Harlow, LRR, Cécora, Aupoix and Vreman & Kuerten were not opened.
- Vallikivi's profiles; the cause of the offset in Pirozzoli's data.
- A_uv was taken from the script; I confirmed by hand only its k and P/ε parts.
- *Exposure:* no injection/suction data, sealed file or scores file was opened. I printed the frozen row inputs without the injection/suction rows. The Kasagi files were not needed.
- *Housekeeping:* my worktree is removed; nothing was committed or pushed. My short scripts and the NASA paper remain in /tmp/claude-0/s/755704392552/scratchpad/judgeft5m.
