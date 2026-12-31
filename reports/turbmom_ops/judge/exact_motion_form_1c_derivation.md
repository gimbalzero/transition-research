JUDGE REPORT  mode=DERIVATION + AUDIT  item=form 1c, pieces/exact_motion/page.md  commit=f5dc9c02  (Ottmar)

VERDICTS
- **Derivation of form 1c: SOUND WITH LIMITS**
- **4a, map: SOUND**
- **4b, box: SOUND WITH LIMITS.** M1 as pushed HOLDS, weakly; the later "three times smaller" mark stays FAILED
- **4c, shear: SOUND WITH LIMITS for the numbers; UNSOUND as support for 1c through the energy parts:** with no cap at all the parts are the same
- **5, given stirrers: SOUND**, says nothing about the cap

## 1. Derivation
Right, by hand and on random states: with W = G R(s)^½ the rule takes the nearest W' with W'W'^H <= R, a convex set. So survivors are unique; 0 <= M <= 1; mirror waves get the conjugate map; uniform carrying drops out; energy is exact. The any-size formula is right *given F*; the page omits that F also needs T <= 1.
**Step to zero:** for a given, smoothly changing R(t) a unique limit exists for the survivors. For the coupled equation it is open, above all where R empties.

1. [limits] **Singular S:** the sentence leaves M open off S. The second formula, tr(SM) + tr(RM^-1), picks one: an extra choice.
2. [limits] **"S f = 0, R f not: M f = f" is wrong in general.** S = ee^T, R = diag(¼,1) turned by 0.3: M f = (-0.084, 0.985), not (0, 1).
3. [limits] **1c can raise survivors in one direction.** MSM <= S fails in 25 to 58% of random states. In shear the cap takes 202% from uu and **-105% from vv** (1/100: 158%, -60%): in the log, not on the page. In large streaks it adds 8% to surviving vv, which linear motion there can only lower.
4. [limits] S and R both vanishing along f: no limit. The page says so.
5. [limits] Non-negative averages: argued, not proven.

**Choices left:** the inequality used for Kaneda's G; energy of the change as measure; each age and wave alone, pairs of times only; the same M on correlation and response; applied at every moment; singular S; h_s uncapped, from present R.
**Assumption about nature:** a swirl's memory is cut exactly when, and only as far as, its survivors would exceed what is there now.

**Ada's yardstick (Alfonsi & Jourdain, formula as quoted): the same map,** with O = eigenvectors of M. Real sizes 2, 3, 6 agree to 2e-12; neither moves less. The Hermitian case follows with O unitary: Λ = O(D^-1 - 1)O* >= 0 and tr Λ(B - MAM) = 0, which suffices for the least value (checked, 1e-12). O must be one for which the bound holds. So the map isn't new.

## 2. My program (written before opening theirs)
Map against theirs: 4e-12 on 4500 real states; 2e-12 on complex ones. Shear, viscosity 1/20, start 1, net 2.5, S t 30 to 40 (24 s):

| | k | -uv/k | uu, vv, ww | lowest |
|---|---|---|---|---|
| 1c, log | 3.48 | 0.288 | .47 .26 .26 | -7e-16 |
| 1c, mine (half step) | 3.49 (3.52) | 0.289 (0.289) | .48 .26 .26 (same) | 0 |
| 1b, mine | 7.3 | 0.23 | .89 .06 .05 | 0 |
| **no cap, mine** | 3.16 | 0.30 | **.48 .26 .26** | **-0.90** |

Share over S t 20 to 40: mine 9 to 14%, log 6 to 8%. I compare the exchange per wave, they per triad slot. "Below 10%, a guard" depends on this unstated definition.

## 3. Shear
- **The change is real** in both programs; net 3 shows the same course.
- **But it is mostly timing.** 1c also piles up streaks (uu 0.82 at S t 16), then bursts at 28; 1b bursts at 43. Run on to S t 120:

| Late state | uu, vv, ww | k | Drain of uu, by cap |
|---|---|---|---|
| 1/20: 1c; 1b | .53 .24 .24; .55 .23 .22 | 2.78 steady; 4.7 to 5.0, still swinging | -5%; -21% |
| 1/100: 1c; 1b | .43 .26 .31; .43 .26 .31 | 4.52; 5.27, both steady | -3%; -7% |

 Late parts hardly tell 1b from 1c. At 1/100 put-back takes 78% of the loss. Within the page's 40 units nothing is steady, as it says.
- **"The brake came from 1b's choice" is fair.** Clean evidence: at nearly equal averages (1/20, S t 4 to 6) the cap cuts the drain of uu by 5% (1c) and 22% (1b). The page compares different states and one instant.
- **Selection: modest, not blind.** 1c was pushed (04:20) before 1b's shear parts (04:25), but with the variant's box shares in view. D4 came after 1b's parts. Nothing was adjusted.

## 4. Failures
Their program, largest waves 1/3, lowest value by step:

| .05 | .04 | .025 | .015 | .0125 | .006 | .004 | .0025 |
|---|---|---|---|---|---|---|---|
| -3e-4 | -3.9e-4 | -1.3e-4 | -1.5e-4 | -1.3e-5 | -4.5e-5 | -7e-6 | -1e-5 |

- **A step error, on this evidence:** no floor seen, one or two steps below zero each time. But the fall is irregular: the page's -4e-5 test would have failed at steps 0.015 and 0.006. "As the step squared at most" isn't supported (value over step² rises from 0.1 to 1.5). 1b shows none of this from 0.05 down.
- **-0.22** (one-component 0/10): below zero in 198 of 200 steps at 0.1, never at 0.05. **Blow-up** at 0.1 replayed: values are negative first; nothing brings the state back.
- One-component 3/10: one step, at t = 13.6. No finer run reaches it: open.
- **M1 HOLDS.** Test 4b reads these cases at step 0.05 alone, limit -1e-3. The -1e-9 line came with the result and isn't the mark. By the follow-up mark, 1c falls behind 1b there.

## 5. Missing
**Without walls:** all choices above written into the equation; what happens when R touches zero; one definition of share; a late state not ruled by put-back and net; decaying round turbulence; a test with a known answer in which the cap matters.
**Between walls, also:** a way to find F at full size; nearly empty R and S at the wall; that M keeps no slip and smoothness under refinement; convergence over many waves; any solved state of the eighth form.

## MAY BE CLAIMED
- "Form 1c is the least change, in energy, that keeps survivors within present averages. For full-range survivors the map is unique and never raises total energy. It is a known Wasserstein projection."
- "In one small sheared box averages stay non-negative to rounding, where the form without cap reaches -0.9. The energy parts are those of the form without cap."
- "Form 1b's choice of survivors slows the hand-over from streaks; 1c's hardly does."
- "In the box, dips below zero shrink with the step, irregularly."
## MAY NOT BE CLAIMED
- That averages are guaranteed; that 1c has one choice, or only removes; that linear motion stays exact where it acts.
- That 0.50/0.47 supports 1c or agrees with experiment; that 1b ends at 0.88; "a guard" without the definition of share.
- M1 as a clean pass; that the stirrers support the cap; anything on walls or rows.

NOT CHECKED: 21-case replay (three replayed); their shear run itself; 1/100 at half step; the paper beyond its abstract; sources of the measured parts. verify_logs.py not used (no clone); logs of joint, stirrers and empty reproduced identically from copies. Repository unchanged.

---
*Correction by the author, 2026-12-25 (small_box_part1.md): in section 3, at viscosity 1/100 put-back takes 64% of the loss, not 78%; the program booked half the viscous loss when printing that share. No verdict changes.*
