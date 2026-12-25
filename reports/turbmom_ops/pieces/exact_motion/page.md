# Piece 2: exact motion, and averages that stay possible (Celeste)

**Status.** Route 1 as first fixed FAILED (test 2); its "never negative" argument below is wrong.

> **Form 1b, judge: derivation and box test each SOUND WITH LIMITS** (`judge/exact_motion_form_1b_derivation.md` on the coordinator's branch).
> - *May be said:* "Form 1b holds every pair correlation at or below one with a map that never amplifies, conserves energy exactly, ignores uniform carrying and leaves steady round turbulence unchanged." / "In a small box with fixed wave vectors, no viscosity and 20 time units (one case 60), averages
> stayed non-negative in all 21 cases at step 0.05; three went negative at step 0.1, and not at 0.025 over 5 units." / "It rests on two choices: which survivors are allowed, and the least-moving map to them. The share, 15 to 30% with stretching and turning together, belongs to these choices."
> - *May not be said:* that averages are guaranteed; that "least moved in energy" is its one assumption or defines it; that linear motion stays exact where the cap acts; that all marks held (energy and size failed); that it is derived, a mere safeguard, or ready to join.

> **Form 1c, judge (own program written first): derivation, box test and shear numbers SOUND WITH LIMITS; UNSOUND as support for 1c through the energy parts** (`judge/exact_motion_form_1c_derivation.md`, coordinator's branch).
> - *May be said:* "Form 1c is the least change, in energy, that keeps survivors within present averages. For full-range survivors the map is unique and never raises total energy. It is a known Wasserstein projection." / "In one small sheared box averages stay non-negative to rounding, where the form without cap reaches -0.9. The
> energy parts are those of the form without cap." / "Form 1b's choice of survivors slows the hand-over from streaks; 1c's hardly does." / "In the box, dips below zero shrink with the step, irregularly."
> - *May not be said:* that averages are guaranteed; that 1c has one choice, or only removes; that linear motion stays exact where it acts; that 0.50/0.47 supports 1c or agrees with experiment; that 1b ends at 0.88; "a guard" without the definition of share; M1 as a clean pass; that the stirrers support the cap; anything on walls or rows.
> - *Corrected by the judge's runs:* the gap in uu between 1b and 1c was mostly timing (to S t 120: 0.55 and 0.53 at 1/20, 0.43 both at 1/100), and with 1c the state is steady late in the run.
> - *Left out by me though it stood in my log:* the cap **adds** to surviving vv: of what it takes, uu is 158 and 202%, vv -60 and -105%. M S M <= S doesn't hold direction by direction, only in total energy.
> - *One definition of share, from now on:* per wave, the sum over waves of |X with cap - X without| over that of |X without|. The numbers on this page are per triad slot and come out lower: 6 to 8% here is 9 to 14% per wave (judge, 1/20). The lines at 10 and 50% were fixed for the old one.

Tests were pushed before they were computed; results are at the end. Piece: [pieces.md](../../pieces.md).

## The problem in one sentence
Find an exchange X(R) that conserves energy triad by triad, moves the three-swirl correlation T exactly as main flow, turning, pressure and viscosity move swirls, lets it last as long as piece 1 says, and never makes an energy v^H R_k v negative.

## Is the conflict real? For the forms tried, yes; as a law, not shown
Notation: G_k(t,s) = what is left at t of the motion swirl k had at s; C_k(t,s) = G_k(t,s) R_k(s) its correlation with then; σ the Gaussian source; T(t) = ∫ds (G⊗G⊗G)(t,s) σ(R(s)).

**A. Present state only: impossible.** *Variables: R(t) alone, R(t) also put where R(s) belongs (item 3 of the [eighth form](../../ideas/v2_equation_8.md)).* Take swirl k with motion along a only, v across it, and partners whose push
points along a. Then source and drain along v vanish without main flow, and with linear motion L
 v^H X v = 2 (∫ s g(s) ds) (v·L a) D + O(L²), D = the drain's coefficient between v and a, g the common loss.
It is first order in L, so L or -L makes it negative. No loss of grip g helps, unless its first moment is zero. So exact motion to first order, positivity and R alone don't go together **in this class**.

**B. Correlation kept, fading blind to the emptying: impossible for a long memory, even without main flow.** N waves that exchange alike: dR_i/dt = Σ_j T_ij, dT_ij/dt = -h T_ij + a²(R_j - R_i). All energy in wave 1 at the start gives
 R_1 = 1/N + (1 - 1/N) q, q'' + h q' + N a² q = 0, lowest q = -exp(-π h/(2ω)), ω² = N a² - h²/4.
R_1 goes negative as soon as exp(-πh/2ω) > 1/(N-1). So h must be of the order of the rate of pushing, or larger. This is a scalar picture of the judge's case "energy in the largest waves, no main flow" (-1.7). **So the
trouble isn't shear. It is a correlation that lasts longer than the motion it is made of.**

**C. Independent random copies: safe and exact in L, but the memory isn't ours to choose.** *Class: each swirl obeys du_k/dt = L u_k - ∫η_k(t,s) u_k(s) ds + f_k, f Gaussian and independent of u's start, one common T for the three members.* Reading the drain off T
gives η_k(t,s) = Σ b b G_p C_q, and G_k must be the response to exactly this η_k. That is Kraichnan's direct-interaction theory, with nothing left to choose except couplings that change in time, and these can only shorten T. The drain counts all swirls, the big ones that only carry
included, so the memory is short. More hidden variables don't help as long as the model stays in this class. A structural argument, not a theorem; our archive has 2.6 to 5.6 times too fast.

**What A and B have in common.** The best guess of the motion now from the motion then can't have more energy than there is now. For any pair of times, exactly:
 **C_k(t,s) R_k(s)^-1 C_k(t,s)^H <= R_k(t), that is G_k(t,s) R_k(s) G_k(t,s)^H <= R_k(t).**
In words: *no correlation coefficient between now and then exceeds one.* Both forms break it. The assumption to drop is therefore: **"the loss of grip is set by pressure and viscosity alone, whatever the exchange takes from the swirl meanwhile".**

*Limit of "exactly":* it is exact for correlations at fixed places. Kaneda's G follows fluid particles; using the inequality for it with R at fixed places is an assumption.

## What broke in each earlier try
| Try | Assumption that broke |
|---|---|
| Eighth form, item 3 | the state then equals the state now (A) |
| Eighth form, correlation kept | fading doesn't know that the swirl is being emptied (B) |
| One moment in time | exact motion between two times can be squeezed into one operator |
| Random copies | a carried swirl forgets |
| "Nothing to give" | limited what is delivered, not the correlation |

## Known from outside (literature check by Ines; pages of the papers read in part, none in full)
- **The diagnosis is published in substance (N1).** [Bowman, Krommes & Ottaviani 1993](https://www.math.ualberta.ca/~bowman/publications/rmc1.pdf) trace negative energies in the classical closure with waves to the relation between C, G and R, and say that C = G R(s) gives no guarantee
 either. Not seen written there: the inequality above as the cause, or B (negative without waves or main flow).
- **Route 1 has a close published relative (N2, low confidence).** Their matrix form removes the growing part of the normalised damping, on the partners' correlations only. That, too, keeps the coefficients at or below one. So routes 1 and 2 are closer than first written here: they clip the
 *rate*, with the full drain as damping; route 1 clips the *finished coefficient*, in all three slots, only above one, with piece 1's fading.
- **What the literature doesn't give route 1.** Their guarantee needs all times jointly. Three times can have every pair allowed and still be impossible together. So "never negative" for route 1 rests only on the argument below and on the tests, not on anything published.
- Bowman & Krommes 1997: the test-field model can fail with waves too. What Kraichnan's 1972 version for mean shear and walls guarantees is not known here (abstract only). Repairing an impossible map by the nearest possible one is known for quantum systems
 ([D'Abbruzzo et al. 2023](https://arxiv.org/abs/2309.16320), abstract only).

## Known from our own archive (found after the first push; the first version of this page missed it)
- [DERIV_LRA_T](../../first_principles/DERIV_LRA_T.md) 9.21.2 already states the conflict as a trilemma: energy per triad, guaranteed averages, Kaneda's memory; pick two. It gives an argument, not a theorem. New here: A and B as explicit counterexamples, B without any main flow, and
 the common cause.
- **9.12 step 3 is a close relative of route 1**: a clip of the growing part of the memory's rate, measured with R. The judge called it unsound for its purpose (measuring another assumption): *it can delete transient growth, which is what the main flow does.* Route 1 limits the
 accumulated coefficient, not the rate, and lets R's own history in, so exact linear motion alone is never clipped. In a **steady** state the difference shrinks: every growth of G R G^H beyond R is removed there too. The objection therefore stands against route 1 in steady wall
 flow, until shown harmless.

## Routes (different physical claims)
1. **No coefficient above one** (this form made here; relative in the archive, see above). G follows exact motion and piece 1's fading. Where a correlation coefficient between now and then would pass one, it is held at one; nothing else changes. *A correlation can't outlive the motion it is made of.*
2. **The published cure,** with matrices: C = R^1/2 K R^1/2, K's damping = the full drain. Expected: guaranteed, but forgets by carrying.
3. **Carried together:** the same big swirl carries all three partners, so its effect on T cancels. Needs T on all triads as an unknown; expensive for all pieces.

### Route 1, all choices stated
- "Correlation coefficients" are the canonical ones: the singular values c_i of R(t)^-1/2 G R(s)^1/2. They don't depend on units or on the choice of components. Each c_i > 1 is replaced by 1. In formulas G -> M G,
 M = R^1/2 min(1, Y^-1/2) R^-1/2, Y = R^-1/2 G R(s) G^H R^-1/2, R = R(t).
- It acts for each swirl and each age separately, and stays done: what is lost isn't regained.
- All three slots of T, in source and drain alike, carry the same G. So **energy is conserved** triad by triad.
- **Unknowns:** R, and the memory G_k(t,s) over the ages. In a steady state: R and one memory curve per swirl, as piece 1 needs anyway. There the rule reads G(s) R G(s)^H <= R.
- **Counted choices:** (i) the inequality is used with piece 1's G; (ii) clipping, the smallest change, is taken instead of a smooth approach to one; (iii) only pairs of times are secured, not all times jointly. No number.

**On paper:**
- *No nonlinear part, or viscosity alone:* the coefficients are exactly one, nothing is clipped; exact linear motion for any L.
- *Uniform carrying:* a phase; the coefficients don't see it.
- *Round steady turbulence:* R constant and G <= 1, so never clipped. Piece 1's constant is untouched, and so is first-order response where the loss is ahead of the emptying.
- *Never negative, argument, not a proof:* as v^H R v -> 0, the inequality forces v^H G(t,s) -> 0 for every s at which R(s) had motion in all directions. Then every part of T along v vanishes, source and drain, and X_vv goes to zero like the
 square root of R_vv. The energy can touch zero, not cross; new correlation then starts from the source, which is >= 0 there. Gap: this square-root law allows no simple uniqueness argument.

## Weighed: two questions from other pieces (paper, unjudged)
**Flora: is "closure in R at one moment" the assumption that makes the conflict look real?** Half.
- For A, yes: there the present R stands where the earlier one belongs, and nothing in R says which it was.
- For B, no: the whole history of R is known there, and the averages still go negative. What breaks B is a fading that ignores the emptying.
- Flora's steady flow has an exact place in the inequality: it is the motion whose correlation with the past **is** one, for every age. A swirl that forgets lies below one. R and its history can't tell the two apart; the two-time correlation C(t,s) can. A closure that computes C from R and a common
 fading, route 1 included, makes a steady flow forget. To give the same answer in both ways of counting, C (or its lasting part) must be an unknown of its own. **Cost for the others:** one more function of age per swirl, also in steady states. Not taken up yet.

**Emeka: close the three-swirl correlation, not the force.** Route 1 does: the exchange is the exact coefficients times T. The clip M = R^1/2 (...) R^-1/2 acts on T's legs and returns only motions that R already holds, so it keeps no slip and no divergence at the wall (by hand, for R with full range;
between walls R^-1/2 is delicate and untested). Growth in uniform shear needs moving wave vectors: it joins test 3.

## What counts as solved, what as proof that it can't be
**Solved (paper level):** a rule with the demands of pieces.md, guaranteed non-negative, tested to a steady state with moving wave vectors and viscosity, and passed by a judge. **Can't be:** a counterexample or proof for *every* closure in R and G, not only the classes above.

## Tests, fixed now
**Test 1, the conflict** (`validation/turbmom_v2_exact_motion_conflict.py`). (1a) Three waves of the box, exact coefficients, R alone: v^H X v changes sign with L and is proportional to it within 2% at small L. (1b) The N-wave model by
time stepping agrees with the formula within 1e-3; negative for N = 10, h = 0.1 ω. (1c) The same model with route 1: lowest R_1 above -1e-6 for N = 3, 10, 100, h = 0 and 0.1 ω, or shrinking at least threefold with each halving of the step.

**Test 2, route 1 in the box** (`validation/turbmom_v2_exact_motion_box.py`): program of [nothing to give](../../ideas/v2_nothing_to_give.md) with its own fading, exact source, all ages, unit energy; steps 0.1 and 0.05.
Cases: round and one-component starts, each with stretching/turning 0.3/0, 1/0, 3/0, 0/1, 0/3, 0/10, 1/3, 3/3, 3/10; nearly all energy in the largest waves 0/0 and 1/3. 20 time units; round 1/3 also to 60.
- M1. Lowest eigenvalue over the mean energy per wave above -1e-3 at the finer step, and at least three times smaller than at the coarser one (or both above -1e-9). M2. Exchange energy zero within 1e-12.
- M3. Not empty: without the rule at least three cases go below -1e-2.
- M4. Share = size of the change the rule makes in the exchange, against a second memory with the same history of R but never clipped; averages over windows of 5 units. **Line: the largest window in every case below 10%**, and the two steps within 20%.
- *Prediction:* M1 to M3 hold; **M4 fails** with main flow, because the box's own fading is weak and big waves are emptied fast. If so, the rule isn't a guard that rarely acts. It is then a claim about memory itself, belongs to piece 1 as much as to this one, and is not called solved.

**Left out of test 2, openly:** moving wave vectors, viscosity, a steady state, walls, a wide range of sizes. They are test 3, if route 1 survives M1 and M2.

---
## Result of test 1

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_exact_motion_conflict.py`.

| Mark | Result |
|---|---|
| 1a. Present state alone goes negative at first order in L | holds. First tried at turning 0.002, where the two signs differ by 5%; the log is at 1e-4 (0.3%) |
| 1b. N waves alike: formula right, negative without main flow | holds: -0.80 for N = 10 without fading, -0.67 with h = 0.1 ω |
| 1c. Route 1 in that model | **FAILS as fixed.** N = 3 and 10 are clean; for N = 100 the lowest value goes -1e-3, -2e-4, -6e-5, -4e-6 (h = 0) and -7e-4, -2e-4, -3e-5, -1e-5 with the step: towards zero, but not threefold each time |

The fourth step was added after three were seen. Reading: the negative rest is an error of the time step, not of the rule, but the order of convergence is uneven, as the square-root law would suggest.

## Result of test 2: route 1 as fixed fails

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_exact_motion_box.py`. Lowest eigenvalue over the mean energy per wave, with the rule, at steps 0.1 and 0.05; share = largest 5-unit window at step 0.05.

| Cases | Without the rule (0.05) | With it (0.1; 0.05) | Share |
|---|---|---|---|
| all 12 with stretching alone or turning alone, round and one-component | positive | positive, **except** one-component 0/10 at step 0.1: -0.22 | 0.3 to 6.6% (0/10 at step 0.1: 37%) |
| largest waves 0/0 | -1.7 | positive | 9.2% |
| round 1/3 | -0.16 | -0.003; **-3.7** | 105% |
| round 3/3 | -7e-4 | -5e-4; -0.002 | 31% |
| round 3/10 | -0.024 | -0.003; -0.13 | 36% |
| one-component 1/3 | -0.16 | -0.011; -0.023 | 35% |
| one-component 3/3 | -0.014 | -2e-4; -0.005 | 76% |
| one-component 3/10 | -0.029 | -0.27; blows up | - |
| largest waves 1/3 | -0.17 | blows up; -0.58 | 48% |
| round 1/3 to 60 units | blows up | blows up at both steps | - |

- **M1 FAILS**, and mostly worse at the finer step, so it isn't a step error. In five cases the rule makes things worse than no rule at step 0.05. **M4 FAILS** as predicted. M3 holds. **M2 FAILS**: rerun by hand at step 0.1, the error is 1e-11 and 3e-11 for stretching 3 alone, 5e-12 for round 1/3, and 9e-4 in one-component 3/10, which later blows up. The triad sums are exact; I read this as rounding, where large parts of the memory cancel, but haven't shown it.
- It cures the case without main flow (B), and does little where nothing was wrong. It fails with stretching and turning together.

**What broke (rule 6).** The assumption that *limiting the correlation also limits the response*. G does two jobs: it carries what a swirl had (C = G R(s)), and it carries what the source gives. The inequality bounds only the first. Along a direction that is nearly
empty, M = R^1/2 (...) R^-1/2 is not a loss at all: its size reached 23 just when the first negative value appeared (round and one-component 1/3, step 0.1). So the clip itself amplified pushes. My sentence "clipping is the smallest change" was wrong in energy, and
"every part of T along v vanishes" holds for the output side of M, not for its input side.
This kills the form, not the inequality, which stays exact.

## Form 1b, fixed now, before it is computed
Same inequality, another way of meeting it. Allowed survivors S_c = R^1/2 min(1, Y) R^1/2, as before; S = G R(s) G^H the survivors. Among all maps with M S M^H = S_c take the one that **moves the swirls least in energy**. It is known and unique for full-range S:
 M = S^-1/2 (S^1/2 S_c S^1/2)^1/2 S^-1/2, Hermitian and >= 0.
- **It never amplifies.** S_c <= S gives S^1/2 S_c S^1/2 <= S², the square root keeps the order, so S^1/2 M S^1/2 <= S and M <= 1.
- **It empties both sides.** If S_c v = 0 then M v = 0, and M is Hermitian: nothing along v comes out of M and nothing along v goes in.
- No clipping means M = 1 exactly. Energy, uniform carrying, exact linear motion alone: as route 1. The energy inner product replaces the freedom from a choice of components; that is a choice, but the physical one.
- *Still open:* only pairs of times are secured. The response to pushes given *after* s is limited only through later ages.

**Test 2b** (`validation/turbmom_v2_exact_motion_least.py`): same program, cases, steps and marks M1 to M4. The cases are no longer blind: seven are known to be hard. The energy error is printed per case. M2 is read where the run stays finite.
*Prediction:* M <= 1 cures the amplification; I put 60% on M1 holding. M4 fails again with stretching and turning together.
**If M1 fails again, limiting pairs of times is not enough,** and I stop repairing this rule: the next route must secure all times jointly, or use more unknowns.

## Result of test 2b, first run: FAILS as fixed, and the program was at fault

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_exact_motion_least.py`.
- Round and one-component 1/3, where route 1 went to -3.7 and -0.02: **positive, 5e-6 and 4e-6, the same at both steps.** Share 20%.
- **Both steps invalid (-inf):** 3/0, 3/3 and 3/10, round and one-component, and round 1/3 to 60 units. At step 0.1 only: one-component 0/10, largest waves 1/3. So M1, M2 and M4 FAIL.
- **Cause, checked in 3/0 and 3/3:** the program computed M with S^-1/2. With energies in one wave apart by 1e4 to 1e6, M came out as large as 5e5, although M <= 1 is proven. So these runs didn't test the form.

## Test 2b again, arithmetic corrected (fixed before the full run; round 3/0 and 3/3 at step 0.1 already seen: lowest 4e-14 and -1.5e-18)
**The same map without any inverse.** For 2 x 2 matrices the solution of M S M = S_c is
 M = (det S_c/det S)^(1/4) Z/(det Z)^(1/2), Z = adj(S)/(det S)^(1/2) + S_c/(det S_c)^(1/2).
If rounding still makes M larger than one, it is divided by its size; how large it was is printed. Script `validation/turbmom_v2_exact_motion_least2.py`. Same cases, steps and marks. The energy error is also printed relative to the size of the
three-swirl correlation, since large parts of it can cancel in the exchange; mark M2 itself stays as it was.
The sentence "if M1 fails again, limiting pairs of times is not enough" now applies to this run.

## Result of test 2b, corrected run

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_exact_motion_least2.py`. Lowest eigenvalue over the mean energy per wave; the last two columns at step 0.05.

| Case (stretching/turning) | Without the rule | Form 1b, steps 0.1; 0.05 | Share, largest window |
|---|---|---|---|
| round 1/3 | -0.16 | 5e-6; 5e-6 | 20% |
| round 1/3 to 60 units | blows up | 4e-9; 3e-9 | 25% |
| round 3/3 | -7e-4 | -1e-18; -1e-18 | 16% |
| round 3/10 | -0.024 | 2e-18; 2e-18 | 30% |
| one-component 1/3 | -0.16 | 5e-6; 4e-6 | 21% |
| one-component 3/3 | -0.014 | -8e-19; -7e-19 | 16% |
| one-component 3/10 | -0.029 | **-0.005**; 2e-19 | 30% |
| largest waves 1/3 | -0.17 | **-8e-4**; 2e-8 | 22% |
| largest waves 0/0 | -1.7 | 2e-8; 2e-8 | 9% |
| one-component 0/10 | 2e-4 | **-0.28**; 2e-4 | 3% (28% at step 0.1) |
| round and one-component 3/0 | 1e-14 to 2e-14 | positive | 10%, 11% |
| the other nine, stretching or turning alone | positive | positive | 0.3 to 6% |

- **M1 holds** as fixed, in all 21 cases. Three cases still go negative at step 0.1 and not at 0.05: there the coarse step is too coarse, and only one step says so. It is no proof.
- **M2 FAILS**: errors up to 1e-3 at step 0.05 (3/0) and 6e-3 at 0.1 (0/10). Cause: M was computed separately for a wave and its mirror image, which must be exact partners, and near an empty state rounding tears them apart. Four cases rerun by hand at step 0.1 with one M per pair
 (3/0 both starts, 3/3, 0/10): error below 1e-15, lowest values and shares as in the table. The mark stays failed for this run.
- M3 holds. **M4 FAILS, as predicted:** 15 to 30% wherever stretching and turning act together, up to 11% for stretching 3 alone, below 10% elsewhere. The two steps agree except in the three cases above.

**What this says.** In this box, limiting the correlation and the response together was enough at step 0.05; limiting the correlation alone was not. *Corrected after the ruling:* linear motion is exact only where the cap doesn't act; where it acts it removes growth that the main flow gives. And the cap acts from birth on, along every direction from which the exchange takes energy.
**What it costs.** Under strong main flow the rule sets a good part of the memory. It is then no guard on piece 1's memory, but a claim about it: *a swirl from which the exchange takes energy forgets faster than pressure and viscosity say.* (Corrected: in a steady sheared flow that is every direction that lives on production, not only one that is being emptied.) By this page's own words that isn't "solved".
**What isn't shown.** A guarantee: the argument covers pairs of times only. Moving wave vectors, viscosity, a steady state, walls, many sizes. That "least moved in energy" is what fluid does: it is a choice. None of the cases was blind: test 2 had failed in eight, in a ninth at the coarse step, and relatives of all had been run.

**Next, test 3:** uniform shear with moving wave vectors and viscosity. Does the equation grow, and does the share stay finite as the box gets larger? To be fixed here before it is computed.

---
## What the equation is as the step goes to zero (by hand, unjudged; asked for by Ada)
Fix a birth time s and write S(t) = G(t,s) R(s) G(t,s)^H. Without the cap, dG/dt = (L - h) G and dS/dt = D, D = (L - h) S + S (L - h)^H. The demand is S <= R at every t.
- *Contact.* A coefficient is one where S f = R f for some f, with f^H R f = 1. Nearby, the largest eigenvalue of R^-1/2 S R^-1/2 changes at the rate **y = f^H (D - dR/dt) f**: how much faster the survivors grow than the average they belong to.
- *One short step dt.* Off contact, or with y <= 0, the map does nothing. With y > 0 it takes off S - S_c = dt y g g^H + O(dt²), g = R f. Put M = 1 - dt m into M S M = S_c. This gives, at first order,
 **m S + S m = max(y, 0) g g^H,  dG/dt = (L - h - m) G,  only while a coefficient is one.**
 For full-range S this has exactly one Hermitian solution, m >= 0. With several contacts at once, max(y, 0) becomes the positive part of the matrix f_i^H (D - dR/dt) f_j. At birth S = R, every direction is in contact, and the same formula holds.
- *So how often M is applied doesn't enter.* Two half steps and one full step differ by O(dt²), a whole run by O(dt), as long as no direction runs empty. The equation has no step in it: **the memory loses extra grip at just the rate that keeps the survivors within what is there.**
- *In words for a steady flow:* dR/dt = 0, and the cap acts only while a coefficient sits at one and main flow would lift the survivors faster than the fading lowers them.
- **Where this argument stops.** (i) Where a direction empties, y, and with it m = y/2 along that direction, grows without bound (corrected after the ruling). The equation is then singular, and I have no proof that its solution exists beyond that moment or is the only one. (ii) The right side jumps at contact; that solutions exist for such equations is a known theory
 (motion held inside a moving set), not checked here for the coupled system. (iii) dR/dt contains the exchange made by the same memories, but at a given moment it follows from R and G alone, so nothing has to be solved in a loop.

*The three cases where step 0.1 went negative* are 0/10, 3/10 and largest waves 1/3. My guess: with turning 10 a step of 0.1 is one full radian, so the step doesn't follow the turning. A guess has to be tested:

**Test 2c, fixed now** (`validation/turbmom_v2_exact_motion_step.py`; one M per mirror pair):
- *c1.* One memory with a given smooth R(t) and L, the motion between caps exact, the cap applied at steps 0.04, 0.02, ... The error against a much finer one halves with the step (ratio 1.7 to 2.3), for an R that stays full and for one whose smaller energy dips to 1e-4 of the larger.
- *c2.* The three cases to 5 time units at steps 0.05 and 0.025: lowest eigenvalue above -1e-9 at both, share within 20% of each other. If one goes negative at 0.025, "three coarse-step cases" was wrong and I say so.
- *Prediction:* c1 holds, less surely near empty. c2 holds.

## Test 3: form 1b in the alive test. Marks fixed now; NOT to be run before Ada's word
Emeka's program (`src/turbmom/v2_alive.py`, 408b2530), under a judge's check now. My class: `src/turbmom/v2_capped.py`, the eighth form (`Kept`) with the cap, one map per mirror pair, on the two directions across each wave. Emeka's marks B1 to B3, U3 and U4 of [alive_test.md](../wall/alive_test.md) (on `claude/piece-wall`) apply unchanged.
- **First run, one case:** net 2.5, start energy 0.1, viscosity 1/100, step 0.05, memory 10, to S t = 40.
- **K1. Lowest eigenvalue above -1e-3 of the mean energy per wave** (Emeka's U3). The eighth form went to -0.6 to -1.4. If it fails, form 1b has no guarantee worth the name with moving wave vectors, and the page says so at the top.
- **K2. The word** (alive, dead, undecided) by B1, and -uv/k between 0.20 and 0.40 if alive.
- **K3. The share** (as in test 2, windows of 5 in S t) **may be anything; it is reported, not a mark on life.** But: *below 10%* the memory is that of the eighth form and the cap is a guard. *10 to 50%*: the result is one of both together. *Above 50%*: whatever comes out is a result of the cap, not of pressure fading, and may be told
 only so.
- K4. Energy of the exchange zero within 1e-12; half the step changes the averages over S t 30 to 40 by less than 10% (run only after the first case is in).
- **Prediction:** K1 holds. Alive, 60%. -uv/k 0.2 to 0.3. Share 15 to 40% over S t 20 to 40, since production works against the fading there all the time.
- *Checks before that run* (`validation/turbmom_v2_exact_motion_capped.py`): with the cap never reached the class gives the eighth form's numbers exactly; energy zero 1e-12; M <= 1 and M S M^H <= R within 1e-9; mirror waves get conjugate maps, exactly; net put back moves S with its wave; Emeka's P3 (energy gained from a streak at short time, 2%).
- Progress is saved after every S t = 2 and a restart is shown bit-identical.

## Result of test 2c: the cap has no step in it, where I could test it
Unjudged, screen-grade. Script and log: `validation/turbmom_v2_exact_motion_step.py`.

| Mark | Result |
|---|---|
| c1. Error halves with the step | **holds**: ratios 1.96 to 2.06, for an R that stays full and for one whose smaller energy dips to 1e-4 of the larger |
| c2. The three coarse-step cases, to 5 time units | **holds**: non-negative at 0.05 and 0.025; shares 3.0 and 3.1% (0/10), 12.7 and 12.8% (3/10), 22.3 and 22.1% (largest waves 1/3) |

- With one map per mirror pair the energy error is below 1e-15 in all three. That repairs the cause of the failed mark M2; the full list of test 2b was not run again with it.
- So the negative values at step 0.1 came from the step. That turning by a full radian per step is the reason fits 0/10 and 3/10; it doesn't explain largest waves 1/3.
- Not covered: a direction that empties completely, and the coupled system beyond 5 time units at the finest step.

## Ready for test 3, not run
Class and run: `src/turbmom/v2_capped.py`. Checks: `validation/turbmom_v2_exact_motion_capped.py`, **all hold.**
- *Three faults found by these checks, all mine, corrected before the log:* a product of two tiny numbers underflowed when a swirl has motion in one direction only, and cost a third of the gain from a streak; my energy check let shear act while the wave vectors stood still;
 and with moving wave vectors the base program lets a small part along the wave vector into T, at second order in the step, which makes energy. The cap now also keeps each leg across its wave vector. So with moving waves it isn't the eighth form to the last digit even where nothing is held.
- **Time:** 0.37 s per step (net 2.5: 150 waves, 856 triads, 200 ages), 800 steps: **about 5 minutes** for the first case, on four cores, share included. Saved after every S t = 2.
- Nothing of the test's outcome has been computed or looked at; the timing printed times only.

## Before test 3 is run (pushed before any number)
- **Program:** Emeka's version cc55f47f, with the fading summed over every stirrer in the box (`every`), as the form is written. The first case is otherwise as fixed above.
- **From the ruling on that program:** at viscosity 1/100 most of the energy is lost when the net is put back, so the level of k and the shares there belong to the box; and "alive" doesn't tell memories apart. So test 3 can stop form 1b, not confirm it.
- **Second case, fixed now:** viscosity 1/20, start energy 1, all else as the first. *Marks:* K1 to K4 as they stand, the same word rule B1, -uv/k between 0.20 and 0.40 if alive. How much of the loss is put-back is printed; above a third, the level of k isn't quoted.
  *Prediction:* K1 holds; alive 50%; share again 15 to 40%.
- The run without exchange, which B1 needs, goes with each.
- Script: `validation/turbmom_v2_exact_motion_alive.py`. Progress is saved by default.

## Form 1c: one choice instead of two (by hand, unjudged; pushed before any number)
The judge found that form 1b first fixes which survivors are allowed and only then takes the least-moving map to them. The other reading was built by the judge as a check, with shares seen for four cases (2.9, 9, 18 and 9%). **I take it up because it needs one choice fewer, not for its share.**

**In one sentence.** *What survives of a swirl's earlier motion is changed as little as possible in energy, so that no more of it is left than there is motion now.*

**The map** (*known mathematics, found after this was written:* Alfonsi & Jourdain 2025, arXiv 2506.23981; comparison in [walls.md](walls.md), section 2)**.** S = survivors, R = averages now. Moving S by M costs the energy tr (1 - M) S (1 - M)^H. Least cost with M S M^H <= R. With a multiplier Λ >= 0 for the demand:
 M = (1 + Λ)^-1, Λ (R - M S M) = 0, or as one problem **M minimises tr(S M) + tr(R M^-1) over 0 < M <= 1.** It is convex, so there is one least value; for full-range R or S there is one M.
- **M <= 1 and M = M^H >= 0 come out,** they aren't put in. No amplification, and what is cut is cut on both sides.
- **Any matrix size.** Let F be an orthonormal basis of the directions that are cut, S_F = F^H S F, R_F = F^H R F. Then
 **M = 1 - F (1 - T) F^H, T S_F T = R_F, T <= 1, T = S_F^-1/2 (S_F^1/2 R_F S_F^1/2)^1/2 S_F^-1/2.**
 For *one* direction f: M = 1 - (1 - t) f f^H, t² = (f.R f)/(f.S f): the amplitude along f is brought down to the one that is there. Which directions: the ones where this moves the most energy. For 2 x 2 that is one root for t; for larger matrices F has no closed form that I know, and the convex problem has to be solved. *So
 between walls there is a definition and a formula given F, not yet a fast program.* For comparison, form 1b for any size, without an inverse of S: with S_c = B B^H, M = B (B^H S B)^-1/2 B^H.
- **An empty direction, R f = 0.** Then M f = 0, whatever S is. If S f isn't zero the problem gives that by itself. If S f = 0 too, the problem leaves M f open; then the exact statement decides: every three-swirl correlation with a motion that isn't there is zero, so M f = 0. *Nothing survived along f but there is motion now* (S f = 0, R f not):
 I wrote M f = f; **that is wrong in general** (judge's counterexample): it holds only if f isn't tied to a cut direction. When f runs empty, |M f| falls as the root of the energy left. What isn't settled: S and R along f going to zero together with S <= R. Then M f = f up to the end and jumps.
- **Without a step.** One contact, S f = R f, f a unit vector, y = f.(D - dR/dt) f/(f.R f): m = (y/2) f f^H, in place of form 1b's m S + S m. At birth S = R and all directions are in contact: m is the least positive one, tr(m R m) smallest, with m R + R m >= D - dR/dt.
- *Kept from 1b, same proofs:* energy (one M per wave on every leg, conjugate for the mirror wave), uniform carrying, linear motion alone untouched, steady round turbulence untouched. *Kept limits:* pairs of times only; linear motion isn't exact where it acts; it acts from birth on.
- **Choices left** (corrected after the ruling: also what M does off the survivors when S is singular, where the least change leaves it open and tr(S M) + tr(R M^-1) picks one; that each age and wave is capped alone; that correlation and response get the same M)**:** energy as the measure of change; and, as before, that the inequality is used with Kaneda's G.

**Test 4a, the map** (`validation/turbmom_v2_exact_motion_joint.py`, class in `src/turbmom/v2_joint.py`): a1 the conditions above, 1e-8, on states with energies spread over 10 and 10^6; a2 never more energy moved than in form 1b; a3 the any-size formula against a general solver, sizes 2, 3, 6, 1e-5; a4 the root law near empty;
a5 the equation without a step, the miss halves with the step.
**Test 4b, the box:** all 21 cases of test 2b at steps 0.1 and 0.05, marks M1 (lowest eigenvalue), M2 (energy, 1e-12) and M3 as they stand, one map per mirror pair, M1 read at step 0.05 where test 2c showed the coarse step to be at fault (one-component 0/10 and 3/10, largest waves 1/3). The share is reported beside form 1b's; **it is no mark and no reason.**
**Test 4c, the alive test:** the two cases of test 3, marks K1 to K4 as they stand.
*Prediction:* 4a holds; M1, M2 and M3 hold, shares below form 1b's with strong turning; in 4c K1 holds and the word is the same as form 1b's.

## Result of test 3: form 1b in uniform shear
Unjudged, screen-grade, one code, one coarse net (|k| <= 2.5), one step (0.05). Script and log: `validation/turbmom_v2_exact_motion_alive.py`. Averages over S t 30 to 40.

| | Viscosity 1/100, start 0.1 | Viscosity 1/20, start 1 |
|---|---|---|
| K1. Lowest eigenvalue over mean energy | **holds**, -1e-15 | **holds**, -6e-16 |
| K2. Word by B1 | **alive** | **alive** |
| -uv/k (0.20 to 0.40) | 0.257 | 0.241 |
| uu, vv, ww (0.52, 0.19, 0.29 measured) | 0.67, 0.16, 0.17 | **0.88, 0.07, 0.05** |
| K3. Share of the cap, windows of 5 in S t | 9, 36, 50, 54, 41, 34, 34, 28% | 11, 36, 53, 59, 61, 57, 51, 42% |
| k, S t 0 to 36 | 0.10 to 4.1, **still growing** | 1 to 7.5, **still growing** |
| Loss by put-back after S t = 20 | 51%: level of k not to be quoted | 6% |
| K4. Energy error of the exchange | 3e-16 | 4e-16; half step **not run** |

- **The averages stay possible with moving wave vectors and viscosity,** where the eighth form without the cap went to -0.6 to -1.4 (Emeka, viscosity 1/100, fading summed over fewer stirrers). That is what this test could decide.
- **My prediction of the share was wrong:** I said 15 to 40% over S t 20 to 40. The first case has 28 to 41%, the second 42 to 61%. By K3's own words the first is a result of cap and pressure fading together; **the second, above 50% in three of the four windows from S t 20 on, may be told only as a result of the cap.**
- **Too much of the energy is in the streaks,** far too much at 1/20. The mark was only on -uv/k, so no mark fails by it, but a flow with uu 0.88 isn't sheared turbulence as measured. Whether the form, the cap or the small net does it isn't separated.
- "Alive" doesn't tell memories apart (ruling on that program). Nothing is steady; nothing about walls.

## Who keeps the energy in uu, the cap or the eighth form? By hand first, pushed before any number
**Argument.** The cap acts along the direction f where main flow lifts the survivors faster than the average there grows, y = f.(D - dR/dt) f > 0. In shear that is, mostly, the streamwise one: production feeds uu alone. There it shortens the memory by m = (y/2) f f^H, on every leg of T that lies along f.
What the exchange takes *out of* uu is a product of T with just such a leg. So at given averages **the cap weakens the hand-over from uu to v and w.** Less is drained, uu rises, and that goes on until production is balanced again, or not at all in 40 units. So I expect *the cap*, not the eighth form's exact motion, to hold the energy in uu.
*Where this can be wrong:* the source into v and w has streamwise legs too, and loses with them; the exchange without cap may itself be poor at handing over; and "without cap" can only be read at the averages of the capped flow, since the eighth form alone has none worth reading.

**Reading, fixed now.** At the same averages, the exchange into uu, vv, ww with the cap and from the twin memory that was never capped; and what the cap takes from the survivors, tr of (S - M S M) over the ages. Each for streaks (no variation along the stream) and other waves, and for |k| up to 1.5 and above. Averages over S t 20 to 40; for form 1b, whose run
kept no such record, only its last saved state (S t = 40).
- **D1.** The capped exchange takes less out of uu than the uncapped, by more than 10%: *the cap*. Within 10%: *the eighth form*. More: my argument is wrong.
- **D2.** More than half of what the cap takes is uu.
- **D3.** Streaks lose a larger part of what the cap takes than their part of the energy.
- **D4.** Form 1c, which moves less, ends with a smaller part of uu than form 1b in both cases.
*Prediction:* D1 the cap, D2 yes, D3 yes with less confidence, D4 yes with less confidence.

**Test 4c, completed:** marks K1 to K3 as fixed. K4, half step: from the state saved at S t = 20, on to S t = 24 at steps 0.05 and 0.025, stored ages filled in between by straight lines; energy, -uv and share, averaged over the stretch, within 10% of each other.

**First reading, form 1b at its last saved state, S t = 40** (one instant, computed by hand from the saved state with `look` in `src/turbmom/v2_joint.py`; no log yet; form 1c's run will carry the full record):

| | Viscosity 1/100 | Viscosity 1/20 |
|---|---|---|
| Exchange into uu, vv, ww with the cap | -1.18, 0.76, 0.42 | -2.41, 1.70, 0.71 |
| The same averages, memory never capped | -1.76, 1.02, 0.74 | -3.98, 2.78, 1.19 |
| D1. Taken out of uu, change by the cap | **-33%** | **-39%** |
| D2. Part of what the cap takes that is uu | 88% | 93% |
| D3. Large streaks: part of what the cap takes; part of the energy | 98%; 37% | 99%; 63% |

**So by D1 it is the cap, as argued:** it sits on the large streaks, in their streamwise motion, and slows the hand-over to v and w by a third or more. *Not shown:* that a flow without this brake would settle at measured parts; the uncapped exchange has no possible averages of its own.
This is a mark against the rule as physics: in real shear flow streaks do hand their energy on.

## Test 5: form 1c on given steady stirrers. Prediction pushed before the number
Emeka's setting ([which_memory.md](../wall/which_memory.md), cc55f47f): six steady stirrers, weak waves around them, no shear. Exact gains, known to me: 0.7445 at a t = 3 and 1.907 at 6 (Eleonora's examination, coordinator's branch). The eighth form without the cap, also known: 0.728 and 1.677, a thin pass.
- **Mark, unchanged: within 15% of exact at both times.** Between 15 and 25% undecided, above that it fails, as for the other forms if their page says no other; the numbers are printed either way. Nothing in form 1c is changed because of the outcome.
- **By hand:** the weak waves start round with equal energy and the stirrers' gradients feed them. Viscosity lowers survivors and averages alike, fading lowers the survivors alone, and the feeding raises the averages. So S <= R holds by itself nearly everywhere.
- **Prediction:** the cap hardly acts, share below 1%, and the gains equal the eighth form's within 0.01: 0.73 and 1.68, a pass at both times. **If so, the pass is the eighth form's and says nothing for or against the cap.**

**Result** (unjudged, screen-grade; `validation/turbmom_v2_exact_motion_stirrers.py`, seconds). The coordinator's marks are the ones above: 15%, and fail beyond 25%.

| | a t = 3 | a t = 6 | Cap |
|---|---|---|---|
| Exact | 0.7445 | 1.907 | |
| Eighth form, my run | 0.728 (-2.2%) | 1.677 (-12.1%) | none |
| Form 1c | 0.728 (-2.2%) | 1.677 (-12.1%) | share 0.14% at most |

**Form 1c passes, and the prediction holds: the pass is the eighth form's.** The cap changes the gains by 0.0004. So it does no harm where swirls are fed by others, and this test can't say anything about it where it does act, on streaks in shear. The limits of the pass are those of the eighth form: two other choices of the test would have made it undecided.

## Result of test 4b: form 1c in the box
Test 4a holds in all five marks (`validation/turbmom_v2_exact_motion_joint.py`). The box, unjudged, screen-grade: `validation/turbmom_v2_exact_motion_joint_box.py`; steps 0.1 and 0.05.

| Case | Without | Form 1c, 0.1; 0.05 | Share at 0.05: 1c | 1b |
|---|---|---|---|---|
| round 1/3 (to 60 units) | -0.16 (blows up) | 6e-6; 6e-6 (7e-8; 5e-8) | 19% (21%) | 20% (25%) |
| round 3/3 | -7e-4 | -1e-16; -1e-16 | 3% | 16% |
| round 3/10 | -0.024 | 2e-18; 2e-18 | 8% | 30% |
| one-component 1/3 | -0.16 | 5e-6; 5e-6 | 21% | 21% |
| one-component 3/3 | -0.014 | -1e-16; -1e-16 | 4% | 16% |
| one-component 3/10 | -0.029 | **-0.023; -9e-9** | 8% | 30% |
| largest waves 1/3 | -0.17 | **blows up; -3e-4** | 13% | 22% |
| largest waves 0/0 | -1.7 | 2e-8; 2e-8 | 9% | 9% |
| one-component 0/10 | 2e-4 | **-0.22**; 2e-4 | 2% | 3% |
| the other nine | positive | positive | up to 6% | up to 6% |
| 3/0, round and one-component | 1e-14 to 2e-14 | positive | 4%, 5% | 10%, 11% |

- **M2 holds in all 21 cases** (2e-15 at most), for the first time in the full list. M3 holds.
- **M1: two readings, and I don't choose.** As written on this page (above -1e-3 at the finer step and at least three times smaller than at the coarser) it **holds**. By the line in my program, -1e-9 at step 0.05, it **FAILS** in two cases. Form 1b stayed above that line in all 21. So with form 1c the same step is not fine enough in two hard cases, or something remains.
- Shares are smaller with stretching and turning at 3 and above, nearly the same at 1/3. That is no reason for the form, as said.

**Finer step, fixed now, before it is computed:** those two cases to 5 time units at steps 0.05 and 0.025. *An error of the step* if the lowest value at 0.025 is above -1e-9 or at least three times smaller than at 0.05; else the form itself lets averages go negative there, and it falls behind form 1b. Prediction: the step.

**Outcome of the finer step** (`validation/turbmom_v2_exact_motion_joint_step.py`; the other runs named here were done by hand, no log):
- **Largest waves 1/3: "not the step", by the reading fixed above.** Lowest -3.0e-4 at step 0.05, -1.3e-4 at 0.025: 2.3 times smaller, not three. **So by my own words form 1c falls behind form 1b here,** which stays at +2e-8 at 0.05 and 0.025 (and at 0.0125 to 0.5 time units).
- *One-component 3/10:* never below zero within these 5 units at either step. The dip of -9e-9 came later in the 20-unit run, so this check says nothing about it; the words "an error of the step" in the log are empty.
- At step 0.0125 the first dip comes earlier, before 0.5 time units, and is smaller (-1.3e-5). The map isn't at fault: an independent, slower program of the same map gives the same -3.0e-4.
- *My first guess at the reason was wrong.* I thought form 1c leaves a response along the empty direction when the survivors lie in one direction. It is the other way round (`validation/turbmom_v2_exact_motion_empty.py`): form 1c leaves about 2 sqrt(r) there, form 1b up to 0.7. So **form 1b doesn't empty both sides when the survivors
 are nearly one-component**, and my sentence "it empties both sides" holds for it only when they aren't.
- *What is left:* the energy along a direction really reaches zero, and a finite step overshoots it by an amount that goes as the step squared at most and depends on where the step falls. **Test, said before it is run:** at step 0.0125 to 1.5 units the lowest value is above -4e-5. If it is near -1e-4, the form lets averages go negative and this is no error of the step.

**The finest step, run:** lowest -1.3e-5 at step 0.0125 to 1.5 units, above the -4e-5 said beforehand; so -3.0e-4, -1.3e-4, -1.3e-5 with the step. That fits an energy that touches zero and is overshot by the step. The mark that failed stays failed, and the energy does touch zero there: with form 1c the guarantee
is as thin as the argument for it. Form 1b stays at +2e-8 at all three steps.

## Result of test 4c: form 1c in uniform shear
Unjudged, screen-grade, one code, one coarse net (|k| <= 2.5). Script and log: `validation/turbmom_v2_exact_motion_joint_alive.py`. Averages over S t 30 to 40 unless said.

| | 1/100, start 0.1: 1c | 1b | 1/20, start 1: 1c | 1b |
|---|---|---|---|---|
| K1. Lowest eigenvalue | **holds**, -1e-15 | -1e-15 | **holds**, -7e-16 | -6e-16 |
| K2. Word; -uv/k | **alive**; 0.256 | alive; 0.257 | **alive**; 0.288 | alive; 0.241 |
| uu, vv, ww (0.52, 0.19, 0.29 measured) | **0.50, 0.24, 0.26** | 0.67, 0.16, 0.17 | **0.47, 0.26, 0.26** | 0.88, 0.07, 0.05 |
| K3. Share of the cap, S t 20 to 40 | **6 to 12%** | 28 to 41% | **6 to 8%** | 42 to 61% |
| K4. Energy error; half step over S t 20 to 24 | 2e-16; 0.3% | 3e-16; not run | 4e-16; 0.2% | 4e-16; not run |
| D1. What the exchange takes out of uu, change by the cap | **-3%** | -33% (one instant) | **-4%** | -39% (one instant) |
| D3. Large streaks: part of what the cap takes; of the energy | 81%; 30% | 98%; 37% | 86%; 36% | 99%; 63% |

- **All of K1, K2 and K4 hold, D2, D3 and D4 too.** By D1's own words the split of the energy is now that of the eighth form's exchange, not of the cap.
- *(Judge: the energy parts are the same without any cap, .48 .26 .26, so they don't support 1c.)* **The brake on the streaks was form 1b's choice of survivors, not the inequality.** Both forms hold the same inequality; the one that changes the survivors least hardly slows the hand-over.
- By K3 the memory is mostly that of the eighth form: the cap is close to a guard after S t = 20 (6 to 12%), and does 12 to 17% before, S t 5 to 20 in the first case.
- *What this isn't.* The measured parts were known before; they were no mark, and vv is above the measured one. Energy isn't steady: k goes 4.9 to 2.9 over the last stretch at 1/20 and still grows at 1/100, where putting the net back takes 56% of the loss (15% at 1/20). "Alive" doesn't tell memories apart. One net, one speed of shear, no walls.
- **Where 1c is worse than 1b:** the hard box case above, and no fast program between walls yet.
