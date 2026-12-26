JUDGE REPORT  mode=DERIVATION  item=no_border.md (896bbaa7) with fast-sum answer.md (85d5814a)  (Philiberta)

# VERDICT: UNSOUND as written, because of one section; the central theorem is sound
- **(0), (1), (2), M on the cut space: SOUND.** No fault found.
- **Survivors continuous in A, also at singular R: SOUND** (proof below; the pages give none).
- **"The weakest motions by hand", answer point 4, "When does case two arise?": UNSOUND.** A row marked E is false for the equation's own S.
- **"The equation": SOUND WITH LIMITS.** The same equation for R > 0 only.

## Findings
1. **[decides] "Fed by others: M e fades like sqrt(r)" needs S invertible.** M S M <= R gives only S M e = 0. In the steady equation S = E R E^H (later E A K K^H A^H E^H): singular whenever R is, though S_ee > 0. Check 3 of the program drew S at random with full rank, which the equation never has at r = 0. Mine, R = diag(1, r), S = E R E^H, S_ee = 0.49 in both:

   | E | size of M e at r = 1e-4, 1e-6, 1e-8 |
   |---|---|
   | [1.5 0; .7 .9] | 0.668, 0.667, 0.667: **doesn't fade** |
   | [.9 0; .7 .9] | 0.036, 0.0038, 0.0004: fades |

   In small age steps (feeding motion grows at 0.5, feeds at 1, e loses at 1) the bare memory of e at age 2 is about 0.32 for r = 1e-4 and 1e-6 alike, at three step sizes. So "leaving e out is then right" holds for the survivors, not for the bare memory.
2. **[decides] "If the partners' gain feeds a motion at all, it is of the first kind" doesn't follow.** S is what is left of the averages at birth; the gain F acts on R and isn't in S. The proposed test (S_ee/r of order one) misses the first line above, where S_ee/r = 5e7.
3. **[decides] "One jump is left, no single value at r = 0" is misplaced.** With S tied to R by a regular E, three random paths to a singular R gave, at distances 1e-2, 1e-3, 1e-4: **one** empty motion, memories apart by 0.053, 0.006, 0.001 (one limit, not zero); **two** empty motions, apart by 0.69, 0.80, 0.81 (no common limit), survivors by 0.11, 0.011, 0.0011. *At* singular R form 1c doesn't settle M: the least sum isn't attained, or many M give it. So it is undefined there; "a jump of its own" is the wrong word. The border's "no memory" is one added choice, and can be off by order one for fed motions too.
4. **[limits] "Error like sqrt(r/S_ee)"** is wrong even for full-rank S. What counts is e's part of S not shared with others, 1/(S^-1)_ee. S = [2.25 x; x .5]: M_ee/sqrt(r) = 1.41, 1.71, 4.24, 10.0 for x = 0, .6, 1, 1.05, as that formula says; 1/sqrt(S_ee) stays 1.41.
5. **[limits] "No negative average can occur" belongs to the way of writing.** A A^H >= 0 for any A. That the equation keeps R from emptying isn't shown; a search that went negative before may now stall at r -> 0.
6. **[limits] "The same equation" holds for R > 0.** It isn't the present program's either: there a birth is the projector on motions above the border, here it is 1.
7. [minor] "Smooth in A" contradicts "Kinks stay": continuous, not smooth.
8. [minor] "Down to about 1e-30": there r is known to one digit at best (reasoned, not run).
9. [minor] E hermitian removes *all* free directions for R > 0, not most: E R + R E = 0 gives E = 0.
10. [minor] (balance) A = 0 can have false solutions at any singular A, not only at a zero column.
11. [minor] The display leaves out the mean-flow equation, though U is an unknown.

