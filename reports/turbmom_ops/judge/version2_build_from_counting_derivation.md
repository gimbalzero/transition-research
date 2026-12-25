JUDGE REPORT  mode=DERIVATION  item=memory/build_from_counting.md  commit=8ba9d4f1

VERDICTS
- 1. Equations: SOUND WITH LIMITS. Factors right; complete only if the frame has no loss of its own. They need more than the demand.
- 2. Table: UNSOUND. Ways 1 and 2 fail: right. Way 3 "agrees": wrong for straining. Way 4 "meets both": wrong as described.
- 3. Open number: the lopsided term WEAKENS, by 1.27. All T terms of that order: 3.65, average R held.
- 4. "The ladder ends, by the demand": UNSOUND as worded; plausible under conditions.
- 5. Weak shear and wear: SOUND WITH LIMITS for straining; wrong for turning.
- 6. Count of what is free: UNSOUND (too short).

Overall: UNSOUND as written. The central equations survive.

FINDINGS (own programs a.py, b.py, here)

1. (limits) Equations. Rederived; the averages and the factor 1/2 are right. In a small random closure of this form, averaged exactly over a frozen Gaussian a, the error per unit slice goes to zero (0.0031, then 0.0008). Without the σ'' term it stays at 0.28.
   The demand fixes only the total rate of R. Also needed: rule 2, T as an unknown with T = E[T_a], no other loss, a slice given in advance.

2. (decides) Way 4 leaves out two leading terms.
   - The closure's trios with one slice member give direct work with R1 driven by l_a R alone. The demand needs the full R1, X[T1] included. Way 4 adds only "the two T terms". Omission leaves an error of 0.17 in the small closure. It vanishes for turning, not in general for straining.
   - W's loss h depends on R, so -E[h'(R1) T1] appears too, from like-sized lopsided stirrers. It is not x² smaller. Omission leaves 0.17. So W can't stay "as an addition" for free.

3. (decides) Way 3. W is zero for every even gradient, so an even main flow put through W's operator does nothing. Way 3 is then way 1, with the same straining mismatch.

4. Way 2 fails firmly for turning: a round R has no first-order answer to turning, by symmetry, so nothing offsets 2.39. For straining every T term weakens too. Way 1 fails for straining because the σ'' term isn't zero; W's own changes enter later in time and can't cancel it at first.

5. The number. Uniform constant gradient, round start, k^(-5/3), T = θσ, θ = 1/Σk^(2/3), R1 = t L_a R. Fall of the direction-summed hand-down, (t²/2) times:

| Term | straining | turning |
|---|---|---|
| Λ_a² T (shared wear) | 1.06 | 2.39 |
| R1 inside T1, then moved: 2Λ_a σ'(R1) | 1.32 | 0 |
| **(1/2) σ''(R1,R1)** | **1.27** | 0 |
| **Sum, average R held** | **3.65** | **2.39** |
| Second-order change of R itself | -1.36 | 0 |
| All, round start, R not held | 2.29 | 2.39 |

   - Grids 48 and 72 agree within 0.3%. Three other θ give 1.26 to 1.28 and 3.62 to 3.70.
   - The earlier 2.29 is reproduced. It contains the σ'' term, and also the energy the slice gives the small swirls, which strengthens the hand-down (-1.36 = -2C, <L²>R = C R, C = 0.6815 computed apart). The demand books that in the equation of R, so 2.29 isn't the total of the T terms.
   - Sign: at slope -11/3 the σ'' term weakens for every mix of the two possible shapes of R1.
   - Timing: 3.65 takes R as already strained for t. With T given and the gradient switched on then, only 1.06 appears at t²; the rest starts at t³. Under a constant gradient the signs hold for any timing, the sum doesn't.

6. (decides) Ladder. For finitely many groups with wide gaps, nesting ends at the largest. That is scale separation plus rule 2, not the demand. Conditions: small gradient times time, negligible back-reaction, Gaussian slice, history along the fluid's path, and the slice's lifetime known. The last fails: a slice is also worn by its own size, which the page leaves open. A continuous range has no gaps; there the ladder isn't ended.

7. (limits) Weak shear. For a steady slice outlasting the small swirls, R1 is the same closure's first-order answer to weak uniform strain, X[T1] and any change of memory included. The bench's C holds the memory fixed, so it is that answer only if the memory doesn't change. Turning's 2.39 has R1 = 0 and is invisible to C. The wear also needs T1: a right C doesn't ensure right wear; a wrong C makes the straining wear unreliable. "One and the same quantity" (pieces.md) is too strong.

8. (decides) Choices missed: rule 2 and T as unknown; a separate f for each term, X[T1] in the direct work included; whether R1 and T1 feel the rest's full effect (the examiner found 11 to 37% error when a joint part was dropped); the slice's lifetime; its Gaussian statistics. "Every such rule passes" is wrong for an added loss that depends on R.

WHAT IT MAY CLAIM
"If the main flow moves the three-swirl correlation exactly, and there is no other loss, a thin, given, Gaussian slice of much larger swirls adds, to second order, E[l_a R1 + h.c.] to the equation of R and E[Λ_a T1] + (1/2)E[σ''(R1,R1)] to that of T, with R1 and T1 the closure's full first-order answers. For a constant straining gradient, a k^(-5/3) range and R strained for the same time, the σ'' term weakens the hand-down by 1.27 (t²/2) S:S and the T terms together by 3.65, average R held. For turning the σ'' term is zero. A loss that depends on R brings further terms of the same order."

WHAT IT MAY NOT CLAIM
That the demand alone fixes this; that way 3 or way 4 as described passes; that W may be added freely; that the ladder ends "by the demand" or in a continuous range; that weak shear fixes the wear by turning; that 3.65 or 2.29 is a loss rate, a Ko or a fact about real turbulence; anything on like sizes.

NOT CHECKED
Later times; R1 with X[T1] in the range (only its possible shapes at -11/3); W's lopsided term as a number; walls; possible averages; prior art; the 17 rows; verify_logs.py. The small closure tests algebra, not turbulence. I read the earlier judge's uncommitted program for the definition of 2.29; the numbers are from my own code.
