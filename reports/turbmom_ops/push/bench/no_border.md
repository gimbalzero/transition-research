# Form 1c's steady equation without the border's jump: on paper (Emmeline and Fitzwilliam, 26 December, third version)
> **Judge (Philiberta, `judge/push_no_border_derivation.md`, 1bcf3854, on 896bbaa7): the central theorem is SOUND, singular R included for the survivors; the second version as a whole UNSOUND, because of one section, "The weakest motions by hand" (Emmeline's).** This version is corrected by findings 1 to 11. What was wrong stands at the end, as corrected. Not judged again.

Nothing was solved for a flow. Algebra checked on random and made-up matrices: `validation/turbmom_v2_bench_factors.py/.log`, Fitzwilliam's `push/fast-sum/no_border/` (F), the judge's own programs. **E** exact, **C** checked in numbers, **G** guess, **?** open.

## The answer in five lines
1. For R > 0 the steady equation can be written in factors, R = A A^H, with **no border and no new number** (E).
2. For R > 0 **the survivors are the point A K, |K| <= 1, nearest to what linear motion and fading left** (E, F). Known mathematics, applied here.
3. The survivors are continuous in A, also where motions are empty (E, proof by the judge).
4. **The bare memory isn't.** For R > 0 it is continuous, with no bound on how fast it moves; at singular R form 1c doesn't settle it at all. Two motions emptying together have no common limit (judge: 0.7 to 0.8 apart, however near).
5. So the border isn't needed, but "no memory below it" can't simply be called its limit either. Whether Newton then succeeds is a guess.

## The cap in factors
B = what is left of A at some age before the cap; S = B B^H. The cap is the M with the least tr(S M) + tr(R M^-1) over 0 < M <= 1; it gives M S M <= R.
 - **(0) E, C. M B = A K is the point nearest to B among all A K with |K| <= 1.** *Why (the judge's way, no exchange of max and min):* with Z = A^H M^-1 A >= A^H A, every allowed M and K obey tr(S M) + tr(R M^-1) >= tr R + tr S - |B - A K|². At the least M put R - M S M = L >= 0 with L (1 - M) = 0; then K = A^-1 M B is a contraction and both sides are equal. At singular R "least" reads "greatest lower bound", and M B tends to the nearest point.
 - **(1) E, C.** M S M <= A A^H exactly when M B = A K with |K| <= 1.
 - **(2) E, C.** All cut: M B = A U, U the unitary factor of A^H B. Some cut: M is 1 except on the space of the cut motions, where this holds for the squeezed factors (F).
 - **What it means (E).** The averages at one birth, now, and between the two can belong together. **For one birth taken alone.** Several births together: the joint matrix goes below zero in most of the judge's made-up cases with two or three motions (143 and 194 of 200).
 - **Continuity (E, judge).** With d = |A - A'|: |T - T'| <= d + 2 sqrt(d |B - T| + d²), and so on from age to age. Continuous, not smooth: there is a kink where a size of K reaches 1.
 - **(3) C, for one made-up S of full rank.** Survivors' answer to a change of R grows like 1/sqrt(r), to a change of A it doesn't. That this stopped the direct search is not shown.

**Known mathematics, named from memory by the judge, literature not checked:** (1) Douglas' lemma, and the Schur complement for two times; (2) polar form, orthogonal Procrustes problem, optimal transport between Gaussians, geometric mean of S^-1 and R; (0) Bures-Wasserstein projection onto {X <= R}, or Procrustes with a contraction.

## Weak motions, corrected
**The equation's own S is E R E^H** (E: the linear step; at later ages E A K K^H A^H E^H). It is singular whenever R is. So from M S M <= R follows only S M e = 0 for an empty motion e, not M e = 0.
| S = E R E^H, R = diag(1, r), e fed equally in both | Size of M e at r = 1e-4, 1e-6, 1e-8 (C) |
|---|---|
| feeding motion grows by 1.5 in the step | 0.668, 0.667, 0.667: **doesn't fade** |
| feeding motion shrinks to 0.9 | 0.036, 0.0038, 0.0004: fades |

After 40 small age steps (strong motion grows at 0.5 and feeds, weak one loses at 1; age 2): the answer to a push on the weak motion is 0.32 at r = 1e-4 and 1e-6 alike, nearly all of it by then **in the strong motion**; without feeding or cap it would be 0.14, in the weak one. Its survivors do go to zero with r.
 - What decides is the part of S that e doesn't share with others, 1/(S^-1)_ee, not S_ee. No test by S_ee/r finds the motions that matter.
 - The border's "no memory" is one added choice, and can be off by order one, for fed motions too.

## The equation, for R > 0
Unknowns A (one matrix per wave and block) and U. T(tau) = G(tau) A, the survivors' factor.

    0 = L R + R L^H + Y + Y^H,   R = A A^H,   Y = int dtau [ F G^H + S A T^H ],   F from T_p A_p^H and T_q A_q^H
    nu U' - <uv> = -y

 - **E, for R > 0 only.** The same as (E1), (E2) of [bench.md](bench.md) with births whole. Not the present program's: there a birth is the projector on motions above the border. Solutions with singular R are outside this form; whether any exist is open.
 - **R >= 0 belongs to this way of writing, not to form 1c.** The equation isn't shown to keep R from emptying. A search that went negative before may now stall at r -> 0; that is then said, never "converged".
 - **The bare memory** G enters in F G^H and as the partner's answer G_p in S.
 - **Measure:** A^-1 (balance) A^-H, whose size doesn't depend on the frame, beside the balance in energy; the mean flow's beside both. Not (balance) A = 0: false solutions at any singular A.
 - **Unknown:** A -> (1 + E) A with E hermitian removes all free directions for R > 0.
 - **G.** In a real steady state a weak motion's gain over r is a loss rate, so this measure isn't stiff there.

## What a program must show before its answers count (the judge's conditions, in short; the wording there binds)
1. Every cap certified in each motion's own size: 1 - K K^H >= 0, (Z - A^H A)(1 - K K^H) = 0, and the gap of (0), against the weakest r. An uncertified cap voids the answer.
2. Agreement with the present cap on M B **and M G** where both are certified, S = E R E^H and later ages among the cases.
3. Frame test: A -> A U, a turned basis and fewer digits leave R, U and the balance unchanged within a line fixed beforehand.
4. Smallest r/r_max printed per block; drifting to r -> 0 is "not settled there".
5. Balance in each motion's own size and in energy, mean flow included.
6. Differences from the border program read knowing that births differ.

**Built (16:25 UTC): the balance and the frame test,** `src/turbmom/v2_bench_factors.py`, `validation/turbmom_v2_bench_factor_balance.py/.log`. Made-up states, Re_tau 60, 3 x 3 waves, 12 modes, weakest motion 1e-4, 1e-6 and 1e-9 of the largest, up to 5 motions cut; single evaluations, no solve. The cap is a stand-in, the present solver used in factors.
| Condition | Outcome |
|---|---|
| 2, balance against the present program (births whole, every motion above its border) | within 1e-6. *First run missed at 1.5e-6 for the weakest motion 1e-4: the stand-in stopped too loosely; its tolerance was tightened, the line not* |
| 3, A turned; basis turned; ten digits in place of sixteen | hold, in energy and in every motion's own size, for all three |
| 1, certificates | K above 1 by up to 1e-5 and slack 1e-4 at the weakest motion 1e-9: **not good enough;** waits for Fitzwilliam's solver |

*What this change of variables can't do (seen while building):* it leaves the spectrum that GMRES meets as it was, since both sides are only written in other units. So the many directions of check (i) won't go away by themselves. What may help is that (0) gives the cap's exact derivative by one small linear system a map, so the guide can hold every wave's own answer at little cost.

## Newton in factors, first trials on small cases (16:52 UTC). Trials: no line was fixed before them
`src/turbmom/v2_bench_factor_newton.py`, `tools/v2_bench_factor_trials.py`, `run_logs/factor_trials.log`. Every motion kept, no border, births whole. Cap: Fitzwilliam's `cap_block` only (191b6a00), an uncertified map ends that trial step and is counted; there was none. Behind the row guard, all clear. Nothing is said on memory below 1e-12.
**What is new:** the guide holds every wave's own derivative exactly, cap included: one small linear system a map, 0.07 s a block; against differences right to 1e-5 or better. A step changes A from the left, A -> exp(E) A, so weak motions follow when strong ones turn; the first trial of a step changes no motion by more than half (only the road).
| Case (weakest motion over the largest) | Start | Outcome |
|---|---|---|
| **C7's stirred state** (1e-6) | 10% off | **found: 9 steps, 57 evaluations, 37 s; within 6e-7 of the program with a border** |
| Made steady, 12 modes, up to 4 motions cut (1e-4) | 2% off | a steady state, balance 7e-10: 11 steps, 53 evaluations. **Not the one it was made from:** 7.5e-6 off in energy, about 6e-5 in <uv>. With steps from the right the known one was found. So this made-up case has two solutions close together |
| Made steady, 18 modes, up to 6 cut (1e-6) | every motion changed by up to 10% | "evaluations": after 15 steps 1.2e-5 off and still closing in |
| the same | 2% off, mean flow too | **"step"** after 4 steps, hardly moved |
| the same, weakest 1e-9 | 2% off, mean flow too | **"step"** after 5 steps |

1. **The linear solves are no longer the obstacle:** 1 to 8 directions everywhere, where 40 and 150 weren't enough before.
2. **The hard case is still not solved from 2% off,** so check (i) of the direct search would still miss. There a small change of the mean flow calls for changes of weak motions by several times their size. That may belong to the made-up stirring, which has nothing to do with the weak motions' energy (a guess); a hard state that isn't made up would tell.
3. **Two neighbouring solutions** mean: a "converged" needs its repeats, and "the same state" a fixed distance.
*Tried and dropped:* judging a step by the change still called for (Deuflhard's test). It made the 12-mode case stop. The four ways were compared on that case only, so choosing among them is no evidence.
**Not shown:** cost with 29 motions a block and 126 blocks. The guide's own matrices grow fast there (841 unknowns a block).

*Work:* Fitzwilliam the cap solver, Emmeline the balance and the frame test. Tonight only small made-up cases and C7; no wall search before a new gate (Ada). In double precision a motion's energy near 1e-30 of the largest would be known to one digit at best, so the useful floor lies higher.

## Said before, and wrong
| Version | Said | Correct |
|---|---|---|
| 1, 2 | A fed motion's memory fades like sqrt(r), and leaving it out is right | false for the equation's own S. **My check drew S at random with full rank, which the equation never has at r = 0** |
| 1, 2 | Only a motion that nobody feeds is a problem; S_ee/r finds it; "one jump of form 1c's own" | see above; at singular R form 1c leaves M open |
| 2 | Error of leaving a motion out: sqrt(r/S_ee) | 1/(S^-1)_ee counts |
| 1, 2 | "No negative average can occur", as a merit of the equation | of the way of writing |
| 1, 2 | "The same equation"; "smooth in A"; "down to 1e-30"; E hermitian removes "most" free directions; false solutions at a zero column | for R > 0; continuous; one digit there; all; at any singular A |
| 1 | No form for the case between; "unique, so continuous" | (0); the minimiser must also stay away from M = 0, as it does for R > 0 (F) |

First and second versions: 4b8b6d49, 896bbaa7.

**Not claimed:** that the square root stopped the search, that Newton will succeed, that a steady state exists, anything on a flow, anything new in mathematics.