## Answers
**1. Claim (0): right.** No exchange is needed. With Z = A^H M^-1 A >= A^H A and 2Re<AK,B> <= |M^1/2 B|² + |M^-1/2 AK|², every allowed M and K obey tr SM + tr RM^-1 >= tr R + tr S - |B - AK|². At the least M (R > 0) the slope condition is R - MSM = L >= 0, L(1 - M) = 0; K = A^-1 M B is then a contraction and both sides are equal. The authors' exchange is valid too.
 A not square: K = A^+ M B; K isn't unique, survivors are. S singular, ties: no change. R singular: "least" must read "greatest lower bound"; the values agree and M B tends to the nearest point.
 *Numbers,* own barrier solver for M and own projection for K: 24 complex cases, sizes 3 to 6, A up to 4x7, rank of S from 1 to full, 1 to 6 cut. Gap at most 2e-14; M B against the nearest point at most 4e-8 of B.
**2. Continuity: proved for survivors, singular R included.** With d = |A - A'|, the sets {AK}, {A'K} lie within d of each other, so |T - T'| <= d + 2 sqrt(d |B - T| + d²). It carries over from age to age. Only this square-root bound is proved (largest ratio in a random search: 5). For M and M G: continuity for R > 0, no bound on speed; nothing at singular R.
**3. |K| <= 1: right for one birth and the present. For several births it says nothing.** Steady state, cap at two ages, three times together, mild random shear: the joint matrix is below zero in 143 of 200 cases of size 2 (lowest -0.10) and 194 of 200 of size 3 (-0.17), each time scaled to 1. Never for size 1.
**4. Same equation:** for invertible A, yes. A^-1 (balance) A^-H = 0 exactly when the balance is zero, its size doesn't depend on the frame, every R > 0 has an A: nothing false, nothing lost. Solutions with singular R are outside this form; whether any exist is open.
**5. Marks.** Earned: (0), (1), (2), M on the cut space; (3) for one made-up S. **Not earned:** first table row (E, C). Second row: right where e shares nothing. "Same equation" E: R > 0 only. The G and ? marks are honest.
 *Known mathematics, from memory, unchecked:* (1) Douglas' lemma; two times: Schur complement test; (2) polar form, orthogonal Procrustes, optimal transport between Gaussians, geometric mean of S^-1 and R; (0) Bures-Wasserstein projection onto {X <= R}, or Procrustes with a contraction; continuity: standard for convex sets. The page names only the polar formula; the earlier ruling already says the map isn't new.

## 6. MAY BE SAID
 - "For R > 0 the survivors are the point A K, |K| <= 1, nearest to what linear motion and fading left. Exact; known mathematics, applied here."
 - "They are continuous in A, also where motions are empty."
 - "For R > 0 the steady equation can be written in A with no border and no new number."
 - "The cap keeps each birth, taken alone, possible together with the present."
## MAY NOT BE SAID
 - That a fed motion's bare memory fades to zero, or that leaving it out is harmless; that only unfed motions are a problem, or that S_ee/r finds them.
 - That the equation is settled at singular R; that form 1c itself prevents negative averages, or makes all times possible together.
 - That the square root stopped the search, that Newton will succeed, or that a steady state exists.

## Conditions before a program's answers count
 1. Every cap certified in each motion's own size: 1 - K K^H >= 0, (Z - A^H A)(1 - K K^H) = 0, and the gap of (0), all against the weakest r. An uncertified cap voids the answer.
 2. Agreement with the present cap on M B **and M G** where both are certified, with S = E R E^H and later ages among the cases.
 3. Frame test: A -> A U, a turned basis and fewer digits leave R, U and the balance unchanged within a line fixed beforehand.
 4. Smallest r/r_max printed per block; a state drifting to r -> 0 is "not settled there", never converged.
 5. Balance read in each motion's own size and in energy, mean flow included.
 6. Differences from the border program read knowing finding 6.

NOT CHECKED: any flow or state; real blocks of 29; fading and partner sum beyond reading; the limit of small age steps in general; whether condition 1 can be met; literature. Both authors' programs, rerun directly from exported copies (not through verify_logs.py), reproduce their logs identically. Mine: ph.py, t1.py to t5.py, beside this report. Repository unchanged.
